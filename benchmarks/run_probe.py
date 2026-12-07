import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from enablement.claude_probe import probe
from enablement.skills import catalog


def main() -> None:
    body = {"probe": probe(), "skills": catalog()}
    out = ROOT / "benchmarks" / "results" / "claude_probe.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(body, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"binary": body["probe"].get("claude_code_binary"), "session": body["probe"].get("claude_code_session")}))


if __name__ == "__main__":
    main()
