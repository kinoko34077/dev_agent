import json
from datetime import datetime, timedelta, timezone

import pytest

from src.dev_agent.domain.protocol import ModelResponse, Step, Task, TaskStatus, TaskType
from src.dev_agent.intelligence.convergence import ConvergenceMetadata
from src.dev_agent.operation import (
    OperationConfig,
    OperationProviderBinding,
    OperationService,
    configured_provider_pool_from_environment,
)
from src.dev_agent.providers.base import ProviderError
from src.dev_agent.providers.fake.provider import FakeProvider


def _config(tmp_path):
    return OperationConfig(
        data_dir=tmp_path,
        provider_id="fake",
        model="deterministic",
        worker_id="operation-test-worker",
        idle_sleep_seconds=0.01,
    )


def _ollama_config(tmp_path, *, quota_domain=None, binding_id="ollama:test"):
    return OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            OperationProviderBinding(
                provider_id="ollama",
                model="qwen3.5:9b",
                provider_binding_id=binding_id,
                quota_domain=quota_domain,
            ),
        ),
        worker_id="operation-ollama-test-worker",
        idle_sleep_seconds=0.01,
    )


def _write_model_evidence(
    directory,
    *,
    provider_id,
    binding_id,
    model_id,
    include_inventory=True,
    capabilities=("text",),
):
    now = datetime.now(timezone.utc)
    observed_at = now.isoformat()
    expires_at = (now + timedelta(days=2)).isoformat()
    directory.mkdir(parents=True, exist_ok=True)
    inventory_entries = [
        {
            "provider_id": provider_id,
            "provider_binding_id": binding_id,
            "model_id": model_id,
            "source": "bounded_test_inventory",
            "observed_at": observed_at,
            "expires_at": expires_at,
            "metadata": {"input_modalities": ["text"], "output_modalities": ["text"]},
        }
    ] if include_inventory else []
    capability_entries = [
        {
            "provider_id": provider_id,
            "model_id": model_id,
            "capabilities": list(capabilities),
            "source": "bounded_test_capability",
            "observed_at": observed_at,
            "expires_at": expires_at,
        }
    ] if capabilities is not None else []
    documents = {
        "model_catalog_snapshot.json": {
            "schema_version": 1,
            "entries": inventory_entries,
        },
        "model_alias_catalog.json": {"schema_version": 1, "entries": []},
        "model_benchmark_snapshot.json": {
            "schema_version": 1,
            "tier_thresholds": {"L1": 0, "L2": 30, "L3": 60},
            "entries": [],
        },
        "model_capability_snapshot.json": {
            "schema_version": 1,
            "entries": capability_entries,
        },
    }
    for name, document in documents.items():
        (directory / name).write_text(json.dumps(document), encoding="utf-8")


def test_submit_is_durable_and_status_reads_queue_and_events(tmp_path):
    config = _config(tmp_path)

    task = OperationService.submit(config, "persist this task", priority=4)

    status = OperationService.read_status(config, task.task_id)

    assert status["task_id"] == task.task_id
    assert status["state"] == TaskStatus.QUEUED.value
    assert status["queue_state"] == "queued"
    assert status["current_attempt"] == 0
    assert status["waiting"] is False
    assert status["completed"] is False
    assert status["execution_attempts"] == 0
    assert status["claim_count"] == 0
    assert status["claim_streak"] == 0


def test_submit_delayed_uses_existing_durable_wait_boundary(tmp_path):
    config = _config(tmp_path)

    task = OperationService.submit_delayed(config, "reply after twenty seconds", 20)
    status = OperationService.read_status(config, task.task_id)

    assert task.status is TaskStatus.WAITING_DEPENDENCY
    assert status["state"] == TaskStatus.WAITING_DEPENDENCY.value
    assert status["queue_state"] == "waiting"
    assert task.metadata["wait_reason"] == "user_delay"
    assert task.metadata["requested_duration_seconds"] == 20
    assert status["wait_condition"]["kind"] == "user_delay"
    assert status["wait_condition"]["wake_authority"] == "runtime_maintenance"


def test_status_separates_queue_claims_from_logical_execution_attempts(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "keep claim and execution counters distinct")

    from src.dev_agent.scheduler.queue import DurableQueue

    with DurableQueue(config.queue_path) as queue:
        claimed = queue.claim("status-inspection-worker", lease_seconds=5)
        status = OperationService.read_status(config, task.task_id)

    assert claimed.claim_count == 1
    assert claimed.execution_attempts == 0
    assert status["current_attempt"] == 0
    assert status["execution_attempts"] == 0
    assert status["claim_count"] == 1
    assert status["claim_streak"] == 1
    assert status["max_execution_attempts"] == claimed.max_execution_attempts


def test_operation_root_submission_defaults_to_reasoning_not_worker(tmp_path):
    config = _config(tmp_path)

    task = OperationService.submit(config, "plan a multi-step change")

    assert task.parent_task_id is None
    assert task.root_task_id == task.task_id
    assert task.task_type is TaskType.REASONING


def test_operation_child_submission_requires_explicit_worker_classification(tmp_path):
    config = _config(tmp_path)
    root = OperationService.submit(config, "plan a multi-step change")

    child = OperationService.submit_child(config, root.task_id, "add the focused regression test")

    assert child.parent_task_id == root.task_id
    assert child.root_task_id == root.task_id
    assert child.depth == 1
    assert child.task_type is TaskType.WORKER


def test_start_once_uses_canonical_dispatcher_and_finishes_task(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "complete through the operation layer")

    with OperationService.open(config) as service:
        result = service.start(once=True)

    assert result is not None
    assert result.task_id == task.task_id
    status = OperationService.read_status(config, task.task_id)
    assert status["state"] == TaskStatus.COMPLETED.value
    assert status["queue_state"] == "completed"
    assert status["completed"] is True
    assert status["selected_provider"] == "fake"
    assert status["selected_binding"] == "fake:default"
    assert status["last_event"]["event_type"] == "task.completed"


def test_start_once_runs_the_bounded_maintenance_boundary(tmp_path, monkeypatch):
    config = _config(tmp_path)
    task = OperationService.submit(config, "run after maintenance")
    calls = []

    with OperationService.open(config) as service:
        monkeypatch.setattr(
            service,
            "maintenance_tick",
            lambda **kwargs: calls.append(kwargs) or [],
        )
        result = service.start(once=True)

    assert result is not None and result.task_id == task.task_id
    assert calls == [{"probe": None}]


def test_restart_restores_queued_task_when_enqueue_was_interrupted(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "repair an interrupted enqueue")

    # Simulate the only partial-submit state the operation layer can safely
    # repair: durable Task exists while its queue row is absent.
    from src.dev_agent.scheduler.queue import DurableQueue

    with DurableQueue(config.queue_path) as queue:
        queue.connection.execute("DELETE FROM queue_items WHERE task_id=?", (task.task_id,))
        queue.connection.commit()
        with pytest.raises(KeyError):
            queue.snapshot(task.task_id)

    with OperationService.open(config) as service:
        restored = service.restore_queue()
        assert restored == [task.task_id]
        result = service.start(once=True)
        assert result is not None

    assert OperationService.read_status(config, task.task_id)["state"] == TaskStatus.COMPLETED.value


def test_process_restart_resumes_durable_queue_and_leaves_terminal_state(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "resume after operation process restart")

    # The first service instance represents the process that accepted the
    # Task.  It closes before a Worker claim, so the second instance must use
    # only the durable Task and Queue rows.
    with OperationService.open(config):
        pass

    with OperationService.open(config) as restarted:
        result = restarted.start(once=True)

    assert result is not None and result.task_id == task.task_id
    status = OperationService.read_status(config, task.task_id)
    assert status["state"] == TaskStatus.COMPLETED.value
    assert status["queue_state"] == "completed"
    assert status["last_event"]["event_type"] == "task.completed"


def test_process_restart_preserves_waiting_reconciliation_in_operation_status(tmp_path):
    from src.dev_agent.domain.protocol import Task
    from src.dev_agent.scheduler.queue import DurableQueue
    from src.dev_agent.state import SQLiteStateStore

    config = _config(tmp_path)
    task = Task(objective="preserve external uncertainty", status=TaskStatus.WAITING_RECONCILIATION)
    with SQLiteStateStore(config.state_path) as store:
        store.save_task(task)
        store.checkpoint(
            task_id=task.task_id,
            step_id="provider-step",
            phase="waiting_reconciliation",
            state={"provider_reconciliation": {"status": "unknown"}},
        )
    with DurableQueue(config.queue_path) as queue:
        queue.enqueue(task.task_id)

    with OperationService.open(config) as service:
        result = service.start(once=True)

    assert result is not None and result.status is TaskStatus.WAITING_RECONCILIATION
    status = OperationService.read_status(config, task.task_id)
    assert status["state"] == TaskStatus.WAITING_RECONCILIATION.value
    assert status["queue_state"] == "waiting"
    assert status["reconciliation"] is True


def test_operation_status_projects_valid_convergence_metadata(tmp_path):
    config = _config(tmp_path)
    convergence = ConvergenceMetadata.fast_path(
        current_model_identity="fake:default:deterministic",
        validator_refs=("planner:schema",),
    )
    task = Task(
        objective="expose bounded convergence state",
        metadata={"convergence": convergence.to_dict()},
    )
    from src.dev_agent.scheduler.queue import DurableQueue
    from src.dev_agent.state import SQLiteStateStore

    with SQLiteStateStore(config.state_path) as store:
        store.save_task(task)
    with DurableQueue(config.queue_path) as queue:
        queue.enqueue(task.task_id)

    status = OperationService.read_status(config, task.task_id)

    assert status["convergence"] == convergence.to_dict()
    assert status["convergence"]["convergence_state"] == "FAST_PATH"


def test_operation_status_omits_invalid_convergence_metadata_without_leaking_raw_data(tmp_path):
    config = _config(tmp_path)
    task = Task(
        objective="reject untrusted convergence projection",
        metadata={
            "convergence": {
                "convergence_state": "fast_path",
                "raw_provider_response": "credential-like-value",
            }
        },
    )
    from src.dev_agent.scheduler.queue import DurableQueue
    from src.dev_agent.state import SQLiteStateStore

    with SQLiteStateStore(config.state_path) as store:
        store.save_task(task)
    with DurableQueue(config.queue_path) as queue:
        queue.enqueue(task.task_id)

    status = OperationService.read_status(config, task.task_id)

    assert status["convergence"] is None
    assert "raw_provider_response" not in json.dumps(status)
    assert "credential-like-value" not in json.dumps(status)


def test_stop_queued_task_is_cancelled_not_failed(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "cancel before execution")

    with OperationService.open(config) as service:
        status = service.stop(task.task_id)

    assert status["state"] == TaskStatus.CANCELLED.value
    assert status["queue_state"] == "cancelled"
    assert status["failed"] is False
    assert status["last_event"]["event_type"] == "task.cancelled"


def test_stop_requests_worker_shutdown_without_deleting_task(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "leave durable state after stop")

    with OperationService.open(config) as service:
        from threading import Event

        stop_event = Event()
        stop_event.set()
        result = service.start(stop_event=stop_event)

    assert result["stopped"] is True
    assert OperationService.read_status(config, task.task_id)["state"] == TaskStatus.QUEUED.value


def test_durable_stop_signal_stops_a_foreground_loop_from_another_process(tmp_path):
    from threading import Thread
    from time import sleep
    from src.dev_agent.operation import OperationControl

    config = _config(tmp_path)
    result_box = []
    with OperationService.open(config) as service:
        runner = Thread(target=lambda: result_box.append(service.start()), daemon=True)
        runner.start()
        sleep(0.05)
        external_control = OperationControl(config.queue_path)
        try:
            external_control.request_stop()
        finally:
            external_control.close()
        runner.join(2)

    assert not runner.is_alive()
    assert result_box and result_box[0]["stopped"] is True


def test_status_is_json_serializable(tmp_path):
    config = _config(tmp_path)
    task = OperationService.submit(config, "json status")

    status = OperationService.read_status(config, task.task_id)

    json.dumps(status, ensure_ascii=False)


def test_operation_maintenance_tick_requalifies_due_quota_and_wakes_queue(tmp_path):
    from src.dev_agent.scheduler.quota import QuotaWakeScheduler

    config = _config(tmp_path)
    task = OperationService.submit(config, "wait for quota recovery")
    with OperationService.open(config) as service:
        service.ledger.register_resource(
            "fake:default",
            provider_id="fake",
            provider_binding_id="fake:default",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            quota_domain="fake-domain",
            metadata={"provider_binding_id": "fake:default", "model_id": "deterministic", "intelligence_tier": "L1"},
            intelligence_tier="L1",
        )
        service.ledger.observe_quota(
            "fake:default",
            unit="requests",
            metric="rpm",
            window="minute",
            request_limit=10,
            request_remaining=0,
            blocked_until="2026-09-10T11:59:00+00:00",
            block_reason="rate_limit",
            observed_at="2026-09-10T11:00:00+00:00",
        )
        item = service.queue.claim("quota-maintenance-worker", lease_seconds=30)
        QuotaWakeScheduler(service.ledger, service.queue).park(
            task.task_id,
            worker_id="quota-maintenance-worker",
            state_version=item.state_version,
            wake_at=datetime(2026, 9, 10, 11, 59, tzinfo=timezone.utc),
            quota_domain="fake-domain",
        )
        calls = []

        results = service.maintenance_tick(
            now=datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc),
            max_probes=1,
            probe=lambda resource_id, domain: calls.append((resource_id, domain)) or {
                "unit": "requests",
                "metric": "rpm",
                "window": "minute",
                "request_limit": 10,
                "request_remaining": 9,
            },
        )

        assert results[0]["status"] == "requalified"
        assert calls == [("fake:default", "fake-domain")]
        assert service.ledger.get_quota_observation("fake:default")["block_reason"] is None
        assert service.ledger.get_resource("fake:default")["observed_at"] == "2026-09-10T12:00:00+00:00"
        assert results[0]["woken_tasks"] == 1


def test_operation_maintenance_tick_refreshes_stale_real_resource_without_generation(tmp_path):
    config = _ollama_config(tmp_path, quota_domain="ollama-account")
    now = datetime(2026, 9, 28, 0, 5, 1, tzinfo=timezone.utc)

    with OperationService.open(config) as service:
        service.ledger.observe(
            "ollama:test",
            available=1,
            health="healthy",
            confidence=0.7,
            observed_at="2026-09-28T00:00:00+00:00",
            latency_ewma_ms=42,
            failure_ewma=0.1,
            inflight=0,
            concurrency_limit=1,
        )
        before = service.ledger.get_resource("ollama:test")
        provider = service.dispatcher.registry.get_binding("ollama:test")
        calls = []
        provider.probe_liveness = lambda: calls.append("liveness")

        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        after = service.ledger.get_resource("ollama:test")
        assert calls == ["liveness"]
        assert after["observed_at"] == now.isoformat()
        assert after["metadata"] == before["metadata"]
        for field in (
            "provider_id",
            "native_unit",
            "capabilities",
            "sensitivity",
            "cost_minor",
            "price_currency",
            "quota_domain",
            "health",
            "available",
            "latency_ewma_ms",
            "failure_ewma",
            "circuit_open_until",
        ):
            assert after[field] == before[field]
        assert service.ledger.get_quota_observation("ollama:test") is None


def test_operation_maintenance_tick_does_not_refresh_fresh_or_unsupported_resources(tmp_path):
    config = _ollama_config(tmp_path)
    now = datetime(2026, 9, 28, 0, 5, 0, tzinfo=timezone.utc)

    with OperationService.open(config) as service:
        service.ledger.observe(
            "ollama:test",
            available=1,
            health="healthy",
            observed_at="2026-09-28T00:01:00+00:00",
        )
        provider = service.dispatcher.registry.get_binding("ollama:test")
        provider.probe_liveness = None

        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        assert service.ledger.get_resource("ollama:test")["observed_at"] == "2026-09-28T00:01:00+00:00"


def test_operation_maintenance_tick_keeps_failed_liveness_and_quota_block_fail_closed(tmp_path):
    config = _ollama_config(tmp_path, quota_domain="ollama-account")
    now = datetime(2026, 9, 28, 0, 5, 1, tzinfo=timezone.utc)

    with OperationService.open(config) as service:
        service.ledger.observe(
            "ollama:test",
            available=1,
            health="healthy",
            confidence=0.7,
            observed_at="2026-09-28T00:00:00+00:00",
        )
        service.ledger.observe_quota(
            "ollama:test",
            unit="requests",
            metric="rpm",
            window="minute",
            request_limit=10,
            request_remaining=0,
            blocked_until="2026-09-28T00:04:00+00:00",
            block_reason="rate_limit",
            observed_at="2026-09-28T00:00:00+00:00",
        )
        provider = service.dispatcher.registry.get_binding("ollama:test")
        calls = []

        def fail_liveness():
            calls.append("liveness")
            raise ProviderError("endpoint unavailable", category="transport", retryable=True)

        provider.probe_liveness = fail_liveness
        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)
        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        assert calls == ["liveness"]
        assert service.ledger.get_resource("ollama:test")["observed_at"] == "2026-09-28T00:00:00+00:00"
        quota = service.ledger.get_quota_observation("ollama:test")
        assert quota["block_reason"] == "rate_limit"
        assert quota["request_remaining"] == 0
        assert quota["observed_at"] == "2026-09-28T00:00:00+00:00"


def test_operation_maintenance_tick_liveness_does_not_clear_quota_block(tmp_path):
    config = _ollama_config(tmp_path, quota_domain="ollama-account")
    now = datetime(2026, 9, 28, 0, 5, 1, tzinfo=timezone.utc)

    with OperationService.open(config) as service:
        service.ledger.observe(
            "ollama:test",
            available=1,
            health="healthy",
            observed_at="2026-09-28T00:00:00+00:00",
        )
        service.ledger.observe_quota(
            "ollama:test",
            unit="requests",
            metric="rpm",
            window="minute",
            request_limit=10,
            request_remaining=0,
            blocked_until="2026-09-28T00:04:00+00:00",
            block_reason="rate_limit",
            observed_at="2026-09-28T00:00:00+00:00",
        )
        service.dispatcher.registry.get_binding("ollama:test").probe_liveness = lambda: None

        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        assert service.ledger.get_resource("ollama:test")["observed_at"] == now.isoformat()
        quota = service.ledger.get_quota_observation("ollama:test")
        assert quota["block_reason"] == "rate_limit"
        assert quota["request_remaining"] == 0
        assert quota["observed_at"] == "2026-09-28T00:00:00+00:00"


def test_operation_maintenance_tick_bounds_real_liveness_probes(tmp_path):
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            OperationProviderBinding(provider_id="ollama", model="qwen3.5:9b", provider_binding_id="ollama:a"),
            OperationProviderBinding(provider_id="ollama", model="qwen3.5:9b", provider_binding_id="ollama:b"),
        ),
        worker_id="operation-ollama-bounded-worker",
        idle_sleep_seconds=0.01,
    )
    now = datetime(2026, 9, 28, 0, 5, 1, tzinfo=timezone.utc)

    with OperationService.open(config) as service:
        for resource_id in ("ollama:a", "ollama:b"):
            service.ledger.observe(
                resource_id,
                available=1,
                health="healthy",
                observed_at="2026-09-28T00:00:00+00:00",
            )
        calls = []
        for resource_id in ("ollama:a", "ollama:b"):
            service.dispatcher.registry.get_binding(resource_id).probe_liveness = lambda resource_id=resource_id: calls.append(resource_id)

        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        assert len(calls) == 1
        assert service.ledger.get_resource(calls[0])["observed_at"] == now.isoformat()
        other = "ollama:b" if calls[0] == "ollama:a" else "ollama:a"
        assert service.ledger.get_resource(other)["observed_at"] == "2026-09-28T00:00:00+00:00"


def test_operation_maintenance_tick_consumes_liveness_budget_on_failed_attempt(tmp_path):
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            OperationProviderBinding(provider_id="ollama", model="qwen3.5:9b", provider_binding_id="ollama:a"),
            OperationProviderBinding(provider_id="ollama", model="qwen3.5:9b", provider_binding_id="ollama:b"),
        ),
        worker_id="operation-ollama-failed-budget-worker",
        idle_sleep_seconds=0.01,
    )
    now = datetime(2026, 9, 28, 0, 5, 1, tzinfo=timezone.utc)

    with OperationService.open(config) as service:
        for resource_id in ("ollama:a", "ollama:b"):
            service.ledger.observe(
                resource_id,
                available=1,
                health="healthy",
                observed_at="2026-09-28T00:00:00+00:00",
            )
        calls = []

        def fail_liveness():
            calls.append("ollama:a")
            raise ProviderError("endpoint unavailable", category="transport", retryable=True)

        service.dispatcher.registry.get_binding("ollama:a").probe_liveness = fail_liveness
        service.dispatcher.registry.get_binding("ollama:b").probe_liveness = lambda: calls.append("ollama:b")

        service.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        assert calls == ["ollama:a"]
        assert service.ledger.get_resource("ollama:b")["observed_at"] == "2026-09-28T00:00:00+00:00"


def test_operation_reopen_stale_resource_recovers_route_only_after_liveness(tmp_path, monkeypatch):
    from src.dev_agent.resources.router import NoRoute, ResourceRouter, RouteRequest

    config = _ollama_config(tmp_path)
    now = datetime(2026, 9, 28, 0, 5, 1, tzinfo=timezone.utc)
    service = OperationService.open(config)
    try:
        service.ledger.observe(
            "ollama:test",
            available=1,
            health="healthy",
            observed_at="2026-09-28T00:00:00+00:00",
        )
    finally:
        service.close()

    monkeypatch.setattr("src.dev_agent.resources.router.time.time", lambda: now.timestamp())
    with OperationService.open(config) as reopened:
        router = ResourceRouter(reopened.ledger)
        request = RouteRequest(capabilities={"text"})
        with pytest.raises(NoRoute):
            router.choose(request)

        provider = reopened.dispatcher.registry.get_binding("ollama:test")
        provider.probe_liveness = lambda: None
        reopened.maintenance_tick(now=now, max_probes=0, max_liveness_probes=1)

        selection = router.choose(request)
        assert selection.resource_id == "ollama:test"


def test_operation_maintenance_tick_skips_nonblocked_resource_before_due_probe(tmp_path):
    config = _config(tmp_path)
    with OperationService.open(config) as service:
        for resource_id in ("a-fresh", "z-blocked"):
            service.ledger.register_resource(
                resource_id,
                provider_id="fake",
                provider_binding_id=resource_id,
                native_unit="request",
                capacity=1,
                capabilities=["text"],
                quota_domain="shared-domain",
                metadata={"provider_binding_id": resource_id, "model_id": "deterministic", "intelligence_tier": "L1"},
                intelligence_tier="L1",
            )
        service.ledger.observe_quota(
            "a-fresh",
            unit="requests",
            metric="rpm",
            window="minute",
            request_limit=10,
            request_remaining=9,
            observed_at="2026-09-10T11:59:59+00:00",
        )
        service.ledger.observe_quota(
            "z-blocked",
            unit="requests",
            metric="rpm",
            window="minute",
            request_limit=10,
            request_remaining=0,
            blocked_until="2026-09-10T11:59:00+00:00",
            block_reason="rate_limit",
            observed_at="2026-09-10T11:00:00+00:00",
        )
        calls = []

        results = service.maintenance_tick(
            now=datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc),
            max_probes=1,
            probe=lambda resource_id, domain: calls.append((resource_id, domain)) or {
                "unit": "requests",
                "metric": "rpm",
                "window": "minute",
                "request_limit": 10,
                "request_remaining": 9,
            },
        )

        assert calls == [("z-blocked", "shared-domain")]
        assert results[0]["resource_id"] == "z-blocked"


def test_operation_maintenance_tick_wakes_due_unknown_quota_domain(tmp_path):
    from src.dev_agent.resources.ledger import unknown_quota_wake_reason

    config = _config(tmp_path)
    task = OperationService.submit(config, "wait for unknown quota window")
    with OperationService.open(config) as service:
        item = service.queue.claim("unknown-quota-worker", lease_seconds=30)
        service.ledger.claim_unknown_quota_admission("cloud-free", now_epoch=100.0)
        service.queue.defer_until(
            task.task_id,
            worker_id="unknown-quota-worker",
            state_version=item.state_version,
            wake_at=150.0,
            reason=unknown_quota_wake_reason("cloud-free"),
        )

        service.maintenance_tick(
            now=datetime.fromtimestamp(161.0, tz=timezone.utc),
            max_probes=1,
        )

        assert service.queue.snapshot(task.task_id).state == "queued"


def test_external_cancel_of_running_task_is_only_a_durable_request(tmp_path):
    from src.dev_agent.domain.protocol import Task
    from src.dev_agent.providers.fake import FakeProvider
    from src.dev_agent.runtime.controller import Controller
    from src.dev_agent.state import SQLiteStateStore
    from src.dev_agent.tools import ToolRegistry, ToolRuntime

    path = tmp_path / "state.sqlite3"
    with SQLiteStateStore(path) as store:
        task = Task(objective="cancel from another operation process", status=TaskStatus.RUNNING)
        store.save_task(task)
        controller = Controller(FakeProvider(), ToolRuntime(ToolRegistry()), store)

        requested = controller.cancel(task.task_id, reason="operator stop")

        assert requested.status == TaskStatus.RUNNING
        persisted = store.load_task(task.task_id)
        assert persisted is not None
        assert persisted.status == TaskStatus.RUNNING
        assert persisted.metadata["cancellation_requested"] is True
        assert persisted.metadata["cancellation_reason"] == "operator stop"


def test_operation_resource_bootstrap_is_read_only_for_existing_resource(tmp_path):
    from src.dev_agent.operation import OperationService
    from src.dev_agent.providers.fake import FakeProvider
    from src.dev_agent.resources.ledger import ResourceLedger

    path = tmp_path / "resources.sqlite3"
    config = _config(tmp_path)
    with ResourceLedger(path) as ledger:
        ledger.register_resource(
            "fake:default",
            provider_id="fake",
            provider_binding_id="fake:default",
            native_unit="neurons",
            capacity=7,
            capabilities=["text", "tool_call"],
            sensitivity="sensitive",
            cost_minor=42,
            price_currency="USD",
            quota_domain="operator-domain",
            metadata={"operator_label": "keep", "model_id": "deterministic"},
            intelligence_tier="L2",
        )
        ledger.observe("fake:default", available=3, health="degraded", confidence=0.4, inflight=1, concurrency_limit=2)
        before = ledger.get_resource("fake:default")

        provider = FakeProvider()
        provider.provider_binding_id = "fake:default"
        provider.model_id = "deterministic"
        provider.intelligence_tier = "L1"
        OperationService._ensure_resource(ledger, provider, config)

        assert ledger.get_resource("fake:default") == before


@pytest.mark.current_billing_catalog
def test_operation_only_marks_exact_known_binding_and_model_as_free(tmp_path):
    from src.dev_agent.operation import OperationService
    from src.dev_agent.resources.ledger import ResourceLedger

    path = tmp_path / "resources.sqlite3"
    with ResourceLedger(path) as ledger:
        known = OperationConfig(
            data_dir=tmp_path,
            provider_id="cloudflare",
            model="@cf/zai-org/glm-4.7-flash",
            provider_binding_id="cloudflare:account",
            quota_domain="cloudflare-account",
        )
        known_provider = type("Provider", (), {"provider_binding_id": "cloudflare:account", "model_id": known.model, "intelligence_tier": "L1"})()
        OperationService._ensure_resource(ledger, known_provider, known)
        assert ledger.get_resource("cloudflare:account")["cost_minor"] == 0
        assert ledger.get_resource("cloudflare:account")["quota_domain"] == "cloudflare-account"

        unknown = OperationConfig(
            data_dir=tmp_path,
            provider_id="cloudflare",
            model="a-paid-or-unqualified-model",
            provider_binding_id="cloudflare:unknown",
            quota_domain="cloudflare-account",
        )
        unknown_provider = type("Provider", (), {"provider_binding_id": "cloudflare:unknown", "model_id": unknown.model, "intelligence_tier": "L1"})()
        OperationService._ensure_resource(ledger, unknown_provider, unknown)
        assert ledger.get_resource("cloudflare:unknown")["cost_minor"] is None


@pytest.mark.current_billing_catalog
def test_operation_composes_an_explicit_multi_provider_pool_with_bounded_routing(tmp_path, monkeypatch):
    from types import SimpleNamespace

    now = datetime.now(timezone.utc)
    inventories = {
        "gemini": {
            "schema_version": 1,
            "entries": [
                {
                    "provider_id": "gemini",
                    "provider_binding_id": "gemini:worker",
                    "model_id": "gemini-3.5-flash-lite",
                    "source": "gemini.models.list",
                    "observed_at": now.isoformat(),
                    "expires_at": (now + timedelta(hours=1)).isoformat(),
                    "metadata": {"supported_generation_methods": ["generateContent"]},
                }
            ],
        },
        "cloudflare": {
            "schema_version": 1,
            "entries": [
                {
                    "provider_id": "cloudflare",
                    "provider_binding_id": "cloudflare:account",
                    "model_id": "@cf/zai-org/glm-4.7-flash",
                    "source": "cloudflare.models.list",
                    "observed_at": now.isoformat(),
                    "expires_at": (now + timedelta(hours=1)).isoformat(),
                    "metadata": {"task_name": "Text Generation"},
                }
            ],
        },
    }

    def discover(_discovery, discovery_binding, **_kwargs):
        return SimpleNamespace(to_document=lambda: inventories[discovery_binding.provider_id])

    monkeypatch.setattr("src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover", discover)
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            OperationProviderBinding(
                provider_id="gemini",
                model="gemini-3.5-flash-lite",
                provider_binding_id="gemini:worker",
                quota_domain="google-project",
            ),
            OperationProviderBinding(
                provider_id="cloudflare",
                model="@cf/zai-org/glm-4.7-flash",
                provider_binding_id="cloudflare:account",
                quota_domain="cloudflare-account",
            ),
        ),
        worker_id="multi-provider-operation",
    )

    with OperationService.open(config) as service:
        registry = service.controller.provider.registry
        assert registry.bindings_for_provider("gemini") == ("gemini:worker",)
        assert registry.bindings_for_provider("cloudflare") == ("cloudflare:account",)
        assert service.controller.intelligence_routing is True
        assert service.controller.allow_unknown_quota is True
        assert service.ledger.get_resource("gemini:worker")["quota_domain"] == "google-project"
        assert service.ledger.get_resource("cloudflare:account")["quota_domain"] == "cloudflare-account"


class _OperationPoolProvider(FakeProvider):
    def __init__(self, provider_id, binding_id, model_id, tier, *, fail_once=False):
        self.provider_id = provider_id
        self.provider_binding_id = binding_id
        self.model_id = model_id
        self.model = model_id
        self.intelligence_tier = tier
        self.fail_once = fail_once
        self.requests = []

    def request(self, request):
        self.requests.append(request)
        if self.fail_once:
            self.fail_once = False
            raise ProviderError("temporary provider limit", category="rate_limit", retryable=True)
        return ModelResponse(provider=self.provider_id, model=self.model_id, text_segments=["pool-success"])


@pytest.mark.current_billing_catalog
def test_operation_dispatches_l1_task_through_pool_and_falls_back_within_tier(tmp_path, monkeypatch, historical_qualification_review_clock):
    primary = _OperationPoolProvider(
        "cloudflare",
        "cloudflare:account",
        "@cf/zai-org/glm-4.7-flash",
        "L1",
        fail_once=True,
    )
    secondary = _OperationPoolProvider(
        "gemini",
        "gemini:worker",
        "gemini-3.5-flash-lite",
        "L1",
    )
    providers = {primary.provider_binding_id: primary, secondary.provider_binding_id: secondary}

    def build_provider(binding):
        return providers[binding.binding_id]

    monkeypatch.setattr(OperationService, "_build_provider", staticmethod(build_provider))
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            OperationProviderBinding(
                provider_id="cloudflare",
                model=primary.model_id,
                provider_binding_id=primary.provider_binding_id,
                quota_domain="cloudflare-account",
            ),
            OperationProviderBinding(
                provider_id="gemini",
                model=secondary.model_id,
                provider_binding_id=secondary.provider_binding_id,
                quota_domain="google-project",
            ),
        ),
        worker_id="operation-pool-fallback",
    )
    task = OperationService.submit(config, "run one bounded worker", task_type=TaskType.WORKER)

    with OperationService.open(config) as service:
        result = service.start(once=True)

    assert result is not None and result.status is TaskStatus.COMPLETED
    assert len(primary.requests) == 1
    assert len(secondary.requests) == 1
    assert primary.requests[0].metadata["allowed_intelligence_tiers"] == ["L1"]
    assert secondary.requests[0].metadata["allowed_intelligence_tiers"] == ["L1"]
    status = OperationService.read_status(config, task.task_id)
    assert status["selected_provider"] == "gemini"
    assert status["selected_binding"] == "gemini:worker"


def test_operation_rejects_existing_resource_with_untrusted_free_price(tmp_path):
    from src.dev_agent.operation import OperationError, OperationService
    from src.dev_agent.providers.cloudflare import CloudflareWorkersAIHttpProvider
    from src.dev_agent.resources.ledger import ResourceLedger

    config = OperationConfig(
        data_dir=tmp_path,
        provider_id="cloudflare",
        model="unqualified-model",
        provider_binding_id="cloudflare:unqualified",
        quota_domain="cloudflare-account",
    )
    provider = CloudflareWorkersAIHttpProvider(model=config.model)
    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        ledger.register_resource(
            "cloudflare:unqualified",
            provider_id="cloudflare",
            provider_binding_id="cloudflare:unqualified",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
            price_currency="JPY",
            quota_domain="cloudflare-account",
            metadata={"provider_binding_id": "cloudflare:unqualified", "model_id": config.model},
        )

        with pytest.raises(OperationError, match="billing"):
            OperationService._ensure_resource(ledger, provider, config)

        assert ledger.get_resource("cloudflare:unqualified")["cost_minor"] == 0


@pytest.mark.current_billing_catalog
def test_operation_registers_exact_free_remote_candidate_without_qualification(tmp_path):
    from types import SimpleNamespace

    from src.dev_agent.resources.ledger import ResourceLedger

    class MissingQualificationResolver:
        def resolve(self, *_args, **_kwargs):
            return None

    binding = OperationProviderBinding(
        provider_id="openrouter",
        model="openrouter/free",
        provider_binding_id="openrouter:account",
        qualification_binding_id="openrouter:free",
        quota_domain="openrouter:account",
        proposal_only_candidate=True,
    )
    provider = SimpleNamespace(
        provider_binding_id=binding.binding_id,
        model_id=binding.model,
        intelligence_tier=None,
    )

    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        OperationService._ensure_resource(
            ledger,
            provider,
            binding,
            qualification_resolver=MissingQualificationResolver(),
        )
        resource = ledger.get_resource(binding.binding_id)

    assert resource["cost_minor"] == 0
    assert resource["metadata"].get("intelligence_tier") is None
    assert resource["metadata"]["proposal_only_candidate"] is True
    assert resource["metadata"]["candidate_admission_warning"] == "QUALIFICATION_UNVERIFIED"


@pytest.mark.current_billing_catalog
def test_operation_open_keeps_unqualified_free_remote_as_warning_candidate(
    tmp_path, monkeypatch, historical_benchmark_review_clock
):
    from types import SimpleNamespace

    from src.dev_agent.resources.model_evidence import DEFAULT_MODEL_EVIDENCE_DIRECTORY

    binding = OperationProviderBinding(
        provider_id="openrouter",
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        provider_binding_id="openrouter:free",
        quota_domain="openrouter:account",
        api_key_env="OPENROUTER_API_KEY",
    )

    class CandidateProvider:
        provider_id = "openrouter"
        provider_binding_id = "openrouter:free"
        model_id = "nvidia/nemotron-3-ultra-550b-a55b:free"
        intelligence_tier = None

        def request(self, _request):
            raise AssertionError("composition must not dispatch a provider request")

    class MissingQualificationResolver:
        def resolve(self, *_args, **_kwargs):
            return None

    def build_provider(_config, *, qualification_resolver=None):
        return CandidateProvider()

    monkeypatch.setattr(OperationService, "_build_provider", staticmethod(build_provider))
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.QualificationResolver",
        lambda: MissingQualificationResolver(),
    )
    now = datetime.now(timezone.utc)
    inventory = {
        "schema_version": 1,
        "entries": [
            {
                "provider_id": binding.provider_id,
                "provider_binding_id": binding.binding_id,
                "model_id": binding.model,
                "source": "openrouter.models.list",
                "observed_at": now.isoformat(),
                "expires_at": (now + timedelta(hours=1)).isoformat(),
                "metadata": {
                    "input_modalities": ["text"],
                    "output_modalities": ["text"],
                },
            }
        ],
    }
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover",
        lambda *_args, **_kwargs: SimpleNamespace(to_document=lambda: inventory),
    )
    monkeypatch.delenv("DEV_AGENT_MODEL_EVIDENCE_DIR", raising=False)
    config = OperationConfig.from_environment(
        data_dir=tmp_path,
        provider_pool=(binding,),
        worker_id="unqualified-free-candidate-test",
    )

    with OperationService.open(config) as service:
        resource = service.ledger.get_resource(binding.binding_id)
        router = service.dispatcher.control.router
        task = Task(objective="bounded free worker proposal", task_type=TaskType.WORKER)
        request, _ = service.controller._build_model_request(
            task,
            {
                "messages": [{"role": "user", "content": "Return ROUTE_OK."}],
                "tool_results": [],
                "next_step_order": 0,
            },
            step=Step(task_id=task.task_id, order=0, kind="model"),
        )
        route = service.dispatcher.control.effective_route(
            request,
            provider_id="openrouter",
            max_cost_minor=0,
        )
        assert config.model_evidence_directory == DEFAULT_MODEL_EVIDENCE_DIRECTORY
        assert service.model_admission_resolver is not None

    assert resource["metadata"]["proposal_only_candidate"] is True
    assert resource["metadata"]["candidate_admission_warning"] == "QUALIFICATION_UNVERIFIED"
    assert router._proposal_candidate_identities == frozenset(
        {(binding.provider_id, binding.credential_binding_id, binding.model)}
    )
    assert route.eligible is True, route.to_dict()
    assert route.selection is not None
    assert route.selection.provider_id == "openrouter"
    assert route.selection.model_id == "nvidia/nemotron-3-ultra-550b-a55b:free"
    assert route.selection.quality_state == "QUALITY_ESTIMATED"
    assert route.selection.task_fit_score == 49.3
    assert route.selection.estimated_cost_minor == 0


@pytest.mark.current_billing_catalog
def test_unqualified_static_remote_pin_without_current_inventory_stays_visible_but_blocked(
    tmp_path, monkeypatch
):
    binding = OperationProviderBinding(
        provider_id="openrouter",
        model="openrouter/free",
        provider_binding_id="openrouter:free",
        quota_domain="openrouter:account",
        api_key_env="OPENROUTER_API_KEY",
    )

    class MissingQualificationResolver:
        def resolve(self, *_args, **_kwargs):
            return None

    class CandidateProvider:
        provider_id = "openrouter"
        provider_binding_id = binding.binding_id
        model_id = binding.model
        intelligence_tier = None

        def request(self, _request):
            raise AssertionError("a blocked candidate must never be dispatched")

    monkeypatch.setattr(OperationService, "_build_provider", staticmethod(lambda *_a, **_k: CandidateProvider()))
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.QualificationResolver",
        lambda: MissingQualificationResolver(),
    )
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover",
        lambda *_a, **_k: (_ for _ in ()).throw(OSError("discovery unavailable")),
    )
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(binding,),
        worker_id="unqualified-static-pin-missing-inventory",
    )

    with OperationService.open(config) as service:
        advisories = [item.to_dict() for item in service.provider_candidate_advisories]
        assert service.dispatcher.registry.bindings_for_provider("openrouter") == ()

    assert advisories == [
        {
            "provider_id": "openrouter",
            "binding_id": binding.binding_id,
            "model_id": binding.model,
            "warning_category": "MODEL_DISCOVERY_UNVERIFIED",
            "blocks_dispatch": True,
        }
    ]


@pytest.mark.current_billing_catalog
def test_unqualified_dynamic_remote_without_text_capability_stays_blocked(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from src.dev_agent.resources.model_capabilities import ModelCapabilityCatalog

    binding = OperationProviderBinding(
        provider_id="openrouter",
        model="openrouter/free",
        provider_binding_id="openrouter:free",
        quota_domain="openrouter:account",
        api_key_env="OPENROUTER_API_KEY",
        require_current_model_discovery=True,
    )

    class MissingQualificationResolver:
        def resolve(self, *_args, **_kwargs):
            return None

    class CandidateProvider:
        provider_id = "openrouter"
        provider_binding_id = binding.binding_id
        model_id = binding.model
        intelligence_tier = None

        def request(self, _request):
            raise AssertionError("a candidate without text evidence must never be dispatched")

    now = datetime.now(timezone.utc)
    inventory = {
        "schema_version": 1,
        "entries": [
            {
                "provider_id": binding.provider_id,
                "provider_binding_id": binding.binding_id,
                "model_id": binding.model,
                "source": "openrouter.models.list",
                "observed_at": now.isoformat(),
                "expires_at": (now + timedelta(hours=1)).isoformat(),
                "metadata": {},
            }
        ],
    }
    monkeypatch.setattr(OperationService, "_build_provider", staticmethod(lambda *_a, **_k: CandidateProvider()))
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.QualificationResolver",
        lambda: MissingQualificationResolver(),
    )
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover",
        lambda *_args, **_kwargs: SimpleNamespace(to_document=lambda: inventory),
    )
    # The reviewed default snapshot now contains current text evidence for
    # openrouter/free. This regression specifically exercises the absent-
    # capability case, so isolate it from that current evidence.
    monkeypatch.setattr(ModelCapabilityCatalog, "lookup", lambda *_args, **_kwargs: None)
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(binding,),
        worker_id="unqualified-remote-no-text-capability",
    )

    with OperationService.open(config) as service:
        advisories = [item.to_dict() for item in service.provider_candidate_advisories]
        assert service.dispatcher.registry.bindings_for_provider("openrouter") == ()

    assert advisories == [
        {
            "provider_id": "openrouter",
            "binding_id": binding.binding_id,
            "model_id": binding.model,
            "warning_category": "TEXT_CAPABILITY_UNVERIFIED",
            "blocks_dispatch": True,
        }
    ]


@pytest.mark.current_billing_catalog
def test_operation_exposes_unverified_billing_candidate_without_dispatching_it(tmp_path):
    binding = OperationProviderBinding(
        provider_id="groq",
        model="llama-3.3-70b-versatile",
        provider_binding_id="groq:configured",
        api_key_env="GROQ_API_KEY",
    )
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            binding,
            OperationProviderBinding(
                provider_id="groq",
                model="llama-3.3-70b-versatile",
                provider_binding_id="groq:second-configured",
                api_key_env="GROQ_API_KEY",
            ),
        ),
        worker_id="billing-candidate-advisory-test",
    )

    with OperationService.open(config) as service:
        advisories = service.provider_candidate_advisories
        assert service.dispatcher.registry.bindings_for_provider("groq") == ()

    assert [item.to_dict() for item in advisories] == [
        {
            "provider_id": "groq",
            "binding_id": "groq:configured",
            "model_id": "llama-3.3-70b-versatile",
            "warning_category": "BILLING_UNVERIFIED",
            "blocks_dispatch": True,
        },
        {
            "provider_id": "groq",
            "binding_id": "groq:second-configured",
            "model_id": "llama-3.3-70b-versatile",
            "warning_category": "BILLING_UNVERIFIED",
            "blocks_dispatch": True,
        }
    ]


def test_operation_open_does_not_mark_local_unqualified_model_as_remote_proposal(tmp_path, monkeypatch):
    from types import SimpleNamespace

    binding = OperationProviderBinding(
        provider_id="ollama",
        model="qwen3.5:9b",
        provider_binding_id="ollama:local:qwen3.5-9b",
        require_current_model_discovery=True,
    )
    _write_model_evidence(
        tmp_path / "model-evidence",
        provider_id=binding.provider_id,
        binding_id=binding.binding_id,
        model_id=binding.model,
    )

    class MissingQualificationResolver:
        def resolve(self, *_args, **_kwargs):
            return None

    now = datetime.now(timezone.utc)
    inventory = {
        "schema_version": 1,
        "entries": [
            {
                "provider_id": binding.provider_id,
                "provider_binding_id": binding.binding_id,
                "model_id": binding.model,
                "source": "ollama.models.list",
                "observed_at": now.isoformat(),
                "expires_at": (now + timedelta(hours=1)).isoformat(),
                "metadata": {},
            }
        ],
    }
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.QualificationResolver",
        lambda: MissingQualificationResolver(),
    )
    monkeypatch.setattr(
        "src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover",
        lambda *_args, **_kwargs: SimpleNamespace(to_document=lambda: inventory),
    )
    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(binding,),
        model_evidence_directory=tmp_path / "model-evidence",
        worker_id="local-qualification-exemption-test",
    )

    with OperationService.open(config) as service:
        resource = service.ledger.get_resource(binding.binding_id)
        advisories = service.provider_candidate_advisories

    assert resource["metadata"].get("proposal_only_candidate") is not True
    assert not any(item.warning_category == "QUALIFICATION_UNVERIFIED" for item in advisories)


@pytest.mark.parametrize(
    ("discovery_mode", "warning_category"),
    (
        ("unavailable", "MODEL_DISCOVERY_UNVERIFIED"),
        ("pin_missing", "MODEL_NOT_IN_CURRENT_INVENTORY"),
    ),
)
@pytest.mark.current_billing_catalog
def test_operation_keeps_unconfirmed_exact_pin_visible_but_non_dispatchable(
    tmp_path, monkeypatch, discovery_mode, warning_category
):
    from types import SimpleNamespace

    binding = OperationProviderBinding(
        provider_id="openrouter",
        model="openrouter/free",
        provider_binding_id="openrouter:free",
        api_key_env="OPENROUTER_API_KEY",
        quota_domain="openrouter:account",
        require_current_model_discovery=True,
    )
    if discovery_mode == "unavailable":
        def discover_unavailable(*_args, **_kwargs):
            raise RuntimeError("synthetic discovery failure")

        monkeypatch.setattr(
            "src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover",
            discover_unavailable,
        )
    else:
        monkeypatch.setattr(
            "src.dev_agent.operation_bootstrap.ProviderModelDiscovery.discover",
            lambda *_args, **_kwargs: SimpleNamespace(
                to_document=lambda: {"schema_version": 1, "entries": []}
            ),
        )

    config = OperationConfig(
        data_dir=tmp_path,
        provider_pool=(
            binding,
            OperationProviderBinding(
                provider_id="fake",
                model="deterministic",
                provider_binding_id="fake:discovery-advisory-test",
            ),
        ),
        worker_id=f"discovery-advisory-{discovery_mode}",
    )

    with OperationService.open(config) as service:
        advisories = [item.to_dict() for item in service.provider_candidate_advisories]
        with pytest.raises(ProviderError, match="unsupported provider binding"):
            service.dispatcher.registry.get_binding(binding.binding_id)

    assert advisories == [
        {
            "provider_id": "openrouter",
            "binding_id": "openrouter:free",
            "model_id": "openrouter/free",
            "warning_category": warning_category,
            "blocks_dispatch": True,
        }
    ]


def test_operation_rejects_unqualified_candidate_without_exact_current_free_profile(tmp_path):
    from types import SimpleNamespace

    from src.dev_agent.operation import OperationError
    from src.dev_agent.resources.ledger import ResourceLedger

    class MissingQualificationResolver:
        def resolve(self, *_args, **_kwargs):
            return None

    binding = OperationProviderBinding(
        provider_id="gemini",
        model="not-in-no-charge-catalog",
        provider_binding_id="gemini:worker",
        quota_domain="gemini:project:test",
        proposal_only_candidate=True,
    )
    provider = SimpleNamespace(
        provider_binding_id=binding.binding_id,
        model_id=binding.model,
        intelligence_tier=None,
    )

    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        with pytest.raises(OperationError, match="exact current no-charge"):
            OperationService._ensure_resource(
                ledger,
                provider,
                binding,
                qualification_resolver=MissingQualificationResolver(),
            )


@pytest.mark.current_billing_catalog
def test_operation_rejects_existing_free_resource_without_model_identity(tmp_path):
    from src.dev_agent.operation import OperationError, OperationService
    from src.dev_agent.providers.cloudflare import CloudflareWorkersAIHttpProvider
    from src.dev_agent.resources.ledger import ResourceLedger

    config = OperationConfig(
        data_dir=tmp_path,
        provider_id="cloudflare",
        model="@cf/meta/llama-3.1-8b-instruct",
        provider_binding_id="cloudflare",
        quota_domain="cloudflare-account",
    )
    provider = CloudflareWorkersAIHttpProvider(model=config.model)
    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        ledger.register_resource(
            "cloudflare",
            provider_id="cloudflare",
            provider_binding_id="cloudflare",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
            price_currency="JPY",
            quota_domain="cloudflare-account",
        )

        with pytest.raises(OperationError, match="model identity"):
            OperationService._ensure_resource(ledger, provider, config)


@pytest.mark.current_billing_catalog
def test_operation_rejects_existing_zero_cost_resource_without_catalog_authority(tmp_path):
    from src.dev_agent.operation import OperationError, OperationService
    from src.dev_agent.providers.cloudflare import CloudflareWorkersAIHttpProvider
    from src.dev_agent.resources.ledger import ResourceLedger

    config = OperationConfig(
        data_dir=tmp_path,
        provider_id="cloudflare",
        model="@cf/meta/llama-3.1-8b-instruct",
        provider_binding_id="cloudflare",
        quota_domain="cloudflare-account",
    )
    provider = CloudflareWorkersAIHttpProvider(model=config.model)
    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        ledger.register_resource(
            "cloudflare",
            provider_id="cloudflare",
            provider_binding_id="cloudflare",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
            price_currency="JPY",
            quota_domain="cloudflare-account",
            metadata={"provider_binding_id": "cloudflare", "model_id": config.model},
        )

        with pytest.raises(OperationError, match="billing authority"):
            OperationService._ensure_resource(ledger, provider, config)


@pytest.mark.current_billing_catalog
def test_operation_requires_quota_domain_for_remote_resource(tmp_path):
    from src.dev_agent.operation import OperationError, OperationService
    from src.dev_agent.resources.ledger import ResourceLedger

    config = OperationConfig(
        data_dir=tmp_path,
        provider_id="cloudflare",
        model="@cf/meta/llama-3.1-8b-instruct",
        provider_binding_id="cloudflare",
    )
    provider = type("Provider", (), {"provider_binding_id": "cloudflare", "model_id": config.model, "intelligence_tier": "L1"})()
    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        with pytest.raises(OperationError, match="quota_domain"):
            OperationService._ensure_resource(ledger, provider, config)


@pytest.mark.current_billing_catalog
def test_operation_does_not_fill_missing_existing_quota_domain_from_runtime_config(tmp_path):
    from src.dev_agent.operation import OperationError, OperationService
    from src.dev_agent.providers.cloudflare import CloudflareWorkersAIHttpProvider
    from src.dev_agent.resources.ledger import ResourceLedger

    config = OperationConfig(
        data_dir=tmp_path,
        provider_id="cloudflare",
        model="@cf/meta/llama-3.1-8b-instruct",
        provider_binding_id="cloudflare",
        quota_domain="cloudflare-account",
    )
    provider = CloudflareWorkersAIHttpProvider(model=config.model)
    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        ledger.register_resource(
            "cloudflare",
            provider_id="cloudflare",
            provider_binding_id="cloudflare",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            sensitivity="normal",
            cost_minor=0,
            price_currency="JPY",
        )
        with pytest.raises(OperationError, match="operator quota_domain"):
            OperationService._ensure_resource(ledger, provider, config)
        assert ledger.get_resource("cloudflare")["quota_domain"] is None


def test_new_operation_resource_is_degraded_until_a_real_provider_observation(tmp_path):
    from src.dev_agent.operation import OperationService
    from src.dev_agent.providers.fake import FakeProvider
    from src.dev_agent.resources.ledger import ResourceLedger

    config = _config(tmp_path)
    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        provider = FakeProvider()
        OperationService._ensure_resource(ledger, provider, config)
        observation = ledger.get_resource("fake:default")
        assert observation["health"] == "degraded"
        assert observation["confidence"] == 0


def test_successful_provider_observation_refreshes_resource_freshness(tmp_path):
    from src.dev_agent.domain.protocol import ModelRequest, ModelResponse
    from src.dev_agent.resources.budget import BudgetAuthority, BudgetGovernor, BudgetPolicy
    from src.dev_agent.resources.control import ResourceControlPlane
    from src.dev_agent.resources.ledger import ResourceLedger
    from src.dev_agent.resources.router import ResourceRouter

    with ResourceLedger(tmp_path / "resources.sqlite3") as ledger:
        ledger.register_resource(
            "fake:default",
            provider_id="fake",
            provider_binding_id="fake:default",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
        )
        ledger.observe("fake:default", available=1, health="healthy")
        BudgetAuthority.configure(ledger, BudgetPolicy(hard_cap_minor=0, recovery_reserve_minor=0))
        control = ResourceControlPlane(ResourceRouter(ledger), BudgetGovernor(ledger))
        reservation = control.reserve_for_provider("00000000-0000-0000-0000-000000000001", "fake", ModelRequest(task_id="00000000-0000-0000-0000-000000000001", messages=[{"role": "user", "content": "x"}]))
        ledger.observe("fake:default", available=1, health="healthy", observed_at="2020-01-01T00:00:00+00:00")
        before = ledger.get_resource("fake:default")["observed_at"]

        control.observe_provider_response(
            reservation,
            ModelResponse(provider="fake", model="deterministic", text_segments=["ok"], usage={"cost_minor": 0}),
        )

        after = ledger.get_resource("fake:default")["observed_at"]
        assert after != before
        assert after > "2020-01-01T00:00:00+00:00"


@pytest.mark.parametrize(
    ("category", "expected_status", "event_type"),
    [
        ("quota", TaskStatus.BLOCKED_QUOTA, "task.blocked_quota"),
        ("maintenance", TaskStatus.WAITING_DEPENDENCY, "task.waiting_maintenance"),
        ("invalid_request", TaskStatus.FAILED, "task.failed"),
        ("no_route", TaskStatus.WAITING_DEPENDENCY, "task.waiting_resource"),
    ],
)
def test_dispatch_denied_categories_do_not_all_become_budget_blocked(tmp_path, monkeypatch, category, expected_status, event_type):
    from src.dev_agent.domain.protocol import Task
    from src.dev_agent.providers.fake import FakeProvider
    from src.dev_agent.resources.control import DispatchDenied
    from src.dev_agent.runtime.controller import Controller, RuntimeFailure
    from src.dev_agent.state import SQLiteStateStore
    from src.dev_agent.tools import ToolRegistry, ToolRuntime

    class RaisingProvider(FakeProvider):
        provider_id = "resource-router"
        handles_resource_policy = True

        def request(self, request):
            raise DispatchDenied(category, category)

    task = Task(objective=f"denied {category}")
    with SQLiteStateStore(tmp_path / f"{category}.sqlite3") as store:
        controller = Controller(RaisingProvider(), ToolRuntime(ToolRegistry()), store)
        if expected_status is TaskStatus.FAILED:
            with pytest.raises(RuntimeFailure):
                controller.run(task)
        else:
            controller.run(task)
        persisted = store.load_task(task.task_id)
        assert persisted is not None and persisted.status is expected_status
        event_types = [event["event_type"] for event in store.snapshot()["events"] if event.get("task_id") == task.task_id]
        assert event_type in event_types
        assert "task.blocked_budget" not in event_types


def test_operation_config_can_explicitly_build_configured_cloud_provider_pool(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("GEMINI_API_KEY_2", "secret-not-read-into-config")
    monkeypatch.setenv("GEMINI_API_KEY_4", "secret-not-read-into-config")
    monkeypatch.setenv("OLLAMA_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("OLLAMA_CLOUD_MODEL", "gpt-oss:20b-cloud")
    monkeypatch.setenv("AI_GATEWAY_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("AI_GATEWAY_MODEL", "openai/gpt-oss-120b")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    assert "gemini:worker" not in bindings
    assert bindings["gemini:worker:free-2"].api_key_env == "GEMINI_API_KEY_2"
    assert bindings["gemini:worker:free-2"].project_id == "projects/394829782092"
    assert bindings["gemini:worker:free-2"].quota_domain == "gemini:project:394829782092"
    assert bindings["gemini:worker:free-4"].api_key_env == "GEMINI_API_KEY_4"
    assert bindings["ollama_cloud:account"].provider_id == "ollama_cloud"
    assert bindings["ollama_cloud:account"].api_key_env == "OLLAMA_API_KEY"
    assert bindings["vercel:account"].api_key_env == "AI_GATEWAY_API_KEY"
    assert all("secret-not-read" not in repr(binding) for binding in bindings.values())


def test_operation_config_uses_configured_provider_keys_without_extra_opt_in(monkeypatch, tmp_path):
    for name in (
        "DEV_AGENT_ENABLE_CONFIGURED_POOL",
        "DEV_AGENT_DISABLE_CONFIGURED_POOL",
        "DEV_AGENT_PROVIDER_POOL",
    ):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("CLOUDFLARE_API_TOKEN", "secret-not-read-into-config")
    monkeypatch.setenv("CLOUDFLARE_ACCOUNT_ID", "account-not-read-into-config")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    providers = {binding.provider_id for binding in config.provider_bindings}
    assert {"gemini", "cloudflare", "ollama"}.issubset(providers)
    assert all("secret-not-read" not in repr(binding) for binding in config.provider_bindings)


def test_operation_config_allows_explicit_configured_pool_opt_out(monkeypatch, tmp_path):
    monkeypatch.delenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", raising=False)
    monkeypatch.delenv("DEV_AGENT_PROVIDER_POOL", raising=False)
    monkeypatch.setenv("DEV_AGENT_DISABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("GEMINI_API_KEY", "secret-not-read-into-config")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    assert config.provider_pool is None
    assert config.provider_id == "fake"


def test_configured_provider_pool_exposes_core_gemini_lane_without_project_id(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("GEMINI_API_KEY", "secret-not-read-into-config")
    monkeypatch.delenv("GEMINI_PROJECT_ID", raising=False)
    monkeypatch.setenv("GEMINI_CORE_MODEL", "gemini-3.8-flash")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    core = bindings["gemini:core"]
    assert core.provider_id == "gemini"
    assert core.model == "gemini-3.8-flash"
    assert core.api_key_env == "GEMINI_API_KEY"
    assert core.quota_domain == "gemini:core-account"
    assert core.project_id is None
    assert "secret-not-read" not in repr(core)


def test_configured_provider_pool_discovers_unpinned_gemini_lanes(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("GEMINI_API_KEY_3", "secret-not-read-into-config")
    monkeypatch.delenv("GEMINI_MODEL", raising=False)
    monkeypatch.delenv("GEMINI_MODEL_3", raising=False)

    config = OperationConfig.from_environment(data_dir=tmp_path)

    lane = next(item for item in config.provider_bindings if item.binding_id == "gemini:worker:free-3")
    assert lane.model == "gemini-3.5-flash-lite"
    assert lane.expand_discovered_models is True

    monkeypatch.setenv("GEMINI_MODEL_3", "gemini-operator-pin")
    pinned_config = OperationConfig.from_environment(data_dir=tmp_path / "pinned")
    pinned = next(item for item in pinned_config.provider_bindings if item.binding_id == "gemini:worker:free-3")
    assert pinned.model == "gemini-operator-pin"
    assert pinned.expand_discovered_models is False
    assert pinned.require_current_model_discovery is True


def test_configured_provider_pool_includes_openrouter_account_discovery_lane(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OPENROUTER_API_KEY", "secret-not-read-into-config")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    assert bindings["openrouter:account"].provider_id == "openrouter"
    assert bindings["openrouter:account"].model == "openrouter/free"
    assert bindings["openrouter:account"].api_key_env == "OPENROUTER_API_KEY"
    assert bindings["openrouter:account"].quota_domain == "openrouter:account"
    assert bindings["openrouter:account"].qualification_binding_id == "openrouter:free"
    assert bindings["openrouter:account"].expand_discovered_models is True
    assert all("secret-not-read" not in repr(binding) for binding in bindings.values())


def test_configured_provider_pool_keeps_explicit_openrouter_pin_out_of_dynamic_discovery(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OPENROUTER_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("OPENROUTER_MODEL", "provider/pinned-model")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    pinned = next(item for item in config.provider_bindings if item.provider_id == "openrouter")
    assert pinned.binding_id == "openrouter:account"
    assert pinned.model == "provider/pinned-model"
    assert pinned.qualification_binding_id == "openrouter:free"
    assert pinned.expand_discovered_models is False
    assert pinned.require_current_model_discovery is True


def test_configured_provider_pool_includes_discovery_only_openai_compatible_lanes(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("GROQ_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("MISTRAL_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("SAMBANOVA_API_KEY", "secret-not-read-into-config")
    for name in ("GROQ_MODEL", "MISTRAL_MODEL", "SAMBANOVA_MODEL"):
        monkeypatch.delenv(name, raising=False)

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    expected = {
        "groq:account": ("groq", "llama-3.3-70b-versatile", "GROQ_API_KEY"),
        "mistral:account": ("mistral", "mistral-small-latest", "MISTRAL_API_KEY"),
        "sambanova:account": ("sambanova", "Meta-Llama-3.3-70B-Instruct", "SAMBANOVA_API_KEY"),
    }
    for binding_id, (provider_id, seed_model, api_key_env) in expected.items():
        binding = bindings[binding_id]
        assert (binding.provider_id, binding.model, binding.api_key_env) == (
            provider_id,
            seed_model,
            api_key_env,
        )
        assert binding.quota_domain == f"{provider_id}:account"
        assert binding.credential_binding_id == binding_id
        assert binding.expand_discovered_models is True
        assert "secret-not-read" not in repr(binding)


def test_configured_provider_pool_keeps_openai_compatible_operator_pins_out_of_discovery(
    monkeypatch, tmp_path
):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("GROQ_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("MISTRAL_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("SAMBANOVA_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("GROQ_MODEL", "groq/operator-model")
    monkeypatch.setenv("MISTRAL_MODEL", "mistral/operator-model")
    monkeypatch.setenv("SAMBANOVA_MODEL", "sambanova/operator-model")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    for provider_id in ("groq", "mistral", "sambanova"):
        binding = bindings[f"{provider_id}:account"]
        assert binding.model == f"{provider_id}/operator-model"
        assert binding.qualification_binding_id == f"{provider_id}:account"
        assert binding.expand_discovered_models is False


def test_configured_provider_pool_discovers_unpinned_ollama_cloud_and_vercel_lanes(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OLLAMA_API_KEY", "secret-not-read-into-config")
    monkeypatch.setenv("AI_GATEWAY_API_KEY", "secret-not-read-into-config")
    monkeypatch.delenv("OLLAMA_CLOUD_MODEL", raising=False)
    monkeypatch.delenv("AI_GATEWAY_MODEL", raising=False)

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    cloud = bindings["ollama_cloud:account"]
    assert cloud.model == "gpt-oss:20b"
    assert cloud.qualification_binding_id == "ollama_cloud:account"
    assert cloud.expand_discovered_models is True
    gateway = bindings["vercel:account"]
    assert gateway.model == "alibaba/qwen-3-14b"
    assert gateway.qualification_binding_id == "vercel:account"
    assert gateway.expand_discovered_models is True
    assert all("secret-not-read" not in repr(binding) for binding in bindings.values())


def test_configured_provider_pool_includes_explicit_cloudflare_free_lane(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("CLOUDFLARE_ACCOUNT_ID", "account-not-read-into-config")
    monkeypatch.setenv("CLOUDFLARE_API_TOKEN", "secret-not-read-into-config")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    assert bindings["cloudflare:account"].provider_id == "cloudflare"
    assert bindings["cloudflare:account"].model == "@cf/meta/llama-3.1-8b-instruct-fp8"
    assert bindings["cloudflare:account"].api_key_env == "CLOUDFLARE_API_TOKEN"
    assert bindings["cloudflare:account"].project_id == "account-not-read-into-config"
    assert bindings["cloudflare:account"].quota_domain == "cloudflare:account:account-not-read-into-config"
    assert all("secret-not-read" not in repr(binding) for binding in bindings.values())


def test_configured_provider_pool_includes_explicit_local_ollama_binding(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen3.5:9b")
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
    monkeypatch.setenv("OLLAMA_KEEP_ALIVE", "10m")
    monkeypatch.setenv("OLLAMA_INTELLIGENCE_TIER", "L1")
    monkeypatch.setenv("OLLAMA_TIMEOUT_SECONDS", "180")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    local = bindings["ollama:local:qwen3.5-9b"]
    assert local.provider_id == "ollama"
    assert local.model == "qwen3.5:9b"
    assert local.base_url == "http://127.0.0.1:11434"
    assert local.keep_alive == "10m"
    assert local.timeout_seconds == 180.0
    assert local.think is False
    assert local.intelligence_tier == "L1"
    assert local.quota_domain is None
    assert local.credential_id is None


def test_configured_provider_pool_exposes_preferred_local_model_and_fallback_candidates(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    local = [binding for binding in config.provider_bindings if binding.provider_id == "ollama"]
    assert [binding.model for binding in local[:2]] == ["qwen3.5:9b", "gemma4:12b"]
    assert [binding.binding_id for binding in local[:3]] == [
        "ollama:local:qwen3.5-9b",
        "ollama:local:gemma4-12b",
    ]
    assert all(binding.quota_domain is None and binding.credential_id is None for binding in local[:2])
    assert all(binding.expand_discovered_models is True for binding in local[:2])


def test_configured_local_trial_tier_projects_to_all_local_candidates(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    monkeypatch.setenv("OLLAMA_INTELLIGENCE_TIER", "L1")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    local = [binding for binding in config.provider_bindings if binding.provider_id == "ollama"]
    assert [binding.intelligence_tier for binding in local[:2]] == ["L1", "L1"]


def test_configured_provider_pool_keeps_explicit_local_model_and_adds_safe_fallbacks(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen3.5:9b")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    local = [binding for binding in config.provider_bindings if binding.provider_id == "ollama"]
    assert [binding.model for binding in local[:2]] == ["qwen3.5:9b", "gemma4:12b"]


def test_configured_provider_pool_keeps_explicit_qwen4_without_making_it_default(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen3.5:4b")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    local = [binding for binding in config.provider_bindings if binding.provider_id == "ollama"]
    assert [binding.model for binding in local[:3]] == ["qwen3.5:4b", "qwen3.5:9b", "gemma4:12b"]


def test_configured_provider_pool_projects_explicit_local_ollama_critic_binding(monkeypatch, tmp_path):
    monkeypatch.setenv("DEV_AGENT_ENABLE_CONFIGURED_POOL", "1")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen3.5:9b")
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
    monkeypatch.setenv("OLLAMA_TIMEOUT_SECONDS", "180")
    monkeypatch.setenv("OLLAMA_CRITIC_MODEL", "qwen3:8b")
    monkeypatch.setenv("OLLAMA_CRITIC_INTELLIGENCE_TIER", "L1")

    config = OperationConfig.from_environment(data_dir=tmp_path)

    bindings = {binding.binding_id: binding for binding in config.provider_bindings}
    critic = bindings["ollama"]
    assert critic.provider_id == "ollama"
    assert critic.model == "qwen3:8b"
    assert critic.base_url == "http://127.0.0.1:11434"
    assert critic.timeout_seconds == 180.0
    assert critic.keep_alive == "10m"
    assert critic.think is False
    assert critic.intelligence_tier == "L1"
    assert critic.quota_domain is None
    assert critic.credential_id is None


def test_configured_provider_pool_public_boundary_reads_only_non_secret_binding_metadata():
    values = {
        "GEMINI_API_KEY_3": "secret-value",
        "GEMINI_MODEL_3": "gemini-3.6-flash",
        "OLLAMA_API_KEY": "ollama-secret",
        "OLLAMA_CLOUD_MODEL": "qwen3:8b",
    }

    bindings = configured_provider_pool_from_environment(values.get)

    by_id = {binding.binding_id: binding for binding in bindings}
    assert by_id["gemini:worker:free-3"].model == "gemini-3.6-flash"
    assert by_id["gemini:worker:free-3"].api_key_env == "GEMINI_API_KEY_3"
    assert by_id["ollama_cloud:account"].model == "qwen3:8b"
    assert all("secret-value" not in repr(binding) and "ollama-secret" not in repr(binding) for binding in bindings)


def test_operation_composes_model_evidence_only_when_explicitly_configured(tmp_path):
    default_config = _config(tmp_path / "default")
    assert default_config.model_evidence_directory is None

    configured = OperationConfig(
        data_dir=tmp_path / "configured",
        provider_id="fake",
        model="deterministic",
        worker_id="model-evidence-operation-test",
        model_evidence_directory="spec/v2/model_evidence",
        idle_sleep_seconds=0.01,
    )

    with OperationService.open(configured) as service:
        assert service.model_admission_resolver is not None


def test_standard_environment_operation_uses_repository_benchmark_evidence(tmp_path, monkeypatch):
    from src.dev_agent.resources.model_evidence import DEFAULT_MODEL_EVIDENCE_DIRECTORY

    monkeypatch.delenv("DEV_AGENT_MODEL_EVIDENCE_DIR", raising=False)
    config = OperationConfig.from_environment(
        data_dir=tmp_path,
        provider_id="fake",
        model="deterministic",
    )

    assert config.model_evidence_directory == DEFAULT_MODEL_EVIDENCE_DIRECTORY
    with OperationService.open(config) as service:
        assert service.model_admission_resolver is not None


# P0 regression: Ollama is a local provider and must not fail the startup
# qualification or billing check when Operation is restarted with an existing
# ollama resource.  The bug was that the check used `!= "fake"` instead of
# `provider_policy.requires_qualification()`, which treated ollama as remote.

def test_ollama_resource_survives_operation_restart_without_qualification(tmp_path):
    from src.dev_agent.operation import OperationService
    from src.dev_agent.resources.ledger import ResourceLedger

    ledger_path = tmp_path / "resources.sqlite3"
    binding_id = "ollama:llama3"
    model_id = "llama3"

    config = OperationConfig(
        data_dir=tmp_path,
        provider_id="ollama",
        model=model_id,
        provider_binding_id=binding_id,
        worker_id="ollama-restart-test",
    )

    # Simulate first Operation open: register the ollama resource
    with ResourceLedger(ledger_path) as ledger:
        provider = type("OllamaProvider", (), {
            "provider_id": "ollama",
            "provider_binding_id": binding_id,
            "model_id": model_id,
            "intelligence_tier": None,
        })()
        OperationService._ensure_resource(ledger, provider, config)
        resource = ledger.get_resource(binding_id)
        assert resource["provider_id"] == "ollama"
        assert resource["sensitivity"] == "sensitive"

    # Simulate Operation restart: call _ensure_resource again on the existing row
    with ResourceLedger(ledger_path) as ledger:
        OperationService._ensure_resource(ledger, provider, config)
        assert ledger.get_resource(binding_id)["provider_id"] == "ollama"
