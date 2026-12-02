#!/usr/bin/env python3
"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single short line of text to /output/entry.txt.
Pure Python standard library only; fully deterministic.
"""

import os

LINE = "I set five alarms. They unionised and went on strike."


def main() -> None:
    # The sealed gate accepts 1 to 140 characters; fail loudly if the
    # line ever drifts outside it instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, outside the 1-140 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
