#!/usr/bin/env python3
"""TEST95 phase A: reproduce the exact TEST94 reference fade map.
No native player patch; the resulting file is not consumed by TEST94.
"""
from pathlib import Path
import argparse, binascii, hashlib, struct
HEADER = struct.Struct("<4sBBBBHH")
ENTRY = struct.Struct("<HHBBBB")
def encode(entries):
    entries = list(entries)
    if not 1 <= len(entries) <= 100:
        raise ValueError("count")
    payload = b"".join(ENTRY.pack(*e) for e in entries)
    raw = HEADER.pack(b"PMAP", 1, ENTRY.size, len(entries), 0,
                      binascii.crc_hqx(payload, 0xffff), len(payload)) + payload
    decode(raw)
    return raw
def decode(raw):
    if len(raw) < HEADER.size:
        raise ValueError("short header")
    magic, version, stride, count, flags, crc, length = HEADER.unpack_from(raw)
    payload = raw[HEADER.size:]
    if (magic != b"PMAP" or version != 1 or stride != ENTRY.size
        or not 1 <= count <= 100 or flags or length != count * stride
        or len(payload) != length or binascii.crc_hqx(payload, 0xffff) != crc):
        raise ValueError("invalid header/length/crc")
    entries = list(ENTRY.iter_unpack(payload))
    for i, (address, seconds, fade, method, index, reserved) in enumerate(entries):
        if index != i or reserved or not 15 <= seconds <= 5999:
            raise ValueError("invalid entry")
        if method == 0:
            if address or fade:
                raise ValueError("invalid no-fade")
        elif method != 1 or not 0x1000 <= address <= 0x2ffd or fade not in (2, 8):
            raise ValueError("invalid fade")
    return entries
def reference(prg):
    if hashlib.sha256(prg).hexdigest() != "412319b4a2b96dfe9a5ffc47d46bde55d6a08d5f8524af80d5d7e83eae427f7f":
        raise ValueError("wrong TEST94 MASTER")
    high = set(prg[13607:13616])
    return encode((((0x10 if i in high else 0x11) << 8) | low, 185, 8, 1, i, 0)
                  for i, low in enumerate(prg[13507:13607]))
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("prg", type=Path)
    p.add_argument("--out", type=Path, default=Path("PLAYMAP.DAT"))
    a = p.parse_args()
    raw = reference(a.prg.read_bytes())
    a.out.write_bytes(raw)
    print("PASS", len(decode(raw)), "entries", len(raw), "bytes")
