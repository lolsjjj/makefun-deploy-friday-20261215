#!/usr/bin/env python3
"""Copy the one-line entry to the make.fun output directory.

Validates entry.txt beside this file (UTF-8, single line, 1-140
characters, not blank, no links), then copies its exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and verifies the
copy matches byte for byte. Standard library only; works with a
read-only repository and any working directory.
"""

import os
import re
import sys

LINK_RE = re.compile(r"(https?://|www\.)", re.IGNORECASE)


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")

    with open(source, "rb") as fh:
        data = fh.read()

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return fail("entry.txt is not valid UTF-8")

    line = text.rstrip("\r\n")
    if "\n" in line or "\r" in line:
        return fail("entry.txt must be a single line")
    if not line.strip():
        return fail("entry.txt must not be blank")
    if not 1 <= len(line) <= 140:
        return fail("entry.txt must be 1-140 characters, got %d" % len(line))
    if LINK_RE.search(line):
        return fail("entry.txt must not contain links")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")

    with open(dest, "wb") as fh:
        fh.write(data)

    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data:
        return fail("output bytes do not match entry.txt")

    print("wrote %s (%d characters)" % (dest, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
