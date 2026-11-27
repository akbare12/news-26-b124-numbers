#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261126 (V120, b124).

The entry image is rendered at build time by gen.py (Pillow) and committed
to this repository as entry.png. The grader runs this program with the
standard library only, in a read-only checkout, with no network, so this
program does exactly one thing: it copies entry.png from the repository
into the output directory the grader provides.

It deliberately imports nothing beyond the standard library: no Pillow,
no numpy, no third-party package of any kind. The destination is always
``<MAKEFUN_OUTPUT_DIR>/entry.png`` (default ``out/entry.png``), never a
path next to this file, because the graded checkout is read-only.

After copying, the program verifies the copy byte for byte against the
source (size and SHA-256) and only then exits successfully, so a partial
or corrupted copy can never pass silently as a valid entry. The copy is
deterministic: the same source bytes always produce the same output
bytes, so the grader's two runs agree exactly.
"""

import hashlib
import os
import shutil
import sys


# Name of the image file this repository carries, and the environment
# variable the grader sets to tell us where finished entries go.
SOURCE_NAME = "entry.png"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "out"

# The entry must stay inside the competition limits: at most 1024 by
# 1024 pixels and at most 1 MiB (1048576 bytes). The PNG header carries
# the width and height in its IHDR chunk, so we can check both limits
# here with the standard library alone, without decoding any pixels.
MAX_BYTES = 1048576
MAX_DIMENSION = 1024


def repository_dir():
    """Absolute path of the directory holding this program file."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Output directory from the environment, or the default."""
    return os.environ.get(OUTPUT_ENV, DEFAULT_OUTPUT_DIR)


def sha256_of(path):
    """SHA-256 hex digest of a file, read in bounded chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """Width and height from a PNG IHDR chunk, or (None, None)."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None, None
    if header[12:16] != b"IHDR":
        return None, None
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def check_source(path):
    """Refuse to copy a source that breaks the competition limits."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit" % size)
    width, height = png_dimensions(path)
    if width is None or height is None:
        raise SystemExit("entry.png is not a readable PNG file")
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit("entry.png is %dx%d, over the 1024x1024 limit"
                         % (width, height))
    return size, width, height


def main():
    """Copy entry.png to the output directory and verify the copy."""
    source = os.path.join(repository_dir(), SOURCE_NAME)
    if not os.path.isfile(source):
        raise SystemExit("entry.png is missing from the repository")
    size, width, height = check_source(source)
    destination_dir = output_dir()
    os.makedirs(destination_dir, exist_ok=True)
    destination = os.path.join(destination_dir, SOURCE_NAME)
    shutil.copyfile(source, destination)
    copied_size = os.path.getsize(destination)
    if copied_size != size:
        raise SystemExit("copy is %d bytes, source is %d bytes"
                         % (copied_size, size))
    if sha256_of(destination) != sha256_of(source):
        raise SystemExit("copy does not match the source byte for byte")
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (destination, width, height, size, sha256_of(source)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
