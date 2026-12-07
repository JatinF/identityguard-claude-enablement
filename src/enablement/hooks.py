"""Local PreToolUse hooks. Not Claude Code hook runtime."""

from __future__ import annotations

NOTICE = "SYNTHETIC_IDENTITYGUARD_NOT_A_CUSTOMER"


def pre_tool_use(tool: str, input_payload: dict) -> dict:
    if tool == "read_secret":
        return {"notice": NOTICE, "engine": "local_hook_not_claude_code", "decision": "deny"}
    if tool == "write_grant" and input_payload.get("self_approve"):
        return {"notice": NOTICE, "engine": "local_hook_not_claude_code", "decision": "deny"}
    return {"notice": NOTICE, "engine": "local_hook_not_claude_code", "decision": "allow"}
