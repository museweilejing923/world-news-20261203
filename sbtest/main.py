#!/usr/bin/env python3
"""Entry: copy the finished news image to /home/hatch/workspace/news-image-20261203/repo/sbtest/output/entry.png.

Standard library only. The image itself is rendered offline by
build.py and committed as entry.png, so every run is byte-identical.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/home/hatch/workspace/news-image-20261203/repo/sbtest/output"
DST = os.path.join(OUT_DIR, "entry.png")


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    try:
        os.chmod(DST, 0o644)
    except OSError:
        pass
    size = os.path.getsize(DST)
    print(f"wrote {DST} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
