# MASTER TEST94 — 2026-11-27

**PASS in VICE, approved by Rico.** TEST93 hides the launcher; TEST94 moves the playing SID to the first row at automatic and manual ENTER handoff. Stable independent violet/yellow selectors, fade, prefetch and original SID bytes remain as in TEST92. Entry 0 is still reserved internally; this is not an arbitrary filename filter.

Frozen exact 15,014-byte launcher: `00player.prg`, Git blob 384a56bc82ad594e06bbe94f68d6702b38dcbe3b. Reference D81: `SIDPLAY64MIX_TEST94_FOLLOW_PLAYING.d81` (100 SIDs, 819,200 bytes). The full disk is distributed separately. The disk uses the original fixed timer. Per-track timers were verified in SpotySID TEST450, not in the standalone TEST94 disk. Combining the two requires relocating the timer code; do not blindly apply TEST450 over TEST94.

Rebuild: `python MASTERS/2026-11-27_TEST94_MASTER/rebuild.py` from the repository root. It verifies TEST92 and reconstructs exact TEST94. Historical binaries and branches remain intact. Root legacy 64tass sources do not recreate the later overlays.
