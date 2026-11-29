"""The Daily Ledger: news-image-20261128 entry (Python 3, stdlib only).

The program copies the broadsheet image held in this repository to
/output/entry.png, byte for byte, identically on every run. No network,
no randomness, no writes besides the one copy.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(DST_DIR, "entry.png")
# Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output, e.g.
#   MAKEFUN_OUTPUT_DIR=out python3 main.py

os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)

# The copy must be exact: same size, same bytes. Fail loudly otherwise.
if os.path.getsize(SRC) != os.path.getsize(DST):
    raise SystemExit("entry.png copy size mismatch")
with open(SRC, "rb") as f:
    src_bytes = f.read()
with open(DST, "rb") as f:
    dst_bytes = f.read()
if src_bytes != dst_bytes:
    raise SystemExit("entry.png copy byte mismatch")
