#!/usr/bin/env python3
"""Write the bed's one-line excuse to the make.fun output directory."""

import os
import stat
from pathlib import Path

ENTRY = (
    "I'm holding your left leg hostage, Alex, and the duvet is my "
    "accomplice — the 6:30 alarm pays 20 minutes or nobody walks."
)


def output_path() -> Path:
    """Return the entry file path inside MAKEFUN_OUTPUT_DIR."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    # Guard the competition gate: one line, at most 280 characters/bytes.
    if "\n" in ENTRY or len(ENTRY) > 280 or len(ENTRY.encode("utf-8")) > 280:
        raise ValueError("entry must be a single line of at most 280 bytes")
    path = output_path()
    path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
