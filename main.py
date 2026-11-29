#!/usr/bin/env python3
"""news-image-20261129: publish the bundled 29 November 2026 news image.

The repository ships entry.png, a 1024x1024 picture that sums up the
world news of Sunday 29 November 2026. This program walks the PNG
chunks to find the IHDR header, confirms the image is exactly
1024x1024 pixels and at most 1 MiB, writes those exact bytes to
/output/entry.png, and checks the written file matches with a
SHA-256 digest. No network, no clock, no randomness: every run
produces identical output bytes.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE = "entry.png"
MAX_SIZE = 1024 * 1024
EDGE = 1024
OUT = Path("/output/entry.png")
SIGNATURE = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])


def fingerprint(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def find_ihdr(data: bytes) -> tuple:
    """Walk PNG chunks (length + type + payload + CRC) until IHDR."""
    if data[:8] != SIGNATURE:
        raise ValueError("bundled file is not a PNG image")
    pos = 8
    while pos + 8 <= len(data):
        length = int.from_bytes(data[pos:pos + 4], "big")
        chunk = data[pos + 4:pos + 8]
        if chunk == b"IHDR":
            if length < 8:
                raise ValueError("IHDR chunk is too short")
            w = int.from_bytes(data[pos + 8:pos + 12], "big")
            h = int.from_bytes(data[pos + 12:pos + 16], "big")
            return w, h
        pos += 12 + length
    raise ValueError("bundled PNG has no IHDR chunk")


def verify_image(data: bytes) -> tuple:
    if len(data) > MAX_SIZE:
        raise ValueError(f"bundled image is {len(data)} bytes, over the 1 MiB limit")
    width, height = find_ihdr(data)
    if (width, height) != (EDGE, EDGE):
        raise ValueError(f"bundled image is {width}x{height}, expected {EDGE}x{EDGE}")
    return width, height


def emit(data: bytes) -> None:
    os.makedirs(OUT.parent, exist_ok=True)
    with open(OUT, "wb") as fh:
        fh.write(data)
    with open(OUT, "rb") as fh:
        written = fh.read()
    if fingerprint(written) != fingerprint(data):
        raise ValueError("output copy failed digest verification")


def main() -> int:
    bundled = Path(__file__).resolve().parent / IMAGE
    if not bundled.exists():
        print(f"error: bundled image missing: {bundled}", file=sys.stderr)
        return 1
    try:
        data = bundled.read_bytes()
        width, height = verify_image(data)
        emit(data)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {OUT} ({len(data)} bytes, {width}x{height} PNG)")
    print(f"sha256: {fingerprint(data)}")
    print(f"image: {width}x{height} pixels, {len(data)} bytes on disk")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
