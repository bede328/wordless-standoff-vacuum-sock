"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry image to /output/entry.png. The picture is a wordless
western duel on a living-room carpet: a round robot vacuum in a tiny
cowboy hat rears up against one upright striped sock, with a dust-bunny
tumbleweed rolling between them in high-noon window light.
"""

import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.png")
DESTINATION = Path("/output/entry.png")


def check_png(path: Path) -> None:
    """Fail loudly unless the image is a 1024x1024 PNG under 1 MiB."""
    data = path.read_bytes()
    if len(data) > 1024 * 1024:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> None:
    check_png(SOURCE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file so /output/entry.png is never partial.
    staging = DESTINATION.with_name("entry.png.tmp")
    shutil.copyfile(SOURCE, staging)
    staging.replace(DESTINATION)
    check_png(DESTINATION)


if __name__ == "__main__":
    main()
