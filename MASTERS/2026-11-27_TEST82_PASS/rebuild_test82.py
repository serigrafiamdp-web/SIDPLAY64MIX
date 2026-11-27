#!/usr/bin/env python3
"""Reproduce the exact approved TEST82 launcher from the pinned TEST59 PRG."""
import argparse
import base64
import hashlib
from pathlib import Path

BASE = "bfaac11797663c3bc98ed84da99c0b17b81530b1228c7b974d739e5deab52bc1"
FINAL = "6c98d12a70bffde854aa2e6eaecf9d30eb2a3a6959ece33fb6cbef762272c773"
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("base", type=Path, nargs="?", default=Path(__file__).with_name("base_test59.prg"))
    p.add_argument("output", type=Path, nargs="?", default=Path("TEST82_rebuilt.prg"))
    args = p.parse_args()
    data = bytearray(args.base.read_bytes())
    if len(data) != 13221 or hashlib.sha256(data).hexdigest() != BASE:
        raise SystemExit("Wrong TEST59 base")
    for i, old, new in [(14,120,76),(15,238,164),(16,48,59),(17,208,234),(293,144,4)]:
        if data[i] != old:
            raise SystemExit("Unexpected base byte")
        data[i] = new
    data += base64.b64decode(Path(__file__).with_name("test82_append.b64").read_text().strip(), validate=True)
    if len(data) != 14665 or hashlib.sha256(data).hexdigest() != FINAL:
        raise SystemExit("Rebuilt launcher hash mismatch")
    args.output.write_bytes(data)
    print("PASS:", FINAL, args.output)
if __name__ == "__main__":
    main()
