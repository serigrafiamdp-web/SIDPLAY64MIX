# 6R6's SIDPLAY64 SID MIX — Mod by Rico

A native Commodore 64 SID player fork of SIDPLAY64 v1.21 by Glenn Rune Gallefoss (6R6 / GRG). The Rico modification focuses on continuous SID playlists, disk prefetch, smooth transitions and an updated presentation while preserving the original player and interface.

## Current approved MASTER — TEST483 (18 December 2026)

Rico confirmed FIRE PASS: either joystick port now selects and plays a song using the same native RETURN routine. This exact approved 16,207-byte player supersedes TEST482 for ordinary SpotySID D81 exports. The vertical navigation, horizontal guard, IRQ, fade/timer engine and PMAP remain unchanged; LUKHASH TEST479 remains independent.

- [Exact approved launcher](MASTERS/2026-12-18_TEST483_PASS/00player.prg)
- [Checkpoint, checksums and reconstruction](MASTERS/2026-12-18_TEST483_PASS/README.md)
- [Source patch and regression tests](TESTS/TEST483_JOYSTICK_FIRE/README.md)

## Previous approved MASTER — TEST482 (18 December 2026)

Rico confirmed VICE PASS for joystick navigation and the Joyport 1 horizontal ghost fix in TEST482. The exact 16,188-byte TEST482 PRG supersedes TEST99 for ordinary SpotySID D81 exports; TEST99 and earlier checkpoints remain frozen. Vertical movement works in both ports, keyboard-mode Joyport 1 horizontal ghosts are suppressed, and the TEST99 audio/PMAP engine is unchanged. The specialized LUKHASH TEST479 remains independent.

- [Exact approved launcher](MASTERS/2026-12-18_TEST482_PASS/00player.prg)
- [Checkpoint, checksums and reconstruction](MASTERS/2026-12-18_TEST482_PASS/README.md)
- [Source patch and regression tests](TESTS/TEST482_JOYSTICK_GUARD/README.md)

## Universal player checkpoint — TEST99 (28 November 2026)

The separate [frozen TEST99 MASTER](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/MASTER-2026-11-28-TEST99) was approved in VICE for the UCTUMI (84 SID) and NordischSound (56 SID) reference disks. The exact same 15,978-byte native player is used for both. SpotySID builds the external PLAYMAP.DAT and individual timer data instead of modifying the executable for each playlist.

During the GitHub interruption, the fixed player and 182 unique full-fade profiles were recovered and integrated into local WBSpotySID. UCTUMI passed; on November 29 the TEST456E exporter also produced audible fades for tested NordischSound and FEGOLHUZZ tracks. Short fades are disabled pending native support, LAXITY fade detection is unresolved, and D64/1541 remains pending. This was the historical TEST99 checkpoint, before TEST482 promotion.

**[Integration progress and fade diagnostics (28–29 November)](docs/WBSPOTYSID_INTEGRATION_2026-11-28_29.md)** · [Frozen TEST99 technical specification](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/blob/MASTER-2026-11-28-TEST99/docs/UNIVERSAL_EXPORTER.md)

## Previous approved MASTER — TEST94 (PASS)

**Approved in VICE by Rico on November 27, 2026.** TEST94 is preserved as the previous default-branch development baseline. TEST92, TEST84B and earlier approved checkpoints are preserved.

- [Frozen TEST94 launcher (00player.prg)](MASTERS/2026-11-27_TEST94_MASTER/00player.prg)
- [MASTER release notes and validation](MASTERS/2026-11-27_TEST94_MASTER/README.md)
- [Reconstruct and verify the exact TEST94 launcher](MASTERS/2026-11-27_TEST94_MASTER/rebuild.py)
- [SHA-256 checksums](MASTERS/2026-11-27_TEST94_MASTER/SHA256SUMS.txt)
- [All approved checkpoints](MASTERS/README.md)
- [Repository layout and experiment index](TESTS/README.md)
- [Technical architecture and development guide](docs/RICO_MOD_DEVELOPMENT.md)
- [Original upstream README](docs/UPSTREAM_README.md)

TEST94 hides the launcher from the visible playlist and follows the playing SID at the top on automatic NEXT and manual RETURN. The exact TEST94 reference disk has the original fixed timer. SpotySID's per-song duration export was approved independently in TEST450. The combined TEST451 integration was confirmed PASS in VICE by Rico on November 27, 2026, and is frozen in the [SpotySID export MASTER](https://github.com/serigrafiamdp-web/SpotySID/tree/MASTER-2026-11-27-TEST451). The standalone TEST94 PRG remains unchanged; the exporter adapts a copy for each playlist.

TEST92 removes the unintended flicker by rendering the active and navigation selectors directly in the original list-drawing pass. Violet reverse video marks the playing SID continuously (including fade-out); yellow marks navigation independently. Violet takes precedence when both select the same row. No deliberate blink.

The prior reference disk `SIDPLAY64MIX_TEST92_STEADY_SELECTORS.d81` is 819,200 bytes: one launcher and 100 PSIDs, including 56 NordischSound tracks, 35 DJ Space tracks and nine tracks by other credited artists. This differs from the TEST84B collection. The exact player and its reconstruction recipe are stored here; the full reference D81 is retained separately. The recipe can recreate it from the exact TEST88B, TEST90 or TEST91 D81 without modifying the SID files. The fade lookup is **collection-specific**: do not substitute or reorder tracks without regenerating and validating the table.

## What Rico's modification adds

- Single-PRG launcher, native C64 execution; original SID files remain separate.
- Krill fastloader integration, background loading of the next track starting five seconds **after playback begins**, and RAM handoff to the next SID.
- Dynamic PSID metadata, LOAD/INIT/PLAY handling and expanded supported memory ranges; previous experiments retain their own checkpoints.
- Sequential playlist operation (N) by default after directory initialization; M cycles N/R/M. The original timer and manual navigation remain.
- Automatic eight-second fade-out before the existing timer expires, independent of the five-second prefetch trigger.
- ENTER on a selected song while music plays first preloads the selected SID at normal volume; after successful staging, an eight-second fade begins, followed by the handoff. First playback is immediate.
- Startup identification for 6R6 and Rico, fixed centered mixed-case footer, original startup text scroller preserved.
- New default black/yellow/purple color theme; original themes 1–9 retained.
- TEST92: independent yellow navigation and stable violet reverse-video playback selectors, rendered in a single pass without flicker or intentional blink.
- Black screen during decompression, followed by a violet welcome header, device selector, setup questions and input text on black.

## Running the approved test disk

Mount the reference D81 on device 8 in VICE (1581 configuration), then run:

```basic
LOAD"00PLAYER.PRG",8,1
RUN
```

Select the device, continue through the color-selection screen (0–9 selects a theme), highlight a SID and press RETURN. N advances automatically, R is the original random mode selector and M is manual. The M key cycles these modes. The timer controls (< and >) and F1/F7 controls are inherited from SIDPLAY64. Use the exact TEST94 reference disk for current regression tests; the launcher alone is not a complete disk.

### Quick transition test

1. Mount the reference D81 and start the player.
2. Use the `<` / `>` keys to set the playback timer to 00:15.
3. Select N (NEXT) mode and press RETURN on any SID.
4. Observe sequential preloading and eight-second automatic fades. Select another SID with RETURN to test preload-first manual transitions.

VICE True Drive Emulation is the tested environment. Real hardware and SD2IEC firmware with Krill support remain compatibility test targets.

## Source layout and reproducibility

The root `sidplay64.tas`, `sidplay64.cfg`, `src/`, `bin/` and legacy batch build scripts retain the original source lineage. The original player is not rewritten or claimed as Rico's work.

The expanded Krill/PSID assembler baseline and history are on [the pinned TEST63 source snapshot](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/11a041390476ac1b1a203b41b9c57c3f62ac3a13), which contains the exact TEST59 packed executable underlying TEST92. The latest experimental changes were implemented as boot-time binary patches against that executable, **not yet merged into the root 64tass sources**. See the technical guide before rebuilding or editing. The active checkpoint contains the exact binary and a self-contained, checksum-verified reconstruction recipe. It does not depend on experimental branches. The patched features have not yet been consolidated into named 64tass modules.

Earlier frozen checkpoints under [MASTERS/](MASTERS/) remain intact, including [TEST84B](MASTERS/2026-11-27_TEST84B_MASTER/README.md) and [TEST82 PASS](MASTERS/2026-11-27_TEST82_PASS/README.md). Use a new test branch for every future change; never overwrite an approved checkpoint.

## Credits

- Glenn Rune Gallefoss (6R6 / GRG) — original SIDPLAY64, original playback, UI and device support.
- Tomaz Kac (Tom-Cat) — song-length injector and original 1541 Ultimate II assistance.
- Krill — fastloader technology.
- RICO — SID MIX modification, design, experimental development with AI assistance and VICE testing.
- Benjamin Dibbert (NordischSound), Thanos B. (DJ Space) and the other credited SID composers — music in the TEST92 reference collection. SID authorship and original files are preserved; the project does not claim ownership of the music.

For the original tools, build instructions and device list see [the upstream README](docs/UPSTREAM_README.md). Real-hardware and broader format compatibility must be tested separately.
