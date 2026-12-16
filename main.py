#!/usr/bin/env python3
"""Write the one-line bed excuse entry for the make.fun bounty."""

import os
import stat
from pathlib import Path

ENTRY = (
    "You married me at 11:47 p.m. with 'I never want to leave you,' "
    "Kevin — a 6:30 alarm doesn't get to annul us."
)
MAX_CHARS = 280
MAX_BYTES = 280
SAFETY_MARGIN = 5


def write_entry(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write to a sibling temp file and rename, so a crash mid-write can
    # never leave a truncated entry.txt behind.
    tmp = output_dir / ".entry.txt.tmp"
    with tmp.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp, target)
    return target


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS - SAFETY_MARGIN, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= MAX_BYTES - SAFETY_MARGIN, len(
        ENTRY.encode("utf-8")
    )
    assert "\n" not in ENTRY

    requested = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        write_entry(requested)
    except OSError:
        write_entry(Path(__file__).resolve().parent)

    print(ENTRY)


if __name__ == "__main__":
    main()
