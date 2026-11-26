#!/usr/bin/env python3
"""Copy the pre-rendered entry image to /output/entry.png.

Pure Python standard library, no third-party packages.
The entry image is rendered beforehand by the builder script and
committed as entry.png next to this file.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy: same size as the source and a real PNG file.
    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(DST)
    if src_size != dst_size:
        print("copy size mismatch: %d != %d" % (dst_size, src_size),
              file=sys.stderr)
        return 1
    with open(DST, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            print("output is not a PNG file", file=sys.stderr)
            return 1
    print("wrote", DST, dst_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
