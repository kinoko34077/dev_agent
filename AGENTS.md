# dev_agent v2 Codex entrypoint

The maintained v2 development line is now `main` (renamed from
`v2/bootstrap` under [branch migration #171](https://github.com/kinoko34077/dev_agent/issues/171)).
The former v1 `main` is preserved at `v1/main`, with the prior default-branch
ref also archived at `legacy/main-before-v2-20261110`. For current development,
unqualified "v2" refers to `main`; historical exact refs and commit pins remain
historical. Local checkouts and external consumers may still need migration;
#171 remains OPEN until those acceptance conditions are met.

## Read order

1. `docs/CURRENT_STATE.md` — current implementation and evidence
2. `docs/SYSTEM_MAP.md` — ownership and dependency map
3. `docs/V2_EXECUTION_PLAN.md` — phase order and stop conditions
4. `docs/DEVFARM.md` — development Worker boundary
5. `docs/CODEX_COMMANDER.md` — parent-plan operation procedure
6. `spec/v2/` and the relevant requirements chapter — exact contract

Confirm the branch, `HEAD`, worktree status, and current Gate status before
changing code. Preserve existing Controller, Queue, StateStore, Provider,
Resource, Recovery, authority, lease/fencing, effect-intent, and reconciliation
boundaries. Do not add a parallel production scheduler or Agent framework.

## Commander and Worker rules

- Codex owns decomposition, dependency DAG, ownership, review, integration,
  conflict resolution, full regression, and evidence/doc synchronization.
- For non-trivial development goals using DA Commander/DevFarm, Codex first records task
  decomposition, dependency, ownership, risk, and Worker eligibility. Narrow
  patches, focused tests, fixtures, parsers, docs, and mechanical refactors
  are Worker candidates; architecture, security, authority, budget, recovery,
  lease/fencing, cross-cutting integration, and final review remain Codex
  work. If Codex keeps a Worker-eligible task, record a concrete reason such
  as `protected`, `cross_cutting`, `no_qualified_worker`, or
  `delegation_overhead`.
- A Free Worker receives one narrow manifest and writes only its isolated
  worktree or proposal artifact. Workers never communicate directly.
- Readable files and externally outbound files are different scopes.
- Every proposal must pass deterministic patch validation and Host Verification
  before it is treated as a candidate for integration.
- `scripts/devfarm_commander.py` stores development-only parent plans under
  `.devfarm/plans/`; it composes the existing DevFarm and never edits the
  official branch automatically.
- Do not assign overlapping file ownership. Keep Remote proposal concurrency
  separate from the small Host verification budget.
- Use explicit bounded retry/reassign. Never replay an unknown external effect
  or bypass approval, budget, privacy, Recovery, or Gate authority.
- Host Verification uses sanitized environment, temporary HOME, bounded
  output, and timeout process-tree termination. It is not an OS filesystem or
  network sandbox; never treat an unsandboxed verification result as the
  highest-trust unattended execution mode.

Protected areas include `spec/v2/GATE_STATUS.json`, budget authority,
`recovery/`, credentials/secrets/private keys, `.env*`, `.git/`, and
`.devfarm/`. Only a human-approved protected path operation may change those.

## Default Daily Development Operation

Follow the [purpose and operating model](docs/requirements/multi-free-provider/01-purpose-and-operating-model.md) and [#127](https://github.com/kinoko34077/dev_agent/issues/127): choose an existing authorized execution path that satisfies the required outcomes and guarantees before adding or using DA-specific machinery. DA Commander/DevFarm is not mandatory for every task; when it is needed, reuse the existing Commander Plan and Supervisor path and apply their full existing contracts. Do not add a duplicate Plan or bookkeeping requirement to an adequate external route. A short request such as `現行ロードマップ進めて` is resolved
from the standard preflight and current repository state; do not ask the Human
for filenames, tests, or Worker choice when existing authority can decide.

- When DA Worker delegation is useful, prefer narrow, qualified Free Worker tasks. Within an existing DA Commander Plan, Codex direct implementation keeps a concrete reason such as `protected`,
  `cross_cutting`, `no_qualified_worker`, or `delegation_overhead`.
- Use `python scripts/devfarm_supervisor.py run <run-id> --root .` for the
  blocking Worker wait. Do not return a turn merely because a Worker was
  dispatched; return at Codex action, Human decision, meaningful checkpoint,
  terminal blocker, or slice completion.
- Start review from the compact ReviewPacket. Do not normally read raw Worker
  conversation or repeatedly poll while the Worker is running.
- `APPROVE_INTEGRATION` goes through the Host integration helper; `REWORK`
  goes through a durable decision and reference-first correction. Never bypass
  Host Verification, approval, budget, privacy, recovery, or Gate authority.
- Resume a matching unfinished plan under `.devfarm/plans/` instead of making
  a duplicate. Skip frozen/non-blocking G6O1, paid-provider, OS-sandbox, and
  other explicitly deferred work unless the Human reopens it. Compression is
  an optional fixed-profile payload optimization: use it only through the
  explicit client/env boundary, and never treat it as G6O1 evidence.

Process Coordination is a separate peer/presence/mailbox/handoff plane, not a
second Task Scheduler. Attach or resume from its durable records only through
`src/dev_agent/coordination/`; do not infer external session discovery from
stale artifacts or thread IDs. Commander ownership remains the source of truth
for task files, and active-plan overlap is rejected before a new plan is
persisted. Guardian, direct process control, revision-pinned runtime, and D9
real mutation remain later gates until their evidence exists.

Numbered work addresses, bounded resume capsules, and NOTE/PARALLEL/INTERRUPT/
CANCEL handling are defined in `docs/CODEX_WORK_COORDINATION.md`. They annotate
existing Task UUIDs and do not replace dependency or ownership checks. External
Worker egress uses Host-owned standing policy plus a per-dispatch content-scanned
manifest; lower models do not re-decide whether an already-allowed file may be
sent. Do not send secrets, credentials, protected source, or raw conversations.

The short operator procedure is in `docs/CODEX_DAILY_DOGFOOD.md`; the durable
contracts remain in `docs/CODEX_SUPERVISOR.md` and
`docs/CODEX_COMMANDER.md`.

## Delivery

Run focused tests, the full `tests/v2` regression, and relevant read-only Gate
checks. Keep live Provider and external blockers truthful. Update repository
Current State when accepted repository-level state actually changes; replace or
retire stale projections instead of appending implementation chronology, and
reference the establishing Issue/PR/evidence compactly when useful. Keep task
progress, temporary blockers, commit chronology, branch/reviewer state, and
individual verification runs in the owning Issue / PR / Actions. Durable
requirement or design changes still update their owning canonical documents.
When the scoped slice is verified, use the protected `main` PR/check/review
path for integration; do not rewrite history or promote a Gate from an artifact alone.
