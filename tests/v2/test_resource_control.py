from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest
from kinotch_time_policy.evidence import _attach
from kinotch_time_policy.runtime import DeepSeekTimePolicy
from kinotch_time_policy.official import PricingEvidenceCache, OfficialPage
from kinotch_time_policy.calendar import HolidayCalendar

from src.dev_agent.domain.protocol import ModelRequest, ModelResponse
from src.dev_agent.resources.budget import BudgetAuthority, BudgetGovernor, BudgetPolicy
from src.dev_agent.resources.control import DispatchDenied, ResourceControlPlane
from src.dev_agent.resources.deepseek_pricing import DeepSeekPricingCalendar, DeepSeekPricingGuard
from src.dev_agent.resources.ledger import MoneyAmount, ResourceLedger, unknown_quota_wake_reason
from src.dev_agent.resources.router import ResourceRouter, RouteSelection


def _control(tmp_path, *, qualification_resolver=None):
    ledger = ResourceLedger(tmp_path / "resources.sqlite3")
    BudgetAuthority.configure(ledger, BudgetPolicy(hard_cap_minor=0, recovery_reserve_minor=0))
    return ledger, ResourceControlPlane(
        ResourceRouter(ledger, qualification_resolver=qualification_resolver),
        BudgetGovernor(ledger),
    )


def test_legacy_resource_reservation_honors_exact_intelligence_tier(tmp_path):
    ledger, control = _control(tmp_path)
    try:
        for resource_id, tier in (("a-vendor-worker", "L1"), ("z-vendor-core", "L2")):
            ledger.register_resource(
                resource_id,
                provider_id="vendor",
                provider_binding_id=resource_id,
                native_unit="request",
                capacity=1,
                capabilities=["text"],
                cost_minor=0,
                intelligence_tier=tier,
                metadata={"intelligence_tier": tier},
            )
            ledger.observe(resource_id, available=1, health="healthy")

        request = ModelRequest(
            task_id=str(uuid4()),
            messages=[{"role": "user", "content": "use the core tier"}],
            metadata={
                "intelligence_routing": "bounded",
                "allowed_intelligence_tiers": ["L2"],
            },
        )

        reservation = control.reserve_for_provider(request.task_id, "vendor", request)

        assert reservation.budget.resource_id == "z-vendor-core"
        control.release(reservation)
    finally:
        ledger.close()


def test_legacy_resource_reservation_can_use_explicit_unknown_quota_bootstrap(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from src.dev_agent.resources.billing_catalog import TrustedResourceProfile
    from src.dev_agent.resources.qualification import QualificationResolver
    import src.dev_agent.resources.router as router_module

    test_profile = TrustedResourceProfile(
        provider_id="gemini",
        provider_binding_id="gemini:worker",
        model_id="gemini-3.5-flash-lite",
        cost_minor=0,
        price_currency="JPY",
        quota_required=True,
        intelligence_tier="L1",
        source="test_only_synthetic_unknown_quota_fixture",
        verified_at="2026-09-01T00:00:00+00:00",
        expires_at="2099-01-01T00:00:00+00:00",
        billing_mode="recurring_allowance",
        allowance_period="daily",
        overage_policy="hard_stop",
    )
    production_profile_for = router_module.profile_for
    monkeypatch.setattr(
        router_module,
        "profile_for",
        lambda provider_id, binding_id, model_id: (
            test_profile
            if (provider_id, binding_id, model_id)
            == ("gemini", "gemini:worker", "gemini-3.5-flash-lite")
            else production_profile_for(provider_id, binding_id, model_id)
        ),
    )
    qualification = QualificationResolver(entries=[{
        "provider": "gemini",
        "provider_binding_id": "gemini:worker",
        "model": "gemini-3.5-flash-lite",
        "intelligence_tier": "L1",
        "tested_at": "2026-09-01T00:00:00+00:00",
        "expires_at": "2099-01-01T00:00:00+00:00",
        "confidence": "high",
        "capabilities": ["text"],
    }])
    ledger, control = _control(tmp_path, qualification_resolver=qualification)
    try:
        future = (datetime.now(timezone.utc) + timedelta(days=28)).isoformat()
        ledger.register_resource(
            "gemini:worker",
            provider_id="gemini",
            provider_binding_id="gemini:worker",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
            price_currency="JPY",
            quota_domain="gemini-project",
            metadata={
                "billing_authority": "trusted_catalog",
                "billing_mode": "recurring_allowance",
                "overage_policy": "hard_stop",
                "no_charge_guaranteed": True,
                "model_id": "gemini-3.5-flash-lite",
                "intelligence_tier": "L1",
                "billing_expires_at": future,
            },
            intelligence_tier="L1",
        )
        ledger.observe("gemini:worker", available=1, health="degraded")
        request = ModelRequest(
            task_id=str(uuid4()),
            messages=[{"role": "user", "content": "one bounded request"}],
            metadata={"allow_unknown_quota": True},
        )

        reservation = control.reserve_for_provider(request.task_id, "gemini", request)

        assert reservation.budget.resource_id == "gemini:worker"
        control.mark_dispatching(reservation)
        control.uncertain(reservation)

        with pytest.raises(DispatchDenied, match="unknown quota admission") as denied:
            control.reserve_for_provider(str(uuid4()), "gemini", request)
        assert denied.value.category == "quota_unknown"
    finally:
        ledger.close()


@pytest.mark.current_billing_catalog
def test_exact_no_charge_zero_price_is_currency_neutral_under_free_only_budget(tmp_path):
    ledger, control = _control(tmp_path)
    try:
        ledger.register_resource(
            "vercel-free-usd",
            provider_id="vercel",
            provider_binding_id="vercel:account",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
            price_currency="USD",
            quota_domain="vercel:account",
            metadata={
                "billing_authority": "trusted_catalog",
                "billing_mode": "free_fixed",
                "overage_policy": "hard_stop",
                "no_charge_guaranteed": True,
                "model_id": "reflection/beam-free",
                "billing_expires_at": "2099-01-01T00:00:00+00:00",
            },
        )
        ledger.observe("vercel-free-usd", available=1, health="degraded")
        selection = RouteSelection(
            resource_id="vercel-free-usd",
            provider_id="vercel",
            native_unit="request",
            estimated_cost_minor=0,
            price_currency="USD",
            provider_binding_id="vercel:account",
            model_id="reflection/beam-free",
        )

        assert control.governor._is_exact_current_zero_price("vercel-free-usd", MoneyAmount("USD", 0)) is True
        reservation = control.reserve_selection("free-task", selection)

        assert reservation.budget.estimated_cost.minor_units == 0
        assert reservation.budget.estimated_cost.currency == "USD"
        assert reservation.no_charge_guaranteed is True
        control.mark_dispatching(reservation)
        control.reconcile_response(
            reservation,
            ModelResponse(provider="vercel", model="reflection/beam-free", usage={"cost_minor": 0}),
        )
        assert ledger.reservation_row(reservation.budget.reservation_id)["status"] == "reconciled"
        assert ledger.budget_config()["hard_cap_minor"] == 0
    finally:
        ledger.close()


def test_unknown_quota_admission_is_domain_scoped_and_expires(tmp_path):
    ledger = ResourceLedger(tmp_path / "unknown-quota-admission.sqlite3")
    try:
        first = ledger.claim_unknown_quota_admission("cloud-free", now_epoch=100.0)
        second = ledger.claim_unknown_quota_admission("cloud-free", now_epoch=100.1)
        other_domain = ledger.claim_unknown_quota_admission("other-cloud", now_epoch=100.1)

        assert first.admitted is True
        assert second.admitted is False
        assert second.retry_at_epoch == 160.0
        assert other_domain.admitted is True
        assert ledger.due_unknown_quota_domains(now_epoch=100.1) == ()
        assert ledger.due_unknown_quota_domains(now_epoch=161.0) == ("cloud-free", "other-cloud")
        after_window = ledger.claim_unknown_quota_admission("cloud-free", now_epoch=161.0)
        assert after_window.admitted is True
        assert unknown_quota_wake_reason("cloud-free") == "quota_unknown:cloud-free"
    finally:
        ledger.close()


def test_recurring_allowance_without_no_charge_authority_cannot_settle_missing_cost_as_zero(tmp_path):
    ledger, control = _control(tmp_path)
    try:
        ledger.register_resource(
            "allowance",
            provider_id="cloud",
            provider_binding_id="cloud:allowance",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=0,
            price_currency="JPY",
            quota_domain="cloud-project",
            metadata={
                "billing_authority": "trusted_catalog",
                "billing_mode": "recurring_allowance",
                "overage_policy": "unknown",
                "no_charge_guaranteed": False,
                "model_id": "cloud-model",
            },
        )
        ledger.observe("allowance", available=1, health="degraded")
        request = ModelRequest(
            task_id=str(uuid4()),
            messages=[{"role": "user", "content": "admit only under explicit unknown policy"}],
            metadata={"allow_unknown_quota": True},
        )
        with pytest.raises(DispatchDenied, match="no eligible resource"):
            control.reserve_for_provider(request.task_id, "cloud", request)
    finally:
        ledger.close()


def test_deepseek_peak_pricing_guard_blocks_before_budget_reservation(tmp_path):
    ledger = ResourceLedger(tmp_path / "deepseek-peak.sqlite3")
    try:
        ledger.register_resource(
            "deepseek-account",
            provider_id="deepseek",
            provider_binding_id="deepseek:account",
            native_unit="request",
            capacity=1,
            capabilities=["text"],
            cost_minor=1,
            price_currency="USD",
            metadata={
                "billing_authority": "trusted_catalog",
                "billing_mode": "recurring_allowance",
                "overage_policy": "hard_stop",
                "no_charge_guaranteed": False,
                "model_id": "deepseek-chat",
                "billing_expires_at": "2026-11-09T00:00:00+00:00",
            },
        )
        ledger.observe("deepseek-account", available=1, health="healthy")
        BudgetAuthority.configure(ledger, BudgetPolicy(hard_cap_minor=100, recovery_reserve_minor=0))
        evidence = DeepSeekPricingCalendar(
                source_url="https://api-docs.deepseek.com/quick_start/pricing/",
                observed_at=datetime(2026, 11, 2, tzinfo=timezone.utc),
                expires_at=datetime(2026, 11, 9, tzinfo=timezone.utc),
        )
        guard = DeepSeekPricingGuard(
            _attach(evidence, "pricing-terms", evidence._evidence_key()),
            now=lambda: datetime(2026, 11, 2, 1, 30, tzinfo=timezone.utc),
        )
        control = ResourceControlPlane(ResourceRouter(ledger), BudgetGovernor(ledger), deepseek_pricing_guard=guard)
        request = ModelRequest(
            task_id=str(uuid4()),
            messages=[{"role": "user", "content": "bounded direct DeepSeek request"}],
            metadata={"deepseek_request_window_seconds": 30},
        )

        selection = RouteSelection(
            resource_id="deepseek-account",
            provider_id="deepseek",
            native_unit="request",
            estimated_cost_minor=1,
            price_currency="USD",
            provider_binding_id="deepseek:account",
            model_id="deepseek-chat",
        )
        with pytest.raises(DispatchDenied, match="peak_pricing") as denied:
            control.ensure_selection_allowed(request, selection)

        assert denied.value.category == "deepseek_peak_pricing_blocked"
        assert ledger.reservation_totals()["active_reservations"] == 0
    finally:
        ledger.close()


def test_provisional_shared_policy_is_host_selected_and_preserves_free_fixed(tmp_path):
    ledger, _ = _control(tmp_path)
    try:
        clock = [datetime(2026, 11, 2, 0, 44, 59, tzinfo=timezone.utc)]
        terms = ("Peak hours are 01:00 - 04:00 and 06:00 - 10:00 UTC, "
                 "Monday through Friday, excluding Chinese public holidays. "
                 "All other hours are off-peak, including weekends and Chinese public holidays in full.")
        def fetch(url):
            page = OfficialPage(url, terms, clock[0], "a"*64)
            return _attach(page, "official-page", page._evidence_key())
        policy = DeepSeekTimePolicy(now=lambda: clock[0],
            pricing=PricingEvidenceCache(now=lambda: clock[0], fetch=fetch),
            holidays=HolidayCalendar(now=lambda: clock[0]))
        control = ResourceControlPlane(ResourceRouter(ledger), BudgetGovernor(ledger),
                                       deepseek_start_policy=policy)
        for rid, mode in (("direct", "metered"), ("free", "free_fixed")):
            ledger.register_resource(rid, provider_id="deepseek", native_unit="request",
                                     capacity=1, capabilities=["text"], cost_minor=0,
                                     metadata={"billing_mode": mode})
        request = ModelRequest(task_id=str(uuid4()), messages=[{"role":"user","content":"test"}])
        def selection(rid):
            return RouteSelection(resource_id=rid, provider_id="deepseek",
                                  native_unit="request", estimated_cost_minor=0, price_currency="JPY")
        # No fabricated request-duration bound.
        control.ensure_selection_allowed(request, selection("direct"))
        clock[0] += timedelta(seconds=1)
        with pytest.raises(DispatchDenied) as denied:
            control.ensure_selection_allowed(request, selection("direct"))
        assert denied.value.category == "deepseek_peak_pricing_blocked"
        assert denied.value.wake_at == datetime(2026, 11, 2, 4, tzinfo=timezone.utc).timestamp()
        control.ensure_selection_allowed(request, selection("free"))
        assert ledger.reservation_totals()["active_reservations"] == 0
    finally:
        ledger.close()
