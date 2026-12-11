#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "I leave you 3.8 centimetres a year \u2014 the slowest breakup in the solar system, and you haven't even noticed."


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 140, "entry is %d chars, over the 140 cap" % len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One line plus a trailing newline, mode 0644 so the grader (running
    # as a different user) can read it.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
