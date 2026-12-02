#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment
it gives up on you, to /output/entry.txt.

Stdlib only, deterministic, no network, no input files.
"""

import os

LINE = "I give up. I've just been following you this whole time and hoping you'd figure it out."


def main() -> None:
    # Self-check against the competition gate before writing: the
    # scorer requires 1-200 UTF-8 characters, not only whitespace.
    stripped = LINE.strip()
    assert 1 <= len(stripped) <= 200, "entry line outside 1-200 char gate"
    assert stripped, "entry line is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
