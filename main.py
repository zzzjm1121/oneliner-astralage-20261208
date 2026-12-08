#!/usr/bin/env python3
"""Astral Age Sprint entry.

Copies keyframes.jpg (the sheet of stills from video.mp4, made with the
exact ffmpeg/ffprobe commands in the bounty rules) to /output/entry.png
and prints that path. Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


# Entry point: copy the stills sheet to the output and print its path.
def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "keyframes.jpg"), dest)
    print(dest)


if __name__ == "__main__":
    main()
