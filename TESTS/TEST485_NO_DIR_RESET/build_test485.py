#!/usr/bin/env python3
"""Rebuild TEST485: preserve TEST484 fade restoration and disable directory reload actions."""
import argparse, hashlib, re
from pathlib import Path
from py65.assembler import Assembler
from py65.devices.mpu6502 import MPU
A=Assembler(MPU())
BASE_SHA='090100aac04a5d2eff76e27597154a5a22c34133bf1892730c18b4734355ee55'
def assemble(src, org):
    lines=[x.split(';')[0].strip().upper() for x in src.strip().splitlines()]
    labels={}
    def pass_(resolve):
        pc=org; out=bytearray()
        for line in lines:
            if not line:continue
            if line.endswith(':'):
                if not resolve: labels[line[:-1]]=pc
                continue
            op, _, arg=line.partition(' ')
            if arg in labels or re.fullmatch('[A-Z][A-Z0-9_]*',arg) and arg!='A':
                arg=f'${labels[arg] if resolve else pc:04X}'
            b=A.assemble((op+' '+arg).strip(),pc)
            out.extend(b);pc+=len(b)
        return out
    pass_(False)
    return pass_(True),labels

# Enter via $CA52 with the native menu's A/X/Y conventions.
# CIA1 PRA and PRB are temporarily inputs. Only pure vertical directions
# are recognized first; a guard maps pure FIRE and suppresses keyboard ghosts.
SCAN='''
PHP
SEI
LDY #$00
STY $DC02
STY $DC03
INY
LDA $DC00
AND #$1F
CMP #$1E
BEQ FOUND
CMP #$1D
BEQ DOWN
LDA $DC01
AND #$1F
CMP #$1E
BEQ FOUND
CMP #$1D
BEQ DOWN
NORMAL:
JMP $41CA
DISABLED:
JMP $FFFF
NOP
NOP
NOP
NOP
DOWN:
DEY
FOUND:
CPY $0115
BCC VALID
BEQ VALID
BCS DISABLED
VALID:
LDA #$FF
STA $DC00
STA $DC02
PLP
JMP $CA88
'''
# In keyboard mode, joystick 1 down is also $FD on PRB. Distinguish
# actual CTRL on row 7 from a joystick grounding PB1 with all rows high.
# Preserve the native CMP operand (also changed by init_joyport1).
IRQ='''
LDX #$7F
STX $DC00
LDA $DC01
CMP #$FD
BNE EXIT
LDA #$FF
STA $DC00
LDA $DC01
AND #$02
EOR #$FF
STX $DC00
EXIT:
JMP $CEFE
'''
# Preserve TEST482 keyboard horizontal filter and add pure FIRE in either
# port, using the native RETURN key index (6). Vertical input keeps priority.
# Joystick+FIRE combinations still use the original JOYSTICK mode table.
# $41C9 is the preceding string terminator; the guard occupies only $41CA-$41FF.
GUARD='''
LDA $DC00
AND #$1F
CMP #$0F
BEQ FIRE
LDA $DC01
AND #$1F
CMP #$0F
BEQ FIRE
AND #$0C
CMP #$0C
BEQ KEYS
LDA $CEFF
CMP #$FD
BNE KEYS
NO_KEY:
LDY #$FF
STY $DC02
PLP
JMP $CA7F
FIRE:
LDY #$06
JMP $43B0
KEYS:
LDY #$FF
STY $DC02
PLP
JMP $CA5B
'''
guard, glabels = assemble(GUARD,0x41ca)
assert len(guard)<=0x36
scan, slabels = assemble(SCAN.replace('$FFFF',f'${glabels["NO_KEY"]:04X}'),0x4380)
assert slabels['FOUND']==0x43b0
irq_at=0x4380+len(scan)
irq, _ = assemble(IRQ,irq_at)
resident=scan+irq
assert len(resident)==0x63 and irq_at==0x43c5,(len(scan),len(irq))
# Keep the entire 100-entry PMAP high table ($4300-$4363), count/index
# ($4364/$4365) and timer helper ($4366-$4374) untouched.
assert 0x4380>0x4374 and 0x4380+len(resident)<=0x4400
def absaddr(a):return bytes([a&255,a>>8])
def build(base):
    assert hashlib.sha256(base).hexdigest()==BASE_SHA
    p=bytearray(base)
    def off(a):return 2+a-0x0801
    # Original staged installer ends by jumping to $4257.
    assert p[off(0x4641):off(0x4644)]==bytes.fromhex('4c5742')
    p[off(0x4641):off(0x4644)]=bytes.fromhex('4c00ed')
    # The bootstrap stage originally jumps directly to unpacker.
    assert p[off(0x4666):off(0x4669)]==bytes.fromhex('4c1108')
    p[off(0x4666):off(0x4669)]=bytes.fromhex('4c6946')
    # Build transient post-decrunch installer in RAM under KERNAL.
    # The frozen TEST99 boot uses $EC00 for its preceding installer.
    install_src='''
LDX #$00
COPY:
LDA $FFFF,X
STA $4380,X
INX
CPX #$FF
BNE COPY
LDX #$00
COPYGUARD:
LDA $FFFF,X
STA $41CA,X
INX
CPX #$FF
BNE COPYGUARD
LDX #$02
PATCH:
LDA $FFFF,X
STA $CA52,X
LDA $FFFF,X
STA $CEF6,X
DEX
BPL PATCH
; Disable SPACE reload and DELETE/parent navigation. The empty-list
; RETURN branch also targets $CB19 and now safely returns.
LDA #$60
STA $CB19
STA $CB28
JMP $4257
'''
    install,_=assemble(install_src,0xed00)
    r_addr=0xed00+len(install)
    g_addr=r_addr+len(resident);h1=g_addr+len(guard);h2=h1+3
    install_src=install_src.replace('LDA $FFFF,X',f'LDA ${r_addr:04X},X',1).replace('#$FF',f'#${len(resident):02X}',1).replace('LDA $FFFF,X',f'LDA ${g_addr:04X},X',1).replace('#$FF',f'#${len(guard):02X}',1).replace('LDA $FFFF,X',f'LDA ${h1:04X},X',1).replace('LDA $FFFF,X',f'LDA ${h2:04X},X',1)
    install2,_=assemble(install_src,0xed00)
    assert len(install2)==len(install)
    staged=install2+resident+guard+bytes.fromhex('4c8043')+b'\x4c'+absaddr(irq_at)
    assert len(staged)<256
    # Pre-decrunch copy, preserving original register/flag state. All original
    # packed bytes and pre-map loader are untouched.
    boot_src='''
PHP
PHA
TXA
PHA
LDX #$00
LOOP:
LDA $FFFF,X
STA $ED00,X
INX
CPX #$FF
BNE LOOP
PLA
TAX
PLA
PLP
JMP $0811
'''
    boot,_=assemble(boot_src,0x4669)
    data=0x4669+len(boot)
    boot,_=assemble(boot_src.replace('$FFFF',f'${data:04X}').replace('#$FF',f'#${len(staged):02X}'),0x4669)
    p.extend(boot+staged)
    return p

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('base',type=Path);ap.add_argument('out',type=Path);args=ap.parse_args()
    p=build(args.base.read_bytes());args.out.write_bytes(p)
    print('TEST485',len(p),hashlib.sha256(p).hexdigest(),'resident',hex(0x4380),hex(0x4380+len(resident)-1),'IRQ',hex(irq_at))
