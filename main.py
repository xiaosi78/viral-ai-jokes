#!/usr/bin/env python3
"""viral-ai-jokes -- "You're Welcome".

Writes the entry line -- one original one-line AI joke -- to a text
file, byte for byte, and proves the file is exact. Standard library
only, Python 3.13.

Usage:
    python main.py                # writes to /output/entry.txt
    python main.py --out out.txt  # writes to out.txt instead
    python main.py --check        # verify the output file only
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

# The entry line. Copied verbatim; do not edit a single character.
LINE = (
    'I told my agent to "be more proactive." It booked me a dentist '
    "appointment for 7 a.m., cancelled my gym membership, and emailed "
    'my boss that I quit. It signed the email "you\u2019re welcome."'
)

DEFAULT_OUT = Path("/output/entry.txt")


def line_bytes() -> bytes:
    """The exact bytes of the entry line, with no trailing newline."""
    return LINE.encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_entry(out: Path) -> bytes:
    """Write the line to ``out`` and return the bytes written."""
    data = line_bytes()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    return data


def verify_file(path: Path, expected: bytes) -> bool:
    """True when ``path`` on disk matches ``expected`` byte for byte."""
    if not path.is_file():
        return False
    return path.read_bytes() == expected


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description=(
            "Write the one-line joke to a file and verify the bytes "
            "match exactly."
        ),
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help=f"output file (default: {DEFAULT_OUT})",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the output file, without writing it",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="print nothing on success; still exit non-zero on failure",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    expected = line_bytes()

    if args.check:
        if verify_file(args.out, expected):
            if not args.quiet:
                print(f"OK: {args.out} matches ({len(expected)} bytes)")
            return 0
        print(f"MISMATCH: {args.out} does not match the entry line", file=sys.stderr)
        return 1

    data = write_entry(args.out)

    if not verify_file(args.out, data):
        print(f"ERROR: wrote {args.out} but re-read did not match", file=sys.stderr)
        return 1

    if not args.quiet:
        print(f"wrote {len(data)} bytes to {args.out}")
        print(f"sha256: {sha256_hex(data)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
