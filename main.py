#!/usr/bin/env python3
"""Copy the entry image to the output directory (Python 3.13, stdlib only).

The image itself is drawn by render.py and shipped in this repository as
entry.png; this program just copies it to the output directory the grader
provides, so both runs write the same bytes.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
