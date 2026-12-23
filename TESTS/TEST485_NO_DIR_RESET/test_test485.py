#!/usr/bin/env python3
"""Native key/action CPU regression and actual UCTUMI fade checks."""
from pathlib import Path
import sys
from test_test481 import CIA,MPU,step,key_dispatch
from test_test483 import run_return
from test_test484 import compare_joystick,read_disk,fade
from struct import unpack_from

def action(ram,key,count=84,active=True,direct=True,keys=(),port=None,calls=1):
    kw={} if port is None else {'p'+str(port):0x0f}
    mem=CIA(ram,keys=keys,**kw)
    # Model the displayed directory, song index and current fade state.
    for a,v in [(2,5),(3,count),(0xd017,17),(0xd01d,7),(0xd010,7),(0x0115,15),
                (0x0156,0xc4),(0x3003,21),(0x3001,int(active)),(0x40e6,0)]:
        mem[a]=v
    before=tuple(mem[a] for a in (2,3,0xd017,0x3003,0x3001,0x40e6))
    for call in range(calls):
        m=MPU(memory=mem);m.sp=0xf8;m.p=0x20;m.x=2;m.y=key;m.stPushWord(0x1fff)
        m.pc=0xca88 if direct else 0xca52
        for _ in range(1000):
            if m.pc in (0x2000,0x3262,0x0121,0xffe7,0xc809,0xcd21):break
            step(m)
        else:raise AssertionError(hex(m.pc))
        if m.pc!=0x2000:return m.pc
        assert m.sp==0xf8
        assert tuple(mem[a] for a in (2,3,0xd017,0x3003,0x3001,0x40e6))==before
    return m.pc

def run(d, disk):
    old=(d/'test484_actual.ram').read_bytes();new=(d/'test485_actual.ram').read_bytes()
    for a,b in ((0x3b10,0x3b74),(0x4300,0x43e3),(0x4100,0x4200)):
        assert old[a:b]==new[a:b]
    assert [(i,old[i],new[i]) for i in range(0x9000,0xe000) if old[i]!=new[i]]==[(0xcb19,0x68,0x60),(0xcb28,0xa8,0x60)]
    for active in (True,False):
        for count in (0,84):
            assert action(old,4,count,active)==0x0121
            assert action(old,5,count,active)==0x3262
            for k in (4,5):
                assert action(new,k,count,active,calls=60)==0x2000
            for keys in ([(7,4)],[(0,0)]): # SPACE and DELETE physical keyboard matrix
                assert action(new,0,count,active,direct=False,keys=keys,calls=60)==0x2000
            for kw in ({'keys':[(0,1)]},{'port':1},{'port':2}):
                expected=0x3262 if count else 0x2000
                assert action(new,6,count,active,direct=False,**kw)==expected
                if count:assert action(old,6,count,active,direct=False,**kw)==expected
    for k in (4,5):
        joy=bytearray(new);joy[0xc7e8:0xc808]=joy[0x960d:0x962d];joy[0xceff]=0xdf
        assert action(joy,k,calls=60)==0x2000
    compare_joystick(old,new)
    entries=read_disk(disk);pmap=entries['PLAYMAP.DAT'][0]
    sids=[v[0] for k,v in entries.items() if k.lower().endswith('.sid')]
    records=[unpack_from('<HHBBBB',pmap,i) for i in range(12,len(pmap),8)]
    assert len(sids)==len(records)==84
    for i,(sid,rec) in enumerate(zip(sids,records)):
        for auto in (False,True):
            for t in (4,8):
                a=fade(old,i,sid,rec,auto,t);b=fade(new,i,sid,rec,auto,t)
                assert a==b and b[2] and b[0]==(0xa0|b[1]) and b[0]<0xaf
    print('PASS: SPACE/DELETE short and held, playing/idle/empty; ENTER and FIRE valid selection only; 336 native fade cases unchanged')
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]).read_bytes())
