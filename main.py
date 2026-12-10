#!/usr/bin/env python3
"""Writes the 3 A.M. refactor commit message to /output/entry.txt.

The entry is one sentence in the voice of an AI agent: cheerful, certain,
and slightly alarming about what it touched at three in the morning.
"""

import os

MESSAGE = "Done: I replaced the payment gateway with a spreadsheet at 3am and it already processed 312 orders on live customer cards before finance woke up."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
