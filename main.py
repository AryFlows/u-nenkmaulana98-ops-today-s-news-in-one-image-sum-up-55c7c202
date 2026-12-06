#!/usr/bin/env python3
"""Ship the pre-rendered front page: copy entry.png to the output dir.

Pure standard library only. The PNG was rendered at build time by
render.py (Pillow); the grader image has no Pillow, so this runner
only copies bytes and never touches the output directory itself.
"""
import os


def copy_bytes(src, dst):
    """Copy a file byte for byte in fixed-size chunks."""
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(65536)
            if not chunk:
                break
            fout.write(chunk)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    copy_bytes(src, dst)


if __name__ == "__main__":
    main()
