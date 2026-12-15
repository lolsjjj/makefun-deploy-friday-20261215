#!/usr/bin/env python3
"""Copy the one-line entry to the make.fun output directory.

Validates entry.txt beside this file (UTF-8, single line, 1-140
characters, not blank, no links, no NUL or other control characters
besides tab), then copies its exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), flushes them to
disk, and verifies the copy matches byte for byte. Standard library
only; works with a read-only repository and any working directory.
"""

import os
import re
import sys

MAX_CHARS = 140
LINK_RE = re.compile(r"(https?://|www\.)", re.IGNORECASE)


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def find_control_char(line):
    """Return the first disallowed control character in line, or None.

    Tab is ordinary whitespace in a one-liner and stays allowed; NUL,
    the rest of C0, and DEL would corrupt downstream text handling
    and almost always mean the entry file is not really plain text.
    """
    for ch in line:
        code = ord(ch)
        if (code < 0x20 and ch != "\t") or code == 0x7F:
            return ch
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")

    try:
        with open(source, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        return fail("cannot read entry.txt: %s" % exc)
    if not data:
        return fail("entry.txt is empty")

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        return fail("entry.txt is not valid UTF-8 (%s)" % exc)

    line = text.rstrip("\r\n")
    if "\n" in line or "\r" in line:
        return fail("entry.txt must be a single line")
    if not line.strip():
        return fail("entry.txt must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        return fail(
            "entry.txt must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    bad = find_control_char(line)
    if bad is not None:
        return fail(
            "entry.txt contains a control character (U+%04X)" % ord(bad)
        )
    if LINK_RE.search(line):
        return fail("entry.txt must not contain links")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")

    with open(dest, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())

    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data:
        return fail("output bytes do not match entry.txt")

    print("wrote %s (%d characters)" % (dest, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
