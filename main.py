"""The Alarm Clock's Funniest Excuse — entry program (make.fun program/v1).

Writes the one-line excuse to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).

The excuse is a fixed string, 54 characters (gate: 1-100 characters,
one line), written with no trailing newline so the file is exactly the
excuse. No randomness, no clock, no network: the two grading runs write
identical bytes.
"""

import os

EXCUSE = "I swallowed my own bell. Mornings don't deserve music."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
