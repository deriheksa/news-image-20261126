"""Copy the pre-rendered entry image to the output directory.

Pure Python standard library, no third-party packages. Reads
entry.png from the same directory as this file, checks it is a whole
PNG inside the size limit, and writes the exact same bytes to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""

import hashlib
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {len(data)} bytes")
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG file")
    if data[-8:-4] != b"IEND":
        raise SystemExit("entry.png is truncated: no IEND chunk at the end")
    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {dst} ({len(data)} bytes, sha256={digest})")


if __name__ == "__main__":
    main()
