#!/usr/bin/env python3
"""CPU-only regression using real D81 PMAP/SID bytes; SID PLAY callback
simulates only the volume store (no complete audio, VIC/CIA emulation)."""
from pathlib import Path
from py65.devices.mpu6502 import MPU
from test_test481 import CIA,menu,key_dispatch,irq_fast
from test_test483 import run_return
from struct import unpack_from
import sys, binascii
def read_disk(disk):
    def sec(t,s):return ((t-1)*40+s)*256
    t,s=40,3
    out={}
    while t:
        o=sec(t,s)
        for i in range(8):
            j=o+i*32
            if not disk[j+2]:continue
            n=disk[j+5:j+21].rstrip(b'\xa0').decode('latin1')
            tt,ss=disk[j+3:j+5];data=bytearray();chain=[]
            while tt:
                k=sec(tt,ss);tt,ss=disk[k:k+2]
                end=k+256 if tt else k+ss+1
                data+=disk[k+2:end];chain.append((k+2,end))
            out[n]=(bytes(data),chain)
        t,s=disk[o:o+2]
    return out
def fade(ram,idx,sid,record,automatic,elapsed):
    site,duration,fade_time,method,entry,reserved=record
    assert idx==entry and fade_time==8 and method==1
    off=int.from_bytes(sid[6:8],'big')
    addr=int.from_bytes(sid[8:10],'big')
    if not addr:addr=int.from_bytes(sid[off:off+2],'little');off+=2
    mem=list(ram);mem[addr:addr+len(sid)-off]=sid[off:]
    original=mem[site:site+3]
    assert original in ([0x8d,0x18,0xd4],[0x9d,0,0xd4]),(idx,hex(site),original)
    def bcd(x):return (x//10)*16+x%10
    mem[0x3003]=idx;mem[0x4365]=mem[0x4364]
    mem[0x40e6]=0 if automatic else 1
    mem[0x40e7]=mem[0x40e8]=0
    mem[0x3001]=1;mem[0x0159]=1
    mem[0x013b]=3;mem[0x013c]=0x10
    for a,v in zip([0x116,0x117,0x119,0x11a],f'{duration//60:02}{duration%60:02}'):
        mem[a]=ord(v)
    seconds=duration-8+elapsed if automatic else elapsed
    mem[0xdc0b]=0;mem[0xdc0a]=bcd(seconds//60);mem[0xdc09]=bcd(seconds%60);mem[0xdc08]=0
    m=MPU(memory=mem);m.sp=0xf8;m.p=0x20;m.stPushWord(0x1fff);m.pc=0x4072
    called=False; patched=False
    for _ in range(2000):
        if m.pc==0x2000:break
        if m.pc==0x013a:
            assert not called;called=True
            if mem[site:site+3]==[0x20,0x91,0x3b]:
                patched=True;m.a=0xaf;m.x=0x18;m.pc=site
                continue
            mem[0xd418]=0xaf;m.pc=(m.stPopWord()+1)&65535;continue
        if patched and m.pc==site+3:
            m.pc=(m.stPopWord()+1)&65535;continue
        assert m.disassemble[mem[m.pc]][0]!='???',hex(m.pc)
        m.step()
    else:raise AssertionError(hex(m.pc))
    assert called and mem[site:site+3]==original and m.sp==0xf8
    return mem[0xd418],mem[0x3bc6],patched

def compare_joystick(old,new):
    for joy in (False,True):
        a,b=bytearray(old),bytearray(new)
        if joy:
            for p in (a,b):
                p[0xc7e8:0xc808]=p[0x960d:0x962d];p[0xceff]=0xdf
        enter=run_return(CIA(b,keys=[(0,1)]))
        for port in (1,2):
            for state in range(32):
                kw={'p'+str(port):state}
                assert key_dispatch(CIA(a,**kw))==key_dispatch(CIA(b,**kw))
                assert irq_fast(CIA(a,**kw))==irq_fast(CIA(b,**kw))
            kw={'p'+str(port):0x0f}
            assert run_return(CIA(b,**kw))==run_return(CIA(a,**kw))
            assert run_return(CIA(b,**kw))[0]==0x3262
            if not joy: assert run_return(CIA(b,**kw))==enter
            for state in ((0x1e,0x1d) if joy else (0x1e,0x1d,0x1b,0x17,0x0b,0x07)):
                kw={'p'+str(port):state}
                for pos,offs in [(0,0),(0,1),(5,1),(14,25)]:
                    for calls in (1,17,60):
                        assert menu(CIA(a,**kw),pos=pos,offs=offs,calls=calls)==menu(CIA(b,**kw),pos=pos,offs=offs,calls=calls)
        if not joy: assert menu(CIA(b,p1=0x1b),calls=60)==(5,1)
    print('PASS both joystick ports: navigation, hold repeat, left guard, FIRE and IRQ in both modes')

def run(directory,disk):
    entries=read_disk(disk)
    pmap=entries['PLAYMAP.DAT'][0]
    assert binascii.crc_hqx(pmap[12:],0xffff)==int.from_bytes(pmap[8:10],'little')
    songs=[item[0] for name,item in entries.items() if name.lower().endswith('.sid')]
    records=[unpack_from('<HHBBBB',pmap,i) for i in range(12,len(pmap),8)]
    assert len(songs)==len(records)
    baseline=(directory/'test99.prg.ram').read_bytes()
    old=(directory/'SIDPLAY64MIX_TEST483_JOYSTICK_FIRE.prg.ram').read_bytes()
    new=(directory/'test484_actual.ram').read_bytes()
    assert baseline[0x4300:0x4380]==new[0x4300:0x4380]
    assert baseline[0x3b10:0x3b74]==new[0x3b10:0x3b74]
    assert not any(baseline[0x4380:0x43e3])
    failures=0;tests=0
    for i,(sid,record) in enumerate(zip(songs,records)):
        for auto in (False,True):
            for elapsed in (4,8):
                expected=fade(baseline,i,sid,record,auto,elapsed)
                actual=fade(new,i,sid,record,auto,elapsed)
                previous=fade(old,i,sid,record,auto,elapsed)
                assert expected==actual and actual[2] and actual[0]==(0xa0|actual[1]) and actual[0]<0xaf,(i,auto,elapsed,expected,actual)
                assert actual[1]==0 if elapsed==8 else 0<actual[1]<15
                tests+=1;failures+=previous!=expected
    print(f'PASS {tests} native fade cases ({len(songs)} tracks x manual/automatic x middle/end); TEST483 differs in {failures}')
    compare_joystick(old,new)
if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]).read_bytes())
