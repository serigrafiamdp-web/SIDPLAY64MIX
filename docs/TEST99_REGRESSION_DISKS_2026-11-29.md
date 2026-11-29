# TEST99 regression disk audit — 2026-11-29

Five original D81 images were recovered and structurally audited after the user reported successful VICE playback/fades. The full local archive is `SIDPLAY64MIX_TEST99_REGRESSION_2026-11-29.zip` (894,622 bytes, SHA-256 `e66b092026ca0d2588b090c21eb157d65abd893a748ed7fb465bc4bcbc603fdd`). The archive is distributed privately to Rico; this repository records checksums and results only, not third-party music binaries.

| Disk | SIDs | 8s fade records | No fade | Timer matches | PMAP CRC |
| --- | ---: | ---: | ---: | ---: | --- |
| SIDPLAY64MIX_TEST99_UCTUMI_TIMERS.d81 | 84 | 84 | 0 | 84/84 | BD14 |
| SIDPLAY64MIX_TEST99_NORDISCHSOUND.d81 | 56 | 56 | 0 | 56/56 | F85E |
| SPOTYSID_TEST456_UCTUMI.d81 | 81 | 81 | 0 | 81/81 | F159 |
| SPOTYSID_TEST456E_NORDISCHSOUND.d81 | 100 | 100 | 0 | 100/100 | FEB4 |
| SPOTYSID_TEST456E_FEGOLHUZZ__FLT_.d81 | 100 | 100 | 0 | 100/100 | 7134 |

All images are exactly 819,200 bytes. All contain the byte-identical 15,978-byte TEST99 launcher, SHA-256 `090100aac04a5d2eff76e27597154a5a22c34133bf1892730c18b4734355ee55`, matching the frozen native baseline. The audit checked directory and file sector chains, directory block counts, PMAP v1 size/count/CRC, SEQ file type, record indices, methods, fade-site opcodes and BCD timer agreement. All 421 records passed these structural checks. This is not an exhaustive runtime or audio test: VICE acceptance is user-reported for the tested tracks. Counts include overlapping SID references across disks.

## SHA-256 of unmodified disk images

```text
84f372c7453eb2f0a106d56ad5d1f0362c2478c003980b12b2014387c7f04eca  SIDPLAY64MIX_TEST99_UCTUMI_TIMERS.d81
956c5bbb86151bbce3a070f7a54c7c736d358c3f8f22693be3a63d425bb249c5  SIDPLAY64MIX_TEST99_NORDISCHSOUND.d81
0de24900394e4481f0f1b3794696e9aa7b4834af3f6b5cef014c9cc70e2a7b80  SPOTYSID_TEST456_UCTUMI.d81
d3b95b367e62bded71d7197fb13306b636a0a1afdaa5423d4c2fc5fc77927448  SPOTYSID_TEST456E_NORDISCHSOUND.d81
6999c5374dd92b5d455408ad3534641b8105d46a9caed53131aaf6e6ed7ca096  SPOTYSID_TEST456E_FEGOLHUZZ__FLT_.d81
```

Archive also includes the extracted player, TRACKS.csv (normalized SID hashes and per-record timing/fade details), AUDIT.json and SHA256SUMS.txt. Preserve these exact images for regressions; do not replace them with newly generated exports. No native executable or exporter code was modified.

See [integration log](WBSPOTYSID_INTEGRATION_2026-11-28_29.md).

## Mixed-artist extension — HOKUTO FORCE / TEST456E

`SPOTYSID_TEST456E_HOKUTO_FORCE.d81` (819,200 bytes), SHA-256 `4f42aacacc6d65976c8093103cc9f631d187e5bcdf4496c9e62cb9f0fd07ea60`.

- Same byte-identical TEST99 launcher (15,978 bytes); valid file chains, no cross-linked sectors, correct directory block counts.
- PMAP v1: 100 records, 812 bytes, CRC-16 `3162`, 100 eight-second fade records (method 1), 100 matching BCD timers, 97 direct STA $D418 and three indexed STA $D400,X sites.
- Header author credits: NordischSound 44, DJ Space 34, Uctumi 21, et1999cc 1. Compared with the prior five disks, 65 normalized SID identities overlap and 35 are additional. Six disks now contain 521 records covering 318 distinct normalized SID identities.
- **Structural PASS and user-confirmed VICE PASS (29 November 2026): audible fades between different artists.** This validates mixed-artist export and transitions for the tested tracks using the unchanged TEST99 player. It is not exhaustive runtime certification or support for every group member.

Updated local archive: `SIDPLAY64MIX_TEST99_REGRESSION_6_DISKS_2026-11-29.zip` (1,098,265 bytes), SHA-256 `73e1efa7353c1af60da4c18221f5d72463fe4893156c884018c8387c9c3682a3`. Contains all six unchanged D81 images, the fixed player, updated checksums, track CSV and audit JSON. ZIP integrity check passed. No music binaries committed to GitHub.
