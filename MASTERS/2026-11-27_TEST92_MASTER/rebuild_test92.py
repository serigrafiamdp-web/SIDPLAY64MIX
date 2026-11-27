#!/usr/bin/env python3
"""Rebuild the approved TEST92 PRG; optionally patch/verify an exact reference D81."""
import argparse
import base64
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRG_SHA = 'b718b6a3efdb59d8993f5132cbbcb4c84a1aa2f110ab1591553f391198dfd1db'
MASTER84_SHA = '35ace8800077adf6d3479d8e738094f9cfba769547328881212a1e8b01cd4d93'
D81_SHA = '42d9fce46b4c6e50a62fda11176258c383e49e3c10a46f46a3be1ffd483d78d0'
REFERENCE_SHA = {
    '9bbd5791463cd468e1b726729aa71e072640eb2be8eb9b3d1c62a68654f8c0b4', # TEST88B
    '02d42f515368fe93d024969559fcbc6dd14dfb8d7b5ef11d674d19c101878c39', # TEST90
    '61913c908f1c969f3ee8cda490da073d87d7388d42033c4a986e652658ff8e27', # TEST91
    D81_SHA,
}
def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, message):
    if not ok:
        raise SystemExit(message)

def rebuild(master):
    require(sha(master) == MASTER84_SHA, 'Wrong TEST84B master')
    tail = base64.b64decode((HERE / 'test92_append.b64').read_text().strip(), validate=True)
    prg = master[:13221] + tail
    require(len(prg) == 15014 and sha(prg) == PRG_SHA, 'PRG hash mismatch')
    require(prg == (HERE / '00player.prg').read_bytes(), 'Frozen PRG mismatch')
    return prg

def patch_disk(raw, prg):
    require(len(raw) == 819200 and sha(raw) in REFERENCE_SHA, 'Wrong reference D81')
    disk = bytearray(raw)
    def sec(t, s):
        require(1 <= t <= 80 and 0 <= s < 40, 'Invalid D81 sector')
        return ((t - 1) * 40 + s) * 256
    o = sec(40, 3)
    require(disk[o+5:o+21].rstrip(b'\xa0') == b'00player.prg', 'Wrong directory entry')
    t, s = disk[o+3:o+5]
    chain = []
    while t:
        o = sec(t, s)
        require(o not in chain, 'Cyclic file chain')
        chain.append(o)
        t, s = disk[o:o+2]
    require(len(chain) == 60 and (len(chain)-1)*254+s-1 == len(prg), 'Wrong PRG chain')
    for i, o in enumerate(chain):
        chunk = prg[i*254:(i+1)*254]
        disk[o+2:o+2+len(chunk)] = chunk
    require(sha(disk) == D81_SHA, 'Output D81 hash mismatch')
    return disk

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base', type=Path, default=HERE.parent / '2026-11-27_TEST84B_MASTER' / '00player.prg')
    p.add_argument('--disk', type=Path, help='Exact TEST88B, TEST90, TEST91 or TEST92 D81')
    p.add_argument('--out', type=Path, default=Path('reconstructed_TEST92'))
    a = p.parse_args()
    prg = rebuild(a.base.read_bytes())
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / '00player.prg').write_bytes(prg)
    print('PASS PRG', sha(prg))
    if a.disk:
        d = patch_disk(a.disk.read_bytes(), prg)
        (a.out / 'SIDPLAY64MIX_TEST92_STEADY_SELECTORS.d81').write_bytes(d)
        print('PASS D81', sha(d))

if __name__ == '__main__':
    main()
