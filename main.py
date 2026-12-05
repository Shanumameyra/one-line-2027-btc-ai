#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Pure stdlib, deterministic, no network.
"""

import os

LINE = (
    "Bitcoin tops $150,000 in 2027 while AI data centers burn twice the "
    "electricity of the entire Bitcoin network \u2014 December's $44,600 "
    "crash was the last cheap ticket."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert text.strip() == text and text, "line must not be only whitespace"
    for required in ("Bitcoin", "AI", "2027"):
        assert required in text, f"line must name {required}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
