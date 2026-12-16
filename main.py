#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about 2030.

Stdlib only. Deterministic: every run writes the same bytes to
/output/entry.txt, creating /output if needed.
"""

import os

LINE = (
    "By 2030, we'll attend meetings as holograms from the next room, "
    "still opening with, 'Sorry, you were on mute.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
