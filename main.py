#!/usr/bin/env python3
"""Whiskers' voicemail greeting — a one-line make.fun entry.

The program writes a single file, ``entry.txt``, into the output
directory. That directory comes from the ``MAKEFUN_OUTPUT_DIR``
environment variable and falls back to ``/output`` when the
variable is unset or empty. The file contains exactly one greeting
line and nothing else: no trailing newline, no extra whitespace.

Only the Python standard library is used.
"""

import os
import sys


def build_greeting_line():
    """Assemble the greeting from its three spoken beats."""
    who = "You've reached Whiskers."
    excuse = "Asleep on your keyboard, bowl empty,"
    queue = "your call is 47th in the queue."
    sign_off = "Leave tuna after the beep."
    return " ".join((who, excuse, queue, sign_off))


def resolve_output_dir():
    """Return the directory where entry.txt belongs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "/output"


def write_entry(directory, text):
    """Create ``directory`` if needed and write ``text`` verbatim."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def run(argv=None):
    """Entry point: build the line and write it out."""
    del argv  # no command-line arguments are accepted
    path = write_entry(resolve_output_dir(), build_greeting_line())
    sys.stdout.write("Wrote %s\n" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
