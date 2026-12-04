"""Hand the finished news image over to the grader.

The picture itself is drawn at build time and lives next to this script as
``entry.png``.  All this script does at grading time is make sure that file
is a genuine, in-limits PNG and then places an exact copy of it where the
grader expects output.  It never touches a pixel, so two runs always yield
the same bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024
IMAGE_NAME = "entry.png"


def refuse(message):
    """Report a problem on stderr and stop with a failing exit code."""
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def read_dimensions(blob):
    """Pull width and height out of the PNG's IHDR chunk."""
    if len(blob) < 24:
        refuse("entry.png is too short to hold a PNG header")
    chunk_kind = blob[12:16]
    if chunk_kind != b"IHDR":
        refuse("entry.png has no IHDR chunk where one should be")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME

    if not source.is_file():
        refuse(f"{IMAGE_NAME} is missing from {here}")

    blob = source.read_bytes()

    if blob[:8] != PNG_SIGNATURE:
        refuse(f"{IMAGE_NAME} does not start with the PNG signature")

    if len(blob) > BYTE_LIMIT:
        refuse(
            f"{IMAGE_NAME} is {len(blob)} bytes, over the {BYTE_LIMIT} byte limit"
        )

    width, height = read_dimensions(blob)

    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        refuse(
            f"{IMAGE_NAME} is {width}x{height}, over the {SIDE_LIMIT}px side limit"
        )

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / IMAGE_NAME
    shutil.copyfile(source, destination)

    print(f"Copied {IMAGE_NAME} ({len(blob)} bytes, {width}x{height}) to {destination}")


if __name__ == "__main__":
    main()
