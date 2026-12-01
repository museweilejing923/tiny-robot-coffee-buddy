#!/usr/bin/env python3
"""Robot entry: deliver the coffee buddy artwork to the output folder."""
import hashlib, os, shutil, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT_NAME = "entry.png"
ARTWORK = ROOT / OUTPUT_NAME
SIGNATURE = b"\x89PNG\r\n\x1a\n"
IHDR_TYPE = b"IHDR"
MAX_BYTES = 1_048_576
MAX_EDGE = 1024
CHUNK_SIZE = 65536
def reject(reason):
    sys.stderr.write(f"rejected: {reason}\n")
    raise SystemExit(1)
def read_dimensions(path):
    with path.open("rb") as stream:
        head = stream.read(24)
    if len(head) < 24 or head[:8] != SIGNATURE:
        reject("entry.png does not start with a PNG signature")
    if head[12:16] != IHDR_TYPE:
        reject("entry.png has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", head[16:24])
    if width < 1 or height < 1:
        reject("entry.png declares an empty canvas")
    return width, height
def file_hash(path):
    state = hashlib.sha256()
    with path.open("rb") as stream:
        block = stream.read(CHUNK_SIZE)
        while block:
            state.update(block)
            block = stream.read(CHUNK_SIZE)
    return state.hexdigest()
def gate_check():
    if not ARTWORK.is_file():
        reject("entry.png is missing beside main.py")
    if ARTWORK.stat().st_size > MAX_BYTES:
        reject("entry.png is larger than 1 MiB")
    width, height = read_dimensions(ARTWORK)
    if max(width, height) > MAX_EDGE:
        reject("entry.png exceeds 1024x1024 pixels")
    if width != height:
        reject("entry.png is not square, so it cannot sit as a game icon")
def main():
    gate_check()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    delivered = destination / OUTPUT_NAME
    shutil.copyfile(ARTWORK, delivered)
    if file_hash(delivered) != file_hash(ARTWORK):
        reject("delivered entry.png differs from the source artwork")
    if read_dimensions(delivered) != read_dimensions(ARTWORK):
        reject("delivered entry.png reports different dimensions")
if __name__ == "__main__":
    main()
