# TASKS.md — Project State & Continuity Tracker

## Current Focus
- The tools are ready for all 372 maps in `MAPS.md`; the big runs have not started.

## Immediate Next Steps
1. Install the 9 sharp maps and the finished test maps (needs the owner's yes), then check them in-game.
2. Upscale the game's own maps: `run.py`, about an hour.
3. Write the label texts of the 168 remaining labeled maps from `review/`, in batches, and run each batch.
4. Redraw icons that upscaled badly; plain dots, squares and rings can be drawn as shapes.

## Active Bugs / Blockers
- None known.

## Recently Completed
- [2026-12-26] Timed test map Eastern Altepa Desert `rom_282_122`: 42 seconds of computing, see `WORKFLOW.md`, Measured times. Checked by eye, not in-game. Fixed a line drawn through labels (`labels.py clean`).
- [2026-12-26] List of all maps with the best source (`maplist.py`, `MAPS.md`), repair of 12 damaged maps, label and icon detection, one-command run (`run.py`, `comfy.sh`).
- [2026-12-26] Test maps done: North Gustaberg [S] (equal to the earlier result), Fei'Yin `rom_18_37`, Chocobo Circuit `rom_284_96`, Ship bound for Selbina `rom_18_53`. Checked by eye, not in-game.
- [2026-12-26] `pasteicons.py`: 13 upscaled icons pasted into North Gustaberg [S].
