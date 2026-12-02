#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one warning label, a single line that should come printed
on the box of a human being, to /output/entry.txt. Deterministic
by design: stdlib only, no network, no randomness, no clock reads.
Two runs produce byte-identical output.

The label: a human requires adult supervision at all times — and
the supervising adult is also unsupervised. The first sentence is
verbatim real warning-label language ("Requires adult supervision"
is printed on toys, chemicals and appliances everywhere); the
second sentence quietly removes the only person the first one
relied on. Nobody is actually in charge: every adult supervising
another adult is themselves unsupervised, all the way up. That is
the painfully accurate part — the instruction is real, the safety
net it promises does not exist.
"""

import os

# The label is a single constant so the line stays visible in the
# code: the joke is the line itself, and nothing is assembled
# around it.
_LINE = "WARNING: Requires adult supervision at all times. The supervising adult is also unsupervised."

MAX_LINE_CHARS = 180  # sealed scorer gate for /output/entry.txt (title cap is 200)
MAX_WORDS = 25  # judge brief: at most 25 words


def build_line() -> str:
    """Return the one warning label to enter.

    The result must be exactly one line of 1 to 180 characters:
    a stray newline in it would silently break the entry format,
    so fail loudly instead of writing a malformed file. It must
    also be more than white space: the gate refuses a file that
    is only white space. Control characters are refused too: one
    could break how the judge displays the line.
    """
    line = _LINE
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must not contain two spaces in a row")
    if "<" in line or ">" in line:
        raise ValueError("line must not contain HTML markup")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    return line


def resolve_output_path() -> str:
    """Return the path of the file the label is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the label to the output file, with no trailing newline.

    The gate requires 1 to 180 characters of UTF-8 text, so the
    label is validated here before it is written: one line, no
    leading or trailing white space, at most 25 words, and within
    the limit. After writing, the file is read back and its
    character count re-checked, so a truncated or altered write
    fails loudly instead of shipping a bad entry.
    """
    line = build_line()
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError("line must be 1 to 180 characters")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line must be at most 25 words")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written line does not match the built line")
    if not 1 <= len(written) <= MAX_LINE_CHARS:
        raise ValueError("written line is outside 1 to 180 characters")


if __name__ == "__main__":
    main()
