#!/usr/bin/env python3
"""Regression for the TEST481-confirmed CIA port-1 horizontal key ghost."""
from pathlib import Path
import argparse
from test_test481 import CIA, menu, key_dispatch, irq_fast

def run(old,new):
    # Actual TEST481 native scan dispatches port 1 LEFT as cursor-right.
    assert key_dispatch(CIA(old,p1=0x1b))==3
    print('Reproduced TEST481 left:',menu(CIA(old,p1=0x1b)))
    assert menu(CIA(old,p1=0x1b))!=(5,1)
    # All horizontal port-1 states in keyboard mode are suppressed.
    for state in range(32):
        if state&0xc!=0xc:
            assert key_dispatch(CIA(new,p1=state)) is None,hex(state)
            assert menu(CIA(new,p1=state),calls=60)==(5,1),hex(state)
        else:
            assert key_dispatch(CIA(new,p1=state))==key_dispatch(CIA(old,p1=state)),hex(state)
    # No change to both tested vertical paths, including repeat and boundaries.
    for port in [1,2]:
        for direction,expected in [(0x1e,(4,1)),(0x1d,(6,1))]:
            state={'p'+str(port):direction}
            assert menu(CIA(new,**state))==menu(CIA(old,**state))==expected
        for direction in (0x1e,0x1d):
            state={'p'+str(port):direction}
            for initial in [(0,0),(0,1),(14,1),(14,25),(5,1)]:
                for calls in [1,17,60]:
                    opts=dict(pos=initial[0],offs=initial[1],maxfile=40,calls=calls)
                    assert menu(CIA(new,**state),**opts)==menu(CIA(old,**state),**opts)
    # The true cursor-right, cursor-left, and other keyboard dispatches remain.
    for keys in [[(0,7)],[(0,7),(6,4)],[(0,2)],[(0,2),(6,2)],[(0,1)],[(7,4)],[(4,4)]]:
        assert key_dispatch(CIA(new,keys=keys))==key_dispatch(CIA(old,keys=keys))
    # Actual joystick mode keeps the original joystick table and combos.
    joy_old=bytearray(old);joy_new=bytearray(new)
    for p in [joy_old,joy_new]:
        p[0xc7e8:0xc808]=p[0x960d:0x962d];p[0xceff]=0xdf
    for state in range(32):
        assert key_dispatch(CIA(joy_new,p1=state))==key_dispatch(CIA(joy_old,p1=state)),hex(state)
    # IRQ correction from TEST481 remains byte-identical and functional.
    assert new[0x4345:0x4363]==old[0x4345:0x4363]
    assert not irq_fast(CIA(new,p1=0x1d))
    assert irq_fast(CIA(new,keys=[(7,1)]))
    assert irq_fast(CIA(joy_new,keys=[(7,5)]))
    # Both runtime native code and PMAP data are untouched.
    assert new[0x9000:0xe000]==old[0x9000:0xe000]
    assert new[0xeb90:0xec00]==old[0xeb90:0xec00]
    print('PASS: horizontal guard, sustained hold, vertical regression, keyboard and joystick modes, IRQ, PMAP')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('old',type=Path);p.add_argument('new',type=Path);a=p.parse_args()
    run(a.old.read_bytes(),a.new.read_bytes())
