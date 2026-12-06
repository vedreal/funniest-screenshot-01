#!/usr/bin/env python3
"""Funniest-screenshot entrypoint (stdlib only).

Copies the pre-rendered screenshot shipped alongside this file to
/output/entry.png. No third-party imports, no network, deterministic:
the output is byte-identical on every run.
"""

import os
import shutil
import sys

ASSET = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ASSET)
    if not os.path.isfile(src):
        print("missing asset: " + src, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(src, OUTPUT_PATH)
    # Sanity check: the copied file must be a non-empty PNG of the
    # exact size we shipped, otherwise the gate would reject it.
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(OUTPUT_PATH)
    if dst_size != src_size or dst_size == 0:
        print("copy failed: size mismatch", file=sys.stderr)
        return 1
    print("wrote " + OUTPUT_PATH + " (" + str(dst_size) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
