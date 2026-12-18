#!/usr/bin/env python3
"""CPU/CIA model checks for FIRE to native RETURN in TEST483."""
from pathlib import Path
import argparse
from test_test481 import CIA, MPU, step, key_dispatch, menu, irq_fast

def run_return(mem,limit=15,last=7,delay=7):
    for a,v in [(2,5),(3,40),(0xd017,3),(0xd01d,last),(0xd010,delay),(0x0115,limit),(0x0156,0xc4)]:mem[a]=v
    m=MPU(memory=mem);m.sp=0xf8;m.x=2;m.p=0x20;m.stPushWord(0x1fff);m.pc=0xca52
    for _ in range(1000):
        if m.pc in [0x3262,0x2000]:
            assert mem.ddra==255 and mem.ddrb==0 and not m.p&4
            return (m.pc,m.a,m.x,m.y,m.sp,mem[2],mem[0xd017],mem[0xd01d],mem[0xd010])
        step(m)
    raise AssertionError(f'Unexpected dispatch {m.pc:04x}')

def run(old,new):
    assert key_dispatch(CIA(old,p1=0x0f))==13
    assert key_dispatch(CIA(old,p2=0x0f)) is None
    enter=run_return(CIA(new,keys=[(0,1)]))
    assert enter[0]==0x3262 and enter[5:7]==(5,3)
    for port in (1,2):
        state={'p'+str(port):0x0f}
        assert key_dispatch(CIA(new,**state))==6
        assert run_return(CIA(new,**state))==enter
        assert run_return(CIA(new,**state),limit=6)==run_return(CIA(new,keys=[(0,1)]),limit=6)
        for limit in range(6):
            assert run_return(CIA(new,**state),limit=limit)[0]==0x2000
        assert run_return(CIA(new,**state),last=0,delay=7)[0]==0x2000
        for d in (0x1e,0x1d):
            arg={'p'+str(port):d}
            for pos,offs in [(0,0),(0,1),(5,1),(14,25)]:
                for calls in (1,17,60):
                    assert menu(CIA(new,**arg),pos=pos,offs=offs,calls=calls)==menu(CIA(old,**arg),pos=pos,offs=offs,calls=calls)
        for k in range(32):
            if k==0x0f:continue
            arg={'p'+str(port):k}
            assert key_dispatch(CIA(new,**arg))==key_dispatch(CIA(old,**arg)),(port,hex(k))
    assert key_dispatch(CIA(new,p1=0x0f,p2=0x1e))==1
    assert key_dispatch(CIA(new,p2=0x0f,p1=0x1d))==0
    for state in (0x1b,0x17,0x0b,0x07):
        assert menu(CIA(new,p1=state),calls=60)==(5,1)
    joy_old=bytearray(old);joy_new=bytearray(new)
    for p in (joy_old,joy_new):
        p[0xc7e8:0xc808]=p[0x960d:0x962d];p[0xceff]=0xdf
    for port in (1,2):
        assert key_dispatch(CIA(joy_new,**{'p'+str(port):0x0f}))==6
        for k in range(32):
            if k==0x0f:continue
            arg={'p'+str(port):k}
            assert key_dispatch(CIA(joy_new,**arg))==key_dispatch(CIA(joy_old,**arg)),(port,hex(k))
    assert not irq_fast(CIA(new,p1=0x1d))
    assert irq_fast(CIA(new,keys=[(7,1)]))
    assert irq_fast(CIA(joy_new,keys=[(7,5)]))
    for a,b in [(0x4100,0x41ca),(0x4200,0x4300),(0x4345,0x4366),(0x9000,0xe000),(0xeb90,0xec00)]:
        assert new[a:b]==old[a:b]
    print('PASS: FIRE both ports reaches the exact native RETURN handoff; disabled menu, debounce, vertical/guard, joystick combos, IRQ and PMAP')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('old',type=Path);p.add_argument('new',type=Path);a=p.parse_args()
    run(a.old.read_bytes(),a.new.read_bytes())
