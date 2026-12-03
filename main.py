#!/usr/bin/env python3
"""Scoring entry point for news-image-20261203.

Standard library only. Copies the already-built entry.png next to this
file into $MAKEFUN_OUTPUT_DIR/entry.png.
"""

import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print("copied entry.png to", out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
