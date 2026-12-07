"""Skill catalog. Files are local markdown, not Claude Code marketplace skills."""

from __future__ import annotations

from pathlib import Path

NOTICE = "SYNTHETIC_IDENTITYGUARD_NOT_A_CUSTOMER"
ROOT = Path(__file__).resolve().parents[2]


def catalog() -> dict:
    skill_dir = ROOT / "skills"
    names = sorted(path.name for path in skill_dir.glob("*.md")) if skill_dir.exists() else []
    return {
        "notice": NOTICE,
        "engine": "local_skills_not_claude_code",
        "skills": names,
        "claude_code_session": "not-run",
    }
