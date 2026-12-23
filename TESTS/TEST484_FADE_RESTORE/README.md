# TEST484 — restore fade after joystick regression (experimental)

TEST481–483 installed the resident joystick scanner and IRQ helper over the PMAP high-byte address table at $4300–$4363. The post-PMAP installer therefore destroyed the patch-site addresses used by both the manual ENTER/FIRE and automatic fade. The user's exported UCTUMI D81 has a valid 84-record PMAP, all eight-second profiles.

TEST484 rebuilds from the exact frozen TEST99 base with TEST483 joystick behavior intact, relocating scanner/IRQ to unused $4380–$43E2, including the guard's jump to $43B0 and IRQ hook at $43C5. PMAP low/high tables, count, directory count, timer helper and native fade implementation are unchanged. The $41CA guard is unchanged except for its relocation target.

CPU-only audit against user's actual disk: 336/336 fade cases (84 SIDs x manual and automatic x middle and end) match TEST99; TEST483 differs in all 336 cases. This runs the native fade routine and patches/restores the real SID volume store, with a simulated SID PLAY callback. Both joystick ports retain the TEST483 dispatch, vertical navigation, guard, repeat, FIRE native handoff and IRQ behavior in both modes. No-PMAP boot also matches the native PMAP area. The private test D81 replaces only player payload bytes; directory, 84 SID files and PLAYMAP.DAT remain byte-identical.

Full VICE/audio and physical C64 confirmation pending. Do not promote until Rico confirms PASS. No LUKHASH or SpotySID production changes.

Build:
```
python -m pip install py65
python build_test484.py ../../MASTERS/2026-11-28_TEST99_PASS/00player.prg 00player.prg
```

Regression: use the private UCTUMI D81 and unpack TEST99, TEST483, TEST484 via TEST481's decode_boot.py with the disk's PLAYMAP.DAT to the corresponding paths used in test_test484.py. Include TEST481 and TEST483 directories on PYTHONPATH.

PRG SHA-256: c603dcee850d52e56315a4b7735cfd593027aa265aab6d382f5cbfabd519e8c8 (16,207 bytes).
