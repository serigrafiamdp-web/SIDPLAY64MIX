#!/usr/bin/env python3
"""Rebuild exact TEST89 PRG from approved TEST84B. Optional reference D81 (TEST88B) creates exact TEST89 disk.
Usage: python rebuild_frozen.py [reference.d81]
Run from any directory. The approved master is taken from the repository.
"""
import base64, hashlib, sys
from pathlib import Path
def sha(b): return hashlib.sha256(b).hexdigest()
here=Path(__file__).resolve().parent
master=(here.parent.parent/'MASTERS/2026-11-27_TEST84B_MASTER/00player.prg').read_bytes()
assert sha(master)=='35ace8800077adf6d3479d8e738094f9cfba769547328881212a1e8b01cd4d93'
payload=base64.b64decode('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',validate=True)
prg=master[:13221]+payload
assert sha(prg)=='f38dbc4bf3ab3a0aea812341ed5d4e1d0e5a81e5186d4d226673997e75a1876c'
out=Path('SIDPLAY64MIX_TEST89_MASTER_DUAL_SELECTORS.prg')
out.write_bytes(prg)
print('PASS PRG:',sha(prg))
if len(sys.argv)>1:
    disk=bytearray(Path(sys.argv[1]).read_bytes())
    assert sha(disk)=='9bbd5791463cd468e1b726729aa71e072640eb2be8eb9b3d1c62a68654f8c0b4'
    def sec(t,s): return ((t-1)*40+s)*256
    o=sec(40,3)
    assert bytes(disk[o+5:o+21]).rstrip(b'\xa0')==b'00player.prg'
    t,s=disk[o+3:o+5]
    chain=[]
    while t:
        o=sec(t,s); assert o not in chain
        chain.append(o); t,s=disk[o:o+2]
    assert len(chain)==60
    for i,o in enumerate(chain):
        chunk=prg[i*254:(i+1)*254]
        disk[o+2:o+256]=chunk.ljust(254,b'\0')
        if i==len(chain)-1: disk[o+1]=len(chunk)+1
    assert sha(disk)=='4396074a626b86d037585441c9f46e4e3cc233eedee5ebc1178326d9e36758a0'
    out.with_suffix('.d81').write_bytes(disk)
    print('PASS D81:',sha(disk))
