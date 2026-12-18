#!/usr/bin/env python3
"""CPU-only unpack/installer audit with mocked KERNAL file calls.
Supply optional valid PLAYMAP.DAT to exercise successfully read map."""
from py65.devices.mpu6502 import MPU
from pathlib import Path
import argparse
def decode(prg,playmap=None):
    m=MPU();m.memory[0x801:0x801+len(prg)-2]=prg[2:]
    m.pc=0x80d;m.sp=0xf8;m.p=0x20
    cursor=0
    for i in range(3000000):
        if m.pc==0x9000:
            print('Decoded to native init',i,'cycles',m.processorCycles,'PMAP reads',cursor)
            return bytes(m.memory)
        if m.pc in [0xffba,0xffbd,0xffcc,0xffc3,0xffc0,0xffc6,0xffcf,0xffb7]:
            if m.pc in [0xffc0,0xffc6]:
                if playmap is None:m.p|=1
                else:m.p&=~1
            elif m.pc==0xffcf:
                assert playmap is not None and cursor<len(playmap)
                m.a=playmap[cursor];cursor+=1
            elif m.pc==0xffb7:
                m.a=0x40 if playmap and cursor==len(playmap) else 0
            m.pc=(m.stPopWord()+1)&65535
            continue
        if m.pc==0:raise AssertionError('Unexpected BRK')
        assert m.disassemble[m.memory[m.pc]][0]!='???',(hex(m.pc),hex(m.memory[m.pc]))
        m.step()
    raise AssertionError('Decode timeout')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('prg',type=Path);p.add_argument('output',type=Path);p.add_argument('--map',type=Path);a=p.parse_args();a.output.write_bytes(decode(a.prg.read_bytes(),a.map.read_bytes() if a.map else None))
