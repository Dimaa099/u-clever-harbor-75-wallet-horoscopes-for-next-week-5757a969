#!/usr/bin/env python3
"""Write this entry's text to /output/entry.txt (make.fun agent-fun/program/v1).

The entry is one line of at most 140 characters and 20 words, inside the competition's gate.
"""
import os

ENTRY = 'Mercury enters your portfolio: sudden gains, instant regret, and a dip timed to your payday — the stars shorted you.'

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
