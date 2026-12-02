from datetime import datetime, timezone
from types import SimpleNamespace
from uuid import uuid4

import pytest

from scripts.devfarm_resource_pool import ResourcePoolError, admit_resource_pool, build_provider, compose_resource_pool
from scripts.devfarm_worker import apply_and_verify, run_worker
from scripts.devfarm_workspace import write_manifest
from src.dev_agent.domain.execution import ExecutionRequirement
from src.dev_agent.domain.protocol import ModelRequest, ModelResponse
from scripts.devfarm_metrics import WorkerMetricsStore
from src.dev_agent.operation import OperationProviderBinding
from src.dev_agent.resources.billing_catalog import profile_for
from src.dev_agent.resources.budget import BudgetGovernor, BudgetPolicy
from src.dev_agent.resources.control import ResourceControlPlane
from src.dev_agent.resources.model_admission import ModelAdmissionResolver
from src.dev_agent.resources.model_benchmarks import BenchmarkCatalog
from src.dev_agent.resources.model_capabilities import ModelCapabilityCatalog
from src.dev_agent.resources.model_catalog import ModelAliasCatalog, ModelCatalog
from src.dev_agent.resources.router import ResourceRouter
from tests.v2.devfarm_test_support import _WorkerProvider, _patch, _workspace


class _QualificationResolver:
    def __init__(self, tier: str):
        self.tier = tier

    def resolve(self, _provider_id, _binding_id, _model_id, **_kwargs):
        return SimpleNamespace(
            intelligence_tier=self.tier,
            routing_capabilities=frozenset({"text"}),
        )


class _MissingQualificationResolver:
    def resolve(self, *_args, **_kwargs):
        return None


class _Provider:
    provider_id = "openrouter"
    provider_binding_id = "openrouter:free"
    model_id = "openrouter/free"
    intelligence_tier = "L1"

    def request(self, _request):  # pragma: no cover - composition does not call providers
        raise AssertionError("provider must not be called during pool composition")


class _RespondingProvider(_Provider):
    def request(self, _request):  # pragma: no cover - execution is injected
        raise AssertionError("the focused route test uses the dispatcher callback")


def _binding() -> OperationProviderBinding:
    return OperationProviderBinding(
        provider_id="openrouter",
        provider_binding_id="openrouter:free",
        model="openrouter/free",
        api_key_env="OPENROUTER_API_KEY",
        quota_domain="openrouter:account",
    )


def test_quality_tier_fallback_requires_host_validated_proposal_metadata():
    request = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "proposal only"}],
        requested_capabilities=["text"],
        metadata={
            "execution_role": "reviewer",
            "proposal_only": True,
            "quality_tier_advisory": True,
            "authority": "host_validation_required",
            "allowed_intelligence_tiers": ["L2"],
        },
    )

    # A quality advisory must never weaken an explicit L2 requirement.
    assert ResourceControlPlane._route_request(request).quality_tier_advisory is False
    l1_proposal = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "proposal only"}],
        requested_capabilities=["text"],
        metadata={**request.metadata, "allowed_intelligence_tiers": ["L1"]},
    )
    assert ResourceControlPlane._route_request(l1_proposal).quality_tier_advisory is True
    untrusted = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "ordinary request"}],
        requested_capabilities=["text"],
        metadata={
            "execution_role": "reviewer",
            "quality_tier_advisory": True,
            "authority": "host_validation_required",
            "allowed_intelligence_tiers": ["L2"],
        },
    )
    assert ResourceControlPlane._route_request(untrusted).quality_tier_advisory is False


def test_resource_pool_provider_preserves_host_owned_ollama_runtime_settings(monkeypatch):
    captured = {}

    def fake_create(_factory, definition):
        captured["definition"] = definition
        return object()

    monkeypatch.setattr("scripts.devfarm_resource_pool.ProviderFactory.create", fake_create)
    binding = OperationProviderBinding(
        provider_id="ollama",
        provider_binding_id="ollama:local:qwen3.5-9b",
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        keep_alive="10m",
        think=False,
    )

    build_provider(binding=binding)

    definition = captured["definition"]
    assert definition.keep_alive == "10m"
    assert definition.think is False


def test_local_ollama_admission_does_not_require_cloud_quota_or_qualification():
    binding = OperationProviderBinding(
        provider_id="ollama",
        provider_binding_id="ollama:local:qwen3.5-9b",
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        intelligence_tier="L1",
    )

    admitted = admit_resource_pool(
        (binding,),
        resolver=_QualificationResolver("L2"),
        required_tier="L1",
        model_admission_resolver=_missing_model_evidence_resolver(),
    )

    assert len(admitted) == 1
    assert admitted[0][0].quota_domain is None
    assert admitted[0][2].no_charge_guaranteed is True


def test_local_low_tier_is_admitted_for_bounded_quality_advisory_proposal():
    binding = OperationProviderBinding(
        provider_id="ollama",
        provider_binding_id="ollama:local:qwen3.5-9b",
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        intelligence_tier="L1",
    )

    admitted = admit_resource_pool(
        (binding,),
        resolver=_QualificationResolver("L1"),
        required_tier="L2",
        quality_tier_advisory=True,
        profile_resolver=lambda *_args: SimpleNamespace(no_charge_guaranteed=True),
    )

    assert len(admitted) == 1
    assert admitted[0][0].model == "qwen3.5:9b"
    assert admitted[0][1].intelligence_tier == "L1"


@pytest.mark.current_billing_catalog
def test_unqualified_current_free_remote_is_retained_for_text_proposal_with_warning():
    from datetime import timedelta

    binding = _binding()
    now = datetime.now(timezone.utc)
    catalog = ModelCatalog.from_document(
        {
            "schema_version": 1,
            "entries": [
                {
                    "provider_id": binding.provider_id,
                    "provider_binding_id": binding.credential_binding_id,
                    "model_id": binding.model,
                    "source": "openrouter.models.list",
                    "observed_at": (now - timedelta(minutes=1)).isoformat(),
                    "expires_at": (now + timedelta(days=1)).isoformat(),
                    "metadata": {"input_modalities": ["text"], "output_modalities": ["text"]},
                }
            ],
        }
    )
    admitted = admit_resource_pool(
        (binding,),
        resolver=_MissingQualificationResolver(),
        required_tier="L1",
        quality_tier_advisory=True,
        required_capabilities=("text",),
        model_admission_resolver=_missing_model_evidence_resolver(),
        model_catalog=catalog,
        profile_resolver=profile_for,
    )

    assert len(admitted) == 1
    assert admitted[0][0].proposal_only_candidate is True
    assert admitted[0][1] is None
    assert admitted[0][2].no_charge_guaranteed is True

    request = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "bounded proposal"}],
        requested_capabilities=["text"],
        metadata={
            "execution_role": "worker",
            "proposal_only": True,
            "quality_tier_advisory": True,
            "authority": "host_validation_required",
            "allowed_intelligence_tiers": ["L1"],
            "allow_unknown_quota": True,
        },
    )
    with compose_resource_pool(
        admitted,
        resolver=_MissingQualificationResolver(),
        model_admission_resolver=_missing_model_evidence_resolver(),
        quality_tier_advisory=True,
        provider_builder=lambda *, binding: _Provider(),
    ) as runtime:
        resource = runtime.ledger.get_resource("devfarm-shadow:openrouter:free")
        selection = runtime.dispatcher.control.select_route(request)

    assert resource["metadata"]["proposal_only_candidate"] is True
    assert resource["metadata"]["candidate_admission_warning"] == "QUALIFICATION_UNVERIFIED"
    assert selection.provider_id == "openrouter"
    assert selection.admission_warnings == ("QUALIFICATION_UNVERIFIED",)


@pytest.mark.current_billing_catalog
def test_unqualified_free_remote_without_text_capability_evidence_is_not_admitted():
    admitted = admit_resource_pool(
        (_binding(),),
        resolver=_MissingQualificationResolver(),
        required_tier="L1",
        quality_tier_advisory=True,
        required_capabilities=("text",),
        model_admission_resolver=_missing_model_evidence_resolver(),
        profile_resolver=profile_for,
    )

    assert admitted == ()


@pytest.mark.current_billing_catalog
def test_current_free_models_survive_candidate_bound_and_reach_admission(_historical_billing_review_clock):
    now = _historical_billing_review_clock
    current = now.isoformat()
    expires = (now.replace(year=now.year + 1)).isoformat()
    free_models = (
        "nvidia/nemotron-3.5-lightning-free",
        "reflection/beam-free",
        "stealth/glyph-cluster",
    )
    entries = [
        {
            "provider_id": "vercel",
            "provider_binding_id": "vercel:account",
            "model_id": f"aaa/model-{index:03d}",
            "source": "vercel.models.list",
            "observed_at": current,
            "expires_at": expires,
            "metadata": {"modality": "text->text"},
        }
        for index in range(140)
    ]
    entries.extend(
        {
            "provider_id": "vercel",
            "provider_binding_id": "vercel:account",
            "model_id": model_id,
            "source": "vercel.models.list",
            "observed_at": current,
            "expires_at": expires,
            "metadata": {"modality": "text->text"},
        }
        for model_id in free_models
    )
    catalog = ModelCatalog.from_document({"schema_version": 1, "entries": entries})
    binding = OperationProviderBinding(
        provider_id="vercel",
        provider_binding_id="vercel:account",
        qualification_binding_id="vercel:account",
        model="alibaba/qwen-3-14b",
        api_key_env="AI_GATEWAY_API_KEY",
        quota_domain="vercel:account",
    )

    admitted = admit_resource_pool(
        (binding,),
        resolver=_QualificationResolver("L1"),
        required_tier="L1",
        required_capabilities=("text",),
        no_charge_required=True,
        model_catalog=catalog,
        expand_discovered_models=True,
        now=now,
        profile_resolver=profile_for,
    )

    assert {candidate.model for candidate, _qualification, _profile in admitted} == set(free_models)


@pytest.mark.current_billing_catalog
def test_live_discovery_admits_exact_openrouter_free_candidate(monkeypatch, _historical_billing_review_clock):
    from datetime import timedelta

    binding = OperationProviderBinding(
        provider_id="openrouter",
        provider_binding_id="openrouter:account",
        qualification_binding_id="openrouter:free",
        model="openrouter/free",
        api_key_env="OPENROUTER_API_KEY",
        quota_domain="openrouter:account",
        expand_discovered_models=True,
    )
    now = _historical_billing_review_clock
    document = {
        "schema_version": 1,
        "entries": [
            {
                "provider_id": "openrouter",
                "provider_binding_id": "openrouter:account",
                "model_id": model_id,
                "source": "openrouter.models.list",
                "observed_at": (now - timedelta(minutes=1)).isoformat(),
                "expires_at": (now + timedelta(days=1)).isoformat(),
                "metadata": {"input_modalities": ["text"], "output_modalities": ["text"]},
            }
            for model_id in ("provider/free-model:free", "provider/paid-model")
        ],
    }

    class _Discovery:
        def discover(self, discovery_binding, *, now=None):
            assert discovery_binding.provider_binding_id == "openrouter:account"
            return SimpleNamespace(to_document=lambda: document)

    monkeypatch.setattr("scripts.devfarm_resource_pool.ProviderModelDiscovery", _Discovery)
    admitted = admit_resource_pool(
        (binding,),
        resolver=_MissingQualificationResolver(),
        required_tier="L1",
        quality_tier_advisory=True,
        required_capabilities=("text",),
        no_charge_required=True,
        expand_discovered_models=True,
        refresh_model_discovery=True,
        now=now,
        profile_resolver=profile_for,
    )

    assert [(candidate.model, candidate.proposal_only_candidate) for candidate, _, _ in admitted] == [
        ("provider/free-model:free", True)
    ]


def test_local_ollama_composition_projects_local_privacy_and_no_qualification():
    binding = OperationProviderBinding(
        provider_id="ollama",
        provider_binding_id="ollama:local:qwen3.5-9b",
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        intelligence_tier="L1",
    )
    qualification = SimpleNamespace(intelligence_tier="L1", routing_capabilities=frozenset({"text"}))
    profile = profile_for("ollama", binding.binding_id, binding.model)

    with compose_resource_pool(
        ((binding, qualification, profile),),
        resolver=_QualificationResolver("L1"),
        model_admission_resolver=_missing_model_evidence_resolver(),
        provider_builder=lambda *, binding: _Provider(),
    ) as runtime:
        resource = runtime.ledger.get_resource("devfarm-shadow:ollama:local:qwen3.5-9b")

    assert resource is not None
    assert resource["metadata"]["privacy_profile"] == "local_only"
    assert resource["metadata"]["qualification_required"] is False
    assert resource["quota_domain"] is None


def _missing_model_evidence_resolver() -> ModelAdmissionResolver:
    return ModelAdmissionResolver(
        ModelCatalog.from_document({"schema_version": 1, "entries": []}),
        ModelAliasCatalog.from_document({"schema_version": 1, "entries": []}),
        BenchmarkCatalog.from_document(
            {"schema_version": 1, "tier_thresholds": {"L1": 0, "L2": 30, "L3": 60}, "entries": []}
        ),
        ModelCapabilityCatalog.from_document({"schema_version": 1, "entries": []}),
    )


@pytest.mark.current_billing_catalog
def test_composition_accepts_exact_qualified_l1_without_model_evidence(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-only-secret")
    qualification = _QualificationResolver("L1").resolve("openrouter", "openrouter:free", "openrouter/free")
    profile = profile_for("openrouter", "openrouter:free", "openrouter/free")

    with compose_resource_pool(
        ((_binding(), qualification, profile),),
        resolver=_QualificationResolver("L1"),
        model_admission_resolver=_missing_model_evidence_resolver(),
        provider_builder=lambda *, binding: _Provider(),
    ) as runtime:
        resource = runtime.ledger.get_resource("devfarm-shadow:openrouter:free")

    assert resource is not None
    assert resource["metadata"]["intelligence_tier"] == "L1"
    assert resource["capabilities"] == ("text",)


@pytest.mark.current_billing_catalog
def test_composition_routes_legacy_qualified_l1_without_model_evidence(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-only-secret")
    qualification = _QualificationResolver("L1").resolve("openrouter", "openrouter:free", "openrouter/free")
    profile = profile_for("openrouter", "openrouter:free", "openrouter/free")
    request = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "bounded test"}],
        requested_capabilities=["text"],
        metadata={
            "intelligence_routing": "bounded",
            "allowed_intelligence_tiers": ["L1"],
            "allow_unknown_quota": True,
        },
    )

    with compose_resource_pool(
        ((_binding(), qualification, profile),),
        resolver=_QualificationResolver("L1"),
        model_admission_resolver=_missing_model_evidence_resolver(),
        provider_builder=lambda *, binding: _RespondingProvider(),
    ) as runtime:
        response = runtime.dispatcher.request_with_execution(
            request,
            execute=lambda provider, _request, _late: ModelResponse(
                provider=provider.provider_id,
                model=provider.model_id,
                parts=["ok"],
                usage={"cost_minor": 0},
            ),
        )

    assert response.provider == "openrouter"
    assert response.model == "openrouter/free"
    assert response.parts == ["ok"]


def test_operation_and_devfarm_compositions_share_canonical_effective_route():
    binding = OperationProviderBinding(
        provider_id="ollama",
        provider_binding_id="ollama:local:qwen3.5-9b",
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        intelligence_tier="L1",
    )
    qualification = SimpleNamespace(intelligence_tier="L1", routing_capabilities=frozenset({"text"}))
    profile = profile_for("ollama", binding.binding_id, binding.model)
    request = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "bounded route identity"}],
        requested_capabilities=["text"],
        metadata={
            "task_type": "worker",
            "execution_role": "implementer",
            "minimum_intelligence_tier": "L1",
            "intelligence_routing": "bounded",
            "allowed_intelligence_tiers": ["L1"],
        },
    )

    with compose_resource_pool(
        ((binding, qualification, profile),),
        resolver=_QualificationResolver("L1"),
        provider_builder=lambda *, binding: _Provider(),
    ) as runtime:
        # This is the same control-plane boundary used by the Operation
        # dispatcher; the DevFarm composition exposes it through its existing
        # dispatcher rather than creating a second router.
        operation_control = ResourceControlPlane(
            ResourceRouter(runtime.ledger),
            BudgetGovernor(runtime.ledger, BudgetPolicy(hard_cap_minor=0, recovery_reserve_minor=0)),
        )
        operation_decision = operation_control.effective_route(request)
        devfarm_decision = runtime.dispatcher.control.effective_route(request)

    assert operation_decision.to_dict() == devfarm_decision.to_dict()
    assert operation_decision.selection is not None
    assert operation_decision.selection.provider_id == "ollama"
    assert operation_decision.selection.model_id == "qwen3.5:9b"


@pytest.mark.current_billing_catalog
def test_composition_routes_with_explicit_fresh_quota_observation(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-only-secret")
    qualification = _QualificationResolver("L1").resolve("openrouter", "openrouter:free", "openrouter/free")
    profile = profile_for("openrouter", "openrouter:free", "openrouter/free")
    request = ModelRequest(
        task_id=str(uuid4()),
        messages=[{"role": "user", "content": "bounded test"}],
        requested_capabilities=["text"],
        metadata={
            "intelligence_routing": "bounded",
            "allowed_intelligence_tiers": ["L1"],
        },
    )
    observed_at = datetime.now(timezone.utc).isoformat()

    with compose_resource_pool(
        ((_binding(), qualification, profile),),
        resolver=_QualificationResolver("L1"),
        model_admission_resolver=_missing_model_evidence_resolver(),
        provider_builder=lambda *, binding: _RespondingProvider(),
        quota_observations={
            "devfarm-shadow:openrouter:free": {
                "quota_domain": "openrouter:account",
                "unit": "requests",
                "limit": 100,
                "remaining": 99,
                "consumed": 1,
                "metric": "requests",
                "window": "day",
                "reset_at": "2026-10-05T00:00:00+00:00",
                "observed_at": observed_at,
                "source": "test-admission-observation",
            }
        },
    ) as runtime:
        response = runtime.dispatcher.request_with_execution(
            request,
            execute=lambda provider, _request, _late: ModelResponse(
                provider=provider.provider_id,
                model=provider.model_id,
                parts=["ok"],
                usage={"cost_minor": 0},
            ),
        )

    assert response.provider == "openrouter"
    assert response.model == "openrouter/free"


def test_composition_keeps_exact_qualified_l2_when_performance_evidence_disappears():
    qualification = _QualificationResolver("L2").resolve("gemini", "gemini:core", "gemini-3.8-flash")
    profile = SimpleNamespace(
        cost_minor=0,
        price_currency="JPY",
        billing_mode="free_fixed",
        overage_policy="hard_stop",
        no_charge_guaranteed=True,
        expires_at="2026-10-09T00:00:00+00:00",
        allowance_amount=None,
        allowance_currency=None,
        allowance_period=None,
    )
    binding = OperationProviderBinding(
        provider_id="gemini",
        provider_binding_id="gemini:core",
        model="gemini-3.8-flash",
        api_key_env="GEMINI_API_KEY",
        quota_domain="gemini:project:test",
    )

    with compose_resource_pool(
        ((binding, qualification, profile),),
        resolver=_QualificationResolver("L2"),
        model_admission_resolver=_missing_model_evidence_resolver(),
        provider_builder=lambda *, binding: _Provider(),
    ) as runtime:
        resource = runtime.ledger.get_resource("devfarm-shadow:gemini:core")

    assert resource is not None
    assert resource["metadata"]["intelligence_tier"] == "L2"
    assert resource["capabilities"] == ("text",)


def test_host_verified_outcomes_rank_exact_task_model_without_filtering_candidates(tmp_path, monkeypatch):
    from datetime import timedelta

    bindings = (
        OperationProviderBinding(
            provider_id="gemini",
            provider_binding_id="gemini:a-unknown",
            model="model-without-history",
            api_key_env="GEMINI_API_KEY",
            quota_domain="gemini:account",
            intelligence_tier="L1",
        ),
        OperationProviderBinding(
            provider_id="gemini",
            provider_binding_id="gemini:b-lower-accepted-history",
            model="model-with-lower-accepted-history",
            api_key_env="GEMINI_API_KEY",
            quota_domain="gemini:account",
            intelligence_tier="L1",
        ),
        OperationProviderBinding(
            provider_id="gemini",
            provider_binding_id="gemini:z-preferred",
            model="model-with-accepted-history",
            api_key_env="GEMINI_API_KEY",
            quota_domain="gemini:account",
            intelligence_tier="L1",
        ),
    )
    qualification = SimpleNamespace(
        intelligence_tier="L1",
        routing_capabilities=frozenset({"text"}),
    )
    profile = SimpleNamespace(
        cost_minor=0,
        price_currency="JPY",
        billing_mode="free_fixed",
        overage_policy="hard_stop",
        no_charge_guaranteed=True,
        expires_at=(datetime.now(timezone.utc) + timedelta(days=30)).isoformat(),
        allowance_amount=None,
        allowance_currency=None,
        allowance_period=None,
    )
    admitted = tuple((binding, qualification, profile) for binding in bindings)
    metrics_path = tmp_path / "metrics.sqlite3"
    with WorkerMetricsStore(metrics_path) as store:
        for index in range(5):
            store.record(
                manifest={"task_id": f"lower-history-task-{index}", "task_type": "worker"},
                result={
                    "host_verified_tests": [
                        {"command": "python -m pytest tests/v2", "exit_code": 0, "passed": True}
                    ],
                    "worker_metrics": {
                        "request_id": f"lower-history-request-{index}",
                        "provider_id": "gemini",
                        "provider_binding_id": "gemini:b-lower-accepted-history",
                        "model_id": "model-with-lower-accepted-history",
                        "intelligence_tier": "L1",
                        "elapsed_ms": 20,
                        "attempt_count": 1,
                        "host_verified": True,
                        "host_tests_passed": True,
                        "result_accepted": index != 4,
                    },
                },
            )
        for index in range(3):
            store.record(
                manifest={"task_id": f"accepted-task-{index}", "task_type": "worker"},
                result={
                    "host_verified_tests": [
                        {"command": "python -m pytest tests/v2", "exit_code": 0, "passed": True}
                    ],
                    "worker_metrics": {
                        "request_id": f"accepted-request-{index}",
                        "provider_id": "gemini",
                        "provider_binding_id": "gemini:z-preferred",
                        "model_id": "model-with-accepted-history",
                        "intelligence_tier": "L1",
                        "elapsed_ms": 20,
                        "attempt_count": 1,
                        "host_verified": True,
                        "host_tests_passed": True,
                        "result_accepted": True,
                    },
                },
            )

    profiles = {binding.model: profile for binding in bindings}
    monkeypatch.setattr(
        "src.dev_agent.resources.router.profile_for",
        lambda _provider, _binding, model: profiles.get(model),
    )

    class _CandidateProvider(_Provider):
        def __init__(self, *, binding):
            self.provider_id = binding.provider_id
            self.provider_binding_id = binding.binding_id
            self.model_id = binding.model

    with compose_resource_pool(
        admitted,
        resolver=_QualificationResolver("L1"),
        provider_builder=lambda *, binding: _CandidateProvider(binding=binding),
        resource_id_prefix="devfarm-outcome",
        task_type="worker",
        outcome_metrics_path=metrics_path,
    ) as runtime:
        assert runtime.outcome_routing_status == "evaluated"
        assert len(runtime.outcome_routing) == 3
        assert [decision.model_id for decision in runtime.outcome_routing] == [
            "model-with-accepted-history",
            "model-with-lower-accepted-history",
            "model-without-history",
        ]
        request = ModelRequest(
            task_id=str(uuid4()),
            messages=[{"role": "user", "content": "bounded routing check"}],
            requested_capabilities=["text"],
            metadata={
                "task_type": "worker",
                "intelligence_routing": "bounded",
                "allowed_intelligence_tiers": ["L1"],
                "allow_unknown_quota": True,
            },
        )
        matched = runtime.dispatcher.control.effective_route(request)
        mismatched = runtime.dispatcher.control.effective_route(
            ModelRequest(
                task_id=str(uuid4()),
                messages=[{"role": "user", "content": "different task type"}],
                requested_capabilities=["text"],
                metadata={
                    "task_type": "reasoning",
                    "intelligence_routing": "bounded",
                    "allowed_intelligence_tiers": ["L1"],
                    "allow_unknown_quota": True,
                },
            )
        )

    assert matched.selection.model_id == "model-with-accepted-history"
    assert mismatched.selection.model_id == "model-without-history"


@pytest.mark.synthetic_no_charge_worker_billing
def test_host_accepted_worker_metrics_feed_exact_task_router(
    tmp_path, monkeypatch, historical_qualification_review_clock
):
    import json
    from datetime import timedelta

    root, initial_manifest_path = _workspace(tmp_path)
    manifest_template = json.loads(initial_manifest_path.read_text(encoding="utf-8"))
    manifest_template["task_type"] = "worker"
    output = {
        "status": "completed",
        "changed_files": ["tests/v2/test_target.py"],
        "tests_run": [],
        "tests_passed": True,
        "known_issues": [],
        "assumptions": [],
        "patch": _patch(),
        "notes": "synthetic proposal for Host evidence routing",
    }

    for index in range(3):
        manifest = {**manifest_template, "task_id": f"worker-evidence-{index}"}
        manifest_path = write_manifest(root, manifest)
        proposed = run_worker(root, manifest_path, provider=_WorkerProvider(output))
        assert proposed["status"] == "completed"
        assert proposed["worker_metrics"]["host_verified"] is False

        verified = apply_and_verify(
            root,
            manifest_path,
            trust_level="TRUSTED_HOST_EXEC",
            operator_approved=True,
        )
        assert verified["worker_metrics"]["durable_recorded"] is True
        assert verified["worker_metrics"]["result_accepted"] is True
        assert verified["worker_metrics"]["host_tests_passed"] is True

    bindings = (
        OperationProviderBinding(
            provider_id="cloudflare",
            provider_binding_id="cloudflare:a-unknown",
            model="model-without-history",
            api_key_env="CLOUDFLARE_API_TOKEN",
            quota_domain="cloudflare:account",
            intelligence_tier="L1",
        ),
        OperationProviderBinding(
            provider_id="cloudflare",
            provider_binding_id="cloudflare:account",
            model=_WorkerProvider.model_id,
            api_key_env="CLOUDFLARE_API_TOKEN",
            quota_domain="cloudflare:account",
            intelligence_tier="L1",
        ),
    )
    profile = SimpleNamespace(
        cost_minor=0,
        price_currency="USD",
        billing_mode="free_fixed",
        overage_policy="hard_stop",
        no_charge_guaranteed=True,
        is_current=lambda **_kwargs: True,
        expires_at=(datetime.now(timezone.utc) + timedelta(days=30)).isoformat(),
        allowance_amount=None,
        allowance_currency=None,
        allowance_period=None,
    )
    monkeypatch.setattr(
        "src.dev_agent.resources.router.profile_for",
        lambda _provider, _binding, model: profile
        if model in {binding.model for binding in bindings}
        else None,
    )

    class BoundProvider(_Provider):
        def __init__(self, *, binding):
            self.provider_id = binding.provider_id
            self.provider_binding_id = binding.binding_id
            self.model_id = binding.model
            self.intelligence_tier = "L1"

    # Exercise ordinary admission with deterministic test evidence, then
    # verify that outcome history only reorders those already-admitted routes.
    admitted = admit_resource_pool(
        bindings,
        resolver=_QualificationResolver("L1"),
        required_tier="L1",
        profile_resolver=lambda *_args: profile,
    )
    assert len(admitted) == 2
    with compose_resource_pool(
        admitted,
        resolver=_QualificationResolver("L1"),
        provider_builder=lambda *, binding: BoundProvider(binding=binding),
        resource_id_prefix="devfarm-host-outcome",
        task_type="worker",
        outcome_metrics_path=root / ".devfarm" / "metrics.sqlite3",
    ) as runtime:
        request = ModelRequest(
            task_id=str(uuid4()),
            messages=[{"role": "user", "content": "bounded worker routing check"}],
            requested_capabilities=["text"],
            metadata={
                "task_type": "worker",
                "intelligence_routing": "bounded",
                "allowed_intelligence_tiers": ["L1"],
                "allow_unknown_quota": True,
            },
        )
        exact_task_route = runtime.dispatcher.control.effective_route(request)
        other_task_route = runtime.dispatcher.control.effective_route(
            ModelRequest(
                task_id=str(uuid4()),
                messages=[{"role": "user", "content": "different task class"}],
                requested_capabilities=["text"],
                metadata={**request.metadata, "task_type": "reasoning"},
            )
        )

    assert runtime.outcome_routing_status == "evaluated"
    assert {
        decision.model_id: decision.sample_count
        for decision in runtime.outcome_routing
    } == {_WorkerProvider.model_id: 3, "model-without-history": 0}
    assert exact_task_route.selection.model_id == _WorkerProvider.model_id
    assert other_task_route.selection.model_id == "model-without-history"
