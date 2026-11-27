# Repository layout and experiment index

Start here when navigating the project. No historical branch or approved checkpoint was deleted during the TEST92 promotion.

| Location | Role |
|---|---|
| [README](../README.md) | Current MASTER, features, usage and credits |
| [MASTERS](../MASTERS/README.md) | Immutable approved checkpoints and exact reproducible player |
| [docs/RICO_MOD_DEVELOPMENT.md](../docs/RICO_MOD_DEVELOPMENT.md) | Architecture, memory constraints, patch history and test workflow |
| [Root assembly and src/](../src/) | Original SIDPLAY64 lineage by 6R6/GRG |
| [Pinned Rico/Krill assembly and TEST59 labels](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/11a041390476ac1b1a203b41b9c57c3f62ac3a13) | Experimental assembly baseline; later overlays are not yet merged into it |
| [sids/](../sids/) | Legacy test SID assets, not the exact TEST92 ordered reference corpus |
| [Branches](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/branches) | Historical experiments and milestones, preserved for reference |

## Recent selector experiments

| Test | Outcome |
|---|---|
| TEST88 / TEST88B | Initial black screen; boot recovered in B, missing violet selector |
| [TEST89](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/test89-dual-selectors/TESTS/TEST89) | FAIL — bank switch during startup |
| [TEST90](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/test90-safe-boot-selectors/TESTS/TEST90) | Boot and selectors visible, redraw flicker remained |
| [TEST91](https://github.com/serigrafiamdp-web/SIDPLAY64MIX/tree/test91-slow-purple-blink/TESTS/TEST91) | Intentional blink experiment, discarded |
| [TEST92](../MASTERS/2026-11-27_TEST92_MASTER/README.md) | PASS — stable single-pass selectors; previous MASTER |
| TEST93 | PASS — launcher hidden; internal SID indices preserved |
| [TEST94](../MASTERS/2026-11-27_TEST94_MASTER/README.md) | PASS — playing SID moves to first row, automatic and ENTER; current MASTER |

Historical recipe files in test branches are retained as-is, and should not be used as the production rebuild chain. At least one earlier TEST90 recipe differs from the actual binary length; the active TEST92 recipe was replaced by the exact extracted patch and verified independently.

## Remaining technical work

- Consolidate Rico's binary patches into named 64tass modules and establish a full source build matching the current player.
- Archive the exact reference D81 separately or in GitHub when binary upload is available; the current repository contains the exact player, patch, hashes and a recipe requiring an existing reference D81.
- Do not remove historic branches until their unique sources, binaries and validation records are inventoried. Keep new tests separate from approved MASTERs.

## Companion export checkpoint

[SpotySID TEST451](https://github.com/serigrafiamdp-web/SpotySID/tree/MASTER-2026-11-27-TEST451) — PASS: D81 with approved TEST94 viewport and individual song lengths, November 27, 2026. This is the approved combined export baseline. The standalone TEST94 binary is unchanged.
