#!/usr/bin/env python3
"""Emit the Cron Job Confessions excuse for the make.fun harness.

The joke grows straight out of the scheduling blunder: one asterisk
landed in the minute field instead of the month field. Checked
against the 140-character, one-line gate before writing.
"""

import os
import sys

TEXT = (
    "I put the asterisk in the minute field, not the month field—so your "
    "monthly report is now a live stream: 43,200 episodes this month."
)
LIMIT = 140


def validate(text):
    """Return every way the excuse could fail the gate."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("entry must be exactly one line")
    if "  " in text:
        problems.append("double space inside the line")
    if "minute" not in text or "month" not in text:
        problems.append("excuse must name the minute/month mix-up")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
