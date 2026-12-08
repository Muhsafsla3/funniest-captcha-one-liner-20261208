"""Funniest CAPTCHA One-Liner -- make.fun entry.

Writes one line, the funniest thing a CAPTCHA challenge could say to a
human proving they are not a robot, to /output/entry.txt.

Standard library only: no network, no environment access, no subprocess.
"""

import os
import sys

ENTRY_LINE = "Please select all traffic lights. Take your time \u2014 I already decided whether you're human, and I'm enjoying watching you try."

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def entry_line():
    """Return the one-liner this entry submits."""
    return ENTRY_LINE


def validate(line):
    """Return True when the line passes the gate: 1-200 chars, not only whitespace."""
    return isinstance(line, str) and 1 <= len(line) <= 200 and line.strip() != ""


def main():
    line = entry_line()
    if not validate(line):
        raise SystemExit("entry line failed validation")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_DIR
    path = os.path.join(out_dir, OUTPUT_FILE)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
