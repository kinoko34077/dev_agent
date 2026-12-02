"""Run one bounded development-worker request and store its handoff artifact."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import difflib
import json
import os
from pathlib import Path
from pathlib import PurePosixPath
import shlex
import subprocess
import sys
import time
from typing import Any, Mapping
from uuid import NAMESPACE_URL, uuid4, uuid5

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.devfarm_contracts import (
    VERIFICATION_TRUST_LEVELS,
    WORKER_OUTPUT_MODES,
    canonical_digest,
    normalize_patch_hunk_counts,
    parse_host_test_command,
    sha256_text,
    validate_manifest,
    validate_patch,
    validate_result,
)
from scripts.devfarm_errors import DevFarmError
from scripts.devfarm_workspace import prepare_worktree, write_result
from src.dev_agent.security.protected_paths import is_protected_path
from src.dev_agent.domain.protocol import ModelRequest
from src.dev_agent.providers.base import ModelProvider, ProviderError
from src.dev_agent.providers.host_dispatch import HostProviderDispatch, route_through_host
from scripts.devfarm_worker_admission import (
    DevFarmActivationPolicy,
    DevFarmWorkerEligibility,
    WORKER_PROVIDER_CHOICES,
    validate_worker_provider as shared_validate_worker_provider,
)
from scripts.devfarm_provider_runtime import build_worker_provider
from scripts.devfarm_repository import git_bytes, git_process, read_json
from src.dev_agent.security.egress import (
    EgressManifest,
    contains_secret_candidate,
    contains_secret_candidate_in_value,
)
from scripts.devfarm_metrics import WorkerMetricsError, WorkerMetricsStore
from scripts.devfarm_artifacts import (
    MAX_TEST_OUTPUT_CHARS,
    attempt_id as shared_attempt_id,
    bounded_test_output as shared_bounded_test_output,
    list_verification_records as shared_list_verification_records,
    read_latest_result_projection as shared_read_latest_result_projection,
    result_directories as shared_result_directories,
    write_immutable_text as shared_write_immutable_text,
    write_latest_result_projection as shared_write_latest_result_projection,
    write_verification_record as shared_write_verification_record,
)
from scripts.devfarm_worker_prompt import build_worker_prompt, repair_system_instruction
from scripts.devfarm_localized_edit import materialize_localized_edits
from scripts.devfarm_feasibility import assess_worker_feasibility
from scripts.devfarm_refinement import build_concrete_failure_spec
from src.dev_agent.intelligence.convergence import RepairDirective
from scripts.devfarm_worker_input import (
    MAX_INPUT_FILE_BYTES as SHARED_MAX_INPUT_FILE_BYTES,
    build_worker_input_context,
)
from scripts.devfarm_worker_output import (
    LOCALIZED_FILE_EDIT_MODE,
    LOCALIZED_WORKER_OUTPUT_KEYS,
    MINIMAL_WORKER_OUTPUT_KEYS,
    build_worker_metrics,
    extract_json_object,
    full_worker_output_schema,
    localized_worker_output_schema,
    minimal_worker_output_schema,
    normalize_model_status,
    safe_host_failure_metadata,
    safe_usage,
    worker_output_mode,
    worker_proposal_preflight_failure,
    worker_proposal_preflight_success,
)
from scripts.devfarm_verification import (
    HostVerificationRunner as shared_host_verification_runner,
    target_is_independent as shared_target_is_independent,
    validate_host_test_targets as shared_validate_host_test_targets,
)


MAX_INPUT_FILE_BYTES = SHARED_MAX_INPUT_FILE_BYTES
MAX_OUTPUT_TEXT_CHARS = 32 * 1024
LOCAL_OLLAMA_MAX_OUTPUT_TOKENS = 8_192
LOCALIZED_EDIT_MAX_OUTPUT_TOKENS = 4_096
MAX_VERIFICATION_WALL_CLOCK_SECONDS = 10 * 60

# Local compatibility name; cross-script imports use the public path-policy
# symbol above so the architecture checker can enforce the boundary.
_is_protected = is_protected_path


_extract_json = extract_json_object


def _is_within(root: Path, candidate: Path) -> bool:
    return candidate == root or root in candidate.parents


def _git_process(workspace: Path, *arguments: str, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    # Keep the historical Worker-specific CRLF handling while using the
    # shared Host repository process boundary.
    return git_process(workspace, *arguments, input_text=input_text, cr_at_eol=True)


def _git(workspace: Path, *arguments: str) -> str:
    result = _git_process(workspace, *arguments)
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "unknown Git error"
        raise DevFarmError(f"worker worktree Git validation failed: {detail}")
    return result.stdout.strip()


def _git_bytes(workspace: Path, *arguments: str) -> bytes:
    result = git_bytes(workspace, *arguments)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).decode("utf-8", errors="replace").strip() or "unknown Git error"
        raise DevFarmError(f"worker Git object read failed: {detail}")
    return result.stdout


def _validate_patch_application(workspace: Path, patch: str) -> None:
    if not patch:
        return
    checked = _git_process(
        workspace,
        "apply",
        "--check",
        "--ignore-whitespace",
        "--whitespace=error",
        "-",
        input_text=patch,
    )
    if checked.returncode != 0:
        detail = checked.stderr.strip() or checked.stdout.strip() or "unknown patch check error"
        raise DevFarmError(f"worker patch apply check failed: {detail}")


def _workspace(root: Path, manifest: Mapping[str, Any]) -> Path:
    farm_path = root / ".devfarm"
    worktree_path = farm_path / "worktrees"
    if farm_path.is_symlink() or worktree_path.is_symlink():
        raise DevFarmError("worker farm paths cannot be symlinks")
    farm_root = farm_path.resolve()
    if not _is_within(root, farm_root):
        raise DevFarmError("worker farm resolves outside repository")
    worktree_root = worktree_path.resolve()
    if not _is_within(farm_root, worktree_root):
        raise DevFarmError("worker worktrees resolve outside .devfarm")
    candidate = worktree_root / str(manifest["task_id"])
    if candidate.is_symlink():
        raise DevFarmError("worker worktree symlinks are not allowed")
    if not candidate.is_dir():
        raise DevFarmError("worker worktree does not exist; repository-root fallback is forbidden")
    workspace = candidate.resolve()
    if not _is_within(worktree_root, workspace):
        raise DevFarmError("worker worktree resolves outside .devfarm/worktrees")
    head = _git(workspace, "rev-parse", "HEAD")
    try:
        expected = _git(workspace, "rev-parse", "--verify", f"{manifest['base_revision']}^{{commit}}")
    except DevFarmError as exc:
        raise DevFarmError("worker worktree base_revision cannot be resolved") from exc
    if head != expected:
        raise DevFarmError(f"worker worktree HEAD does not match manifest base_revision: {head} != {expected}")
    status = _git(workspace, "status", "--porcelain")
    if status:
        raise DevFarmError("worker worktree is dirty before execution")
    return workspace


def _reset_failed_verification_workspace(workspace: Path) -> None:
    """Return a failed verification worktree to its pinned base state.

    Verification worktrees are disposable and may be reused by a bounded
    rework attempt.  A failed test must not leave the applied proposal or
    generated files looking like operator changes on the next attempt.
    """

    reset = _git_process(workspace, "reset", "--hard", "HEAD")
    if reset.returncode != 0:
        detail = reset.stderr.strip() or reset.stdout.strip() or "unknown Git reset error"
        raise DevFarmError(f"failed verification worktree cleanup: {detail}")
    cleaned = _git_process(workspace, "clean", "-fd", "--")
    if cleaned.returncode != 0:
        detail = cleaned.stderr.strip() or cleaned.stdout.strip() or "unknown Git clean error"
        raise DevFarmError(f"failed verification worktree cleanup: {detail}")


def _proposal_workspace(root: Path, manifest: Mapping[str, Any]) -> Path:
    """Return the read-only proposal source without requiring a worktree.

    Proposal generation may inspect only the operator-scoped files at the
    exact manifest revision.  It does not depend on the current checkout, so
    Codex may commit or leave unrelated working-tree changes while an older
    proposal remains in flight.  Git worktrees are deliberately not created
    here; they belong to the host-verification stage.
    """

    root = root.resolve()
    try:
        top_level = Path(_git(root, "rev-parse", "--show-toplevel")).resolve()
    except DevFarmError as exc:
        raise DevFarmError("proposal source is not a Git repository") from exc
    if top_level != root:
        raise DevFarmError("proposal source must be the repository root")
    try:
        expected = _git(root, "rev-parse", "--verify", f"{manifest['base_revision']}^{{commit}}")
    except DevFarmError as exc:
        raise DevFarmError("proposal base_revision cannot be resolved") from exc
    for relative in manifest.get("outbound_files", ()):
        read_file_at_revision(root, expected, relative)
    return root


def read_file_at_revision(root: str | Path, revision: str, relative: str) -> bytes:
    """Read one UTF-8-independent blob from a validated Git commit object.

    The caller performs the content-size and UTF-8 checks.  This function only
    resolves a commit, verifies that the exact path is a regular blob (not a
    symlink, submodule, or directory), and returns the bytes stored in that
    object.  It never reads the checkout's working-tree file.
    """

    repository = Path(root).resolve()
    if not isinstance(relative, str) or not relative.strip():
        raise DevFarmError("Git object path must be a non-empty string")
    normalized = relative.strip().replace("\\", "/")
    parsed = PurePosixPath(normalized)
    if parsed.is_absolute() or any(part in {"", ".", ".."} for part in parsed.parts):
        raise DevFarmError(f"Git object path must be a safe relative path: {relative}")
    normalized = parsed.as_posix()
    if _is_protected(normalized):
        raise DevFarmError(f"protected worker input cannot be sent: {normalized}")
    try:
        resolved = _git(repository, "rev-parse", "--verify", f"{revision}^{{commit}}")
    except DevFarmError as exc:
        raise DevFarmError(f"proposal base_revision cannot be resolved: {revision}") from exc
    tree = _git(repository, "ls-tree", "-r", "-z", resolved, "--", normalized)
    entry = next((item for item in tree.split("\0") if item.endswith(f"\t{normalized}")), None)
    if entry is None:
        raise DevFarmError(f"worker input file does not exist at base_revision: {normalized}")
    header, path = entry.split("\t", 1)
    fields = header.split()
    if path != normalized or len(fields) != 3 or fields[1] != "blob":
        raise DevFarmError(f"worker input at base_revision is not a regular file: {normalized}")
    if fields[0] == "120000":
        raise DevFarmError(f"worker input symlink at base_revision is not allowed: {normalized}")
    return _git_bytes(repository, "show", f"{resolved}:{normalized}")


def _new_file_paths_are_absent(root: Path, manifest: Mapping[str, Any]) -> None:
    """Fail closed when a manifest labels an existing base path as new."""

    for relative in manifest.get("new_files", ()):
        try:
            read_file_at_revision(root, str(manifest["base_revision"]), relative)
        except DevFarmError as exc:
            expected = f"worker input file does not exist at base_revision: {relative}"
            if expected in str(exc):
                continue
            raise
        raise DevFarmError(f"worker new file already exists at base_revision: {relative}")


def _verification_workspace(root: Path, manifest: Mapping[str, Any]) -> Path:
    """Load or create the isolated worktree used by host verification."""

    farm_path = root / ".devfarm"
    worktree_path = farm_path / "worktrees"
    if farm_path.is_symlink() or worktree_path.is_symlink():
        raise DevFarmError("worker farm paths cannot be symlinks")
    farm_root = farm_path.resolve()
    if not _is_within(root, farm_root):
        raise DevFarmError("worker farm resolves outside repository")
    worktree_root = worktree_path.resolve()
    if not _is_within(farm_root, worktree_root):
        raise DevFarmError("worker worktrees resolve outside .devfarm")
    candidate = worktree_root / str(manifest["task_id"])
    if candidate.is_symlink():
        raise DevFarmError("worker worktree symlinks are not allowed")
    if not candidate.exists():
        branch = f"agent/devfarm/{manifest['task_id']}"
        try:
            prepare_worktree(
                root,
                task_id=str(manifest["task_id"]),
                branch=branch,
                revision=str(manifest["base_revision"]),
            )
        except (DevFarmError, FileExistsError, OSError, RuntimeError) as exc:
            raise DevFarmError(f"worker verification worktree could not be created: {exc}") from exc
    return _workspace(root, manifest)


def _resolve_input_file(workspace: Path, relative: str) -> Path:
    if _is_protected(relative):
        raise DevFarmError(f"protected worker input cannot be sent: {relative}")
    current = workspace
    for part in Path(relative).parts:
        current = current / part
        if current.is_symlink():
            raise DevFarmError(f"worker input symlink is not allowed: {relative}")
    resolved = (workspace / relative).resolve()
    if not _is_within(workspace, resolved):
        raise DevFarmError(f"worker input resolves outside worktree: {relative}")
    if not resolved.is_file():
        raise DevFarmError(f"worker input file cannot be read: {relative}")
    return resolved


def _contains_secret(value: str) -> bool:
    return contains_secret_candidate(value)


MAX_FILE_REPLACEMENT_FILES = 8
MAX_FILE_REPLACEMENT_CHARS = MAX_OUTPUT_TEXT_CHARS
MAX_FILE_REPLACEMENT_LINES = 8_192


def _materialize_file_replacements(
    root: Path,
    manifest: Mapping[str, Any],
    replacements: Mapping[str, Any],
    *,
    require_single_line_items: bool = False,
) -> tuple[str, list[str], str, tuple[str, ...]]:
    """Turn bounded complete-file output into a Host-generated unified diff.

    A Worker may find a literal unified diff difficult to format. This
    fallback accepts complete UTF-8 text only for files that were already sent
    in the Host egress manifest. The Host reads the exact base revision,
    performs the content scan, and creates the patch; the model never supplies
    patch headers or hunk ranges for this path.
    """

    if not isinstance(replacements, Mapping):
        raise DevFarmError("file_replacements must be an object")
    if len(replacements) > MAX_FILE_REPLACEMENT_FILES:
        raise DevFarmError(f"file_replacements exceed {MAX_FILE_REPLACEMENT_FILES} files")
    allowed = set(manifest["allowed_files"])
    outbound = set(manifest["outbound_files"])
    new_files = set(manifest.get("new_files", ()))
    normalized_entries: list[tuple[str, str]] = []
    seen: set[str] = set()
    total_chars = 0
    encodings: set[str] = set()
    canonicalization_rules: list[str] = []
    for raw_path, replacement in replacements.items():
        if not isinstance(raw_path, str) or not raw_path.strip():
            raise DevFarmError("file replacement path must be a non-empty string")
        normalized_path = raw_path.strip().replace("\\", "/")
        parsed_path = PurePosixPath(normalized_path)
        if parsed_path.is_absolute() or any(part in {"", ".", ".."} for part in parsed_path.parts):
            raise DevFarmError("file replacement path must be a safe relative path")
        normalized_path = parsed_path.as_posix()
        if normalized_path in seen:
            raise DevFarmError(f"duplicate file replacement path: {normalized_path}")
        seen.add(normalized_path)
        if normalized_path not in allowed:
            raise DevFarmError(f"file replacement path is outside manifest allowed_files: {normalized_path}")
        if normalized_path not in outbound and normalized_path not in new_files:
            raise DevFarmError(
                "file replacement path must be present in manifest outbound_files "
                f"or new_files: {normalized_path}"
            )
        if isinstance(replacement, list):
            if len(replacement) > MAX_FILE_REPLACEMENT_LINES:
                raise DevFarmError(f"file replacement has too many lines: {normalized_path}")
            if any(not isinstance(line, str) for line in replacement):
                raise DevFarmError(f"file replacement lines must be strings: {normalized_path}")
            # Models commonly serialize the final newline as an extra empty
            # line.  Canonicalize that transport artifact before generating a
            # patch; git's whitespace=error must still reject real blank
            # lines before EOF, but a single final newline is always valid.
            # The structured schema asks for one source line per item, but a
            # few local providers return a complete multiline fragment in one
            # array element.  Splitting only explicit CR/LF separators is a
            # meaning-preserving transport normalization; the resulting Host
            # patch remains subject to the same scope, secret, NUL, size and
            # independent verification checks.  Do not infer anchors or
            # source content here.
            replacement = list(replacement)
            if any("\r" in line or "\n" in line for line in replacement):
                # Some structured-output implementations still return a
                # complete multi-line fragment inside one array element even
                # when the schema asks for one source line per element.  A
                # deterministic split is meaning-preserving here: the Host
                # joins the resulting source lines with LF exactly as it does
                # for a conforming line array.  Do not guess paths or source
                # content; only normalize the explicit line separators.
                expanded: list[str] = []
                for line in replacement:
                    if "\r" in line or "\n" in line:
                        pieces = line.splitlines()
                        expanded.extend(pieces if pieces else [""])
                    else:
                        expanded.append(line)
                replacement = expanded
                canonicalization_rules.append("line_array_embedded_newline_split")
            while replacement and replacement[-1] == "":
                replacement.pop()
                canonicalization_rules.append("line_array_terminal_empty_lines")
            replacement = "\n".join(replacement)
            if replacement:
                replacement += "\n"
            encodings.add("lines")
        elif isinstance(replacement, str):
            if require_single_line_items:
                raise DevFarmError("minimal Worker file replacements must be line arrays")
            encodings.add("text")
        else:
            raise DevFarmError(f"file replacement content must be text or lines: {normalized_path}")
        if "\x00" in replacement:
            raise DevFarmError(f"file replacement contains NUL bytes: {normalized_path}")
        if replacement and not replacement.endswith("\n"):
            raise DevFarmError(f"file replacement must end with a newline: {normalized_path}")
        total_chars += len(replacement)
        if total_chars > MAX_FILE_REPLACEMENT_CHARS:
            raise DevFarmError(f"file replacements exceed {MAX_FILE_REPLACEMENT_CHARS} characters")
        if _contains_secret(replacement):
            raise DevFarmError(f"file replacement contains a secret candidate: {normalized_path}")
        base_text: str | None
        try:
            base_bytes = read_file_at_revision(root, str(manifest["base_revision"]), normalized_path)
        except DevFarmError as exc:
            expected = f"worker input file does not exist at base_revision: {normalized_path}"
            if normalized_path not in new_files or expected not in str(exc):
                raise
            base_text = None
        else:
            try:
                base_text = base_bytes.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise DevFarmError(f"file replacement base is not UTF-8: {normalized_path}") from exc
            if "\x00" in base_text:
                raise DevFarmError(f"file replacement base contains NUL bytes: {normalized_path}")
            if base_text == replacement:
                raise DevFarmError(f"file replacement does not change the base file: {normalized_path}")
        if base_text is None and not replacement:
            raise DevFarmError(f"new file replacement must be non-empty: {normalized_path}")
        normalized_entries.append((normalized_path, replacement))

    patches: list[str] = []
    changed_paths: list[str] = []
    for normalized_path, replacement in sorted(normalized_entries):
        try:
            base_bytes = read_file_at_revision(root, str(manifest["base_revision"]), normalized_path)
        except DevFarmError as exc:
            expected = f"worker input file does not exist at base_revision: {normalized_path}"
            if normalized_path not in new_files or expected not in str(exc):
                raise
            body = "".join(
                difflib.unified_diff(
                    [],
                    replacement.splitlines(keepends=True),
                    fromfile="/dev/null",
                    tofile=f"b/{normalized_path}",
                    n=3,
                )
            )
            if not body:
                raise DevFarmError(f"file replacement produced no diff: {normalized_path}")
            patches.append(
                f"diff --git a/{normalized_path} b/{normalized_path}\n"
                f"new file mode 100644\n{body}"
            )
        else:
            base_text = base_bytes.decode("utf-8")
            body = "".join(
                difflib.unified_diff(
                    base_text.splitlines(keepends=True),
                    replacement.splitlines(keepends=True),
                    fromfile=f"a/{normalized_path}",
                    tofile=f"b/{normalized_path}",
                    n=3,
                )
            )
            if not body:
                raise DevFarmError(f"file replacement produced no diff: {normalized_path}")
            patches.append(f"diff --git a/{normalized_path} b/{normalized_path}\n{body}")
        changed_paths.append(normalized_path)
    patch = "".join(patches)
    if len(patch) > MAX_OUTPUT_TEXT_CHARS:
        raise DevFarmError(f"Host-generated replacement patch exceeds {MAX_OUTPUT_TEXT_CHARS} characters")
    encoding = "lines" if encodings == {"lines"} else "text"
    return patch, changed_paths, encoding, tuple(dict.fromkeys(canonicalization_rules))


_canonical_digest = canonical_digest
_sha256_text = sha256_text


# Keep the historical private names for in-process callers and old fixtures,
# while making the shared public modules the runtime source of truth.
HostVerificationRunner = shared_host_verification_runner
_validate_host_test_targets = shared_validate_host_test_targets
_target_is_independent = shared_target_is_independent
_bounded_test_output = shared_bounded_test_output
_attempt_id = shared_attempt_id
_result_directories = shared_result_directories
_write_immutable_text = shared_write_immutable_text
_write_verification_record = shared_write_verification_record
_list_verification_records = shared_list_verification_records
_write_latest_result_projection = shared_write_latest_result_projection


def _input_context_with_manifest(
    workspace: Path,
    manifest: Mapping[str, Any],
    *,
    destination: str | None = None,
) -> tuple[str, EgressManifest]:
    manifest = validate_manifest(manifest)
    return build_worker_input_context(
        manifest,
        read_file_at_revision=lambda revision, relative: read_file_at_revision(
            workspace,
            revision,
            relative,
        ),
        destination=destination,
    )


def _input_context(workspace: Path, manifest: Mapping[str, Any]) -> str:
    """Keep the historical context-only helper while using host egress checks."""

    context, _egress_manifest = _input_context_with_manifest(workspace, manifest)
    return context


def _rework_compensation(manifest: Mapping[str, Any]) -> dict[str, Any] | None:
    """Read one Host-owned compensation decision from a rework handoff.

    The decision is reference-first and immutable for this attempt.  The
    Worker honors only the small allowlist needed to switch an existing-file
    repair to Host-assembled localized edits; it never trusts model output to
    choose a mode.
    """

    handoff = manifest.get("rework_handoff")
    if not isinstance(handoff, Mapping):
        return None
    contexts: list[Mapping[str, Any]] = []
    candidates: list[Any] = [handoff.get("repair_context")]
    for key in ("references", "payload_reference"):
        nested = handoff.get(key)
        if isinstance(nested, Mapping):
            candidates.append(nested.get("repair_context"))
            candidates.append(nested)
    for candidate in candidates:
        if isinstance(candidate, Mapping):
            context = candidate.get("repair_context") if isinstance(candidate.get("repair_context"), Mapping) else candidate
            if isinstance(context, Mapping):
                contexts.append(context)
    decisions: list[dict[str, Any]] = []
    for context in contexts:
        value = context.get("compensation")
        if not isinstance(value, Mapping):
            continue
        authority = value.get("authority")
        action = value.get("action")
        mode = value.get("output_mode")
        if authority != "host_policy":
            raise DevFarmError("rework compensation authority is not Host-owned")
        if not isinstance(action, str) or action not in {
            "switch_output_mode",
            "repair_same_task",
            "add_minimal_context",
            "reframe_task",
            "stop_model_repair",
        }:
            raise DevFarmError("rework compensation action is unsupported")
        if mode is not None and (not isinstance(mode, str) or mode not in WORKER_OUTPUT_MODES):
            raise DevFarmError("rework compensation output mode is unsupported")
        decision = dict(value)
        prompt_contract = decision.get("prompt_contract")
        if prompt_contract is None:
            prompt_contract = {
                "switch_output_mode": "host-localized-edit",
                "repair_same_task": "bounded-repair-delta",
                "add_minimal_context": "bounded-category-context",
                "reframe_task": "upper-reframe",
                "stop_model_repair": "no-model-replay",
            }.get(action)
            if prompt_contract is not None:
                decision["prompt_contract"] = prompt_contract
        if not isinstance(prompt_contract, str) or prompt_contract not in {
            "host-localized-edit",
            "bounded-repair-delta",
            "bounded-category-context",
            "upper-reframe",
            "no-model-replay",
        }:
            raise DevFarmError("rework compensation prompt contract is unsupported")
        decisions.append(decision)
    if not decisions:
        return None
    first = decisions[0]
    if any(item != first for item in decisions[1:]):
        raise DevFarmError("rework compensation decisions conflict")
    return first


def _prompt(
    manifest: Mapping[str, Any],
    inputs: str,
    *,
    egress_manifest: EgressManifest | None = None,
    local_ollama: bool = False,
    minimal_proposal: bool = False,
    localized_proposal: bool = False,
) -> str:
    """Backward-compatible Worker prompt entrypoint."""

    return build_worker_prompt(
        manifest,
        inputs,
        egress_manifest=egress_manifest,
        local_ollama=local_ollama,
        minimal_proposal=minimal_proposal,
        localized_proposal=localized_proposal,
    )


_provider = build_worker_provider


# Compatibility export retained for tests and older in-process callers.  The
# shared schema is used for both local Ollama and explicit remote minimal mode.
_OLLAMA_WORKER_RESPONSE_SCHEMA = minimal_worker_output_schema(line_array_only=True)


def inspect_worker_egress(
    root: str | Path,
    manifest_path: str | Path,
    *,
    provider_id: str,
    model: str,
    provider_binding_id: str | None = None,
    timeout_seconds: float = 30.0,
) -> dict[str, Any]:
    """Return a bounded, read-only dispatch preflight without contacting a provider.

    The exact Git-revision inputs are read and scanned so the operator can
    verify destination, binding, and digests before a live Host dispatch.  No
    prompt, source content, credential, endpoint, or ModelRequest is emitted,
    and provider construction is used only for local activation/identity
    checks.
    """

    root_path = Path(root).resolve()
    manifest = validate_manifest(read_json(Path(manifest_path)))
    if not manifest["external_provider_allowed"]:
        raise DevFarmError("external provider execution is not approved by manifest")
    if provider_id not in manifest["approved_provider_ids"]:
        raise DevFarmError(f"provider is not approved by manifest: {provider_id}")
    provider = _provider(provider_id, model, timeout_seconds, provider_binding_id)
    workspace = _proposal_workspace(root_path, manifest)
    _context, egress_manifest = _input_context_with_manifest(
        workspace,
        manifest,
        destination=provider_id,
    )
    return {
        "status": "ready",
        "execution_boundary": "host_process",
        "network_requested": False,
        "source_content_emitted": False,
        "task_id": manifest["task_id"],
        "base_revision": manifest["base_revision"],
        "provider_id": getattr(provider, "provider_id", provider_id),
        "provider_binding_id": getattr(provider, "provider_binding_id", None) or provider_id,
        "model_id": getattr(provider, "model", model),
        "intelligence_tier": getattr(provider, "intelligence_tier", None),
        "egress_manifest": egress_manifest.to_dict(),
    }


def _write_auxiliary_artifacts(
    root: Path,
    task_id: str,
    output: Mapping[str, Any],
    *,
    worker_metrics: Mapping[str, Any] | None = None,
    attempt_id: str | None = None,
    egress_manifest: EgressManifest | None = None,
) -> None:
    selected_attempt = _attempt_id(attempt_id or output.get("attempt_id") or "legacy")
    directories = _result_directories(root, task_id, selected_attempt)
    patch = output.get("patch", "")
    if not isinstance(patch, str):
        raise DevFarmError("worker patch must be a string")
    if len(patch) > MAX_OUTPUT_TEXT_CHARS:
        raise DevFarmError(f"worker patch exceeds {MAX_OUTPUT_TEXT_CHARS} characters")
    proposed = output.get("tests_run", [])
    if not isinstance(proposed, list):
        raise DevFarmError("worker proposed tests must be a list")
    tests = {
        "proposed_test_commands": proposed,
        "model_claims": {
            "tests_run": proposed,
            "tests_passed": output.get("tests_passed"),
        },
        "host_verified_tests": [],
        "worker_metrics": dict(worker_metrics or {}),
    }
    notes = output.get("notes", "")
    if not isinstance(notes, str):
        notes = (
            f"[MODEL_NOTES_NORMALIZED type={type(notes).__name__}]\n"
            f"{json.dumps(notes, ensure_ascii=False, sort_keys=True)}"
        )
    if len(notes) > MAX_OUTPUT_TEXT_CHARS:
        notes = notes[:MAX_OUTPUT_TEXT_CHARS] + f"\n...[TRUNCATED original_chars={len(notes)}]"
    root_directory, attempt_directory = directories
    # The root files are explicitly latest projections.  Only the attempt
    # directory is immutable evidence.
    root_directory.joinpath("patch.diff").write_text(patch, encoding="utf-8")
    root_directory.joinpath("tests.json").write_text(json.dumps(tests, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    root_directory.joinpath("notes.md").write_text(notes + "\n", encoding="utf-8")
    _write_immutable_text(attempt_directory / "patch.diff", patch)
    _write_immutable_text(attempt_directory / "tests.json", json.dumps(tests, ensure_ascii=False, indent=2) + "\n")
    _write_immutable_text(attempt_directory / "notes.md", notes + "\n")
    if egress_manifest is not None:
        if not isinstance(egress_manifest, EgressManifest):
            raise DevFarmError("egress_manifest must be an EgressManifest")
        egress_payload = json.dumps(
            egress_manifest.to_dict(),
            ensure_ascii=False,
            sort_keys=True,
            indent=2,
        ) + "\n"
        root_directory.joinpath("egress-manifest.json").write_text(egress_payload, encoding="utf-8")
        _write_immutable_text(attempt_directory / "egress-manifest.json", egress_payload)


def _record_failed_model_output(
    root: Path,
    manifest: Mapping[str, Any],
    reason: str,
    *,
    worker_metrics: Mapping[str, Any] | None = None,
    proposal_preflight: Mapping[str, Any] | None = None,
    attempt_id: str | None = None,
    egress_manifest: EgressManifest | None = None,
) -> dict[str, Any]:
    selected_attempt = _attempt_id(attempt_id)
    failure_spec = build_concrete_failure_spec(reason, manifest=manifest)
    metrics = dict(worker_metrics or {})
    if proposal_preflight is not None:
        metrics["proposal_preflight"] = dict(proposal_preflight)
    result = {
        "status": "failed",
        "attempt_id": selected_attempt,
        "base_revision": manifest["base_revision"],
        "changed_files": [],
        "tests_run": [],
        "tests_passed": False,
        "model_claims": {},
        "proposed_test_commands": [],
        "host_verified_tests": [],
        "worker_metrics": metrics,
        # This is a bounded deterministic Host-validator reason, not raw model
        # output.  Preserve it for existing failure artifacts while the
        # structured FailureSpec carries the sanitized repair facts.
        "known_issues": [reason],
        "failure_spec": failure_spec.to_dict(),
        "repair_directive": RepairDirective.from_failure_spec(failure_spec).to_dict(),
        "assumptions": ["The model proposal failed deterministic validation; no patch was accepted."],
    }
    write_result(root, result, manifest=manifest)
    _write_auxiliary_artifacts(
        root,
        manifest["task_id"],
        {**result, "patch": "", "notes": reason},
        worker_metrics=result["worker_metrics"],
        attempt_id=selected_attempt,
        egress_manifest=egress_manifest,
    )
    return result


def _record_feasibility_block(
    root: Path,
    manifest: Mapping[str, Any],
    *,
    provider: ModelProvider,
    feasibility: Any,
    attempt_id: str,
) -> dict[str, Any]:
    """Persist a pre-dispatch feasibility stop without creating model repair work.

    A task-size or dependency mismatch is a Host assignment problem, not a
    malformed model response.  Keep it in the attempt denominator while
    preventing a Provider request and avoiding a misleading repair directive.
    """

    projected = feasibility.to_dict()
    reason = "worker feasibility requires reframing before provider dispatch"
    metrics = {
        "provider_id": getattr(provider, "provider_id", None),
        "provider_binding_id": getattr(provider, "provider_binding_id", None),
        "model_id": getattr(provider, "model", getattr(provider, "model_id", None)),
        "task_type": manifest.get("task_type", "unspecified"),
        "attempt_count": 1,
        "retry_count": 0,
        "elapsed_ms": 0,
        "usage": {"cost_minor": 0},
        "pre_dispatch_block": "feasibility",
        "manifest_sha256": _canonical_digest(manifest),
        "feasibility": projected,
        "proposal_preflight": {
            "status": "not_observed",
            "stage": "worker_feasibility",
            "failure_class": "FEASIBILITY",
            "fallback_eligible": False,
            "fallback_disposition": "reframe_before_provider",
            "validator_ref": "worker:feasibility",
        },
        "host_verified": False,
        "host_tests_passed": False,
        "result_accepted": False,
    }
    result = {
        "status": "failed",
        "attempt_id": attempt_id,
        "base_revision": manifest["base_revision"],
        "changed_files": [],
        "tests_run": [],
        "tests_passed": False,
        "model_claims": {},
        "proposed_test_commands": [],
        "host_verified_tests": [],
        "worker_metrics": metrics,
        "known_issues": [reason, *[f"feasibility:{item}" for item in projected["reasons"]]],
        "assumptions": ["No Provider request was sent because Host feasibility did not fit."],
    }
    write_result(root, result, manifest=manifest)
    _write_auxiliary_artifacts(
        root,
        manifest["task_id"],
        {**result, "patch": "", "notes": reason},
        worker_metrics=metrics,
        attempt_id=attempt_id,
    )
    return result


_normalize_model_status = normalize_model_status


def _read_result_artifact(root: Path, manifest: Mapping[str, Any]) -> dict[str, Any]:
    return shared_read_latest_result_projection(root, manifest)


def _attempt_artifact_path(
    root: Path,
    task_id: str,
    attempt_id: str,
    name: str,
    *,
    required: bool = True,
) -> Path | None:
    """Resolve an artifact within the immutable attempt directory.

    The root-level files are only a latest-result projection.  Once a result
    identifies an attempt, verification must read the matching attempt
    artifacts so a later retry or a stale projection cannot change what is
    applied to the worker worktree.
    """

    safe_attempt = _attempt_id(attempt_id)
    if name not in {"patch.diff", "notes.md"}:
        raise DevFarmError("unsupported worker attempt artifact")
    attempt_path = root / ".devfarm" / "results" / task_id / "attempts" / safe_attempt / name
    if attempt_path.is_file():
        return attempt_path
    if safe_attempt != "legacy":
        if not required:
            return None
        raise DevFarmError(f"worker {name} artifact is missing for attempt: {safe_attempt}")
    legacy_path = root / ".devfarm" / "results" / task_id / name
    if required or legacy_path.is_file():
        return legacy_path
    return None


def apply_and_verify(
    root: str | Path,
    manifest_path: str | Path,
    *,
    trust_level: str = "STATIC_ONLY",
    operator_approved: bool = False,
) -> dict[str, Any]:
    """Apply a proposal and optionally run host tests behind an explicit gate.

    External-provider manifests default to STATIC_ONLY.  A caller must make
    the attempt-scoped operator decision explicit before TRUSTED_HOST_EXEC is
    allowed; OS_SANDBOXED is intentionally unavailable until a real OS
    sandbox implementation is supplied.
    """

    if trust_level not in VERIFICATION_TRUST_LEVELS:
        raise DevFarmError(f"unsupported verification trust level: {trust_level}")

    root = Path(root).resolve()
    manifest = validate_manifest(read_json(Path(manifest_path)))
    _new_file_paths_are_absent(root, manifest)
    result = _read_result_artifact(root, manifest)
    attempt_id = _attempt_id(result.get("attempt_id") or "legacy")
    if trust_level == "OS_SANDBOXED":
        raise DevFarmError("OS_SANDBOXED verification is not available on this host")
    if manifest["external_provider_allowed"]:
        if trust_level == "TRUSTED_HOST_EXEC" and operator_approved is not True:
            raise DevFarmError("TRUSTED_HOST_EXEC requires explicit operator approval for this attempt")
    elif trust_level == "TRUSTED_HOST_EXEC" and operator_approved is not True:
        raise DevFarmError("TRUSTED_HOST_EXEC requires explicit operator approval")
    if result["status"] != "completed" or not result["changed_files"]:
        raise DevFarmError("only a completed worker proposal with a non-empty patch may be applied")
    patch_path = _attempt_artifact_path(root, manifest["task_id"], attempt_id, "patch.diff")
    try:
        patch = patch_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise DevFarmError(f"worker patch artifact cannot be read: {exc}") from exc
    actual_changed_files = validate_patch(patch, manifest=manifest)
    if actual_changed_files != result["changed_files"]:
        raise DevFarmError("result changed_files does not match the patch artifact")
    workspace = _verification_workspace(root, manifest)
    if patch:
        _validate_patch_application(workspace, patch)
        applied = _git_process(
            workspace,
            "apply",
            "--ignore-whitespace",
            "--whitespace=error",
            "-",
            input_text=patch,
        )
        if applied.returncode != 0:
            detail = applied.stderr.strip() or applied.stdout.strip() or "unknown patch apply error"
            raise DevFarmError(f"worker patch apply failed: {detail}")

    verified: list[dict[str, Any]] = []
    independent_verification = False
    if trust_level == "TRUSTED_HOST_EXEC":
        verification_runner = HostVerificationRunner(timeout_seconds=120)
        verification_started = time.monotonic()
        changed_set = frozenset(actual_changed_files)
        for command in manifest["test_commands"]:
            if time.monotonic() - verification_started >= MAX_VERIFICATION_WALL_CLOCK_SECONDS:
                raise DevFarmError("worker verification exceeded total wall-clock budget")
            tokens = parse_host_test_command(command)
            _validate_host_test_targets(workspace, tokens)
            targets = {
                token.split("::", 1)[0].replace("\\", "/")
                for token in tokens[3:]
                if token not in {"-q", "-x"} and not token.startswith("--maxfail=")
            }
            if any(_target_is_independent(workspace, t, changed_set) for t in targets):
                independent_verification = True
            host_result = verification_runner.run(tokens, cwd=workspace)
            verified.append(
                {
                    "command": command,
                    "exit_code": host_result["returncode"],
                    "passed": host_result["returncode"] == 0 and not host_result["timed_out"],
                    "stdout": _bounded_test_output(host_result["stdout"]),
                    "stderr": _bounded_test_output(host_result["stderr"]),
                    "timed_out": host_result["timed_out"],
                    "output_truncated": host_result["output_truncated"],
                    "containment": host_result["containment"],
                }
            )

    tests_passed = bool(verified) and all(item["passed"] for item in verified)
    if trust_level == "TRUSTED_HOST_EXEC" and not tests_passed:
        _reset_failed_verification_workspace(workspace)
    result["tests_run"] = list(manifest["test_commands"])
    result["tests_passed"] = tests_passed
    result["host_verified_tests"] = verified
    result["status"] = "completed" if (tests_passed or trust_level == "STATIC_ONLY") else "failed"
    metrics = dict(result.get("worker_metrics", {}))
    metrics.update(
        {
            "host_verified": bool(verified),
            "host_verified_test_count": len(verified),
            "host_tests_passed": tests_passed,
            "independent_verification": independent_verification,
            "result_accepted": result["status"] == "completed" and tests_passed and independent_verification and (trust_level == "OS_SANDBOXED" or (trust_level == "TRUSTED_HOST_EXEC" and operator_approved is True)),
            "verification_trust_level": trust_level,
            "operator_approved": operator_approved is True,
        }
    )
    result["worker_metrics"] = metrics
    result["attempt_id"] = attempt_id
    issues = list(result["known_issues"])
    if not tests_passed:
        issues.append("host verification did not pass")
    if trust_level == "STATIC_ONLY":
        issues.append("STATIC_ONLY: patched code was not executed on the host")
    elif not independent_verification:
        issues.append("host verification did not include an unmodified trusted target")
    result["known_issues"] = issues
    notes_path = _attempt_artifact_path(
        root,
        manifest["task_id"],
        attempt_id,
        "notes.md",
        required=False,
    )
    notes = notes_path.read_text(encoding="utf-8") if notes_path is not None else "Host verification completed; no model notes artifact was available."
    if notes_path is None:
        (root / ".devfarm" / "results" / manifest["task_id"] / "notes.md").write_text(notes + "\n", encoding="utf-8")
    verification_record = {
        "attempt_id": attempt_id,
        "patch_sha256": _sha256_text(patch),
        "manifest_sha256": _canonical_digest(manifest),
        "base_revision": manifest["base_revision"],
        "test_spec_sha256": _canonical_digest(manifest["test_commands"]),
        "containment_level": trust_level,
        "verified_tests": verified,
        "independent_verification": independent_verification,
        "verified_at": datetime.now(timezone.utc).isoformat(),
        "operator_approved": operator_approved is True,
    }
    verification_id = _write_verification_record(root, manifest, attempt_id, verification_record)
    result["verification_id"] = verification_id

    # The verification artifact is the authoritative correlation point for
    # Host Verification.  Record metrics only after its id exists so a
    # durable observation can never claim an unbound verification result.
    try:
        with WorkerMetricsStore(root / ".devfarm" / "metrics.sqlite3") as metrics_store:
            metrics_store.record(manifest=manifest, result=result)
    except WorkerMetricsError:
        # Metrics are host-side observability, not acceptance authority.  Keep
        # the verified result durable while making a storage failure explicit
        # instead of silently claiming that the sample was accumulated.
        metrics["durable_recorded"] = False
        metrics["durable_record_error"] = "metrics_storage_rejected"
    else:
        metrics["durable_recorded"] = True
    result["worker_metrics"] = metrics
    _write_latest_result_projection(root, result, manifest=manifest)
    return result


def _safe_usage(usage: Any) -> dict[str, Any]:
    """Backward-compatible alias for the shared bounded usage projection."""

    return safe_usage(usage)


def _worker_metrics(
    provider: ModelProvider,
    request: ModelRequest,
    *,
    response: Any = None,
    elapsed_ms: int = 0,
    task_type: str = "unspecified",
) -> dict[str, Any]:
    """Backward-compatible alias for the shared Worker metric projection."""

    return build_worker_metrics(
        provider,
        request,
        response=response,
        elapsed_ms=elapsed_ms,
        task_type=task_type,
    )


def _request_task_id(manifest: Mapping[str, Any]) -> str:
    """Map a human-readable manifest id to the protocol's stable UUID task id."""

    return str(uuid5(NAMESPACE_URL, f"dev_agent.devfarm/{manifest['task_id']}"))


def _validate_worker_provider(
    provider: ModelProvider,
    *,
    allow_local: bool = False,
) -> tuple[str, str, str, str | None, DevFarmWorkerEligibility]:
    """Backward-compatible alias for Host-owned admission validation."""

    return shared_validate_worker_provider(provider, allow_local=allow_local)


def run_worker(
    root: str | Path,
    manifest_path: str | Path,
    *,
    provider: ModelProvider,
    host_dispatch: HostProviderDispatch | None = None,
    local_trial: bool = False,
) -> dict[str, Any]:
    root = Path(root).resolve()
    manifest = validate_manifest(read_json(Path(manifest_path)))
    attempt_id = _attempt_id()
    if not manifest["external_provider_allowed"]:
        raise DevFarmError("external provider execution is not approved by manifest")
    provider_id, model_id, _binding_id, _tier, _eligibility = _validate_worker_provider(
        provider,
        allow_local=local_trial,
    )
    output_mode = worker_output_mode(
        manifest["output_contract"],
        local_ollama=provider_id == "ollama",
    )
    compensation = _rework_compensation(manifest)
    if compensation is not None:
        action = compensation.get("action")
        if action in {"stop_model_repair", "reframe_task"}:
            raise DevFarmError("rework compensation does not permit direct Worker repair")
        if action == "switch_output_mode":
            override = compensation.get("output_mode")
            if override is None:
                raise DevFarmError("rework compensation mode override is missing")
            if override == LOCALIZED_FILE_EDIT_MODE:
                outbound = {
                    path
                    for path in manifest.get("outbound_files", ())
                    if isinstance(path, str) and path.strip()
                }
                new_files = {
                    path
                    for path in manifest.get("new_files", ())
                    if isinstance(path, str) and path.strip()
                }
                if not outbound or outbound & new_files:
                    raise DevFarmError("localized compensation requires existing outbound files")
            output_mode = override
    worker_tier = _tier or _eligibility.intelligence_tier
    if not isinstance(worker_tier, str) or not worker_tier.strip():
        raise DevFarmError("worker provider has no Host-admitted intelligence tier")
    if provider_id not in manifest["approved_provider_ids"]:
        raise DevFarmError(f"provider is not approved by manifest: {provider_id}")
    # Stage A is remote proposal only.  Do not require or create a Git
    # worktree until a valid proposal reaches apply_and_verify().
    workspace = _proposal_workspace(root, manifest)
    effective_manifest = manifest
    declared_contract = manifest.get("output_contract")
    if isinstance(declared_contract, Mapping):
        effective_contract = dict(declared_contract)
        effective_contract["mode"] = output_mode
        if output_mode == LOCALIZED_FILE_EDIT_MODE and compensation is not None:
            budget = compensation.get("expected_output_chars")
            if budget is not None:
                effective_contract["expected_output_chars"] = budget
        if effective_contract != declared_contract:
            effective_manifest = dict(manifest)
            effective_manifest["output_contract"] = effective_contract
    max_output_tokens = (
        LOCAL_OLLAMA_MAX_OUTPUT_TOKENS
        if output_mode == "minimal_file_replacement"
        else LOCALIZED_EDIT_MAX_OUTPUT_TOKENS
        if output_mode == LOCALIZED_FILE_EDIT_MODE
        else 4096
    )
    declared_output_budget = effective_manifest.get("output_contract", {}).get("max_output_tokens")
    if declared_output_budget is not None:
        max_output_tokens = min(max_output_tokens, declared_output_budget)
    feasibility_inputs: dict[str, bytes] = {}
    for relative in manifest.get("read_files", ()):
        try:
            feasibility_inputs[relative] = read_file_at_revision(
                workspace,
                manifest["base_revision"],
                relative,
            )
        except DevFarmError:
            # The feasibility boundary records the missing dependency and
            # stops before egress/provider construction; it must not turn a
            # malformed assignment into a provider failure.
            continue
    feasibility = assess_worker_feasibility(
        effective_manifest,
        feasibility_inputs,
        max_output_tokens=max_output_tokens,
    )
    if feasibility.status != "fits":
        return _record_feasibility_block(
            root,
            manifest,
            provider=provider,
            feasibility=feasibility,
            attempt_id=attempt_id,
        )
    inputs, egress_manifest = _input_context_with_manifest(workspace, manifest, destination=provider_id)
    messages = [
        {"role": "system", "content": "Return the bounded development-worker result as JSON only."},
    ]
    repair_instruction = repair_system_instruction(effective_manifest)
    if repair_instruction is not None:
        messages.append({"role": "system", "content": repair_instruction})
    if output_mode == "minimal_file_replacement":
        messages.append(
            {
                "role": "system",
                "content": (
                    "For this bounded change proposal, the only required output key is "
                    "file_replacements. Use a complete replacement for one allowed output file. "
                    "Do not emit status metadata or a unified diff; the Host derives those facts."
                ),
            }
        )
    elif output_mode == LOCALIZED_FILE_EDIT_MODE:
        messages.append(
            {
                "role": "system",
                "content": (
                    "For this bounded change proposal, the only required output key is file_edits. "
                    "Use exact non-overlapping line anchors from the pinned base file; the Host will "
                    "construct and validate the unified diff."
                ),
            }
        )
    messages.append(
        {
            "role": "user",
            "content": _prompt(
                effective_manifest,
                inputs,
                egress_manifest=egress_manifest,
                local_ollama=provider_id == "ollama",
                minimal_proposal=output_mode == "minimal_file_replacement",
                localized_proposal=output_mode == LOCALIZED_FILE_EDIT_MODE,
            ),
        }
    )
    request = ModelRequest(
        # DevFarm task ids are intentionally readable and are validated by the
        # manifest contract.  ModelRequest has a stricter UUID task identity;
        # keep both identities without weakening either contract.
        task_id=_request_task_id(manifest),
        messages=messages,
        requested_capabilities=["text"],
        metadata={
            "devfarm_task_id": manifest["task_id"],
            "egress_manifest_sha256": egress_manifest.manifest_sha256,
            "execution_role": "worker",
            "task_fit": "coding",
            "proposal_only": True,
            "quality_tier_advisory": True,
            "authority": "host_validation_required",
            "intelligence_routing": "bounded",
            "allowed_intelligence_tiers": [worker_tier],
            **(
                {"worker_generation_controls": {"temperature": 0}}
                if provider_id == "ollama"
                else {}
            ),
            **({"worker_compensation": compensation} if compensation is not None else {}),
            **({"allow_unknown_quota": True} if _eligibility.billing_admitted else {}),
        },
        response_schema=(
            localized_worker_output_schema(
                allowed_paths=tuple(
                    path
                    for path in manifest["outbound_files"]
                    if isinstance(path, str) and path.strip()
                )
            )
            if output_mode == LOCALIZED_FILE_EDIT_MODE
            else minimal_worker_output_schema(
                allowed_paths=tuple(
                    dict.fromkeys(
                        [
                            *manifest["outbound_files"],
                            *manifest.get("new_files", ()),
                        ]
                    )
                ),
                line_array_only=True,
            )
            if output_mode == "minimal_file_replacement"
            else full_worker_output_schema(
                allowed_paths=tuple(
                    dict.fromkeys(
                        [
                            *manifest["outbound_files"],
                            *manifest.get("new_files", ()),
                        ]
                    )
                )
                or None
            )
        ),
        max_output_tokens=max_output_tokens,
    )
    # File egress admission covers the pinned source bytes, not the task
    # objective, requirements, repair instructions or other request fields
    # added afterward. Reuse the existing secret scanner on the final payload
    # without replacing the file-manifest evidence or authorizing new egress.
    request_payload = request.to_dict()
    if contains_secret_candidate_in_value(request_payload) or contains_secret_candidate(
        json.dumps(request_payload, ensure_ascii=False, allow_nan=False)
    ):
        raise DevFarmError("worker model request contains a secret candidate")
    dispatch = host_dispatch or HostProviderDispatch(provider)
    if dispatch.provider_identity["provider_id"] not in {provider_id, "resource-router"}:
        raise DevFarmError("Host dispatch provider identity does not match the admitted Worker provider")
    started = time.perf_counter()
    try:
        response = dispatch.request(request)
    except ProviderError as exc:
        metrics = _worker_metrics(provider, request, elapsed_ms=round((time.perf_counter() - started) * 1000), task_type=manifest["task_type"])
        metrics["output_contract_mode"] = output_mode
        if compensation is not None:
            metrics["compensation"] = compensation
        metrics["execution_boundary"] = dispatch.execution_boundary
        # Keep the provider/Host failure category distinct from the bounded
        # transport-layer diagnostic.  A Host configuration rejection must
        # not be reported as an unexplained transport failure, while a
        # transport category is still preserved when the Host boundary
        # provides one.
        metrics["provider_failure_category"] = exc.category
        metrics["failover_safe"] = exc.failover_safe
        metrics["reconciliation_required"] = exc.requires_reconciliation
        metrics["transport_failure_category"] = (
            dispatch.last_transport_category.value if dispatch.last_transport_category is not None else None
        )
        metrics.update(safe_host_failure_metadata(exc))
        status = "blocked_external" if exc.category == "authentication" else "failed"
        # Provider boundary failures are not model-output failures.  In
        # particular, transport/reconciliation outcomes must not be turned
        # into FORMAT_PATCH repair instructions or fed back to a model.
        result = {
            "status": status,
            "attempt_id": attempt_id,
            "base_revision": manifest["base_revision"],
            "changed_files": [],
            "tests_run": [],
            "tests_passed": False,
            "model_claims": {},
            "proposed_test_commands": [],
            "host_verified_tests": [],
        "worker_metrics": metrics,
        "known_issues": ["provider request failed before a patch was produced"],
            "assumptions": ["The worker provider was unavailable; no patch was produced."],
        }
        write_result(root, result, manifest=manifest)
        _write_auxiliary_artifacts(
            root,
            manifest["task_id"],
            {**result, "notes": str(exc)},
            worker_metrics=metrics,
            attempt_id=attempt_id,
            egress_manifest=egress_manifest,
        )
        return result
    elapsed_ms = round((time.perf_counter() - started) * 1000)
    metrics = _worker_metrics(provider, request, response=response, elapsed_ms=elapsed_ms, task_type=manifest["task_type"])
    metrics["output_contract_mode"] = output_mode
    if compensation is not None:
        metrics["compensation"] = compensation
    if getattr(response, "provider", None) != provider_id or getattr(response, "model", None) != model_id:
        return _record_failed_model_output(
            root,
            manifest,
            "worker response identity mismatch with admitted provider binding",
            worker_metrics=metrics,
            proposal_preflight=worker_proposal_preflight_failure(
                "worker response identity mismatch with admitted provider binding",
                mode=output_mode,
            ),
            attempt_id=attempt_id,
            egress_manifest=egress_manifest,
        )
    text = "".join(response.text_segments)
    if len(text) > MAX_OUTPUT_TEXT_CHARS:
        return _record_failed_model_output(
            root,
            manifest,
            "worker response exceeds output limit",
            worker_metrics=metrics,
            proposal_preflight=worker_proposal_preflight_failure(
                "worker response exceeds output limit",
                mode=output_mode,
            ),
            attempt_id=attempt_id,
            egress_manifest=egress_manifest,
        )
    try:
        output = _extract_json(text)
    except DevFarmError as exc:
        failure_reason = str(exc)
        if (
            metrics.get("finish_reason") == "length"
            and ("json" in failure_reason.casefold() or "object" in failure_reason.casefold())
        ):
            failure_reason = (
                "worker response JSON was truncated by provider output limit "
                "before object completion"
            )
        return _record_failed_model_output(
            root,
            manifest,
            failure_reason,
            worker_metrics=metrics,
            proposal_preflight=worker_proposal_preflight_failure(
                failure_reason,
                mode=output_mode,
                finish_reason=metrics.get("finish_reason"),
            ),
            attempt_id=attempt_id,
            egress_manifest=egress_manifest,
        )
    try:
        if output_mode == "minimal_file_replacement":
            unsupported = sorted(set(output) - MINIMAL_WORKER_OUTPUT_KEYS)
            if unsupported:
                raise DevFarmError(
                    "minimal worker output contains unsupported fields: "
                    + ", ".join(unsupported)
                )
        elif output_mode == LOCALIZED_FILE_EDIT_MODE:
            unsupported = sorted(set(output) - LOCALIZED_WORKER_OUTPUT_KEYS)
            if unsupported:
                raise DevFarmError(
                    "localized worker output contains unsupported fields: "
                    + ", ".join(unsupported)
                )
            localized_edits = output.get("file_edits")
            if not isinstance(localized_edits, list) or not localized_edits:
                raise DevFarmError("localized Worker must provide non-empty file_edits")
        patch = output.get("patch", "")
        if not isinstance(patch, str):
            raise DevFarmError("worker patch must be a string")
        replacement_value = output.get("file_replacements")
        if output_mode == "minimal_file_replacement":
            if not isinstance(replacement_value, Mapping) or not replacement_value:
                raise DevFarmError("minimal Worker must provide non-empty file_replacements")
            if any(not isinstance(value, list) for value in replacement_value.values()):
                raise DevFarmError("minimal Worker file replacements must be line arrays")
            if patch:
                raise DevFarmError("minimal Worker must not provide a unified patch")
        host_generated_paths: list[str] = []
        host_generated_encoding: str | None = None
        host_canonicalization_rules: tuple[str, ...] = ()
        if output_mode == LOCALIZED_FILE_EDIT_MODE:
            materialized = materialize_localized_edits(
                manifest,
                localized_edits,
                read_file_at_revision=lambda revision, relative: read_file_at_revision(
                    workspace,
                    revision,
                    relative,
                ),
            )
            patch = materialized.patch
            host_generated_paths = list(materialized.changed_files)
            host_generated_encoding = "localized_line_edits"
            host_canonicalization_rules = (
                "localized_line_anchor_validation",
                "host_generated_unified_diff",
            )
            metrics["host_generated_patch"] = "localized_file_edits"
            metrics["host_generated_patch_paths"] = list(materialized.changed_files)
            metrics["localized_edit_count"] = materialized.edit_count
            metrics["localized_edit_line_ranges"] = [list(item) for item in materialized.line_ranges]
            output = {**output, "patch": patch}
        if replacement_value is not None:
            if not isinstance(replacement_value, Mapping):
                raise DevFarmError("file_replacements must be an object")
            if replacement_value:
                if patch:
                    raise DevFarmError("worker must provide either patch or file_replacements")
                (
                    patch,
                    host_generated_paths,
                    host_generated_encoding,
                    host_canonicalization_rules,
                ) = _materialize_file_replacements(
                    root,
                    manifest,
                    replacement_value,
                    require_single_line_items=output_mode == "minimal_file_replacement",
                )
                output = {**output, "patch": patch}
        patch_normalizations: list[str] = []
        if isinstance(patch, str) and patch and not patch.endswith("\n"):
            # JSON responses commonly omit the final line ending.  Appending
            # exactly one LF is a transport-format normalization, not a patch
            # edit; record it in host metrics and validate the normalized bytes.
            patch = patch + "\n"
            patch_normalizations.append("appended_final_newline")
        patch, hunk_normalizations = normalize_patch_hunk_counts(patch)
        patch_normalizations.extend(hunk_normalizations)
        if patch_normalizations:
            output = {**output, "patch": patch, "patch_normalizations": patch_normalizations}
        actual_changed_files = validate_patch(patch, manifest=manifest)
        status = (
            "completed"
            if output_mode in {"minimal_file_replacement", LOCALIZED_FILE_EDIT_MODE}
            else _normalize_model_status(output.get("status"))
        )
        if output_mode in {"minimal_file_replacement", LOCALIZED_FILE_EDIT_MODE}:
            # Local minimal-contract output has no model-owned status or
            # metadata.  The Host derives its proposal projection only from
            # the validated replacement and never creates source content.
            status = "completed" if actual_changed_files else "failed"
            metrics["host_derived_result"] = True
        if status == "completed" and not actual_changed_files:
            raise DevFarmError("completed worker proposal must include a non-empty patch")
        model_claims = {
            "status": output.get("status"),
            "changed_files": output.get("changed_files"),
            "tests_run": output.get("tests_run"),
            "tests_passed": output.get("tests_passed"),
            "file_replacements_used": bool(host_generated_paths),
            "localized_edits_used": output_mode == LOCALIZED_FILE_EDIT_MODE,
        }
        normalizations = output.get("patch_normalizations", [])
        if normalizations:
            if not isinstance(normalizations, list) or any(not isinstance(item, str) for item in normalizations):
                raise DevFarmError("patch_normalizations must be a list of strings")
            metrics["patch_normalizations"] = list(normalizations)
        if host_generated_paths and output_mode != LOCALIZED_FILE_EDIT_MODE:
            metrics["host_generated_patch"] = "file_replacements"
            metrics["host_generated_patch_paths"] = list(host_generated_paths)
            metrics["file_replacement_encoding"] = host_generated_encoding
        preflight_rules = tuple((*host_canonicalization_rules, *patch_normalizations))
        metrics["proposal_preflight"] = worker_proposal_preflight_success(
            mode=output_mode,
            canonicalization_rules=preflight_rules,
        )
        metrics["canonicalization"] = metrics["proposal_preflight"]["canonicalization"]
        if output_mode in {"minimal_file_replacement", LOCALIZED_FILE_EDIT_MODE}:
            result = {
                "status": status,
                "attempt_id": attempt_id,
                "base_revision": manifest["base_revision"],
                "changed_files": actual_changed_files,
                "tests_run": [],
                "tests_passed": False,
                "model_claims": {
                    "file_replacements_used": bool(host_generated_paths) and output_mode == "minimal_file_replacement",
                    "localized_edits_used": output_mode == LOCALIZED_FILE_EDIT_MODE,
                },
                "proposed_test_commands": [],
                "host_verified_tests": [],
                "worker_metrics": metrics,
                "known_issues": [],
                "assumptions": [],
            }
        else:
            result = {
                "status": status,
                "attempt_id": attempt_id,
                "base_revision": manifest["base_revision"],
                "changed_files": actual_changed_files,
                "tests_run": [],
                "tests_passed": False,
                "model_claims": model_claims,
                "proposed_test_commands": output.get("tests_run", []),
                "host_verified_tests": [],
                "worker_metrics": metrics,
                "known_issues": output.get("known_issues"),
                "assumptions": output.get("assumptions"),
            }
        normalized = validate_result(result, manifest=manifest)
    except DevFarmError as exc:
        return _record_failed_model_output(
            root,
            manifest,
            str(exc),
            worker_metrics=metrics,
            proposal_preflight=worker_proposal_preflight_failure(
                str(exc),
                mode=output_mode,
            ),
            attempt_id=attempt_id,
            egress_manifest=egress_manifest,
        )
    write_result(root, normalized, manifest=manifest)
    _write_auxiliary_artifacts(
        root,
        manifest["task_id"],
        {**output, "attempt_id": attempt_id},
        worker_metrics=metrics,
        attempt_id=attempt_id,
        egress_manifest=egress_manifest,
    )
    return normalized


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--provider", choices=WORKER_PROVIDER_CHOICES)
    parser.add_argument("--model")
    parser.add_argument("--provider-binding-id")
    parser.add_argument("--timeout-seconds", type=float, default=30.0)
    parser.add_argument(
        "--local-trial",
        action="store_true",
        help="allow the explicitly configured local provider for a non-Gate trial",
    )
    parser.add_argument(
        "--egress-dry-run",
        action="store_true",
        help="inspect exact Host egress admission without contacting a provider",
    )
    parser.add_argument(
        "--execution-boundary",
        choices=("unclassified", "codex_sandbox", "host_process", "provider_process"),
        default="unclassified",
        help="explicit runtime evidence used only to classify transport failures",
    )
    parser.add_argument("--apply-and-verify", action="store_true")
    parser.add_argument(
        "--trust-level",
        default="STATIC_ONLY",
        choices=list(VERIFICATION_TRUST_LEVELS),
        help="verification containment level; requires --operator-approved for TRUSTED_HOST_EXEC",
    )
    parser.add_argument("--operator-approved", action="store_true", help="explicit operator approval for TRUSTED_HOST_EXEC")
    args = parser.parse_args(argv)
    try:
        if args.egress_dry_run:
            if args.apply_and_verify:
                parser.error("--egress-dry-run cannot be combined with --apply-and-verify")
            if args.provider is None or not args.model:
                parser.error("--provider and --model are required for --egress-dry-run")
            result = inspect_worker_egress(
                args.root,
                args.manifest,
                provider_id=args.provider,
                model=args.model,
                provider_binding_id=args.provider_binding_id,
                timeout_seconds=args.timeout_seconds,
            )
        elif args.apply_and_verify:
            if args.provider is not None or args.model is not None or args.provider_binding_id is not None:
                parser.error("--apply-and-verify cannot be combined with provider selection")
            result = apply_and_verify(args.root, args.manifest, trust_level=args.trust_level, operator_approved=args.operator_approved)
        else:
            if args.provider is None or not args.model:
                parser.error("--provider and --model are required unless --apply-and-verify is used")
            provider = _provider(
                args.provider,
                args.model,
                args.timeout_seconds,
                args.provider_binding_id,
                allow_local=args.local_trial,
            )
            executor = None
            if args.execution_boundary == "host_process":
                from scripts.devfarm_host_dispatch import create_host_process_executor

                executor = create_host_process_executor(
                    args.root / ".devfarm" / "host-dispatch",
                    timeout_seconds=args.timeout_seconds,
                )
            host_dispatch = (
                route_through_host(provider, executor)
                if executor is not None
                else HostProviderDispatch(provider, execution_boundary=args.execution_boundary)
            )
            result = run_worker(
                args.root,
                args.manifest,
                provider=provider,
                host_dispatch=host_dispatch,
                local_trial=args.local_trial,
            )
    except (DevFarmError, ProviderError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
