#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry 1.

Produces one AI-generated picture of a kitten: a tiny ginger kitten tucked
inside a soft knitted slipper, only its face and one paw poking out, in warm
lamplight. The picture ships in this repository as kitten.png; this program
validates it against the bounty gate (whole PNG, at most 1 MiB, at most
1024x1024 px) and writes it to /output/entry.png.

Stdlib only: no third-party packages, no network access, nothing read from
outside this repository.
"""

import os
import struct
import sys

# The bounty gate, from the competition rules.
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
OUTPUT_PATH = "/output/entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _read_png_dimensions(data):
    """Return (width, height) parsed from a PNG IHDR chunk (stdlib only)."""
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    # IHDR is the first chunk: length (4) + type (4) + data (13) + CRC (4).
    ihdr_length = struct.unpack(">I", data[8:12])[0]
    ihdr_type = data[12:16]
    if ihdr_type != b"IHDR" or ihdr_length != 13:
        raise ValueError("not a PNG file: first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def _check_png_complete(data):
    """Walk the PNG chunk chain and require a terminating IEND chunk.

    A truncated file still parses as an IHDR, so the gate's "whole PNG"
    needs this: every chunk must be in bounds and the last one must be IEND.
    """
    pos = 8
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError("not a whole PNG: chunk %r runs past end of file" % chunk_type)
        if chunk_type == b"IEND":
            if end != len(data):
                raise ValueError("not a whole PNG: trailing bytes after IEND")
            return
        pos = end
    raise ValueError("not a whole PNG: no IEND chunk found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "kitten.png")
    with open(source, "rb") as handle:
        data = handle.read()

    size = len(data)
    if size > MAX_BYTES:
        raise ValueError(
            "kitten.png is %d bytes, over the 1 MiB gate" % size
        )
    width, height = _read_png_dimensions(data)
    _check_png_complete(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            "kitten.png is %dx%d, over the 1024x1024 gate" % (width, height)
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)

    # Re-read what was written and confirm it is the same valid image.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("/output/entry.png differs from kitten.png")
    out_width, out_height = _read_png_dimensions(written)
    print("wrote %s (%d bytes, %dx%d PNG)" % (OUTPUT_PATH, len(written), out_width, out_height))
    print("gate: OK (<=1 MiB, <=1024x1024, whole PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
