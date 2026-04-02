#!/usr/bin/env python3
"""Delegate to the shared skill-creator-advanced check_regression_gates script."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def find_shared_script(script_name: str) -> Path | None:
    here = Path(__file__).resolve()
    candidates = [
        here.parents[2] / "skill-creator-advanced" / "scripts" / script_name,
        here.parents[3] / "skills" / "skill-creator-advanced" / "scripts" / script_name,
    ]
    for candidate in candidates:
        if candidate.exists() and candidate != here:
            return candidate
    return None


def main() -> int:
    target = find_shared_script(Path(__file__).name)
    if target is None:
        sys.stderr.write(
            "Shared toolchain not found. Install or keep "
            "`skill-creator-advanced` alongside this skill.\n"
        )
        return 1

    result = subprocess.run([sys.executable, str(target), *sys.argv[1:]], check=False)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
