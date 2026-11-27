# TEST95B — standalone PLAYMAP reader: VICE PASS, 2026-11-27

Rico supplied a screenshot from VICE C64SC showing PASS - PLAYMAP LOADED, 812 BYTES / 100 SID RECORDS, CRC AND REFERENCE MAP OK, and READY FOR PLAYER INTEGRATION. This is acceptance of the standalone reader, not of integrated music playback or Krill coexistence.

Frozen reader: MAPTEST.PRG (702 bytes), SHA256 f2092a0bbd709a7307adddf7e900a75eb4f6a716c88a4a7ddae6ce995a2e209c.
Reference map: ../TEST95/PLAYMAP.DAT (812 bytes), SHA256 aa098fb1cfb616260e855901b21e43fba0ff2f030f5417de08598fd40fbfdc82.
Reference disk distributed separately: SIDPLAY64MIX_TEST95B_PLAYMAP_READER.d81 (819200 bytes), SHA256 13b3fb41b15674087d185490d27821fa8d90078ece5449511ea09212a32162c5.

The probe reads the SEQ file PLAYMAP.DAT via KERNAL IEC into $2000-$232B while no music is playing, verifies exact length and EOF, header and CRC, and checks reference CRC. The buffer is temporary and NOT safe as persistent music-time storage. Next step TEST96: integrate the reader before Krill ownership, validate directory identity, exclude the auxiliary file from the playable list and reserve persistent RAM or compact the reference table into audited existing storage. Keep TEST94 MASTER and SpotySID unchanged until integrated VICE acceptance.
