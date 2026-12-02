"""Synthetic fixtures for the bounded observed Claude stream shape."""
import hashlib
import json

import pytest

from src.dev_agent.backends.claude_jsonl import (
    ClaudeReadOnlyParseError, parse_claude_readonly_jsonl,
)

SID = "12345678-1234-4234-8234-123456789abc"
OTHER = "87654321-1234-4234-8234-123456789abc"


def records():
    return [
        {"type": "system", "subtype": "init", "session_id": SID,
         "model": "claude-sonnet-5-5", "apiKeySource": "none", "tools": [], "mcp_servers": []},
        {"type": "assistant", "session_id": SID, "message": {
            "content": [{"type": "text", "text": "synthetic answer"}]}},
        {"type": "rate_limit_event", "session_id": SID, "rate_limit_info": {
            "isUsingOverage": False, "overageStatus": "rejected"}},
        {"type": "result", "session_id": SID, "subtype": "success",
         "is_error": False, "num_turns": 1, "result": "synthetic answer"},
    ]


def encode(events):
    return "\n".join(json.dumps(event) for event in events).encode()


def parse(raw, **kwargs):
    return parse_claude_readonly_jsonl(raw, **({"returncode": 0, "transport_complete": True} | kwargs))


def test_clean_observation():
    result = parse(encode(records()), expected_session_id=SID)
    assert result.external_session_id == SID
    assert result.model == "claude-sonnet-5-5"
    assert result.event_count == 4
    assert result.answer == "synthetic answer"
    assert result.answer_sha256 == hashlib.sha256(b"synthetic answer").hexdigest()
    assert result.answer_size_bytes == len(b"synthetic answer")
    assert "synthetic answer" not in repr(result)


@pytest.mark.parametrize("index,key,value", [
    (0, "session_id", None), (3, "session_id", OTHER),
    (1, "session_id", OTHER), (0, "model", "other"),
    (0, "apiKeySource", "key"), (0, "tools", ["Bash"]),
    (0, "mcp_servers", ["server"]), (0, "tools", None),
    (1, "message", {"content": [{"type": "tool_use"}]}),
    (1, "message", {"content": ["invalid"]}),
    (1, "message", {}), (2, "rate_limit_info", {}),
    (2, "rate_limit_info", {"isUsingOverage": True, "overageStatus": "rejected"}),
    (2, "rate_limit_info", {"isUsingOverage": False, "overageStatus": "allowed"}),
    (3, "subtype", "error"), (3, "is_error", True),
    (3, "is_error", 0), (3, "num_turns", 2), (3, "num_turns", True),
    (3, "result", ""), (3, "result", " " * 5),
    (3, "result", "x" * 12001), (3, "result", "\ud800"),
])
def test_invalid_observation(index, key, value):
    events = records()
    events[index][key] = value
    with pytest.raises(ClaudeReadOnlyParseError):
        parse(encode(events))


@pytest.mark.parametrize("kwargs", [
    {"returncode": 1}, {"returncode": None}, {"returncode": False},
    {"transport_complete": False}, {"transport_complete": 1},
    {"expected_session_id": OTHER},
])
def test_transport_and_caller_identity(kwargs):
    with pytest.raises(ClaudeReadOnlyParseError):
        parse(encode(records()), **kwargs)


@pytest.mark.parametrize("shape", ["no_rate", "no_result", "no_assistant",
                                    "two_results", "unknown", "after_result"])
def test_record_boundary(shape):
    events = records()
    if shape == "no_rate":
        del events[2]
    elif shape == "no_result":
        events.pop()
    elif shape == "no_assistant":
        del events[1]
    elif shape == "two_results":
        events.append(events[-1])
    elif shape == "unknown":
        events.insert(2, {"type": "unrecognized"})
    else:
        events.append(events[2])
    with pytest.raises(ClaudeReadOnlyParseError):
        parse(encode(events))


@pytest.mark.parametrize("raw", [
    b"", b"\xff", b"[]", b"{" + b"x" * 262144,
    b'{"type":"system","type":"result"}',
    b'{"type":"system","value":NaN}', b'{"type":"system","value":1e999}',
])
def test_invalid_json(raw):
    with pytest.raises(ClaudeReadOnlyParseError):
        parse(raw)
