# 6R6's SIDPLAY64 SID MIX — Mod by Rico

A native Commodore 64 SID player fork of SIDPLAY64 v1.21 by Glenn Rune Gallefoss (6R6 / GRG). The Rico modification focuses on continuous SID playlists, disk prefetch, smooth transitions and an updated presentation while preserving the original player and interface.

## Current approved MASTER — TEST84B

**Approved MASTER, November 27, 2026 (Rico-authorized promotion of TEST84B).**

The eight-second transition engine was confirmed PASS in VICE at TEST83C. TEST84B retains that engine and completes the purple startup prompts.

- [Frozen TEST84B launcher (00player.prg)](MASTERS/2026-11-27_TEST84B_MASTER/00player.prg)
- [MASTER release notes and validation](MASTERS/2026-11-27_TEST84B_MASTER/README.md)
- [Reproduce the exact TEST84B launcher](MASTERS/2026-11-27_TEST84B_MASTER/rebuild_test84b.py)
- [Checksums](MASTERS/2026-11-27_TEST84B_MASTER/SHA256SUMS.txt)
- [Technical architecture and development guide](docs/RICO_MOD_DEVELOPMENT.md)
- [Original upstream README](docs/UPSTREAM_README.md)

The reference test disk is `SIDPLAY64MIX_TEST84B_NORDISCHSOUND_ALL_PURPLE_BOOT.d81`: 819,200 bytes, one launcher plus 100 original NordischSound PSIDs. The approved launcher is archived here; the full reference D81 is retained as a separate test artifact (its SHA-256 is recorded in the release notes and checksum file). The fade implementation in this release is **collection-specific**; do not replace its music files with arbitrary SIDs and expect the fade to work.

## What Rico's modification adds

- Single-PRG launcher, native C64 execution; original SID files remain separate.
- Krill fastloader integration, background loading of the next track starting five seconds **after playback begins**, and RAM handoff to the next SID.
- Dynamic PSID metadata, LOAD/INIT/PLAY handling and expanded supported memory ranges; previous experiments retain their own checkpoints.
- Sequential playlist operation (N) by default after directory initialization; M cycles N/R/M. The original timer and manual navigation remain.
- Automatic eight-second fade-out before the existing timer expires, independent of the five-second prefetch trigger.
- ENTER on a selected song while music plays first preloads the selected SID at normal volume; after successful staging, an eight-second fade begins, followed by the handoff. First playback is immediate.
- Startup identification for 6R6 and Rico, fixed centered mixed-case footer, original startup text scroller preserved.
- New default black/yellow/purple color theme; original themes 1–9 retained.
- Black screen during decompression, followed by a violet welcome header, device selector, setup questions and input text on black.

## Running the approved test disk

Mount the reference D81 on device 8 in VICE (1581 configuration), then run:

```basic
LOAD"00PLAYER.PRG",8,1
RUN
```

Select the device, continue through the color-selection screen (0–9 selects a theme), highlight a SID and press RETURN. N advances automatically, R is the original random mode selector and M is manual. The M key cycles these modes. The timer controls (< and >) and F1/F7 controls are inherited from SIDPLAY64. Use the exact reference disk for TEST84B regression tests; the launcher alone is not a complete disk.

### Quick transition test

1. Mount the reference D81 and start the player.
2. Use the `<` / `>` keys to set the playback timer to 00:15.
3. Select N (NEXT) mode and press RETURN on any SID.
4. Observe sequential preloading and eight-second automatic fades. Select another SID with RETURN to test preload-first manual transitions.

VICE True Drive Emulation is the tested environment. Real hardware and SD2IEC firmware with Krill support remain compatibility test targets.

## Source layout and reproducibility

The root `sidplay64.tas`, `sidplay64.cfg`, `src/`, `bin/` and legacy batch build scripts retain the original source lineage. The original player is not rewritten or claimed as Rico's work.

The expanded Krill/PSID assembler baseline and history are on [the pinned TEST63 source snapshot](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/11a041390476ac1b1a203b41b9c57c3f62ac3a13), which contains the exact TEST59 packed executable used in TEST73–84B. The latest experimental changes were implemented as boot-time binary patches against that executable, **not yet merged into the root 64tass sources**. See the technical guide before rebuilding or editing. The checkpoint contains a reproducible binary patch and the exact binary.

Earlier frozen checkpoints under [MASTERS/](MASTERS/) remain intact, including [TEST82 PASS](MASTERS/2026-11-27_TEST82_PASS/README.md). Use a new test branch for every future change; never overwrite an approved checkpoint.

## Credits

- Glenn Rune Gallefoss (6R6 / GRG) — original SIDPLAY64, original playback, UI and device support.
- Tomaz Kac (Tom-Cat) — song-length injector and original 1541 Ultimate II assistance.
- Krill — fastloader technology.
- RICO — SID MIX modification, design, experimental development with AI assistance and VICE testing.
- Benjamin Dibbert (NordischSound) — music used in the reference test collection. SID authorship and original files are preserved; the project does not claim ownership of the music.

For the original tools, build instructions and device list see [the upstream README](docs/UPSTREAM_README.md). Real-hardware and broader format compatibility must be tested separately.
