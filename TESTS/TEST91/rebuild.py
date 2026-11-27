#!/usr/bin/env python3
"""TEST91: exact binary delta from TEST90; no change to boot installer.
Usage: python TESTS/TEST91/rebuild.py [TEST90.d81 or TEST90.prg]
If no argument, run from repository root after reconstructing TEST90 PRG.
"""
from pathlib import Path
import hashlib,sys
def sha(b):return hashlib.sha256(b).hexdigest()
p=Path(sys.argv[1] if len(sys.argv)>1 else 'SIDPLAY64MIX_TEST90_SAFE_BOOT_SELECTORS.prg')
b=p.read_bytes()
disk=None
if len(b)==819200:
    assert sha(b)=='02d42f515368fe93d024969559fcbc6dd14dfb8d7b5ef11d674d19c101878c39'
    disk=bytearray(b)
    def sec(t,s):return ((t-1)*40+s)*256
    o=sec(40,3);t,s=disk[o+3:o+5];chain=[];data=bytearray()
    while t:
        o=sec(t,s);assert o not in chain;chain.append(o);t,s=disk[o:o+2]
        data+=disk[o+2:o+256] if t else disk[o+2:o+s+1]
    b=bytes(data)
assert sha(b)=='3ed8ab21c488a3c218c17dfcd823884dfa9d91bac3d901dbc62d1e2a459d3174'
b=bytearray(b)
assert b[13883:13886]==bytes.fromhex('4c803b')
assert b[13915:13918]==bytes.fromhex('8dc63b')
b[13883:13886]=bytes.fromhex('4cb942')
b[13915:13918]=bytes.fromhex('20b242')
b[14758:14982]=bytes.fromhex('08788a489848d8a9368501a2ff206d42a2ff206d42a6028e0c42a907207042a2ff8e1142ad0130f03cad033018690138ed17d0aae00fb02d8e1142a904207042a5052903186d56018505208a428d5b42a9348501a00fb104297f098091048810f5a936850168a868aa28a93660ad7093e00fb01548bdc2428504bdd14209d8850568a00f91048810fb60ad0bdc48ae09dcac0adcad08dc68291fd00798d004e0059008adc1421003a980608a4a90f9a900608dc63b8dc14260a9ff8dc1424c803bff2a527aa2caf21a426a92bae20a325a010101010101020202020202030303')
assert sha(b)=='4021bbd837e3ab6c3ba92a35bf0dcc2824da8221ffe81830c46b56e2d2387fdc'
out=Path('SIDPLAY64MIX_TEST91_SLOW_PURPLE_BLINK.prg')
out.write_bytes(b)
print('PASS PRG',sha(b))
if disk is not None:
    for i,o in enumerate(chain):
        chunk=b[i*254:(i+1)*254]
        disk[o+2:o+2+len(chunk)]=chunk
    assert sha(disk)=='61913c908f1c969f3ee8cda490da073d87d7388d42033c4a986e652658ff8e27'
    out.with_suffix('.d81').write_bytes(disk)
    print('PASS D81',sha(disk))
