#!/usr/bin/env python3
"""news-image-20261126 v8 entry: copy the entry PNG to /output/entry.png.

Pure stdlib. Verifies the copied file is a complete PNG (size + signature)
before declaring success. v8: 28 stories, mixed honest labels
(CONFIRMED 12 / OFFICIAL 3 / REPORTED 10 / CLAIM 3).
"""
import hashlib
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size < 100_000:
        print(f"entry.png too small: {size} bytes", file=sys.stderr)
        return 1
    with open(SRC, "rb") as f:
        head = f.read(8)
    if head != PNG_SIG:
        print("entry.png is not a PNG (bad signature)", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        digest = hashlib.md5(f.read()).hexdigest()
    print(f"copied entry.png ({size} bytes, md5 {digest}) to {DST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
