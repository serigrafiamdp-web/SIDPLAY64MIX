#!/usr/bin/env python3
"""TEST93: hide launcher from viewport; preserve internal indices. Experimental.
Usage: python TESTS/TEST93/rebuild.py TEST92.prg TEST93.prg [TEST92.d81]
"""
from pathlib import Path
import hashlib, sys
SHA='b718b6a3efdb59d8993f5132cbbcb4c84a1aa2f110ab1591553f391198dfd1db'
D81_SHA='42d9fce46b4c6e50a62fda11176258c383e49e3c10a46f46a3be1ffd483d78d0'
def sha(b): return hashlib.sha256(b).hexdigest()
def build(p):
    assert sha(p)==SHA and len(p)==15014
    p=bytearray(p)
    assert p[14755:14758]==bytes.fromhex('4ce042')
    def helper(addr,code):
        o=14758+addr-0x4200
        assert not any(p[o:o+len(code)])
        p[o:o+len(code)]=code
    patches=[(0xc916,bytes.fromhex('209042ea')),(0xc991,bytes.fromhex('20c042eaea'))]
    installer=bytearray()
    for addr,data in patches:
        for i,b in enumerate(data):
            a=addr+i;installer.extend([0xa9,b,0x8d,a&255,a>>8])
    installer.extend(bytes.fromhex('4ce042'))
    assert len(installer)==48
    helper(0x4260,installer)
    helper(0x4290,bytes.fromhex('a936850108a503c902900fad17d0d00aee17d0a502f003c602ea28a93660'))
    helper(0x42c0,bytes.fromhex('ad34dfc90fb005186d35df1860'))
    p[14756]=0x60
    assert sha(p)=='3fd2d0eafbb9e4ac7debce714af1be6c715f91d780cb9fb1a707efc0fb536b2d'
    return bytes(p)
def patch_disk(d,p):
    assert sha(d)==D81_SHA
    d=bytearray(d);o=((40-1)*40+3)*256
    assert d[o+5:o+21].rstrip(b'\xa0')==b'00player.prg'
    t,s=d[o+3:o+5];chain=[]
    while t:
        o=((t-1)*40+s)*256;assert o not in chain;chain.append(o);t,s=d[o:o+2]
    assert len(chain)==60 and (len(chain)-1)*254+s-1==len(p)
    for i,o in enumerate(chain):
        c=p[i*254:(i+1)*254];d[o+2:o+2+len(c)]=c
    assert sha(d)=='27b1b98bb9029101c192e3f9741247acd15e6654f5a90ed764c973e6d7e0634d'
    return bytes(d)
if __name__=='__main__':
    base=Path(sys.argv[1]);out=Path(sys.argv[2]);p=build(base.read_bytes());out.write_bytes(p);print('PRG',sha(p))
    if len(sys.argv)>3:
        d=patch_disk(Path(sys.argv[3]).read_bytes(),p);out.with_suffix('.d81').write_bytes(d);print('D81',sha(d))
