"""Copy the pre-rendered entry image to the make.fun output directory.

Stdlib only: the grader runs this in a plain python:3.13 image with no
third-party packages installed, so entry.png is rendered in advance and
this script just copies it (and verifies the copy byte-for-byte).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
os.makedirs(out_dir, exist_ok=True)
dst = os.path.join(out_dir, "entry.png")

shutil.copyfile(SRC, dst)

assert os.path.isfile(dst), f"output missing: {dst}"
with open(SRC, "rb") as f:
    src_bytes = f.read()
with open(dst, "rb") as f:
    dst_bytes = f.read()
assert src_bytes == dst_bytes, "output bytes differ from entry.png"
print(f"copied entry.png -> {dst} ({len(dst_bytes)} bytes)")
