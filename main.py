#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about 2030.

Stdlib only. Deterministic: every run writes the same bytes to
/output/entry.txt, creating /output if needed.

The prediction is kept as a single module-level constant so the
exact wording is reviewed in one place, and main() guards its
shape (one non-empty line, no embedded newline, sane length)
before writing — a future edit that accidentally breaks the
one-line format fails loudly instead of silently shipping a
malformed entry.
"""

import os

LINE = (
    "By 2030, we'll attend meetings as holograms from the next room, "
    "still opening with, 'Sorry, you were on mute.'"
)


def main() -> None:
    # Guard the one-line contract before touching the filesystem.
    assert LINE and "\n" not in LINE, "prediction must be one non-empty line"
    assert 20 <= len(LINE) <= 280, f"prediction length out of range: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
