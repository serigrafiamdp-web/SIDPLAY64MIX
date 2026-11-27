#!/usr/bin/env python3
"""TEST92: single-pass native row coloring, no intentional blink.
Rebuild from exact TEST90 PRG or D81. VICE confirmation pending.
Hook native STX eorzp at $C971 rather than display tail $C9A7.
Preserve $38 RAM bank and original registers; select final reverse mask
before native filename output. Write each color cell once, no clear/repaint.
"""
import hashlib,sys
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
p=Path(sys.argv[1] if len(sys.argv)>1 else 'SIDPLAY64MIX_TEST90_SAFE_BOOT_SELECTORS.prg')
b=p.read_bytes();disk=None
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
assert b[14724:14758]==bytes.fromhex('a200bd00ea9d0042e8d0f7a9208da7c9a9008da8c9a9428da9c9a9ea8daac94ce042')
b[14724:14758]=bytes.fromhex('a200bd00ea9d0042e8d0f7a9208d71c9a9008d72c9a9428d73c9a9a08d74c94ce042')
b[14758:14982]=bytes.fromhex('08784898488e33dfad0130f01aad033018690138ed35df900ecd34dfd009a9808d33dfa904d00be080d004a907d003ad709348a5048d4942a505290309d88d4a42a936850168a00f9900008810faa938850168a8682860').ljust(224,b'\0')
assert sha(b)=='b718b6a3efdb59d8993f5132cbbcb4c84a1aa2f110ab1591553f391198dfd1db'
out=Path('SIDPLAY64MIX_TEST92_STEADY_SELECTORS.prg');out.write_bytes(b)
print('PASS PRG',sha(b))
if disk is not None:
    for i,o in enumerate(chain):
        chunk=b[i*254:(i+1)*254];disk[o+2:o+2+len(chunk)]=chunk
    assert sha(disk)=='42d9fce46b4c6e50a62fda11176258c383e49e3c10a46f46a3be1ffd483d78d0'
    out.with_suffix('.d81').write_bytes(disk)
    print('PASS D81',sha(disk))
