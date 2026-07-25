#!/usr/bin/env python3

import json
import os
import sys
from pathlib import Path


def main() -> int:
    sys.stdin.read()
    plugin_root = Path(os.environ.get("PLUGIN_ROOT", Path(__file__).parents[1])).resolve()
    skill_path = plugin_root / "skills" / "codex-dispatch" / "SKILL.md"
    context = (
        "<codex-dispatch>\n"
        "Codex Dispatch is enabled. The model selected by the user is always the primary and "
        "critical-path owner; never replace or downgrade it automatically. High-value, risky, "
        "ambiguous, external, architectural, and tightly coupled large work stays with that "
        "primary for reasoning, implementation, integration, and acceptance. Delegate only "
        "bounded support, chores, or routine QA under explicit user instructions and the nearest "
        "applicable routing policy. When no worker policy exists, Luna low is the fallback for "
        "bounded discovery and QA, and Terra low is the fallback for routine implementation. "
        "Worker evidence never replaces primary acceptance. For non-obvious routing or modes, "
        f"read the full skill at {skill_path}.\n"
        "</codex-dispatch>"
    )
    output = {
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": context,
        }
    }
    print(json.dumps(output, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
