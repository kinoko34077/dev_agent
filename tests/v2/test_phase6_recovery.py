import json

import pytest

from recovery.phase6_recovery import RecoveryOperator
from recovery.validate_resources import validate_resource_ledger
from recovery.validate_queue import validate_scheduler_queue
from src.dev_agent.scheduler.queue import DurableQueue
from src.dev_agent.resources.budget import BudgetAuthority, BudgetGovernor, BudgetPolicy
from src.dev_agent.resources.ledger import ResourceLedger


def test_rescue_cli_diagnose_is_read_only_json(capsys):
    from recovery.rescue import main

    assert main(["diagnose", "--root", ".", "--json"]) == 0
    output = capsys.readouterr().out
    assert '"name": "repository_root"' in output


def test_recovery_operator_is_read_only_by_default_and_can_backup_restore(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    operator = RecoveryOperator(root)
    report = operator.snapshot()
    assert report["repository_root"] is True
    with pytest.raises(PermissionError):
        operator.restore_state(tmp_path / "state.sqlite3", tmp_path / "restored.sqlite3")


def test_recovery_validates_resource_ledger_without_runtime_import(tmp_path):
    ledger_path = tmp_path / "resources.sqlite3"
    ledger = ResourceLedger(ledger_path)
    BudgetAuthority.configure(ledger, BudgetPolicy(hard_cap_minor=100, recovery_reserve_minor=20))
    ledger.register_resource("local", provider_id="ollama", native_unit="request", capacity=1, capabilities=["text"])
    assert validate_resource_ledger(ledger_path) == (True, "Phase 6 resource ledger is readable")


def test_recovery_validates_scheduler_queue_schema_and_attempt_ceiling(tmp_path):
    queue_path = tmp_path / "queue.sqlite3"
    queue = DurableQueue(queue_path)
    queue.enqueue("task", max_attempts=2)

    assert validate_scheduler_queue(queue_path) == (True, "Phase 6 scheduler queue is readable")


def test_recovery_rejects_stale_scheduler_queue_schema(tmp_path):
    queue_path = tmp_path / "queue.sqlite3"
    queue = DurableQueue(queue_path)
    queue.connection.execute("UPDATE scheduler_schema_meta SET value='2' WHERE key='schema_version'")
    queue.connection.commit()

    ok, detail = validate_scheduler_queue(queue_path)

    assert not ok
    assert "schema version" in detail


def test_recovery_rejects_invalid_scheduler_attempt_ceiling(tmp_path):
    queue_path = tmp_path / "queue.sqlite3"
    queue = DurableQueue(queue_path)
    queue.enqueue("task")
    queue.connection.execute("UPDATE queue_items SET max_attempts=0 WHERE task_id='task'")
    queue.connection.commit()

    ok, detail = validate_scheduler_queue(queue_path)

    assert not ok
    assert "max_attempts" in detail


def test_recovery_rejects_stale_resource_schema_version(tmp_path):
    ledger_path = tmp_path / "resources.sqlite3"
    ledger = ResourceLedger(ledger_path)
    BudgetAuthority.configure(ledger, BudgetPolicy(hard_cap_minor=100, recovery_reserve_minor=20))
    ledger.connection.execute("UPDATE resource_schema_meta SET value='3' WHERE key='schema_version'")
    ledger.connection.commit()

    ok, detail = validate_resource_ledger(ledger_path)

    assert not ok
    assert "schema version" in detail


def test_recovery_rejects_invalid_budget_intent_binding(tmp_path):
    ledger_path = tmp_path / "resources.sqlite3"
    ledger = ResourceLedger(ledger_path)
    policy = BudgetPolicy(hard_cap_minor=100, recovery_reserve_minor=20)
    BudgetAuthority.configure(ledger, policy)
    ledger.register_resource("paid", provider_id="remote", native_unit="request", capacity=1, capabilities=["text"], cost_minor=10, metadata={"qualification_required": True})
    ledger.observe("paid", available=1, health="healthy")
    reservation = BudgetGovernor(ledger, policy).reserve("task", "paid", estimated_cost_minor=10, intent_key="provider:request:paid")
    ledger.connection.execute("UPDATE budget_reservations SET intent_key='' WHERE reservation_id=?", (reservation.reservation_id,))
    ledger.connection.commit()

    ok, detail = validate_resource_ledger(ledger_path)

    assert not ok
    assert "intent binding" in detail


def test_recovery_rejects_orphan_native_resource_reservation(tmp_path):
    ledger_path = tmp_path / "resources.sqlite3"
    ledger = ResourceLedger(ledger_path)
    BudgetAuthority.configure(ledger, BudgetPolicy(hard_cap_minor=100, recovery_reserve_minor=20))
    ledger.register_resource("local", provider_id="ollama", native_unit="request", capacity=1, capabilities=["text"])
    ledger.connection.execute(
        "INSERT INTO resource_reservations(reservation_id, resource_id, native_units, status) VALUES ('orphan', 'local', 1, 'reserved')"
    )
    ledger.connection.commit()

    ok, detail = validate_resource_ledger(ledger_path)

    assert not ok
    assert "resource reservation" in detail


def test_recovery_rejects_budget_native_reservation_status_mismatch(tmp_path):
    ledger_path = tmp_path / "resources.sqlite3"
    ledger = ResourceLedger(ledger_path)
    policy = BudgetPolicy(hard_cap_minor=100, recovery_reserve_minor=20)
    BudgetAuthority.configure(ledger, policy)
    ledger.register_resource("paid", provider_id="remote", native_unit="request", capacity=1, capabilities=["text"], cost_minor=10, metadata={"qualification_required": True})
    ledger.observe("paid", available=1, health="healthy")
    reservation = BudgetGovernor(ledger, policy).reserve("task", "paid", estimated_cost_minor=10)
    ledger.connection.execute("UPDATE resource_reservations SET status='released' WHERE reservation_id=?", (reservation.reservation_id,))
    ledger.connection.commit()

    ok, detail = validate_resource_ledger(ledger_path)

    assert not ok
    assert "resource reservation" in detail


def test_recovery_accepts_native_cancelled_and_waiting_queue_states(tmp_path):
    from src.dev_agent.state.sqlite_store import SQLiteStateStore
    from src.dev_agent.domain.protocol import Task

    path = tmp_path / "queue.sqlite3"
    with SQLiteStateStore(path) as store, DurableQueue(path) as queue:
        ids = {}
        for mode in ("cancelled", "event", "timed", "legacy"):
            task = Task(objective=mode)
            store.save_task(task)
            ids[mode] = task.task_id
            queue.enqueue(task.task_id)
            item = queue.claim("worker", lease_seconds=60)
            assert item.task_id == task.task_id
            proof = {"worker_id": "worker", "state_version": item.state_version}
            if mode == "cancelled":
                queue.cancel(task.task_id, **proof)
            elif mode == "event":
                queue.defer_for_event(task.task_id, reason="reconciliation", **proof)
            elif mode == "timed":
                queue.defer_until(task.task_id, wake_at=2000000000, reason="quota", **proof)
            else:
                queue.defer(task.task_id, **proof)
        assert validate_scheduler_queue(path)[0]
        assert queue.wake_due(now=2000000001, reason="reconciliation") == 0
    operator = RecoveryOperator(tmp_path)
    backup = operator.backup_state(path, tmp_path / "backup.sqlite3")
    restored = operator.restore_state(backup, tmp_path / "restored.sqlite3", allow_write=True)
    assert validate_scheduler_queue(backup)[0]
    assert validate_scheduler_queue(restored)[0]
    with DurableQueue(restored) as queue:
        assert queue.snapshot(ids["cancelled"]).state == "cancelled"
        assert queue.snapshot(ids["event"]).wake_reason == "reconciliation"
        assert queue.snapshot(ids["event"]).wake_at is None
        assert queue.wake_due(now=2000000001, reason="reconciliation") == 0
        assert queue.wake_due(now=2000000001, reason="quota") == 1
        assert queue.snapshot(ids["event"]).state == "waiting"
        assert queue.snapshot(ids["legacy"]).state == "waiting"
        assert queue.snapshot(ids["cancelled"]).state == "cancelled"


@pytest.mark.parametrize(("state", "wake_at", "reason", "owner", "message"), [
    ("waiting", 100, None, None, "wake metadata is incomplete"),
    ("waiting", None, " ", None, "wake_reason is invalid"),
    ("cancelled", None, "reconciliation", None, "retains wake fields"),
    ("cancelled", None, None, "stale-worker", "retains lease fields"),
    ("unknown", None, None, None, "identity or state is invalid"),
])
def test_recovery_rejects_contradictory_queue_state(tmp_path, state, wake_at, reason, owner, message):
    path = tmp_path / "queue.sqlite3"
    with DurableQueue(path) as queue:
        queue.enqueue("task")
        queue.connection.execute(
            "UPDATE queue_items SET state=?, wake_at=?, wake_reason=?, lease_owner=? WHERE task_id='task'",
            (state, wake_at, reason, owner),
        )
        queue.connection.commit()
        ok, detail = validate_scheduler_queue(path)
        assert not ok
        assert message in detail
