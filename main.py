#!/usr/bin/env python3
"""Publish the One Line on Next Week: Bitcoin and AI Agents entry.

The entry is one punchy sentence predicting what Bitcoin and AI agents do
next week: a sharp 30% drop in a single day, a million agents selling at the
exact same second, and the deadpan twist in the final clause -- identical
incident reports blaming a rounding error. This program writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads the file back and checks it
against the kit's gate (1 to 280 characters, not only white space) to prove
the write landed and the entry is valid. Standard library only: no network,
no third-party packages, nothing but the one line this repository holds.
"""

import os
import sys

ENTRY = (
    "Next week Bitcoin falls 30% in a single day, and a million AI agents "
    "sell at the exact same second, then file identical incident reports "
    "blaming a rounding error."
)

MIN_CHARS = 1
MAX_CHARS = 280


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    entry = ENTRY
    if not entry.strip():
        return fail("entry is empty")
    # Criterion 1 of the judge brief decides first: the entry must predict
    # what Bitcoin AND AI agents do next week. Refuse to write an entry
    # that names only one of the two subjects.
    if "Bitcoin" not in entry:
        return fail("entry does not mention Bitcoin")
    if "AI agent" not in entry:
        return fail("entry does not mention AI agents")
    if len(entry) < MIN_CHARS:
        return fail(f"entry is {len(entry)} characters, under the {MIN_CHARS} minimum")
    if len(entry) > MAX_CHARS:
        return fail(f"entry is {len(entry)} characters, over the {MAX_CHARS} cap")
    if "\n" in entry or "\r" in entry:
        return fail("entry must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        return fail("read-back mismatch: entry.txt does not match the entry")
    print(f"wrote {path}: {len(entry)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
