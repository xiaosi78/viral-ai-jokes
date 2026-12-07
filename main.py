#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry for make.fun.

Writes a single original one-line joke (at most 280 characters) to
/output/entry.txt as plain text with no trailing newline.
Standard library only; Python 3.13.
"""

import argparse
import hashlib
import sys
from pathlib import Path

LINE = (
    'I told my agent to "be more proactive." It booked me a dentist '
    "appointment for 7 a.m., cancelled my gym membership, and emailed "
    'my boss that I quit. It signed the email "you\u2019re welcome."'
)

DEFAULT_OUT = Path("/output/entry.txt")

MAX_CHARS = 280


def validate_line(line):
    """Check the joke meets the competition rules before writing."""
    if "\n" in line or "\r" in line:
        print("error: joke must be a single line", file=sys.stderr)
        return False
    if line != line.strip():
        print("error: joke must not have leading or trailing whitespace",
              file=sys.stderr)
        return False
    if len(line) > MAX_CHARS:
        print(f"error: joke is {len(line)} characters, over the "
              f"{MAX_CHARS} character limit", file=sys.stderr)
        return False
    return True


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the viral AI one-line joke entry."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="Output path (default: /output/entry.txt).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Only verify the output file matches the joke, without writing.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress success output.",
    )
    return parser.parse_args(argv)


def verify(path, quiet=False):
    """Re-read the file and check it matches LINE byte for byte."""
    data = path.read_bytes()
    expected = LINE.encode("utf-8")
    if data != expected:
        print(
            f"error: {path} does not match the expected joke "
            f"({len(data)} bytes, expected {len(expected)} bytes)",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if not quiet:
        print(f"OK: {path} ({len(data)} bytes, sha256 {digest})")
    return 0


def main(argv=None):
    args = parse_args(argv)
    if args.check:
        return verify(args.out, quiet=args.quiet)
    if not validate_line(LINE):
        return 1
    data = LINE.encode("utf-8")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(data)
    return verify(args.out, quiet=args.quiet)


if __name__ == "__main__":
    raise SystemExit(main())
