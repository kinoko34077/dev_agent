from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

from kinotch_time_policy.evidence import _attach

from src.dev_agent.resources.deepseek_pricing import (
    DeepSeekPricingCalendar,
    DeepSeekPricingGuard,
)


def _calendar(*, observed_at: str = "2026-11-02T00:00:00+00:00", expires_at: str = "2026-11-09T00:00:00+00:00") -> DeepSeekPricingCalendar:
    evidence = DeepSeekPricingCalendar(
        source_url="https://api-docs.deepseek.com/quick_start/pricing/",
        observed_at=datetime.fromisoformat(observed_at),
        expires_at=datetime.fromisoformat(expires_at),
    )
    return _attach(evidence, "pricing-terms", evidence._evidence_key())


def test_off_peak_interval_is_allowed_only_with_current_verified_calendar():
    guard = DeepSeekPricingGuard(_calendar(), now=lambda: datetime(2026, 11, 2, 0, 30, tzinfo=timezone.utc))

    decision = guard.evaluate(started_at=datetime(2026, 11, 2, 0, 30, tzinfo=timezone.utc), duration_seconds=30)

    assert decision.allowed is True
    assert decision.reason_code == "off_peak"


@pytest.mark.parametrize(
    ("started_at", "duration_seconds"),
    [
        (datetime(2026, 11, 2, 1, 0, tzinfo=timezone.utc), 1),
        (datetime(2026, 11, 2, 3, 59, 59, tzinfo=timezone.utc), 2),
        (datetime(2026, 11, 2, 9, 59, 59, tzinfo=timezone.utc), 2),
    ],
)
def test_peak_overlap_is_blocked_for_the_entire_possible_request_window(started_at: datetime, duration_seconds: int):
    guard = DeepSeekPricingGuard(_calendar(), now=lambda: started_at)

    decision = guard.evaluate(started_at=started_at, duration_seconds=duration_seconds)

    assert decision.allowed is False
    assert decision.reason_code == "deepseek_peak_pricing_blocked"
    assert decision.next_safe_at is not None


def test_exact_peak_end_and_weekend_are_not_peak():
    guard = DeepSeekPricingGuard(_calendar(), now=lambda: datetime(2026, 11, 2, 4, tzinfo=timezone.utc))

    end_boundary = guard.evaluate(
        started_at=datetime(2026, 11, 2, 4, 0, tzinfo=timezone.utc),
        duration_seconds=1,
    )
    weekend_at = datetime(2026, 11, 7, 2, 0, tzinfo=timezone.utc)
    weekend = DeepSeekPricingGuard(_calendar(), now=lambda: weekend_at).evaluate(
        started_at=weekend_at,
        duration_seconds=1,
    )

    assert end_boundary.allowed is True
    assert weekend.allowed is True


def test_stale_calendar_and_missing_window_fail_closed():
    stale = DeepSeekPricingGuard(
        _calendar(
            observed_at="2026-10-01T00:00:00+00:00",
            expires_at="2026-11-01T00:00:00+00:00",
        ),
        now=lambda: datetime(2026, 11, 2, 0, tzinfo=timezone.utc),
    )

    stale_decision = stale.evaluate(
        started_at=datetime(2026, 11, 2, 0, tzinfo=timezone.utc),
        duration_seconds=1,
    )
    missing_window = DeepSeekPricingGuard(_calendar(), now=lambda: datetime(2026, 11, 2, 0, tzinfo=timezone.utc)).evaluate(
        started_at=datetime(2026, 11, 2, 0, tzinfo=timezone.utc),
        duration_seconds=None,
    )

    assert stale_decision.allowed is False
    assert stale_decision.reason_code == "deepseek_pricing_calendar_stale"
    assert missing_window.allowed is False
    assert missing_window.reason_code == "deepseek_request_window_unknown"


@pytest.mark.parametrize("duration", [0, -1, True, float("nan"), float("inf"), -float("inf"), 10**1000, 301])
def test_invalid_or_overlarge_window_is_typed_denial(duration):
    start = datetime(2026, 11, 2, 1, tzinfo=timezone.utc)
    guard = DeepSeekPricingGuard(_calendar(), now=lambda: start)
    decision = guard.evaluate(duration_seconds=duration)
    assert not decision.allowed
    assert decision.reason_code == "deepseek_request_window_unknown"


@pytest.mark.parametrize("bound", [0, -1, True, float("nan"), float("inf"), 10**1000])
def test_invalid_maximum_rejected(bound):
    with pytest.raises(ValueError, match="finite and positive"):
        DeepSeekPricingGuard(_calendar(), max_request_seconds=bound)


def test_calendar_must_cover_complete_half_open_interval():
    now = datetime(2026, 11, 2, 0, 30, tzinfo=timezone.utc)
    cal = _calendar(expires_at="2026-11-02T00:30:05+00:00")
    guard = DeepSeekPricingGuard(cal, now=lambda: now)
    assert guard.evaluate(duration_seconds=5).allowed
    decision = guard.evaluate(duration_seconds=5.000001)
    assert not decision.allowed
    assert decision.reason_code == "deepseek_pricing_calendar_stale"


@pytest.mark.parametrize("offset", [-120, 120])
def test_explicit_timestamp_cannot_move_window(offset):
    now = datetime(2026, 11, 2, 1, tzinfo=timezone.utc)
    guard = DeepSeekPricingGuard(_calendar(), now=lambda: now)
    decision = guard.evaluate(started_at=now + timedelta(seconds=offset), duration_seconds=10)
    assert not decision.allowed
    assert decision.reason_code == "deepseek_clock_unknown"


def test_positive_sub_microsecond_window_cannot_round_to_zero_at_peak():
    now = datetime(2026, 11, 2, 1, tzinfo=timezone.utc)
    guard = DeepSeekPricingGuard(_calendar(), now=lambda: now)
    assert guard.evaluate(duration_seconds=0.0000001).reason_code == "deepseek_peak_pricing_blocked"


def test_clock_is_sampled_once_and_date_overflow_is_denied():
    calls = []
    now = datetime(2026, 11, 2, 0, 30, tzinfo=timezone.utc)
    def clock():
        calls.append(now)
        return now
    guard = DeepSeekPricingGuard(_calendar(), now=clock)
    assert guard.evaluate(duration_seconds=1).allowed
    assert calls == [now]
    near_max = datetime.max.replace(tzinfo=timezone.utc) - timedelta(seconds=1)
    cal = DeepSeekPricingCalendar(_calendar().source_url, near_max - timedelta(days=1), datetime.max.replace(tzinfo=timezone.utc))
    _attach(cal, "pricing-terms", cal._evidence_key())
    guard = DeepSeekPricingGuard(cal, now=lambda: near_max)
    assert guard.evaluate(duration_seconds=2).reason_code == "deepseek_request_window_unknown"
