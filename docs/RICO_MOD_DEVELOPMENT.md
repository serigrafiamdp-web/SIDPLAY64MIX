# Rico SID MIX — development guide

## Ownership and source lineage

Upstream SIDPLAY64 v1.21 by 6R6/GRG remains the foundation. The root assembly is the original lineage; read `sidplay64.tas`, `sidplay64.cfg`, `src/irq.tas`, `src/init.tas`, `src/init-colors-normal.tas`, `src/irq-attract-mode.tas`, `src/devicecheck.tas`, `src/iec_errorchannel.tas`, and original playlist and loader modules. Preserve upstream credit, scroller and original device behavior.

The expanded experimental source is pinned at commit `11a041390476ac1b1a203b41b9c57c3f62ac3a13` ([browse](../../../tree/11a041390476ac1b1a203b41b9c57c3f62ac3a13)). Key files there: `src/mix10_glenn_symbiont.tas` (loader, dynamic metadata, music wrapper and RAM handoff), `src/irq.tas` (PLAY IRQ), `TESTS/TEST59/SIDPLAY64MIX.labels`, `tools/test50_relocate_krill.py`, `.github/workflows/test59-0f80-0fef.yml` (64tass + PuCrunch build). TEST82 uses the exact packed TEST59 PRG (13221 bytes, Git blob bdfc0502432f3f9c87978217ead744ed9b1b7810). The later Rico features are experimental machine-code patches with a reproducible binary recipe, not a fully integrated assembly build. Do not claim that building root sources produces TEST82.

## Runtime architecture

The native CIA TOD clock controls the existing timer, displayed in minutes and seconds. The Krill background service begins staging the next track at elapsed 00:05, well before the end of the song. It preserves the music IRQ while possible; the actual handoff copies the staged payload and calls native restart/INIT. The new fade does not move the prefetch trigger. For a timer of 3:05 the automatic fade begins at 3:00 and hands off at 3:05. Automatic fade is active for automatic modes and uses a TOD snapshot and a 0–15 volume cap at tenth-second resolution. ENTER captures a selected target, stages it using Krill, blocks automatic advance while a manual request is pending, then dispatches the handoff after five seconds. Repeated ENTER during a pending transition is ignored. First selection remains immediate.

The SID master-volume register $D418 is write-only for practical purposes. Never read it back to recover filter bits. The experimental fade temporarily intercepts the verified music routine's STA $D418 or indexed STA $D400,X store, caps the low four bits, preserves the upper four bits from the original written value, and restores the original instruction after PLAY. Non-volume indexed writes are passed through. This avoids forcing full volume on a quiet passage. It is not a generalized SID emulator or a universal fade algorithm.

## Critical constraints

TEST82 is scoped to the original 100-track NordischSound collection: curated single-chip PAL PSID v2, LOAD/INIT $1000 and PLAY $1003. The fade store-address lookup depends on the original ordered SID index; changing the corpus or directory order invalidates that mapping. New helpers occupy $4000 and $4100, which conflicts with previously supported $4000-range music. Additional reserved memory and source changes must be audited before wider use. Historical compatible load-address ranges are not a universal compatibility claim for TEST82. Do not advertise an HVSC-wide percentage as measured coverage. No guarantee for RSID, multi-SID, self-IRQ PLAY=0, arbitrary zero-page usage, custom volume engines, unusual relocation, high-memory tunes, Random sequencing, missing disk or hardware. Keep the established NEXT behavior and verify random/manual edge cases separately.

## TEST82 patch map (addresses in the decoded base image)

| Location | Purpose |
|---|---|
| $3046–$304A | native display wrapper and service dispatch |
| $3058–$3059 | PLAY wrapper calls fade |
| $3262–$3264, $3285–$3286, $328F–$3290 | manual selection and staging hooks |
| $3B08–$3BFD | corpus-specific store lookup, fade support |
| $3E80–$3FEA | automatic fade routine and support |
| $4000–$40D5 | deferred ENTER transition |
| $4100–$4144 | fixed mixed-case footer |
| $922B–$9237, $9397–$9399 | theme 0 palette and frame-color hook |
| $9468–$9472, $95A0–$95B1 | welcome/reveal hook |
| $9640–$96FC | custom welcome message and palette helper |
| $C90D–$C90F | default NEXT after directory initialization |
| $C9EB–$C9EF | suppress native auto advance during manual fade |
| $CE70–$CE71 | suppress DOS status screen write, retain disk I/O |

Other native memory conventions: Krill resident $3C00–$3DFF, PSID header cache $3E00–$3E7F, staging around $5000, native UI/IRQ relocatable code, TOD $DC08–$DC0B, timer ASCII digits $0116–$011A, mode $0159, active/current/ready state $3001/$3003/$3002. Original TEST59 diagnostics around $3FF0–$3FFF. Check banking, IRQ state and actual labels before editing. The old selector limit was 163 total entries (launcher + 162 SID); the current test disk has 101.

## Boot, colors and footer

The packed base is preserved with only five byte replacements and an appended loader/patch payload. Early boot disables VIC display ($D011 DEN), sets $D020/$D021 black before using screen RAM as scratch, then reveals at the native device message. Startup-only helpers must not overlap strings or their NUL terminators. TEST75 showed why changing X before the original zero-page clear is unsafe. TEST79 showed why editing the shared screen template breaks the original attract-mode scroller. Only repaint the footer in the live main player, using the native mixed-case screen codes and screen base. Keep the DOS channel handling, but suppress its screen output. The theme 0 frame recolor is applied after native setup; themes 1–9 remain original.

## Future development workflow

1. Start from the frozen TEST82 launcher and exact test disk; do not rebuild the legacy master expecting the new behavior.
2. Create a separate test branch and a new test number. Change one feature at a time.
3. Verify PRG/D81 hashes, all SID payloads and directory order, disk chains/BAM, startup and CPU state, and actual assembly addresses.
4. Test in VICE: cold start; device prompt; all ten color themes and original scroller; footer; first ENTER; timed N advance; manual ENTER mid-track in N/M/R; minute-boundary fade; short timers; repeated ENTER; last-to-first and long playlists. Check volume/filter behavior, no audible pops, no jams or stale targets. Validate physical hardware separately.
5. Only record PASS after the user confirms the relevant behavior. Archive immutable launcher, disk checksum, source/patch recipe and limitations.
6. Highest priority: port TEST82 patches into named 64tass modules, replace corpus-index lookup with a safe engine-aware volume strategy and resolve helper memory conflicts. Add regression cases for failed prefetch, pause/restart, random target selection, other load ranges, and NTSC/real 1581 or SD2IEC. Preserve original credits.

Reference history: TEST35 (October 27, 2026) is an earlier confirmed 19-SID checkpoint; TEST59–63 expand compatibility and list handling; TEST73–82 are the NordischSound regression series. No old checkpoint is deleted by this update.
