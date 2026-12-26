# HANDOFF.md

## Completed (2026-12-26)
- Project split off from `ffxi-on-linux`: tools and local images moved here, notes written.
- The owner's upscaled icon sheet is in `icons/icons-upscaled.jpeg` (local only). Its layout is good; size and weak icons are in `WORKFLOW.md`, Icons.

## Current State
- Public repository, branch `main`. Images, maps and DATs are local only (`.gitignore`).
- All 180 original maps are in `in-all/`. `in/` holds North Gustaberg [S] `rom_285_40` and 5 test maps: Ranguemont Pass `rom_17_111`, Western Altepa Desert `rom_282_127`, Den of Rancor `rom_283_15`, Rabao `rom_283_68`, Windurst Waters [S] `rom_285_48`.
- Installed in the game's `XIVision-HD` overlay: North Gustaberg [S] with redrawn labels, and the 5 test maps still as rejected Real-ESRGAN versions.
- The 5 test maps also exist as plain SeedVR2 upscales in `out/seedvr2-7b/`, not installed.
- Nothing runs in the background.

## Open questions for the owner
1. Is North Gustaberg [S] with redrawn labels good in-game?
2. Use the game's own maps as the base for the damaged ones? XIVision's labels and markers must then be added again.

## Next Step
- Write the paste step for icons (`TASKS.md`, step 1) and test it on Rabao. Files: new `pasteicons.py`, `icons/icons.json`, `labels.py`.
