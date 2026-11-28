# TEST99 — UNIVERSAL PLAYER / DOUBLE PASS — 2026-11-28

Rico confirmed VICE PASS for UCTUMI (84 SIDs), then NordischSound (56 SIDs): fade and individual timers. Both exact reference disks contain the same 15,978-byte launcher. This is a frozen accepted checkpoint, not a claim of universal HVSC support. TEST94 remains preserved and the active master branch is not changed by this checkpoint.

## Frozen artifacts
- `00player.prg`: 15978 bytes, SHA256 `090100aac04a5d2eff76e27597154a5a22c34133bf1892730c18b4734355ee55`, Git blob `d9a5b3c63ee18c168cf7855be2eae07ee680b3df`.
- `SIDPLAY64MIX_TEST99_UCTUMI_TIMERS.d81`: 819200 bytes, SHA256 `84f372c7453eb2f0a106d56ad5d1f0362c2478c003980b12b2014387c7f04eca`.
- `SIDPLAY64MIX_TEST99_NORDISCHSOUND.d81`: 819200 bytes, SHA256 `956c5bbb86151bbce3a070f7a54c7c736d358c3f8f22693be3a63d425bb249c5`.
- Separately distributed checkpoint ZIP SHA256 `87fabdfd608f258a2888811c5c94f39d868bad36fc3729965eca40ea01201c6c` (its original README predates the NordischSound PASS; this document supersedes that status). D81s and ZIP not committed.

Actual disk sector extraction verified identical PRG bytes in both D81s. Both PMAP v1 files have valid payload CRC and ordered record counts; 684 bytes UCTUMI, 460 bytes NordischSound. All 140 copied SID header BCD durations agree with the respective PMAP records. NordischSound: 54 title-based catalog matches, two defaults 03:05. PASS is user-confirmed VICE acceptance, not a new exhaustive per-song or hardware test.

## Objective: universal exporter, not per-playlist patches
One fixed, versioned player for all supported playlists. SpotySID generates only the data and disk: original SID payloads, ordered PLAYMAP.DAT and the unmodified fixed player. No per-composer or per-playlist machine-code patching. Compatibility expands through validated engine profiles and data indexed by SID hash (and subtune where needed), safe analysis and explicit no-fade fallback. New runtime capabilities must be generic and regression-tested; a compatibility rule is not a substitute for memory safety.

## Next integration
1. Freeze TEST99 as regression baseline. Keep TEST94 and TEST452 recoverable. Do not deploy yet.
2. Integrate exact TEST99 into an experimental SpotySID branch; generate PMAP v1 records (8 bytes each: absolute fade site, seconds, fade seconds, method, index, reserved; 12-byte header with count and CRC). Keep directory order exact and auxiliary file excluded. Test counts, CRC, missing/malformed map, ordering, disk capacity and timer/fade behavior.
3. Reproduce the UCTUMI and NordischSound disks and test mixed playlists. Unknown fade sites must not be guessed; retain no-fade playback where safe.
4. Move durations to PLAYMAP as the single source of truth; TEST99 still reads timer BCD bytes 122/123 from exported SID header copies. Preserve original SID bytes after this change. Version data format and bind records to actual file identity/order; CRC alone is insufficient.
5. Replace historical binary overlays with maintainable named 64tass modules and a reproducible build. Archive exact approved binary as regression oracle, not as long-term patching strategy. Audit the RAM map, banking, IRQ/ZP and Krill before widening load ranges. Add support in measured steps, no blanket compatibility promises.

Do not touch the approved fade engine unless a generic capability or demonstrated defect requires it. Promote only after VICE regression PASS.
