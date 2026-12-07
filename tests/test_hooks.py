from enablement.auth import actor_from_token
from enablement.claude_probe import probe
from enablement.hooks import pre_tool_use
from enablement.session import child_session, engineer_session
from enablement.skills import catalog
from enablement.store import Store


def test_hooks_skills_and_child_boundary() -> None:
    assert pre_tool_use("read_secret", {})["decision"] == "deny"
    assert pre_tool_use("propose_grant", {})["decision"] == "allow"
    skills = catalog()
    assert "grant-review.md" in skills["skills"]
    store = Store()
    parent = engineer_session(store, actor_from_token("dev-engineer-a"), "SYN-GRANT-001")
    child = child_session(store, parent, "narrow review")
    assert child.parent_id == parent.session_id
    assert child.can_widen is False
    binary = probe()
    assert binary["claude_code_session"] == "not-run"
    assert binary["claude_agent_sdk"] == "not-run"
