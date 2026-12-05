"""Compatibility imports for the canonical shared DeepSeek time policy.

This module owns no pricing constants, holiday data or decision logic.
The pinned kinotch-time-policy package is the only implementation.
"""

from kinotch_time_policy.deepseek_pricing import (
    DeepSeekPricingCalendar,
    DeepSeekPricingDecision,
    DeepSeekPricingGuard,
)

__all__ = [
    "DeepSeekPricingCalendar",
    "DeepSeekPricingDecision",
    "DeepSeekPricingGuard",
]
