#!/usr/bin/env python3
"""Entry: One Line: The Worst Advice You Ever Actually Followed.

Writes a single short line to /output/entry.txt for the house judge.
The answer is a module constant so the deliverable reads cleanly.
"""
import os

ADVICE = "I followed 'just reinstall it' for three days and now the printer is my manager."

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the trimmed answer as one clean sentence.

    A single helper keeps the writing step obvious to the reviewer.
    """
    return ADVICE.strip()


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
