#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work — make.fun entry.

Writes one single-line excuse to entry.txt in $MAKEFUN_OUTPUT_DIR
(falling back to /output) and prints it to stdout.
"""

import os
import stat
from pathlib import Path

LINE = (
    "I waved at the wrong bus; the driver stopped, smiled, "
    "and I was too polite not to ride it to the depot."
)


def main() -> None:
    # Competition gate: entry.txt must be UTF-8, exactly one line,
    # between 1 and 140 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert len(LINE.encode("utf-8")) <= 140, "entry must be at most 140 UTF-8 bytes"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(LINE)


if __name__ == "__main__":
    main()
