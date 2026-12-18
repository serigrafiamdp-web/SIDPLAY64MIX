#!/usr/bin/env python3
"""Build joystick test from frozen TEST99 (requires py65). No SID changes."""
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
# are recognized; nonvertical inputs use the existing key/joystick scanner.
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
LDY #$FF
STY $DC02
INY
PLP
JMP $CA5B
DOWN:
DEY
FOUND:
CPY $0115
BCC VALID
BEQ VALID
BCS NORMAL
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
scan, _ = assemble(SCAN,0x4300)
irq_at=0x4300+len(scan)
irq, _ = assemble(IRQ,irq_at)
resident=scan+irq
assert len(resident)<=0x65,(len(scan),len(irq))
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
STA $4300,X
INX
CPX #$FF
BNE COPY
LDX #$02
PATCH:
LDA $FFFF,X
STA $CA52,X
LDA $FFFF,X
STA $CEF6,X
DEX
BPL PATCH
JMP $4257
'''
    install,_=assemble(install_src,0xed00)
    r_addr=0xed00+len(install)
    h1=r_addr+len(resident);h2=h1+3
    install_src=install_src.replace('LDA $FFFF,X',f'LDA ${r_addr:04X},X',1).replace('#$FF',f'#${len(resident):02X}',1).replace('LDA $FFFF,X',f'LDA ${h1:04X},X',1).replace('LDA $FFFF,X',f'LDA ${h2:04X},X',1)
    install2,_=assemble(install_src,0xed00)
    assert len(install2)==len(install)
    staged=install2+resident+bytes.fromhex('4c0043')+b'\x4c'+absaddr(irq_at)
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
    print('TEST481',len(p),hashlib.sha256(p).hexdigest(),'resident',hex(0x4300),hex(0x4300+len(resident)-1),'IRQ',hex(irq_at))
