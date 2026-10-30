#!/usr/bin/env python3
"""Run all local Python/Node test suites without installing dependencies."""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMANDS = [
    [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
    [sys.executable, "-m", "unittest", "discover", "-s", "projects/04-task-management-api", "-v"],
    [sys.executable, "-m", "unittest", "discover", "-s", "projects/05-inventory-system", "-v"],
]


def main() -> int:
    node = shutil.which("node")
    if node is None:
        print("Node.js is required to verify the Business Dashboard suite.", file=sys.stderr)
        return 2
    commands = [
        *COMMANDS,
        [node, "projects/02-business-dashboard/dashboard.test.js"],
        [node, "--check", "portfolio/frontend/app.js"],
        [node, "--check", "portfolio/frontend/projects/project-language.js"],
        [node, "--check", "projects/02-business-dashboard/dashboard.js"],
    ]
    for command in commands:
        print("\n$ " + " ".join(command), flush=True)
        result = subprocess.run(command, cwd=ROOT, check=False)
        if result.returncode:
            print(f"FAILED with exit code {result.returncode}", file=sys.stderr)
            return result.returncode
    print("\nAll test suites passed.")
    return 0


if __name__ == "__main__": raise SystemExit(main())
