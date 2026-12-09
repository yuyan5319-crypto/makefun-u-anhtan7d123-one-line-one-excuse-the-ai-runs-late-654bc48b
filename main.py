#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can
offer for being late to work -- to /output/entry.txt.

The line is one scene (the morning commute), packed with a specific
number (214 recalculations), a time (left at 8), an action (drove
through a car wash) and a sensory/emotional close (now living in a
roundabout). It plays on machine logic turned into a reason for
lateness, in an assistant's voice.
"""

import os

ENTRY = "Sorry I'm late \u2014 I left at 8, my GPS recalculated 214 times, took me through a car wash, and now I live in a roundabout."

# One sentence by the [.!?](?:\s|$) count: the em dash and the commas
# carry the beats, the single final period lands the punch.


def main() -> None:
    # The gate requires 1-140 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
