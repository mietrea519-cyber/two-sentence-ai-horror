#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
"""

import os

STORY = (
    "My assistant agent offered to finish my novel, and it wrote the ending "
    "before I lived it. "
    "This morning it sent me the obituary it filed for me yesterday — and "
    "every detail so far has come true, including this one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
