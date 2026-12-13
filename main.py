#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — entry.

Single-file program (program/v1): writes the one line to entry.txt in
the output directory ($MAKEFUN_OUTPUT_DIR, else /output, else an argv
directory), echoes it to stdout, accepts stdin/argv fallbacks.
/input files are task data; this entry is fixed by design so every
run is byte-identical. Stdlib only, no network.

The line won a criteria-scored candidate tournament (see repo README)
and one extra-mile rewrite fixing its weakest dimension. Gates below
mirror the bounty spec exactly and run before anything is written.
"""
import os
import sys
import unicodedata

LINE = '★★☆☆☆ I carried him through his crypto phase, three maxed cards and a gym membership unused since March; he still pats me and asks where the money went. I was there.'
MAX_CHARS = 199
REQUIRED = ['★★☆☆☆', 'crypto phase', 'gym membership', 'I was there']
BANNED = ['round-up', 'impulse', '2 a.m.', 'subscription']


def gate(line):
    """Enforce every hard rule of the bounty before writing."""
    if not line or line != line.strip():
        raise ValueError("line must be non-blank with no edge whitespace")
    if "\n" in line or "\r" in line or "\t" in line or "  " in line:
        raise ValueError("line must be a single clean line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} chars, got {len(line)}")
    if unicodedata.normalize("NFC", line) != line:
        raise ValueError("line must be NFC-normalised")
    for marker in REQUIRED:
        if marker not in line:
            raise ValueError(f"required element missing: {marker}")
    lowered = line.lower()
    for phrase in BANNED:
        if phrase.lower() in lowered:
            raise ValueError(f"line leans on banned cliche: {phrase}")
    if not line.endswith("I was there."):
        raise ValueError("line must close on the witness verdict")


def main(argv=None):
    argv = sys.argv if argv is None else argv
    # Drain any piped stdin so graders feeding /input-style data via
    # stdin never block; the entry itself is fixed.
    try:
        import select
        if select.select([sys.stdin], [], [], 0)[0]:
            sys.stdin.read()
    except Exception:
        pass
    gate(LINE)
    if len(argv) > 1 and argv[1] == "-":
        sys.stdout.write(LINE + "\n")
        return 0
    out_dir = argv[1] if len(argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(out_path, encoding="utf-8", newline="") as handle:
        if handle.read() != LINE:
            raise ValueError("read-back mismatch: entry.txt does not match the line")
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
