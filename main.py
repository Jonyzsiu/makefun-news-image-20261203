#!/usr/bin/env python3
"""Sum up 3 December's world news in one image -- make.fun entry.

Copies the poster this repository holds (``news.png``, drawn by
``draw_poster.py`` from 3 December 2026 world news) to
``<MAKEFUN_OUTPUT_DIR>/entry.png`` (default ``/output``).

Deterministic: no randomness, no clock, no network, no input files
beyond the poster itself, so every run writes byte-identical output.
The poster is a whole PNG, 1024 by 1024 pixels, under 1 MiB.
"""

import hashlib
import os
import shutil
import struct

POSTER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")

MAX_BYTES = 1048576
MAX_PIXELS = 1024


def png_size(path: str) -> tuple:
    """Read width and height from the PNG IHDR chunk, no libraries."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("poster must be a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("poster must start with a PNG IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate_poster(path: str) -> None:
    """Check the poster against every hard constraint of the bounty."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"poster is {size} bytes, over the {MAX_BYTES} limit")
    width, height = png_size(path)
    if width > MAX_PIXELS or height > MAX_PIXELS:
        raise ValueError(f"poster is {width}x{height}, over {MAX_PIXELS}x{MAX_PIXELS}")


def main() -> int:
    validate_poster(POSTER)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    dest = os.path.join(output_dir, "entry.png")
    shutil.copyfile(POSTER, dest)
    digest = hashlib.sha256(open(dest, "rb").read()).hexdigest()
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
