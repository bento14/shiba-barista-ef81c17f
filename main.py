#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint entry, v2.

Writes the shipped picture to /output/entry.png and validates it against
the gate: a whole PNG or JPEG, at most 1 MiB, exactly 1024x1024.
v2 keeps v1 polished CGI craft and replaces the generic heart-rosetta
with latte art shaped as a tiny Shiba face -- the dog pouring a portrait
of itself -- so humor and latte-art clarity read in under two seconds.
JPEG-encoded (explicitly allowed by the gate), well under 1 MiB.
"""
import os, struct
from pathlib import Path
MAX_BYTES = 1_048_576
SIZE = 1024
def jpeg_size(data):
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1; continue
        marker = data[i+1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i+5:i+9]); return w, h
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            i += 2; continue
        i += 2 + struct.unpack(">H", data[i+2:i+4])[0]
    return None
def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n": return None
    return struct.unpack(">II", data[16:24])
def validate(data, label):
    # Finisher second pass: name the format explicitly, so a file that is
    # neither PNG nor JPEG fails here with a clear reason instead of
    # falling through to a bare dimension mismatch.
    assert 0 < len(data) <= MAX_BYTES, f"{label}: {len(data)} bytes over 1 MiB"
    dims = png_size(data)
    fmt = "PNG"
    if dims is None:
        dims, fmt = jpeg_size(data), "JPEG"
    assert dims is not None, f"{label}: not a whole PNG or JPEG"
    assert dims == (SIZE, SIZE), f"{label}: {fmt} dims {dims} != 1024x1024"
    return dims
def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    validate(data, "shipped entry.png")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    out.write_bytes(data)
    written = out.read_bytes()
    assert written == data, "written bytes differ from shipped bytes"
    validate(written, "/output/entry.png")
    print(f"OK {out} {len(written)} bytes 1024x1024")
if __name__ == "__main__":
    main()
