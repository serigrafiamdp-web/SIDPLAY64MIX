# MASTER TEST82 — 2026-11-27

**Status: PASS in VICE, explicitly confirmed by Rico on November 27, 2026.** This supersedes the previous approved working build for continued development, without deleting earlier MASTER checkpoints.

## Frozen artifacts

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| 00player.prg | 14665 | 6c98d12a70bffde854aa2e6eaecf9d30eb2a3a6959ece33fb6cbef762272c773 |

The authoritative launcher SHA-256 is **6c98d12a70bffde854aa2e6eaecf9d30eb2a3a6959ece33fb6cbef762272c773** (see SHA256SUMS.txt). Git blob SHA-1: ff5dfbcc7e6e545791e23c5035869d30d3c2eb58.

Reference disk: `SIDPLAY64MIX_TEST82_NORDISCHSOUND_BLACK_BOOT.d81` (819200 bytes). SHA-256: `a5cace5d410f735385aedb8edfe9501ce3eaa6a9b0d0a1b853859f1a1febd323`. The disk is retained separately; only the launcher and reconstruction inputs are committed in this checkpoint. One launcher and 100 original, unmodified, ordered NordischSound SID files.

## Approved changes and history

- TEST73: baseline 100-track curated collection; sequential playback confirmed.
- TEST74: timer-relative automatic fade, PASS.
- TEST75: failed startup; do not use. TEST75B moves default N selection after directory initialization, retaining the original X register during zero-page clearing.
- TEST76B: 6R6/Rico welcome header, PASS.
- TEST77: manual ENTER fade and target preparation; carried forward in the approved checkpoint.
- TEST78 variants: unsuccessful footer placement; superseded.
- TEST79: fixed footer but affected the original startup scroller; TEST79B restored scroller, PASS.
- TEST80: yellow text, purple frames, black background, PASS.
- TEST81: footer spelling changed from Sidmix to Sid Mix.
- TEST82: blank VIC display during decompression, restore on welcome screen, correct welcome-string terminator; PASS.

The final PASS is a user-reported VICE acceptance, not an independently executed full hardware test. Earlier CPU-only checks cover patch behavior, not raster/audio emulation. The final launcher was reconstructed from the original GitHub TEST59 blob and its Git blob hash matches the local approved PRG exactly. See the development guide for constraints.

## Recovery

`python rebuild_test82.py base_test59.prg rebuilt.prg` recreates the exact launcher using the archived original packed base and appended patch bytes. It checks both SHA-256 values. Use a copy of the reference D81 with its original ordered SID corpus for regression testing. The reconstruction script does not generate the songs or the complete D81.
