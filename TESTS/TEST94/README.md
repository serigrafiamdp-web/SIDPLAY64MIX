# TEST94 — Follow playing SID (VICE pending)

TEST93 launcher hiding confirmed PASS by Rico. TEST94 preserves its viewport clamp and absolute row clipping. Hooks original restart JSR at $304E and Krill metadata JSR at $39C7 by replacing their operands; wrappers at $42D0/$42D6 preserve original call targets. Shared routine sets $D017 to active SID index + 1 and $02 to zero only when playback is active, with bank and flags restored. No repaint loop or prefetch changes. Installer at $4257 preserves existing native hooks and the original $42E0 exit. 6,000 wrapper cases in instruction subset simulation, installer writes verified, 100 SID files and directory entries identical to TEST93. Actual first load, manual handoff, NEXT, scrolling near end and VICE boot pending. Not integrated into SpotySID TEST450; timer overlay conflicts with this test's helper locations. No MASTER promotion yet.

Rebuild: python TESTS/TEST94/rebuild.py TEST93.prg TEST94.prg TEST93.d81
