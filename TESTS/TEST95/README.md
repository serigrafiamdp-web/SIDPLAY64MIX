# TEST95 — Phase A: external playback map contract (experimental)

**Not a runnable TEST95 player yet.** TEST94 and SpotySID main remain unchanged. This branch prepares an external map using the exact approved TEST94 mixed corpus (56 NordischSound, 35 DJ Space, 9 other composers), not the earlier pure NordischSound disk. The 100 fade addresses are reconstructed from the approved low-byte map and its nine page-$10 indices. All durations are deliberately the original 03:05 default, not individual Songlengths. No new SID compatibility is asserted.

## PMAP v1 (little endian)
Header: magic PMAP (4 bytes), version (1), entry size (1), count (1), flags (1, zero), CRC-16/CCITT-FALSE of payload (2, initial FFFF), payload byte length (2). Each 8-byte record: absolute fade address (2), duration seconds (2), fade seconds (1), method (1: 0 none, 1 existing temporary STA interception), SID index (1, zero-based in playable directory order), reserved (1, zero). Count 1..100. Method 0 has address and fade zero. Method 1 accepts addresses $1000–$2FFD and fade 2 or 8 as a data contract; actual runtime support remains pending. Reference size 812 bytes. CRC does not authenticate directory identity; a future version needs a directory binding or per-entry name check before any fade.

## Startup integration to implement and test
- Native init calls mix10_prepare after device selection and before directory/Krill ownership. Existing source warns against additional startup KERNAL disk reads; a test must prove banking, IRQ/stack and IEC channel restoration. Never call KERNAL after Krill owns the drive.
- Directory source check_addfile_entry currently counts any nonzero-size entry, including DAT. Explicitly exclude exact reserved filename from playable entries without shifting the original SID index; directory order and count must match before enabling fade. Do not rely on file type alone. Reject unexpected/reordered directory entries; count and CRC alone are insufficient.
- Reserve audited RAM for 812 bytes plus loader; no unverified address selected. $3C00–$3DFF Krill, $3E00 header/cache, $4145–$418F timers, $4200–$42FF viewport and $5000 staging are not free. Original code must be inspected and a VICE memory watch run before reserving additional RAM.
- If map absent/invalid/mismatched, disable fade and use original timer. Keep native PLAY, prefetch and list behavior. Only after reference VICE PASS implement full 16-bit fade addressing and broader export in SpotySID.
- Until native reader is implemented, do not put PLAYMAP.DAT into a TEST94 disk (it can appear as a playable entry). No published disk is modified.

Validation: 1725 contract checks: reference, every single-byte low-bit mutation, every truncation, and all 100 address comparisons with TEST94. No native code or VICE test performed.
