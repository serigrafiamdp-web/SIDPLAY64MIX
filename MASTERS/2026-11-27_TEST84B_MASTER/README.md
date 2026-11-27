# MASTER TEST84B — 2026-11-27

**Status: approved for MASTER by Rico on November 27, 2026.**

This checkpoint replaces TEST82 as the active MASTER without modifying the previous archived release.

## Changes since TEST82

- TEST83 and TEST83B: failed eight-second fade experiments; discarded.
- TEST83C: automatic fade extended to eight seconds; manual RETURN preloads the selected SID first, then starts the eight-second fade after the load completes. User-confirmed PASS in VICE. Original background prefetch trigger remains 00:05.
- TEST84: violet welcome and device-selection text; green configuration questions remained.
- TEST84B: remaining setup questions and responses made violet. Original scroller, ten color palettes, Krill and fade logic retained. User authorized promotion of this build to MASTER.

## Frozen files

- `00player.prg`: exact TEST84B launcher, 14,700 bytes.
- `base_test59.prg`: original packed baseline, 13,221 bytes.
- `test84b_append.b64`: complete appended boot-time patch payload.
- `rebuild_test84b.py`: deterministic reconstruction with SHA-256 verification.
- `SHA256SUMS.txt`: launcher and reference disk checksums.

Launcher SHA-256: `35ace8800077adf6d3479d8e738094f9cfba769547328881212a1e8b01cd4d93`

Launcher Git blob: `7fb9167a83e81a8a3759f900ccc517e784d433ac`

Reference D81: `SIDPLAY64MIX_TEST84B_NORDISCHSOUND_ALL_PURPLE_BOOT.d81` (819,200 bytes).

D81 SHA-256: `8b858f7543ceca0598f248c8c0adc30e69106154b9bc90c00213b2b8858f17f1`

The exact launcher is stored in GitHub. The complete D81 is distributed separately. This disk contains the launcher followed by the same 100 original NordischSound PSIDs in the same directory order as TEST82. Both SID bytes and order were checked against TEST82. The fade algorithm is specific to this ordered collection. Do not substitute or reorder SIDs without reviewing the fade map.

## Validation

- TEST83C transition behavior: VICE PASS (user report).
- TEST84B: decoded byte comparison against TEST84 confirms only the 11 remaining startup color bytes changed; ten palette outputs identical; boot CPU state preserved.
- TEST84B D81: 101 entries, original SID names, data and order verified against TEST82; exact launcher extracted and reconstructed from TEST59.
- TEST84B MASTER promotion: explicitly authorized by Rico. No independent full-hardware test is claimed.

## Rebuild and continue

Run `python rebuild_test84b.py` from this directory to regenerate the frozen launcher. Do not expect the root legacy assembly build to reproduce the new binary: the newest work is represented as boot-time patches. The pinned assembler baseline is documented in [the development guide](../../docs/RICO_MOD_DEVELOPMENT.md). Future work starts from TEST84B in a new test branch. Preserve the approved disk, hashes, original source credits and historical checkpoints.

Previous MASTER: [TEST82 PASS](../2026-11-27_TEST82_PASS/README.md).
