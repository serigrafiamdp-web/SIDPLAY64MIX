# TEST485 — disable directory reset in exported compilations

TEST484's fade-address relocation is preserved. Native SPACE reaches $CB19 (two stack pulls, CIA reset, close all and jump to directory selector). Native DELETE reaches $CB28 and then the zero-Y parent/load route. Replace only these first instructions with RTS during the post-decrunch installation. Neither action now reloads or leaves the compilation's directory. ENTER/FIRE on a valid selection are unchanged; the empty-list fallback to $CB19 returns harmlessly. Startup directory reading and proper selected-song loading remain intact.

Runtime comparison to TEST484 shows exactly two changed native menu bytes: $CB19 $68->$60 and $CB28 $A8->$60. No change to fade, joystick, PMAP, timer, staging or IRQ. Player 16,215 bytes / 64 blocks. SHA-256 `77aab2ce86b770febf63d2e2e42b8f59911f0d6ab9ddbb832a7684b7ccca5dde`.

CPU-only checks: SPACE/DELETE tap and hold in playback/idle/empty states without changes to cursor/offset/song state; valid ENTER and dual-port FIRE use original load handoff; empty ENTER/FIRE do nothing. All 336 actual UCTUMI fade cases match TEST484; both-port joystick behavior and IRQ match TEST484 in both modes. Full VICE and real-hardware testing pending.

Build from exact frozen TEST99 using `python build_test485.py ../../MASTERS/2026-11-28_TEST99_PASS/00player.prg 00player.prg`. Regression uses TEST481/483/484 test helpers and decoded actual UCTUMI PMAP/SID fixture (private, supplied by Rico). Run `test_test485.py <decoded-rams-dir> <UCTUMI.d81>` with prior test dirs on PYTHONPATH.
