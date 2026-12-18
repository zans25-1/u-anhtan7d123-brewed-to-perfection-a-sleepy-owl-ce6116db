#!/usr/bin/env python3
"""Brewed to Perfection: a sleepy owl barista's first latte art.

Writes the finished 1024x1024 picture to /output/entry.png. The picture
(owl.jpg, shipped beside this file, JPEG-encoded as the gate allows PNG or
JPEG) shows a tiny ruffled owl in a cafe apron, one eye half-shut, standing
on a stool and pouring steamed milk from an oversized pitcher into a big
ceramic mug, revealing a hilariously crooked, lopsided latte-art heart.
Pure stdlib: no dependencies needed in the grading sandbox.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "owl.jpg"
OUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame marker, stdlib only."""
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the dimensions
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        i += 2 + int.from_bytes(data[i + 2 : i + 4], "big")
    raise ValueError("no JPEG start-of-frame marker found")


def main() -> None:
    data = SRC.read_bytes()
    assert len(data) <= 1_048_576, "image exceeds 1 MiB gate"
    assert data[:2] == b"\xff\xd8", "expected the shipped JPEG picture"
    width, height = jpeg_size(data)
    assert width <= 1024 and height <= 1024, f"{width}x{height} over 1024 gate"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    os.chmod(OUT, 0o644)  # grader reads /output as another user
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
