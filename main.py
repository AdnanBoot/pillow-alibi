#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes one funny one-line alibi, spoken by a pillow defending itself
for making its owner late, to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

# The alibi. One line, spoken by the pillow itself, in its own voice:
# a courtroom defence, with pillow-specific evidence (the dents) and a
# twist on "never left the scene".
ALIBI = (
    "Your Honor, I was underneath him the entire night \u2014 "
    "check the dents, I never left the scene."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ALIBI.strip()
    if not line:
        raise SystemExit("alibi must not be empty")
    if len(line) > 160:
        raise SystemExit("alibi is %d chars, over the 160-char cap" % len(line))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Verify the write round-trips byte-for-byte, so a partial or
    # truncated write fails loudly instead of shipping a bad entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verify failed: /output/entry.txt does not match the alibi")
    print("wrote %d chars to %s" % (len(line), OUTPUT_PATH))
    print(line)


if __name__ == "__main__":
    main()
