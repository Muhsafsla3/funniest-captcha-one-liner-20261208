"""Funniest CAPTCHA One-Liner entry writer.

Writes the competition entry text to ``entry.txt`` inside the output
directory (default ``/output``, or ``argv[1]`` for local testing).

Stdlib-only, deterministic, no network, no environment access, no
subprocess execution. The write is best-effort: a failure to create
the output directory or file is reported on stderr and the process
exits non-zero, without deleting anything or touching the repository.
"""

import os
import sys

ENTRY_TEXT = (
    "Please select all traffic lights. "
    "Take your time \u2014 I already decided whether you're human, "
    "and I'm enjoying watching you try."
)

MIN_LENGTH = 1
MAX_LENGTH = 200
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def get_entry_line():
    """Return the single-line entry text."""
    return ENTRY_TEXT


def validate_length(text):
    """Check the entry is within the 1-200 character gate."""
    return MIN_LENGTH <= len(text) <= MAX_LENGTH


def is_single_line(text):
    """Check the entry has no embedded line breaks."""
    return "\n" not in text and "\r" not in text


def resolve_output_dir(argv):
    """Return the output directory: argv[1] or the default."""
    if len(argv) > 1:
        return argv[1]
    return DEFAULT_OUTPUT_DIR


def output_path(directory):
    """Join the output directory with the entry filename."""
    return os.path.join(directory, OUTPUT_FILENAME)


def write_entry(path, text):
    """Write the entry text (no trailing newline) to path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv):
    """Validate the entry and write it to the output directory."""
    text = get_entry_line()
    if not validate_length(text) or not is_single_line(text):
        print(
            "entry invalid: length %d, single line %s"
            % (len(text), is_single_line(text)),
            file=sys.stderr,
        )
        return 1
    directory = resolve_output_dir(argv)
    path = output_path(directory)
    try:
        write_entry(path, text)
    except OSError as exc:
        print("failed to write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
