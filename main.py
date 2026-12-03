#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

The image is the entry.png beside this file: a dense text infographic drawn
with PIL that sums up Thursday 3 December 2026 in 48 stories across 7 regions
and 17 fields, each story first reported that day, with a per-story confidence
mark (three dots: confirmed by 2+ outlets; two dots: single outlet).

The program copies it to /output/entry.png, so both runs write the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None when not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    # When the output directory is the repository itself, the copy is a no-op
    # rather than a self-overwrite.
    if os.path.abspath(SOURCE) != os.path.abspath(DEST):
        shutil.copyfile(SOURCE, DEST)
    problems = []
    size = os.path.getsize(DEST)
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    dims = png_size(DEST)
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can be read")
    else:
        width, height = dims
        if width > MAX_WIDTH or height > MAX_HEIGHT:
            problems.append(
                f"picture cap: entry.png is {width}x{height} pixels "
                f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
            )
    for line in problems:
        print(line, file=sys.stderr)
    if problems:
        return 1
    print(f"copied entry.png ({size} bytes, {dims[0]}x{dims[1]} pixels) to {DEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
