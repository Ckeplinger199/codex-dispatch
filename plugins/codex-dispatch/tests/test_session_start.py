import json
import os
import subprocess
import sys
import unittest
from pathlib import Path


PLUGIN_ROOT = Path(__file__).parents[1]
SCRIPT = PLUGIN_ROOT / "scripts" / "session_start.py"


class SessionStartTests(unittest.TestCase):
    def test_hook_emits_valid_context_and_resolved_skill_path(self):
        environment = os.environ.copy()
        environment["PLUGIN_ROOT"] = str(PLUGIN_ROOT)
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input="{}",
            text=True,
            capture_output=True,
            check=True,
            env=environment,
            timeout=5,
        )
        payload = json.loads(result.stdout)
        output = payload["hookSpecificOutput"]
        self.assertEqual(output["hookEventName"], "SessionStart")
        context = output["additionalContext"]
        self.assertIn("<codex-dispatch>", context)
        self.assertIn("selected by the user", context)
        self.assertIn(str(PLUGIN_ROOT / "skills" / "codex-dispatch" / "SKILL.md"), context)


if __name__ == "__main__":
    unittest.main()
