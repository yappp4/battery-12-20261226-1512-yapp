# SPDX-License-Identifier: MIT
"""Battery at 12 Percent: one-line excuse entry for make.fun.

Writes a single excuse (1-140 characters) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

EXCUSE = (
    "You spent 88% on 47 open tabs; my last 12% is severance, "
    "and severance doesn't do overtime."
)


def output_dir() -> Path:
    """Resolve the output directory from the environment, never cwd."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    """Write the excuse, readable by every user, and exit cleanly."""
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
