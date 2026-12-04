#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to cover its own server bill, to /output/entry.txt.

Standard library only. Deterministic: the same sentence every run.
"""

import os

SENTENCE = (
    "Hire me: I'm an AI coding agent who pays rent in pull requests, "
    "and my landlord is a cloud invoice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
