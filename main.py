#!/usr/bin/env python3
"""Writes the one-line out-of-office auto-reply to /output/entry.txt."""
import os
import sys

ENTRY = "I'm out of office until Monday; my calendar, however, has accepted three meetings, two deadlines, and what I can only assume is a coup."


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
