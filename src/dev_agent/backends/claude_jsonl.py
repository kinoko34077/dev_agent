"""Normalize one captured, tool-free Claude CLI analysis.

This is an observation parser, not a runner, subscription qualification,
admission decision, or authority to dispatch. Unknown or unsupported streams
are rejected; callers must not automatically retry an uncertain effect.
No raw events, account metadata, or model text enter normalized event logs.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
import math
import re
from uuid import UUID


class ClaudeReadOnlyParseError(ValueError):
    """The captured stream cannot establish a clean analysis observation."""


@dataclass(frozen=True)
class ClaudeReadOnlyObservation:
    external_session_id: str
    model: str
    answer: str = field(repr=False)
    event_count: int

    @property
    def answer_sha256(self) -> str:
        return hashlib.sha256(self.answer.encode("utf-8")).hexdigest()

    @property
    def answer_size_bytes(self) -> int:
        return len(self.answer.encode("utf-8"))


def _require(condition: bool, reason: str) -> None:
    if not condition:
        raise ClaudeReadOnlyParseError(reason)


def _unique(pairs):
    value = {}
    for key, item in pairs:
        _require(key not in value, "duplicate JSON key")
        value[key] = item
    return value


def _finite(value):
    number = float(value)
    _require(math.isfinite(number), "nonfinite JSON number")
    return number


def _constant(_value):
    raise ClaudeReadOnlyParseError("nonfinite JSON number")


def _session(value):
    try:
        _require(type(value) is str and str(UUID(value)) == value,
                 "invalid external session identity")
    except (ValueError, AttributeError) as exc:
        raise ClaudeReadOnlyParseError("invalid external session identity") from exc
    return value


def parse_claude_readonly_jsonl(
    raw: bytes, *, returncode: int | None, transport_complete: bool,
    expected_session_id: str | None = None,
) -> ClaudeReadOnlyObservation:
    """Parse a complete host-captured stream from the observed read-only route.

    Structural checks deliberately support only the bounded one-turn stream
    seen in Claude Code 2.1.334. An unrecognized shape is not a clean result.
    These checks cannot establish the launch policy or actual billing.
    """
    _require(transport_complete is True and type(returncode) is int and returncode == 0,
             "transport completion unverified")
    _require(type(raw) is bytes and 0 < len(raw) <= 262144, "stream size invalid")
    try:
        lines = [line for line in raw.decode("utf-8").split("\n") if line.strip()]
        _require(0 < len(lines) <= 1024, "record count invalid")
        events = [json.loads(line, object_pairs_hook=_unique, parse_float=_finite,
                             parse_constant=_constant) for line in lines]
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise ClaudeReadOnlyParseError("invalid JSON stream") from exc
    _require(all(type(e) is dict for e in events), "record must be an object")
    _require(all(type(e.get("type")) is str and e["type"] in
                 {"system", "assistant", "rate_limit_event", "result"} for e in events),
             "unsupported record type")
    init = [e for e in events if e["type"] == "system"]
    results = [e for e in events if e["type"] == "result"]
    _require(len(init) == 1 and init[0] is events[0] and init[0].get("subtype") == "init",
             "initialization unverified")
    _require(len(results) == 1 and results[0] is events[-1], "result boundary unverified")
    start, result = init[0], results[0]
    sid = _session(start.get("session_id"))
    _require(_session(result.get("session_id")) == sid, "session conflict")
    if expected_session_id is not None:
        _require(_session(expected_session_id) == sid, "session conflict")
    _require(all(_session(e["session_id"]) == sid for e in events if "session_id" in e),
             "session conflict")
    model = start.get("model")
    _require(type(model) is str and re.fullmatch(r"claude-sonnet-[A-Za-z0-9.-]{1,100}", model)
             is not None, "model unverified")
    _require(start.get("apiKeySource") == "none" and start.get("tools") == []
             and start.get("mcp_servers") == [], "tool or API source unverified")
    assistants = [e for e in events if e["type"] == "assistant"]
    _require(bool(assistants), "assistant record absent")
    for event in assistants:
        message = event.get("message")
        _require(type(message) is dict, "assistant record invalid")
        content = message.get("content")
        _require(type(content) is list and bool(content), "assistant content invalid")
        _require(all(type(block) is dict and block.get("type") in
                     ("text", "thinking", "redacted_thinking") for block in content),
                 "unsupported assistant content")
    rates = [e.get("rate_limit_info") for e in events if e["type"] == "rate_limit_event"]
    _require(bool(rates) and all(type(rate) is dict
             and rate.get("isUsingOverage") is False
             and rate.get("overageStatus") == "rejected" for rate in rates),
             "overage observation unverified")
    _require(result.get("subtype") == "success" and result.get("is_error") is False
             and type(result.get("num_turns")) is int and result["num_turns"] == 1,
             "single successful result unverified")
    answer = result.get("result")
    _require(type(answer) is str and 0 < len(answer) <= 12000 and bool(answer.strip()),
             "answer size invalid")
    try:
        _require(len(answer.encode("utf-8")) <= 48000, "answer size invalid")
    except UnicodeError as exc:
        raise ClaudeReadOnlyParseError("invalid answer encoding") from exc
    return ClaudeReadOnlyObservation(sid, model, answer, len(events))
