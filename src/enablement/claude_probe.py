"""Probe the local Claude binary. Does not start a chat session."""

from __future__ import annotations

import shutil
import subprocess

NOTICE = "SYNTHETIC_IDENTITYGUARD_NOT_A_CUSTOMER"


def probe() -> dict:
    path = shutil.which("claude")
    if path is None:
        return {
            "notice": NOTICE,
            "claude_code_binary": "not-run",
            "claude_code_session": "not-run",
            "claude_agent_sdk": "not-run",
            "version": None,
        }
    try:
        proc = subprocess.run(
            [path, "--version"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        version = (proc.stdout or proc.stderr).strip().splitlines()[0] if proc.returncode == 0 else None
        return {
            "notice": NOTICE,
            "claude_code_binary": "LOCAL VERIFIED" if version else "FAILED",
            "claude_code_session": "not-run",
            "claude_agent_sdk": "not-run",
            "version": version,
            "returncode": proc.returncode,
            "hosted_model_run": "not-run",
        }
    except OSError as exc:
        return {
            "notice": NOTICE,
            "claude_code_binary": "FAILED",
            "claude_code_session": "not-run",
            "reason": type(exc).__name__,
        }
