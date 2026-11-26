"""The Painfully Honest Out-of-Office.

Writes one fixed out-of-office auto-reply to entry.txt in the output
directory. The line is a single sentence of 176 characters, well under
the 200-character gate, and it is written exactly the same on every
run: no clock, no randomness, no network, no model calls, standard
library only.

The line: it thanks the sender, admits the truth a real employee would
only say privately (the 300 unread messages were already being
avoided), and still promises a reply, in professional language a
manager would let stand. The turn of phrase is the ending: replies
come "in the order I can face them", which is honest about dread
without being rude about the sender.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys


LINE = (
    "Thank you for your email \u2014 I\u2019m out of the office until "
    "Monday, and honestly, your message joins 300 unread ones I was "
    "already avoiding; I\u2019ll reply in the order I can face them."
)

MAX_CHARS = 200


def check_line(line):
    """Refuse anything that would fail the gate, before writing."""
    if not line or not line.strip():
        raise ValueError("out-of-office line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "out-of-office line is %d chars, over %d" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("out-of-office line must be a single line")
    return line


def output_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv):
    line = check_line(LINE)
    if len(argv) > 1:
        target = argv[1]
    else:
        target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the out-of-office line, nothing more.
        handle.write(line)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
