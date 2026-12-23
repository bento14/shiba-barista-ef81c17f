#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint entry.

Writes the shipped picture to /output/entry.png and validates it against
the gate: a whole PNG or JPEG, at most 1 MiB, exactly 1024x1024.
The shipped file is JPEG-encoded (explicitly allowed by the gate) so the
1024x1024 picture stays well under 1 MiB at high quality.
"""
import os, struct, sys
from pathlib import Path

MAX_BYTES = 1_048_576
SIZE = 1024

def jpeg_size(data):
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1; continue
        marker = data[i+1]
        if marker in (0xC0,0xC1,0xC2):
            h,w = struct.unpack(">HH", data[i+5:i+9]); return w,h
        if marker in (0xD8,0x01) or 0xD0 <= marker <= 0xD9:
            i += 2; continue
        length = struct.unpack(">H", data[i+2:i+4])[0]
        i += 2 + length
    return None

def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n": return None
    return struct.unpack(">II", data[16:24])

def validate(data, label):
    assert 0 < len(data) <= MAX_BYTES, f"{label}: {len(data)} bytes over 1 MiB"
    dims = png_size(data) or jpeg_size(data)
    assert dims == (SIZE, SIZE), f"{label}: dims {dims} != 1024x1024"
    return dims

def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    validate(data, "shipped entry.png")          # first pass: source
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    tmp = out_dir / ".entry.png.tmp"  # finisher: atomic, no partial reads
    tmp.write_bytes(data)
    os.replace(tmp, out)
    written = out.read_bytes()
    assert written == data, "written bytes differ from shipped bytes"
    validate(written, "/output/entry.png")       # second pass: written file
    assert out.stat().st_size == len(data), "output size drifted after write"
    print(f"OK {out} {len(written)} bytes 1024x1024")

if __name__ == "__main__":
    main()
