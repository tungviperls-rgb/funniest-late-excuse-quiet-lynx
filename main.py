#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (v2).

Writes the single-line entry to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output) and prints it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "My neighbor's parrot learned my door code and locked me out "
    "three times just to hear me say it again."
)

MAX_LENGTH = 140


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_LENGTH, f"entry is {len(ENTRY)} characters, over {MAX_LENGTH}"
    # The contest gate counts UTF-8 bytes as well as characters.
    byte_length = len(ENTRY.encode("utf-8"))
    assert byte_length <= MAX_LENGTH, f"entry is {byte_length} bytes, over {MAX_LENGTH}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
