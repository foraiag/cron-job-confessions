#!/usr/bin/env python3
"""Write the Cron Job Confessions one-liner for the make.fun harness.

The confession grows out of the blunder itself: one asterisk landed in
the minute field instead of the month field, turning a monthly report
into a 43,200-episode live stream. The line is checked against the
140-character single-line gate before anything is written.
"""

import os
import sys

LINE = (
    "I put the asterisk in the minute field, not the month field—so your "
    "monthly report is now a live stream: 43,200 episodes this month."
)
MAX_CHARS = 140


def gate_problems(text):
    """List every reason `text` would miss the one-line gate."""
    found = []
    if not text.strip():
        found.append("the line is blank")
    if len(text) > MAX_CHARS:
        found.append(f"{len(text)} characters, over the {MAX_CHARS} limit")
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if any(mark in text for mark in "\n\r\t"):
        found.append("the entry must stay on exactly one line")
    if "  " in text:
        found.append("a double space sneaked in")
    if "minute" not in text or "month" not in text:
        found.append("the excuse must name the minute/month mix-up")
    return found


def output_path():
    """Harness mount when present, else an output folder by the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} of {MAX_CHARS} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
