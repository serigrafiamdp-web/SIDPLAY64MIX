# MASTER TEST92 — 2026-11-27

**Status: PASS in VICE, approved by Rico on November 27, 2026.** This is the previous MASTER, superseded by TEST94. TEST84B is the previous approved MASTER and is not overwritten.

## Approved behavior
- Violet reverse-video selector marks the playing SID continuously, including fade-out.
- Yellow selector moves independently for browsing; violet takes priority if the two overlap.
- No blink or post-render reinversion. The final reverse mask is selected in the native row-rendering routine before the filename is drawn; row color is written directly.
- Working TEST90 boot sequence retained. Existing scroll and eight-second fade algorithm retained; the five-second background prefetch timing is unchanged.
- One player and 100 original SID files in the reference disk.

## Frozen artifacts
- `00player.prg` — exact launcher extracted from the approved TEST92 D81; 15,014 bytes. Git blob `39930e8cc09a4a19a98010303fac2d650abfdd34`.
- `test92_append.b64` — exact appended binary patch (1,793 decoded bytes).
- `rebuild_test92.py` — deterministic reconstruction from the frozen TEST84B launcher plus this patch, comparing with the exact TEST92 PRG.
- `SHA256SUMS.txt` — hashes for launcher, patch and reference disk.
- Reference D81: `SIDPLAY64MIX_TEST92_STEADY_SELECTORS.d81` — 819,200 bytes; SHA-256 `42d9fce46b4c6e50a62fda11176258c383e49e3c10a46f46a3be1ffd483d78d0`. The full disk is distributed separately; its binary is not stored in this checkpoint.

The reference corpus is not the TEST84B NordischSound-only collection: it contains 56 NordischSound, 35 DJ Space and nine other credited composers' PSIDs, all with LOAD/INIT $1000 and PLAY $1003. SHA-256 of the concatenated directory filenames (without padding), NUL separator and raw 32-byte file SHA-256, in SID directory order: `638e8f74f860ac761085d6e0cca8beaa0f032e408626f269d477e7e1d45bb1f1`. Preserve file order, bytes and collection-specific fade table.

## Rebuild and verify

From the repository root:

```sh
python MASTERS/2026-11-27_TEST92_MASTER/rebuild_test92.py
# optional: recreate the exact D81 using a matching reference disk
python MASTERS/2026-11-27_TEST92_MASTER/rebuild_test92.py --disk path/to/TEST90.d81
```

The script accepts the exact TEST88B, TEST90, TEST91 or TEST92 D81 by SHA-256. It verifies the launcher sector chain and output hash, writes a new file, and leaves the input unchanged. Local disk reconstruction was checked from all four reference images. The exact archived PRG is also independently verified by its Git blob ID and SHA-256. Building the original root assembler sources does not reproduce TEST92: these later patches remain binary overlays, not yet integrated into 64tass source. The original upstream credits and source are preserved.

## Validation and limits
User-confirmed VICE PASS for TEST92. The earlier 10,800 rendering cases were CPU simulation, not separate hardware tests. The exact approved disk and its player hashes were checked before archival. No general HVSC-wide compatibility or real-hardware validation is claimed. Keep future changes on a separate branch, use the frozen TEST92 as baseline, and promote only after Rico confirms PASS.

Previous MASTER: [TEST84B](../2026-11-27_TEST84B_MASTER/README.md). See [technical guide](../../docs/RICO_MOD_DEVELOPMENT.md) and [experiment index](../../TESTS/README.md).
