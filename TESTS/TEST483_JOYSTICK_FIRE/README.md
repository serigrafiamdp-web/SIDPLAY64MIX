# TEST483 — FIRE as native RETURN on both joystick ports (PASS)

Base: Rico-approved TEST482 normal universal player (18 Dec 2026). Rebuild uses the frozen TEST99 binary and the TEST482 patch recipe; previous MASTERs are unchanged. The user wants to choose and play a track on real C64 without needing the keyboard for menu confirmation.

- Pure FIRE on either port resolves to native key index 6 (RETURN/ENTER) and the identical native selected-track handoff at $3262.
- UP/DOWN keep TEST482 behavior and take priority if the other port simultaneously supplies FIRE. Existing horizontal ghost guard and IRQ correction remain. Direction+FIRE combinations still fall through to original JOYSTICK mode defaults; only pure FIRE is newly handled.
- Respects native enabled-key limit and repeat state. The scanner uses the same return path and timing as keyboard RETURN. No new fade/load mechanism.
- Guard uses $41CA–$41FF in already reserved space, leaving prior $41C9 string terminator intact. Small scan continuation change in $4300 page; TEST482 IRQ, native runtime code, timer/fade and PMAP unchanged.

CPU-only test with and without valid PMAP: both ports FIRE reaches native RETURN handoff with identical machine state as keyboard RETURN; first activation, release/hold debounce and restricted key range; all 32 input states in both modes (except intentionally changed FIRE), vertical scrolling and horizontal guard, joystick combos, IRQ and PMAP verified. Rico confirmed FIRE PASS on 18 December 2026; independent physical C64 testing is not claimed.

Rebuild:
```
python -m pip install py65
python build_test483.py ../../MASTERS/2026-11-28_TEST99_PASS/00player.prg 00player.prg
python ../TEST481_JOYSTICK_NAVIGATION/decode_boot.py ../../MASTERS/2026-12-18_TEST482_PASS/00player.prg old.ram
python ../TEST481_JOYSTICK_NAVIGATION/decode_boot.py 00player.prg new.ram
PYTHONPATH=../TEST481_JOYSTICK_NAVIGATION python test_test483.py old.ram new.ram
```

PRG SHA-256 `61cbdc49e15647eb3c9549638bd7dfa1d8f3df10e6ae921fe6c8ded12415058a`, 16,207 bytes (still 64 disk blocks).
Private test D81 SHA-256 `15df29c1ae1f7ccc6641bc3f3c7fdd0d9fda147968f9a1f6425f262f198f2fde`; same 24 UCTUMI tracks and timings as TEST482, standard disk verification passed.

VICE check (keyboard mode first): navigate with UP/DOWN; press FIRE to start selected track on port 1 then port 2; while music plays, select another track and press FIRE, observe normal staging/fade and new violet playing row. Verify short tap/hold behavior, keyboard Enter still works. Repeat in joystick mode if desired. User PASS authorizes promotion to the normal SpotySID exporter; LUKHASH remains separate.
