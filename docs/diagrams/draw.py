"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "IdentityGuard permission lab: one grant review",
        "subtitle": "Morgan proposes SYN-GRANT-001 (directory.read for SYN-APP-BILLING). "
        "Quinn approves. Assistant turns are fixtures the Anthropic SDK parses.",
        "rows": [
            {
                "label": None,
                "chain": True,
                "boxes": [
                    ("eng", "Engineer session", "Morgan · tenant-a", "white"),
                    ("agent", "Agent loop", "anthropic messages.create\nfixture HTTP transport",
                     "orange"),
                    ("hook", "PreToolUse hook", "denies read_secret and\nself-approved writes",
                     "red"),
                    ("perm", "Permission order", "deny · ask · mode · allow\n· canUseTool",
                     "yellow"),
                ],
            },
            {
                "groups": [
                    {
                        "label": "Scoped sub-agent",
                        "color": "purple",
                        "frac": 1,
                        "cols": 1,
                        "boxes": [
                            ("child", "Child session", "mode dontAsk · cannot widen\n"
                             "lookup_grant · read_policy only", "purple"),
                        ],
                    },
                    {
                        "label": "Authenticated MCP server (bearer → scopes)",
                        "color": "blue",
                        "frac": 2,
                        "cols": 3,
                        "boxes": [
                            ("t1", "lookup_grant", None, "blue"),
                            ("t2", "read_policy", None, "blue"),
                            ("t3", "request_approval", None, "blue"),
                            ("t4", "decide_approval", "approver only", "blue"),
                            ("t5", "record_decision", "after approval", "blue"),
                            ("t6", "read_secret", "denied for every token", "red"),
                        ],
                    },
                ]
            },
            {
                "groups": [
                    {
                        "label": "Evidence",
                        "color": "gray",
                        "frac": 1,
                        "cols": 1,
                        "boxes": [
                            ("ev", "Evaluations + workshop", "benchmarks/run_eval.py\n"
                             "60-minute workshop in CI", "white"),
                        ],
                    },
                    {
                        "label": "Approval gate (local store)",
                        "color": "green",
                        "frac": 2,
                        "cols": 2,
                        "boxes": [
                            ("ap", "Quinn decides", "requester cannot approve\nexpired or "
                             "decided → stop", "green"),
                            ("rec", "Grant recorded", "completion_claimed true only\nwhen the "
                             "store has it", "green"),
                        ],
                    },
                ]
            },
        ],
        "edges": [
            ("perm", "t3", "allowed calls"),
            ("agent", "child", "delegate", {"dash": True}),
            ("t4", "ap", "approver"),
            ("ap", "rec", "approve"),
        ],
        "notes": ["live_directory stays false: no directory is changed."],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
