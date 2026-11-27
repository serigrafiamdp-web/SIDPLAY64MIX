#!/usr/bin/env python3
"""Rebuild TEST94 from exact TEST93 PRG, optionally patch exact TEST93 D81."""
from pathlib import Path
import hashlib,sys
def sha(b):return hashlib.sha256(b).hexdigest()
def build(p):
    assert sha(p)=='3fd2d0eafbb9e4ac7debce714af1be6c715f91d780cb9fb1a707efc0fb536b2d'
    p=bytearray(p)
    def put(a,b):
        o=14758+a-0x4200
        p[o:o+len(b)]=b
    assert p[14755:14758]==bytes.fromhex('4c6042')
    for a,b in [(0x57,0x60),(0xae,0xc0),(0xd0,0xe0),(0xed,0x100)]:
        assert not any(p[14758+a:14758+b])
    install=bytearray()
    for value,addresses in [(0x20,[0xc916,0xc991]),(0x42,[0xc918,0xc993,0x3050,0x39c9]),(0x90,[0xc917]),(0xc0,[0xc992]),(0xea,[0xc919,0xc994,0xc995]),(0xd0,[0x304f]),(0xd6,[0x39c8])]:
        install.extend([0xa9,value])
        for a in addresses:install.extend([0x8d,a&255,a>>8])
    install.extend(bytes.fromhex('4ce042'))
    put(0x4257,install.ljust(0x39,b'\0'))
    put(0x42d0,bytes.fromhex('20ed424c1e0120ed424c1a3a'))
    put(0x42ed,bytes.fromhex('0878ad0130f00aa50148a93585014cae422860'))
    put(0x42ae,bytes.fromhex('ad03301869018d17d0a90085026885012860'))
    p[14756]=0x57
    assert sha(p)=='412319b4a2b96dfe9a5ffc47d46bde55d6a08d5f8524af80d5d7e83eae427f7f'
    return bytes(p)
def patch_disk(raw,p):
    assert sha(raw)=='27b1b98bb9029101c192e3f9741247acd15e6654f5a90ed764c973e6d7e0634d'
    d=bytearray(raw);o=((40-1)*40+3)*256
    assert d[o+5:o+21].rstrip(b'\xa0')==b'00player.prg'
    t,s=d[o+3:o+5];chain=[]
    while t:
        o=((t-1)*40+s)*256;assert o not in chain;chain.append(o);t,s=d[o:o+2]
    assert len(chain)==60 and (len(chain)-1)*254+s-1==len(p)
    for i,o in enumerate(chain):
        c=p[i*254:(i+1)*254];d[o+2:o+2+len(c)]=c
    assert sha(d)=='786cba3111091dfc113d679d08d05c74db24e7550f5aa6a70c47c1bb8a055ca9'
    return bytes(d)
if __name__=='__main__':
    base,out=map(Path,sys.argv[1:3]);p=build(base.read_bytes());out.write_bytes(p);print('PRG',sha(p))
    if len(sys.argv)>3:
        d=patch_disk(Path(sys.argv[3]).read_bytes(),p);out.with_suffix('.d81').write_bytes(d);print('D81',sha(d))
