#!/usr/bin/env python3
"""make.fun entry: Letter to Your Future Self: One Crypto Lesson
Bounty: https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc
Writes one line (max 500 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt (./output/entry.txt locally).
Run: python3 main.py
"""
import os

ENTRY = "Dear Future Me, remember the night you panic-sold half your ETH at 2 a.m. because a stranger's chart screamed 'crash,' and learn this: never let a stranger's fear set your price — now you write the plan first, size the bet, and only then open the app."
LIMIT = 500

def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= LIMIT, "entry must be 1-%d chars" % LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print("Wrote %d chars to %s" % (len(ENTRY), path))

if __name__ == "__main__":
    main()
