# TEST89 — Dual selectors (experimental, VICE pending)

Baseline: approved TEST84B MASTER, not TEST88B launcher. The reference TEST88B D81 supplied by Rico is used only for the 100-track corpus and its associated fade store lookup. It is a different ordered corpus from TEST84B. No change to fade algorithm, scroll logic or SID payloads.

## Changes
- Native display tail at decoded $C9A7: JSR $4200 / NOP, replacing LDA #$36 / STA $01.
- Selector routine $4200–$42CB (204 bytes). Preserve X/Y, processor flags and native exit A=$36. Enable I/O before reading $D017, the directory offset.
- Current visible row = $3003 + 1 - $D017, only when $3001 is active and row 0..14. Navigation row = $02. Restore previous marked row colors from native filename color $9370; paint navigation VIC color 7; paint playback VIC color 4 and OR $80 into the 16 filename screen codes. Playback wins if same row. Color RAM begins at $D800+$12A; screen RAM base from $0156. Bank RAM while reading screen codes.
- Startup installer under KERNAL ROM ($E900/$EA00 scratch), not KERNAL workspace. Installs the selector and hook before entering original reset.
- Corpus-specific fade lookup data copied from reference disk's launcher; not a new general fade strategy.

## Rebuild
Run `python TESTS/TEST89/rebuild_frozen.py` to recover the exact launcher from the frozen TEST84B in this repository. Pass the exact TEST88B reference D81 as an optional argument to reconstruct the test disk. The reference and test D81 binaries are distributed separately; the branch does not contain the SID collection. Root legacy assembly is not yet the full experimental build.

SHA-256:
- TEST84B PRG: 35ace8800077adf6d3479d8e738094f9cfba769547328881212a1e8b01cd4d93
- TEST88B input D81: 9bbd5791463cd468e1b726729aa71e072640eb2be8eb9b3d1c62a68654f8c0b4
- TEST89 PRG: f38dbc4bf3ab3a0aea812341ed5d4e1d0e5a81e5186d4d226673997e75a1876c
- TEST89 D81: 4396074a626b86d037585441c9f46e4e3cc233eedee5ebc1178326d9e36758a0

## Validation
Local instruction simulation: 2,160 selector cases including independent navigation, offscreen playback, overlapping rows, banked I/O and three screen bases; boot installer CPU state and hook verified. All 100 SID file hashes, directory order and entries unchanged. Complete C64 boot, actual IRQ timing, visible selectors and palette changes in VICE are not yet validated. Do not promote to MASTER until Rico confirms PASS.
