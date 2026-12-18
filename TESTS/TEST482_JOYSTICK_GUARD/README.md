# TEST482 — Joyport 1 horizontal ghost guard

Rico confirmed TEST481 vertical navigation PASS in VICE on 18 December 2026, then reported a remaining Joyport 1 LEFT problem (cursor jumped multiple list positions). TEST482 builds from the same exact TEST99 master via the TEST481 recipe and preserves its IRQ and vertical handlers.

## Fix

In keyboard mode, Joyport 1 LEFT grounds CIA1 PRB bit 2 ($FB), so the native matrix scanner mistakes it for cursor-right / page-down. RIGHT also grounds PRB bit 3 and can look like another key. TEST482 checks for either horizontal line while CIA1 both ports are inputs and suppresses the keyboard scan for that poll. The native no-key handler resets its repeat state. Actual keyboard input when joystick is neutral remains unchanged; physical JOYSTICK input mode preserves original configured left/right and combinations. Fire alone follows the original scan. Port 2 vertical and port 1 vertical retain TEST481 priority and behavior.

Only the previous NORMAL continuation at $4325–$432E changes to a JMP with padding; guard installed at unused $41D0–$41F2 of the already reserved $4100 page. The TEST481 IRQ routine at $4345–$4362 remains byte-identical. The original player/keyboard native code, fades, timers, PMAP, CIA fast-forward fix and supported bank range remain unchanged.

## Build/test

```
python -m pip install py65
python build_test482.py ../../MASTERS/2026-11-28_TEST99_PASS/00player.prg 00player.prg
python ../TEST481_JOYSTICK_NAVIGATION/decode_boot.py ../TEST481_JOYSTICK_NAVIGATION/00player.prg old.ram
python ../TEST481_JOYSTICK_NAVIGATION/decode_boot.py 00player.prg new.ram
PYTHONPATH=../TEST481_JOYSTICK_NAVIGATION python test_test482.py old.ram new.ram
```

CPU-only verification with and without valid 24-record PMAP reproduced old cursor jump from row 5 to 14, checked all 32 port-1 states, 60 held polls, both vertical ports and scroll bounds, keyboard keys, JOYSTICK mode table and original IRQ correction. Native RAM at $9000–$DFFF and PMAP data remain equal to TEST481. Rico confirmed TEST482 VICE PASS on 18 December 2026.

PRG size 16,188 bytes, SHA-256 `61b606a7865334b1ffefa34763383e66da42b366ca9d39fbda0ef9d5e2a5e787`.
Private TEST482 disk SHA-256 `4e3a6d6966d07adeaca3e96e381687f69208b28c10c972747be62a99eb897139`: identical extracted SID data and PLAYMAP.DAT to TEST481 with only the launcher changed; standard disk verification passed.

## VICE acceptance

Use keyboard mode, Joyport 1 mapped to host arrows. LEFT and RIGHT must not move the yellow menu cursor; hold them to verify no page jumps or unintended functions. UP/DOWN should continue to move normally. Repeat during playback and confirm Joyport 2 works as before. Actual C64 keyboard navigation should remain intact when joystick is neutral.

Rico authorized promotion to the normal SpotySID exporter on 18 December 2026. TEST479/LUKHASH remains independent and unchanged.
