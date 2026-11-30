#!/usr/bin/env python3
"""News Image 29 Nov 2026 entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file, drawn fresh for this
bounty: one newspaper-style poster summing up six verified world stories of
Sunday 29 November 2026. This program copies it to /output/entry.png.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# The gate's limits (reference/gate.json): a whole PNG of at most 1 MiB and
# 1024 by 1024 pixels. The gate refuses a picture past them, not this program,
# which copies it either way; this names on stderr each limit entry.png is
# past, so a local run shows it before you submit.
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_refusals(path):
    """Each gate limit the picture at path is past, one line each."""
    data = path.read_bytes()
    found = []
    if len(data) > MAX_BYTES:
        found.append(
            f"picture cap: entry.png is {len(data):,} bytes "
            f"(max {MAX_BYTES:,})"
        )
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        found.append("picture: entry.png is not a PNG")
    else:
        width, height = struct.unpack(">II", data[16:24])
        if width > MAX_WIDTH or height > MAX_HEIGHT:
            found.append(
                f"picture cap: entry.png is {width}x{height} pixels "
                f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
            )
    return found


for line in picture_refusals(SOURCE):
    print(f"main.py: {line}", file=sys.stderr)

shutil.copyfile(SOURCE, OUTPUT_DIR / "entry.png")
