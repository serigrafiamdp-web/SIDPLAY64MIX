# SIDPLAY64MIX — TEST99 / WBSpotySID integration progress, 28–29 November 2026

Development log recorded after GitHub access returned. No native binary changes are made by this documentation checkpoint.

## Frozen native baseline — 28 November

The approved [MASTER-2026-11-28-TEST99](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/MASTER-2026-11-28-TEST99) is the regression baseline for universal playlist export. [Original specification and hashes](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/blob/MASTER-2026-11-28-TEST99/docs/UNIVERSAL_EXPORTER.md). TEST94 remains the earlier approved default-branch baseline; do not overwrite frozen masters.

- Exact fixed `00player.prg`: 15,978 bytes, SHA-256 `090100aac04a5d2eff76e27597154a5a22c34133bf1892730c18b4734355ee55`.
- User-confirmed reference D81 PASS: UCTUMI (84 SIDs) and NordischSound (56 SIDs), individual timers and fade; same launcher bytes in both.
- Backup `SIDPLAY64MIX-MASTER-2026-11-28-TEST99.zip` and both reference D81s were recovered locally while GitHub was inaccessible. The standalone launcher was installed into local WBSpotySID and its hash verified.

## One player, one external map per playlist

SpotySID, not the native player, selects and classifies the music and builds the disk. The player is identical for every supported playlist. PMAP v1 has a 12-byte header and eight-byte little-endian records: absolute fade site (u16), duration seconds (u16), fade seconds (u8), method (u8), zero-based SID index (u8), reserved (u8). The header includes count, payload length and CRC-16/CCITT with initial 0xffff. Map records follow the actual SID directory order, excluding the launcher and map itself. The tested map is stored as a SEQ file. Current TEST99 timers still depend on BCD bytes 122/123 of exported PSID header copies; PMAP duration must agree. No original library files are changed.

The local export integration recovered 182 unique eight-second profiles from TEST94 and both TEST99 reference corpora. It removes the old per-playlist executable fade-table patching and its special nine-slot limitation. D81 construction, capacity checks and map generation are performed by the browser application.

## Integration results

- 28 Nov, local TEST456B: UCTUMI export PASS in VICE (timing and audible fade).
- 28 Nov, NordischSound export: 100 SIDs played and timed, but pressing ENTER waited eight seconds before a hard change. TEST456C prioritized fade candidates without solving attenuation.
- Comparison of original and exported NordischSound D81: identical TEST99 launcher; 55 common SID hashes had exactly matching fade addresses, methods and durations. Map type 129 (closed SEQ) matched. This eliminated mismatched recovered profiles as the explanation for those 55 tracks.
- 29 Nov, TEST456D/E: local diagnosis indicated that two-second PMAP records are not accepted by the current TEST99 native validation path, despite the historical PMAP encoder permitting them. Therefore local TEST456E disables short fade records until genuine native support is implemented. It also expands engine-pattern-based candidate recognition in SpotySID. No patch to the frozen TEST99 executable.
- Rico reported audible fade PASS for NordischSound (tracks tested) and FEGOLHUZZ with local TEST456E. LAXITY currently yields no recognized fade candidates among 100 selected SIDs; do not assume all accepted candidates have been runtime-verified.

## Compatibility policy and next steps

Keep audible attenuation distinct from waiting for a fade interval. Use verified profiles and conservatively detected engine patterns; do not infer compatibility merely from a composer name or an apparent write to the SID volume register. Unknown or unsafe fade sites must use no-fade fallback, provided playback itself meets the supported native constraints. Avoid adding per-composer executable patches.

Future native work: verify and implement actual two-second fade support with PMAP parser/engine regression tests, validate malformed-map fallback and mixed playlists, audit RAM/IRQ/ZP and loader constraints before expanding support, and move timer authority to a versioned map that binds records to track identity. D64/1541 remains pending end-to-end; an image builder alone does not establish native drive compatibility. Preserve TEST99 and TEST94 for regression.

Browser-side offline launcher, community caching, local resources and export improvements are documented in the [SpotySID recovery log](https://github.com/serigrafiamdp-web/SpotySID/blob/main/docs/WBSPOTYSID_RECOVERY_2026-11-28_29.md). Local patches still need reconciliation with GitHub; do not mistake this log for a deployed code update.
