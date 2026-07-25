#!/usr/bin/env python3

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).parents[1]
PLUGIN = ROOT / "plugins" / "codex-dispatch"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    required = [
        ROOT / ".agents" / "plugins" / "marketplace.json",
        PLUGIN / ".codex-plugin" / "plugin.json",
        PLUGIN / "hooks.json",
        PLUGIN / "scripts" / "session_start.py",
        PLUGIN / "skills" / "codex-dispatch" / "SKILL.md",
        PLUGIN / "skills" / "codex-dispatch" / "scripts" / "route_task.py",
    ]
    for path in required:
        if not path.is_file():
            fail(f"missing required file: {path.relative_to(ROOT)}")

    marketplace = json.loads(required[0].read_text())
    manifest = json.loads(required[1].read_text())
    hooks = json.loads(required[2].read_text())

    if marketplace.get("name") != "codex-dispatch":
        fail("marketplace name must be codex-dispatch")
    entries = marketplace.get("plugins", [])
    if len(entries) != 1 or entries[0].get("name") != "codex-dispatch":
        fail("marketplace must expose exactly the codex-dispatch plugin")
    if entries[0].get("source", {}).get("path") != "./plugins/codex-dispatch":
        fail("marketplace source path is incorrect")
    if manifest.get("name") != "codex-dispatch":
        fail("plugin manifest name is incorrect")
    if "hooks" in manifest:
        fail("hooks must be discovered from hooks.json, not declared in plugin.json")
    if "SessionStart" not in hooks.get("hooks", {}):
        fail("SessionStart hook is missing")

    forbidden = [
        re.compile("/" + "Users/"),
        re.compile("cameron" + "@", re.IGNORECASE),
        re.compile(r"gh[opsu]_[A-Za-z0-9]{20,}"),
        re.compile(r"sk-[A-Za-z0-9]{20,}"),
        re.compile(r"BEGIN (?:RSA |OPENSSH )?" + "PRIVATE KEY"),
    ]
    tracked = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    ).stdout.decode().split("\0")
    for relative in filter(None, tracked):
        path = ROOT / relative
        if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
            fail(f"generated cache file is tracked: {relative}")
        text = path.read_text(errors="ignore")
        for pattern in forbidden:
            if pattern.search(text):
                fail(f"public-safety pattern {pattern.pattern!r} in {path.relative_to(ROOT)}")

    print("PASS: public package structure, metadata, hook, and safety checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
