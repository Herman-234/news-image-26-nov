#!/usr/bin/env python3
"""Deliver the finished 26 November 2026 front page to the grader.

This is the program the sandbox runs. It takes the rendered ``entry.png``
sitting beside it and places an identical copy where the platform reads
the entry from. Only the standard library is used, so there is nothing to
install and no network call anywhere in the run.

The picture itself is fixed: build_image.py painted it from the day's
verified headlines, and this file never edits a pixel — it only checks
the file is a real 1024x1024 PNG and copies it byte for byte.
"""

import hashlib
import os
import shutil
import struct
import sys

# The exact bytes build_image.py produced on this machine.
IMAGE_SHA256 = "781761fde5e50e2a50b22b433d87db249a57de0f3fb20e44405be842648b7e8b"
IMAGE_WIDTH = 1024
IMAGE_HEIGHT = 1024

FOLDER = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(FOLDER, "entry.png")


def resolve_output_folder():
    """Pick where the entry goes, preferring the platform's folder.

    MAKEFUN_OUTPUT_DIR wins when set. Otherwise a writable /output at the
    filesystem root is used, and a local ./output folder is the last
    resort so the program still runs on a developer's machine.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(FOLDER, "output")


def read_png_size(path):
    """Pull width and height out of a PNG file's IHDR chunk."""
    with open(path, "rb") as stream:
        head = stream.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if head[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first: %s" % path)
    wide, tall = struct.unpack(">II", head[16:24])
    return wide, tall


def digest_file(path):
    """SHA-256 of a file, read in chunks so memory stays flat."""
    hasher = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def main():
    wide, tall = read_png_size(PICTURE)
    if (wide, tall) != (IMAGE_WIDTH, IMAGE_HEIGHT):
        print("entry.png is %dx%d, expected %dx%d"
              % (wide, tall, IMAGE_WIDTH, IMAGE_HEIGHT), file=sys.stderr)
        return 1
    if digest_file(PICTURE) != IMAGE_SHA256:
        print("entry.png hash mismatch: rebuild it with build_image.py",
              file=sys.stderr)
        return 1
    folder = resolve_output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    shutil.copyfile(PICTURE, target)
    if digest_file(target) != IMAGE_SHA256:
        print("copy failed verification", file=sys.stderr)
        return 1
    print("entry.png (%dx%d) written to %s" % (wide, tall, target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
