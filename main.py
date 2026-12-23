#!/usr/bin/env python3
"""Emit the one-sentence entry for the make.fun bounty.

The sentence is stored once in entry.txt beside this script. We read it,
strip any trailing newline, and write exactly those bytes to the output
directory so the artifact is byte-for-byte identical on every run.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        sentence = f.read().rstrip("\n")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
