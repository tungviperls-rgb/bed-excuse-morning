#!/usr/bin/env python3
"""Write the one-line bed excuse entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "My memory foam remembers you awake at 2 a.m. rehearsing replies "
    "to Dave's email — I'm not handing you back to its author yet."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
