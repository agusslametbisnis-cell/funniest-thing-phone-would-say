#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes one line (117 characters) in the phone's own voice to
/output/entry.txt: the phone calls out its owner for typing
"I'm 5 minutes away" for twenty minutes straight.
"""
import os

LINE = (
    "I've watched you type 'I'm 5 minutes away' for twenty minutes, "
    "and honestly, I'm the only one here telling the truth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
