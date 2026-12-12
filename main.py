#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — entry writer (stdlib only)."""
import os
import sys

MAX_CHARS = 200

LINE = (
    "54%: by Dec 2027 a Lloyd's syndicate will insure an AI agent's "
    "bitcoin wallet against prompt injection, capped at 0.25 BTC "
    "\u2014 custody gets an actuarial table."
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    line.encode("utf-8")
    return line


def output_dir() -> str:
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def write_entry(line: str) -> str:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main() -> int:
    line = validate(LINE)
    path = write_entry(line)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise RuntimeError("written entry does not match validated line")
    print(f"wrote {len(line)} chars / {len(line.encode('utf-8'))} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
