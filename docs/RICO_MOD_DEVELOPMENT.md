# Rico SID MIX — development guide

## Ownership and source lineage

Upstream SIDPLAY64 v1.21 by 6R6/GRG remains the foundation. The root assembly is the original lineage; read `sidplay64.tas`, `sidplay64.cfg`, `src/irq.tas`, `src/init.tas`, `src/init-colors-normal.tas`, `src/irq-attract-mode.tas`, `src/devicecheck.tas`, `src/iec_errorchannel.tas`, and original playlist and loader modules. Preserve upstream credit, scroller and original device behavior.

The expanded experimental source is pinned at commit `11a041390476ac1b1a203b41b9c57c3f62ac3a13` ([browse](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/11a041390476ac1b1a203b41b9c57c3f62ac3a13)). Key files there: `src/mix10_glenn_symbiont.tas` (loader, dynamic metadata, music wrapper and RAM handoff), `src/irq.tas` (PLAY IRQ), `TESTS/TEST59/SIDPLAY64MIX.labels`, `tools/test50_relocate_krill.py`, `.github/workflows/test59-0f80-0fef.yml` (64tass + PuCrunch build). TEST84B uses the exact packed TEST59 PRG (13221 bytes, Git blob bdfc0502432f3f9c87978217ead744ed9b1b7810). The later Rico features are experimental machine-code patches with a reproducible binary recipe, not a fully integrated assembly build. TEST92 retains this architecture. Building root sources does not reproduce TEST84B or TEST92; use the frozen TEST92 reconstruction recipe.

## Runtime architecture

The native CIA TOD clock controls the existing timer, displayed in minutes and seconds. The Krill background service begins staging the next track at elapsed 00:05, well before the end of the song. It preserves the music IRQ while possible; the actual handoff copies the staged payload and calls native restart/INIT. The new fade does not move the prefetch trigger. For a timer of 3:05 the automatic eight-second fade begins at approximately 2:57 and hands off at 3:05. Automatic fade is active for automatic modes and uses a TOD snapshot and a 0–15 volume cap at tenth-second resolution. ENTER captures a selected target, stages it using Krill at normal volume, blocks automatic advance while a manual request is pending, starts the eight-second manual fade only after successful staging, and dispatches the handoff after the fade. Repeated ENTER during a pending transition is ignored. First selection remains immediate.

The SID master-volume register $D418 is write-only for practical purposes. Never read it back to recover filter bits. The experimental fade temporarily intercepts the verified music routine's STA $D418 or indexed STA $D400,X store, caps the low four bits, preserves the upper four bits from the original written value, and restores the original instruction after PLAY. Non-volume indexed writes are passed through. This avoids forcing full volume on a quiet passage. It is not a generalized SID emulator or a universal fade algorithm.

## Critical constraints

TEST84B is scoped to the original 100-track NordischSound collection: curated single-chip PAL PSID v2, LOAD/INIT $1000 and PLAY $1003. The fade store-address lookup depends on the original ordered SID index; changing the corpus or directory order invalidates that mapping. New helpers occupy $4000 and $4100, which conflicts with previously supported $4000-range music. Additional reserved memory and source changes must be audited before wider use. Historical compatible load-address ranges are not a universal compatibility claim for TEST84B. Do not advertise an HVSC-wide percentage as measured coverage. No guarantee for RSID, multi-SID, self-IRQ PLAY=0, arbitrary zero-page usage, custom volume engines, unusual relocation, high-memory tunes, Random sequencing, missing disk or hardware. Keep the established NEXT behavior and verify random/manual edge cases separately.

## Active MASTER TEST92 — selector and boot changes

The [TEST92 checkpoint](../MASTERS/2026-11-27_TEST92_MASTER/README.md) supersedes TEST84B as the active baseline. Its ordered reference corpus consists of 100 PSIDs with LOAD/INIT $1000 and PLAY $1003; the fade lookup differs from the earlier NordischSound-only disk. Preserve it with this corpus. TEST92 preserves TEST90's working boot trampoline and changes the native display hook from the tail ($C9A7) to the row renderer ($C971, original STX eorzp). The routine at $4200 selects the final reverse mask before the native filename output, sets the row's color once, and uses the saved directory offset and current-song index. Violet (VIC color 4) is the active song, yellow (7) is navigation, and active wins on overlap. No post-render invert, blink timer or fade hook. Keep the original screen loop, timer, scroll behavior and fade engine.

Avoid restoring the KERNAL ROM while executing code in the same ROM-covered RAM region: that was the TEST89 black-screen failure. The safe RAM trampoline at $42E0 remains reserved. Additional helper code at $4200–$42FF is not universally safe for other SID load ranges. TEST88B booted but the violet marker failed; TEST90 fixed visibility but retained a redraw flicker; TEST91 experimented with intentional blink and was discarded; TEST92 fixed the redraw and was user-confirmed PASS in VICE. TEST92 was promoted at that stage and is now superseded by TEST94. The archived script uses the exact extracted binary tail rather than chaining historical experimental recipes.

## Historical TEST82 patch map (addresses in the decoded base image)

This table records the TEST82 checkpoint. The exact changes for TEST84B are listed immediately below it; use both the pinned original labels and actual decoded TEST84B image when editing.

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

### TEST84B changes relative to TEST82

| Decoded address range | Change area |
|---|---|
| $3049, $3058, $328F | service, PLAY and manual-selection hooks |
| $3BCE–$3BFD | revised fade support |
| $3F1D, $3F30–$3F33 | revised automatic timing |
| $4001, $4010–$40E5 | manual transition state and preload-first fade |
| $C9EC | auto-advance guard |
| $939D, $93C4, $93C8, $93E7, $93EB, $9410, $9414, $942D, $9431, $943B, $943D | setup prompt/response PETSCII violet ($9C) |
| $94D6 | device cursor/color RAM violet (4) |
| $9640, $9643, $967C | welcome PETSCII violet ($9C) |

Ranges are an actual byte-difference summary, not a substitute for a disassembly. The failed TEST83 and TEST83B experiments removed the audible fades and are not production baselines. TEST83C restored transitions from TEST82 and was confirmed PASS in VICE. TEST84 changed welcome colors; TEST84B unified the remaining prompts and was authorized for MASTER promotion. The TEST84B packed launcher is 14,700 bytes; its patch prelude uses 95 bytes followed by a 1,384-byte payload. Temporary payload storage spans $0400–$07FF, $0334–$03FF, $0234–$0276 and $02A7–$02FF. Audit these scratch areas and restore boot CPU state before adding further records.

Other native memory conventions: Krill resident $3C00–$3DFF, PSID header cache $3E00–$3E7F, staging around $5000, native UI/IRQ relocatable code, TOD $DC08–$DC0B, timer ASCII digits $0116–$011A, mode $0159, active/current/ready state $3001/$3003/$3002. Original TEST59 diagnostics around $3FF0–$3FFF. Check banking, IRQ state and actual labels before editing. The old selector limit was 163 total entries (launcher + 162 SID); the current test disk has 101.

## Boot, colors and footer

The packed base is preserved with only five byte replacements and an appended loader/patch payload. Early boot disables VIC display ($D011 DEN), sets $D020/$D021 black before using screen RAM as scratch, then reveals at the native device message. Startup-only helpers must not overlap strings or their NUL terminators. TEST75 showed why changing X before the original zero-page clear is unsafe. TEST79 showed why editing the shared screen template breaks the original attract-mode scroller. Only repaint the footer in the live main player, using the native mixed-case screen codes and screen base. Keep the DOS channel handling, but suppress its screen output. The theme 0 frame recolor is applied after native setup; themes 1–9 remain original. TEST84B changes startup text controls to PETSCII $9C and the device cursor color to VIC color 4. The ten theme setup outputs are unchanged.

## Future development workflow

1. Start from the frozen TEST92 launcher and exact test disk; do not rebuild the legacy master expecting the new behavior.
2. Create a separate test branch and a new test number. Change one feature at a time.
3. Verify PRG/D81 hashes, all SID payloads and directory order, disk chains/BAM, startup and CPU state, and actual assembly addresses.
4. Test in VICE: cold start; device prompt; all ten color themes and original scroller; footer; first ENTER; timed N advance; manual ENTER mid-track in N/M/R; minute-boundary fade; short timers; repeated ENTER; last-to-first and long playlists. Check volume/filter behavior, no audible pops, no jams or stale targets. Validate physical hardware separately.
5. Only record PASS after the user confirms the relevant behavior. Archive immutable launcher, disk checksum, source/patch recipe and limitations.
6. Highest priority: port TEST92 patches into named 64tass modules, replace corpus-index lookup with a safe engine-aware volume strategy and resolve helper memory conflicts. Add regression cases for failed prefetch, pause/restart, random target selection, other load ranges, and NTSC/real 1581 or SD2IEC. Preserve original credits.

Reference history: TEST35 (October 27, 2026) is an earlier confirmed 19-SID checkpoint; TEST59–63 expand compatibility and list handling; TEST73–84B are the NordischSound regression series. TEST84B and TEST82 remain frozen as preceding MASTER checkpoints. No old checkpoint is deleted by this update.

## Active MASTER TEST94 (2026-11-27)

TEST93 and TEST94 were confirmed PASS in VICE by Rico. The frozen TEST94 player is now active, with the exact TEST92 corpus and fade map unchanged. Native hooks $C916/$C991 clamp the viewport above entry 0 and clip by absolute index; $304E and $39C7 hook initial and Krill handoffs. The $4200–$42FF helper page contains selector, launcher hiding and follow-playing routines. The original $42E0 exit remains. SpotySID TEST450's older timer overlay overlaps this page and MUST NOT be applied unchanged. The exact approved TEST94 disk uses the fixed timer; the combined TEST451 export has since passed user VICE testing. Start future development from TEST94 rather than TEST92. See [checkpoint](../MASTERS/2026-11-27_TEST94_MASTER/README.md).

## SpotySID TEST451 — combined export MASTER (user PASS)

On November 27, 2026 Rico confirmed PASS for the new D81 exported with TEST94 plus individual song durations. See [frozen exporter](https://github.com/serigrafiamdp-web/SpotySID/tree/MASTER-2026-11-27-TEST451) and its `docs/MASTER_2026-11-27_TEST451.md`. The relocated timer helpers use $4145–$418F and staging $EB00, leaving the TEST94 $4200 helper page intact. Export-time fade remap and BCD header-copy injection remain collection-specific; standalone TEST94 uses its original timer. Preserve both approved baselines. D64 and arbitrary SID support are pending. No fresh full-system or hardware verification is claimed beyond user acceptance.
