#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office line to ``entry.txt`` in the output
directory. The line is a fixed, hand-written message: an auto-reply a
real person would actually set while away, warm and dryly funny, with
one specific detail (the dog being taught to answer emails) and a
concrete callback at the end (he only barks at the spam).

Output rules (sealed gate): UTF-8, 1-120 characters, no trailing
newline, not only whitespace.

Standard library only.
"""

import os
import sys

LINE = (
    "I'm off until Monday, teaching my dog to answer emails. "
    "So far he only barks at the spam, which feels right."
)


def output_dir() -> str:
    """Resolve the output directory.

    The grader may hand the entry MAKEFUN_OUTPUT_DIR, or the plain
    /output path. Prefer the environment variable when it is set.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def input_dir() -> str:
    """Resolve the input directory (accepted for symmetry; unused)."""
    env_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if env_dir:
        return env_dir
    return "/input"


def main() -> int:
    # The task ships no input data; read the input directory only to
    # honour the harness contract, then ignore its contents.
    _ = input_dir()

    line = LINE
    if not line or not line.strip():
        print("error: empty line", file=sys.stderr)
        return 1
    if len(line) > 120:
        print("error: line exceeds 120 characters", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line: UTF-8, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Self-check the artifact the way the sealed gate will: re-read
    # the bytes, decode as UTF-8, and confirm the 1-120 character
    # window, a single line, and no trailing newline.
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if written != line or raw.endswith(b"\n"):
        print("error: entry.txt does not match the line exactly",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
