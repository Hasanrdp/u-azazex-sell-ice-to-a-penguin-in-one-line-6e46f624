#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single 168-character pitch line to /output/entry.txt.

The pitch reframes the sale: the penguin is not buying frozen water
(he is standing on plenty of that) but the envy of the whole colony
when he serves drinks on a cube older than their bloodline -- and it
closes with a price in the only currency a penguin carries, one pebble.

The gate wants 1 to 199 characters of UTF-8 text, so the file holds the
line exactly, with no trailing newline and nothing else in it.
"""

import hashlib
import os
import sys

PITCH = (
    "I'm not selling you ice \u2014 I'm selling you the look on every "
    "other penguin's face when you serve drinks on a cube older than "
    "their whole bloodline. Yours for one pebble."
)

# Pinned expectations for the exact bytes the entry must write.
# The line is 168 characters; the em dash is 3 bytes in UTF-8, so the
# file is 170 bytes with no trailing newline.
EXPECTED_CHARS = 168
EXPECTED_BYTES = 170
EXPECTED_SHA256 = "142a44d31dd2bddf5ae28a535d68feaf29846913006ac018e4c6b3f63c0c30ee"

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    output_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT

    if len(PITCH) != EXPECTED_CHARS:
        print(f"pitch is {len(PITCH)} characters, expected {EXPECTED_CHARS}",
              file=sys.stderr)
        return 1

    data = PITCH.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"pitch is {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("pitch bytes do not match the pinned sha256", file=sys.stderr)
        return 1

    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(data)

    print(f"wrote {len(data)} bytes to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
