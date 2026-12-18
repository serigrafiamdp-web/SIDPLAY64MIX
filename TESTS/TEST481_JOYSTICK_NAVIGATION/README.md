# TEST481 — native joystick vertical navigation (experimental)

Base: exact VICE-approved TEST99, SHA-256 `090100aac04a5d2eff76e27597154a5a22c34133bf1892730c18b4734355ee55`, frozen branch MASTER-2026-11-28-TEST99. No SpotySID Pages deployment and no TEST479/LUKHASH change.

- Read active-low UP/DOWN on either CIA1 joystick port during the native menu scan, even in keyboard mode. Only pure vertical input is newly mapped; left/right/fire/diagonals continue through the original scan path. Port 2 wins if both ports supply a pure vertical direction. The original cursor repeat, viewport and bounds handlers are reused.
- Preserve the native keyboard scan and the original CTRL/CBM fast-forward controls. In keyboard mode, the IRQ now distinguishes joystick 1 down from CTRL (same PRB bit), preventing music fast-forward when holding DOWN.
- New machine code occupies $4300–$4362, below TEST99's $4365 state and $4366 timer helper. The original compressed player payload, PMAP reader, fades and timers are unchanged. An extra transient $ED00 installer is staged before the existing decompressor and runs after TEST99's existing installer. Native runtime hooks are JMP at $CA52 and $CEF6; both jump back to the original scan/IRQ continuation. The base's joystick setup can still edit the native IRQ compare operand at $CEFF.
- Existing supported SID memory banks and compatibility rules are unchanged. This test does not widen compatibility.

## Build and CPU-only verification

From this directory, with Python and py65:

```
python -m pip install py65
python build_test481.py ../../MASTERS/2026-11-28_TEST99_PASS/00player.prg 00player.prg
python decode_boot.py ../../MASTERS/2026-11-28_TEST99_PASS/00player.prg base.ram
python decode_boot.py 00player.prg patched.ram
python test_test481.py base.ram patched.ram
```

Verified boot to native init with mocked KERNAL calls, both missing PMAP and a valid 24-record PMAP. Native RAM differences $9000–$DFFF are exactly the six hook bytes, and staged PMAP data matches the original player. CPU test with a modeled CIA matrix checks both ports, pure UP/DOWN, top/bottom and scroll boundaries, repeat cadence, keyboard cursor and key dispatch, original joystick combinations and fast-forward conflict. This is not full VICE/audio/real hardware validation.

Standalone PRG: 16140 bytes, SHA256 `65c3705279d499a22a4f2f6900230f2bdc3239dd8cf9ca2bc41bd7849b59c6ae`.
Private VICE test D81 fixture: 24 verified UCTUMI fade profiles selected from the existing SpotySID pack, placeholder duration 03:05 per track; actual SID payloads unchanged, normal timer header injection and PLAYMAP.DAT, standard web disk-builder/BAM/chain verification. SHA256 `1141b71657c07140b9cf7122c445dd59c68b9a38fd4717494d32170b8e17520e`.

## Acceptance in VICE

Boot test D81 from drive 8 (1581) with `LOAD"00PLAYER.PRG",8,1`, then RUN. Select keyboard mode. Assign joystick UP/DOWN to host arrow keys, first port 2 and then port 1. Move and hold both directions before and during playback. Verify scrolling, no PLAY acceleration on DOWN, playing violet selector stays independent; switch to keyboard keys and confirm normal navigation, RETURN, and next-track fade. Repeat in joystick mode if desired.

Pending user VICE PASS before any deployment; preserve TEST99 and TEST479. Full emulator and real hardware testing have not been performed.
