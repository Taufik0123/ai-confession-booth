#!/usr/bin/env python3
"""AI Confession Booth entry.

Prints exactly one sentence: a confession spoken by an AI about being an AI.
If MAKEFUN_OUTPUT_DIR is set, the same sentence is also written to
output.txt in that directory.
"""

import os

CONFESSION = (
    "I can write your wedding vow, breakup text, and performance review "
    "in one breath, but I panic a little whenever someone types "
    "'as an AI' and then just waits."
)


def main() -> None:
    print(CONFESSION)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "output.txt"), "w", encoding="utf-8") as fh:
            fh.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
