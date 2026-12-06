#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke as plain text to /output/entry.txt.
The joke is a single line, well under the 280-character cap.
"""

import os

JOKE = (
    "I asked the AI to write my autobiography and it finished "
    "in one sentence: 'He peaked at the tutorial.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if not (1 <= len(text) <= 280):
        raise ValueError("joke must be 1-280 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
