# TEST478 — Rico Adaptive E / Krill prefetch probe

Experimental, based on user-PASS TEST477. The original TEST99 and SpotySID Pages are unchanged.

Native list, navigation, individual times and fade retained. Krill v184 installer/resident extracted from frozen TEST19. KERNAL loads INSTA/RESIDENT only during startup; subsequent Txx files use Krill at $9000, staged at $5000. Stage next at 5s, stage a different selected target before manual fade, commit only the correct pending target after fade. Temporary raster IRQ during transfer, dedicated $C0–$D5 loader/music ZP swapping. No guarantee of real-time behavior until VICE. On error stop instead of calling KERNAL on a Krill-owned drive.

Memory: SID $1000–$36FF, control extension $3800–$3FFF, staging $5000–$76FF (overwrites installer after activation), Krill installer $6000, resident $9000–$91EE, TEST477 core $C000–$C8FF. Original SID files preserved. Only load address of auxiliary Txx PRG copies changes.

Native base: SpotySID commit 7b018c39c813a0fd0eb1bb47f007d2e5f7404417, reference D81. Input disk SHA256 eb5de6dfbccdb953923f8b58900759387fcd2fdad4c90a5c58f4be36e50d2b0b. Original TEST19 D64 SHA256 b247f58ce9d3df87025d0f09ca145998bffe31e8f9e520c5c29dcfc238d66cc5. PRG SHA256 6038406df5e552c8f1c8f878c8f71aa2593de8e3fc74766e97a8e44df4555d21. D81 SHA256 9483eda37adab9d957439338023b1364b84d1b88ad988823e8cfd12464c8a657.

Static tests: input hashes, source patch guards, branch range checks, RAM bounds, D81 allocation/BAM/payload verification, original SID hashes. No assembler/emulator execution was performed. VICE true-drive PAL 1581 required. Diagnostics: $3a94 (1 installed, 2 loading, 3 staged, 4 commit, FF failure), IRQ count byte $3a95. Pending index $3a92 zero-based. User test: listen continuously at 5s and verify nonconsecutive ENTER and wraparound; report diagnostics if hangs. Dreams RSID remains out of playback.

Source build478.js exports reproducible emitter; pass the embedded 00PLAYER.PRG extracted from TEST477 reference disk, not the generic asset, because its table contains playlist data. Binary uses original Krill code, original SID authorship unchanged.
