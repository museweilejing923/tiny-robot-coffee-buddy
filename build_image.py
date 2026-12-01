#!/usr/bin/env python3
"""Prepare the robot coffee buddy artwork for the entry gate.

The generated picture lands in raw/. This script trims it to a centered
square (the jam wants a square icon), scales it down to 1024 pixels at
most, and stores entry.png next to itself, shrinking further whenever
the PNG would break the one-mebibyte limit.
"""

import os
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "raw"
TARGET = ROOT / "entry.png"
MAX_BYTES = 1_048_576
MAX_EDGE = 1024
CANDIDATE_SIZES = (MAX_EDGE, 896, 768, 640, 512)
RESAMPLE = Image.LANCZOS


def locate_artwork():
    """Pick the newest PNG the generator dropped into raw/."""
    pictures = sorted(RAW_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime)
    if not pictures:
        sys.stderr.write("error: raw/ holds no PNG to build from\n")
        raise SystemExit(1)
    return pictures[-1]


def to_square(picture):
    """Crop the middle square out of a rectangular picture."""
    w, h = picture.size
    edge = min(w, h)
    x0 = (w - edge) // 2
    y0 = (h - edge) // 2
    return picture.crop((x0, y0, x0 + edge, y0 + edge))


def emit(square, edge):
    """Write the square at edge x edge and report its size in bytes."""
    square.resize((edge, edge), RESAMPLE).save(
        TARGET, format="PNG", optimize=True
    )
    return TARGET.stat().st_size


def verify_target(edge):
    """Reopen entry.png and confirm it is square, on-size and under cap."""
    with Image.open(TARGET) as written:
        if written.size != (edge, edge):
            sys.stderr.write(
                f"error: entry.png is {written.size}, expected {edge}x{edge}\n"
            )
            raise SystemExit(1)
    if TARGET.stat().st_size > MAX_BYTES:
        sys.stderr.write("error: entry.png is larger than 1 MiB\n")
        raise SystemExit(1)


def main():
    """Build entry.png, stepping down sizes until it fits the gate."""
    source = locate_artwork()
    with Image.open(source) as picture:
        square = to_square(picture.convert("RGB"))
    print(f"artwork: {source.name}, squared to {square.size[0]}px")
    for edge in CANDIDATE_SIZES:
        written = emit(square, edge)
        print(f"  {edge}x{edge} -> {written} bytes")
        if written <= MAX_BYTES:
            verify_target(edge)
            print(f"done: entry.png is {edge}x{edge}, {written} bytes")
            return
    sys.stderr.write("error: could not fit entry.png under 1 MiB\n")
    raise SystemExit(1)


if __name__ == "__main__":
    main()
