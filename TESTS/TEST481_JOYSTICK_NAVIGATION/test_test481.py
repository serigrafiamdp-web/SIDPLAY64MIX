#!/usr/bin/env python3
"""Run real native menu/IRQ machine code under py65 with a CIA matrix model.
This is not a VIC/CIA timing, IRQ audio or emulator integration test."""
from pathlib import Path
from py65.devices.mpu6502 import MPU
import argparse
class CIA:
    def __init__(self,ram,p1=0x1f,p2=0x1f,keys=()):
        self.ram=bytearray(ram);self.p1=p1|0xe0; self.p2=p2|0xe0;self.keys=keys
        self.pra=0xff;self.prb=0xff;self.ddra=0xff;self.ddrb=0
    def __getitem__(self,a):
        if a==0xdc00:return ((self.pra&self.ddra)|(~self.ddra&255))&self.p2
        if a==0xdc01:
            pa=self[0xdc00];pb=self.p1&((self.prb&self.ddrb)|(~self.ddrb&255))
            for row,col in self.keys:
                if not pa&(1<<row):pb&=~(1<<col)
            return pb
        if a==0xdc02:return self.ddra
        if a==0xdc03:return self.ddrb
        return self.ram[a]
    def __setitem__(self,a,v):
        if a==0xdc00:self.pra=v
        elif a==0xdc01:self.prb=v
        elif a==0xdc02:self.ddra=v
        elif a==0xdc03:self.ddrb=v
        else:self.ram[a]=v
def step(m):
    if m.memory[m.pc]==0xa7: # NMOS undocumented LAX zp in original cursor-up path
        val=m.memory[m.memory[m.pc+1]];m.a=m.x=val;m.FlagsNZ(val);m.pc+=2
    else:
        assert m.disassemble[m.memory[m.pc]][0]!='???',hex(m.pc)
        m.step()
def menu(mem, pos=5, offs=1, last=7, delay=7, maxfile=40, calls=1, limit=15):
    for a,v in [(2,pos),(3,maxfile),(0xd017,offs),(0xd01d,last),(0xd010,delay),(0x0115,limit),(0x0156,0xc4)]:mem[a]=v
    for _ in range(calls):
        m=MPU(memory=mem);m.sp=0xf8;m.x=2;m.p=0x20;m.stPushWord(0x1fff);m.pc=0xca52
        for k in range(1000):
            if m.pc==0x2000:break
            step(m)
        else:raise AssertionError(f'bad menu return: {m.pc:04x}')
        assert m.sp==0xf8 and mem.ddra==255 and mem.ddrb==0
        assert not m.p&4,'IRQ state not restored'
    return mem[2],mem[0xd017]
def key_dispatch(mem):
    mem[0x0115]=15;mem[0x0156]=0xc4
    m=MPU(memory=mem);m.sp=0xf8;m.stPushWord(0x1fff);m.pc=0xca52
    for k in range(1000):
        if m.pc==0xca88:return m.y
        if m.pc==0x2000:return None
        step(m)
    raise AssertionError('scan timeout')

def irq_fast(mem):
    m=MPU(memory=mem);m.pc=0xcef6
    for k in range(100):
        if m.pc in [0xcee4,0xcf02]:return m.pc==0xcee4
        step(m)
    raise AssertionError('IRQ timeout')
def run(base,patch):
    for port in [1,2]:
        for direction,expected in [(0x1e,(4,1)),(0x1d,(6,1))]:
            state={'p'+str(port):direction}
            assert menu(CIA(patch,**state))==expected
        assert menu(CIA(patch,**{'p'+str(port):0x1e}),pos=0,offs=1)==(0,0)
        assert menu(CIA(patch,**{'p'+str(port):0x1e}),pos=0,offs=0)==(0,0)
        assert menu(CIA(patch,**{'p'+str(port):0x1d}),pos=14,offs=1)==(14,2)
        assert menu(CIA(patch,**{'p'+str(port):0x1d}),pos=14,offs=25,maxfile=40)==(14,25)
        assert menu(CIA(patch,**{'p'+str(port):0x1d}),calls=15)==(6,1)
        assert menu(CIA(patch,**{'p'+str(port):0x1d}),calls=17)==(7,1)
    assert menu(CIA(patch))==(5,1)
    assert menu(CIA(patch,keys=[(0,7)]))==menu(CIA(base,keys=[(0,7)]))==(6,1)
    assert menu(CIA(patch,keys=[(0,7),(6,4)]))==menu(CIA(base,keys=[(0,7),(6,4)]))==(4,1)
    assert menu(CIA(patch,p2=0x1e),limit=0)==(5,1)
    assert irq_fast(CIA(base,p1=0x1d)) # existing bug
    assert not irq_fast(CIA(patch,p1=0x1d))
    assert irq_fast(CIA(base,keys=[(7,1)])) and irq_fast(CIA(patch,keys=[(7,1)]))
    assert not irq_fast(CIA(patch))
    # RETURN, SPACE, horizontal cursor and manual mode use original key dispatch.
    for keys in [[(0,1)],[(7,4)],[(0,2)],[(4,4)],[(0,2),(6,2)]]:
        assert key_dispatch(CIA(patch,keys=keys))==key_dispatch(CIA(base,keys=keys))
    # Nonvertical joystick combinations fall through unchanged in both input modes.
    for port in [1,2]:
        for state in [0x1b,0x17,0x0f,0x1a,0x19,0x0e,0x0d]:
            arg={'p'+str(port):state}
            assert key_dispatch(CIA(patch,**arg))==key_dispatch(CIA(base,**arg))
    joy_base=bytearray(base);joy_patch=bytearray(patch)
    for p in [joy_base,joy_patch]:p[0xc7e8:0xc808]=p[0x960d:0x962d]
    for state in [0x1b,0x17,0x0f,0x0e,0x0d]:
        assert key_dispatch(CIA(joy_patch,p1=state))==key_dispatch(CIA(joy_base,p1=state))
    # JOYSTICK mode uses CBM instead of CTRL to fast-forward.
    joy=bytearray(patch);joy[0xceff]=0xdf
    assert irq_fast(CIA(joy,keys=[(7,5)]))
    assert not irq_fast(CIA(joy,p1=0x1d))
    print('PASS: both joystick ports, native bounds and repeat, original keyboard arrows, IRQ CTRL/CBM conflict.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('patched',type=Path);a=p.parse_args()
    run(a.base.read_bytes(),a.patched.read_bytes())
