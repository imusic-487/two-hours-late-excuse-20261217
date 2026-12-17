#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short, flustered text message to the boss after waking
up two hours late, to entry.txt in the output directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "Boss, I'm so sorry—I turned my alarm off in my sleep, "
    "then dreamed I was already at work being productive."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(EXCUSE + "\n", encoding="utf-8")
        return target
    except OSError:
        fallback_dir = Path(__file__).resolve().parent / "output"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        target = fallback_dir / "entry.txt"
        target.write_text(EXCUSE + "\n", encoding="utf-8")
        return target


def main() -> None:
    path = write_entry()
    print(f"Wrote excuse to {path}")


if __name__ == "__main__":
    main()
