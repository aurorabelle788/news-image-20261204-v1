#!/usr/bin/env python3
"""news-image-20261204-v1: write the front page to the output.

The entry image is a 1024x1024 newspaper front page, "THE WORLD -
FRIDAY 4 DECEMBER 2026", drawn from 53 verified stories first reported
on 4 December 2026. The program itself is stdlib-only and deterministic:
it copies entry.png (shipped in this repository) to /output/entry.png.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Fail loudly unless path is a whole PNG of exactly 1024x1024.

    The gate refuses anything else, so a bad ship must never pass as a
    quiet success: check the magic bytes and the IHDR dimensions, and
    confirm the file ends with the IEND chunk.
    """
    with open(path, "rb") as fh:
        head = fh.read(33)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if head[:8] != PNG_MAGIC:
        raise SystemExit("entry.png: not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png: {width}x{height}, need 1024x1024")
    if tail[4:8] != b"IEND":
        raise SystemExit("entry.png: missing IEND chunk")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png: missing from repository")
    shutil.copyfile(src, dst)
    check_png(dst)


if __name__ == "__main__":
    main()
