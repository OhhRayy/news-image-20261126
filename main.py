#!/usr/bin/env python3
"""make.fun entry: news-image-20261126 ("Thursday Full Edition").

Copies the pre-rendered front page (entry.png, drawn by draw.py) into the
make.fun output directory. Standard library only, no network, no
randomness: two runs produce byte-identical output. It never deletes
anything — it only copies one file.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def pick_target():
    """Work out where the front page should land.

    MAKEFUN_OUTPUT_DIR normally names a directory; when it names a .png
    file directly, that file is the destination instead.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".png"):
        return out_dir
    return os.path.join(out_dir, "entry.png")


def main():
    dest = pick_target()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
