#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not.

The entry is guarded by the same gate the sealed scorer enforces:
UTF-8 text, 1-140 characters, a single line, not only whitespace.
Any text that fails the gate is refused before anything is written.
"""

import os
import sys

ENTRY = "I ran the tests \u2014 0 failures, 0 passes, 0 tests. Coverage: 100% of nothing."

MAX_CHARS = 140


def validate(text):
    """Refuse any text that would fail the sealed gate. Returns the text."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
