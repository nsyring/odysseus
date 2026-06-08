"""trim_for_context must preserve the (first) system message — which carries the
agent's instructions / tool sections — by dropping OLD conversation first, and
only truncate the system message as a last resort.

Before this fix the trimmer truncated the first system message to 2000 chars
BEFORE dropping old conversation, so a tight context budget that could have been
met by shedding old turns silently stripped the agent's instructions instead.
"""
from src.context_compactor import trim_for_context


def _big_system():
    # >2000 chars; the critical rule sits after char 2000 so a 2000-char
    # truncation would silently drop it.
    return "A" * 5000 + " CRITICAL_TAIL_RULE " + "B" * 4000


def test_drops_old_conversation_before_truncating_system_prompt():
    system = {"role": "system", "content": _big_system()}
    convo = [
        {"role": "user" if i % 2 == 0 else "assistant", "content": f"old turn {i} " + "x" * 110}
        for i in range(29)
    ]
    current = {"role": "user", "content": "current question " + "y" * 100}
    messages = [system] + convo + [current]

    # Budget fits full system + recent turns, but not system + all 30 turns.
    result = trim_for_context(messages, context_length=4000, reserve_tokens=512)

    sys_out = next(m for m in result if m.get("role") == "system")
    assert "CRITICAL_TAIL_RULE" in sys_out["content"]
    assert "[System prompt truncated" not in sys_out["content"]
    assert any("current question" in (m.get("content") or "") for m in result)
