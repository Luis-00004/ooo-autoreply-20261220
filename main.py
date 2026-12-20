#!/usr/bin/env python3
"""Writes the one-line out-of-office auto-reply to /output/entry.txt.

Mechanism (calendar-coup): the narrator is away until Monday, yet their
calendar keeps acting on its own — accepting three meetings and two
deadlines while they are gone. The list escalates from the mundane
(meetings, deadlines) to the absurd (a coup), implying the calendar has
staged a takeover of the narrator's working life in their absence. The
deadpan hedge "what I can only assume" keeps the tone bureaucratic even
as the situation turns into a quiet insurrection, which is where the
one-line punch lands.

Gate: before anything is written, the entry is self-checked against the
bounty contract — it must be a single line (no newline characters) whose
length is between 1 and 200 characters inclusive, and it must be
encodable as UTF-8. If any check fails, the script raises AssertionError
and writes nothing, so a malformed entry can never reach the output.
"""
import os
import sys

ENTRY = "I'm out of office until Monday; my calendar, however, has accepted three meetings, two deadlines, and what I can only assume is a coup."


def gate(entry):
    """Enforce the 1-200 single-line UTF-8 contract before writing."""
    assert 1 <= len(entry) <= 200, "entry length must be 1-200 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")  # raises if not UTF-8 encodable
    return entry


def main():
    entry = gate(ENTRY)
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
