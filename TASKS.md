# TASKS.md — Project State & Continuity Tracker

## Current Focus
- All 372 maps in `MAPS.md` are upscaled and compared with the originals. Next: install the last 168 and check in-game.

## Immediate Next Steps
1. Install the 168 maps built in `dat/build-2026-12-27/` (see `HANDOFF.md`).
2. The owner checks a few maps in-game.
3. Before the release as a separate map mod: make sure the 5 rejected test maps are replaced (they are among the 168) and ship the credits from `README.md` with it. The 9 sharp maps go in, with credit. No permission was found for the borrowed maps: XICombinedMaps has no license either, and XIVision's repository has no license and credits unnamed community authors.

## Active Bugs / Blockers
- 37 maps in `done/` were made from palette maps that `ffximap.py` read wrongly (fixed 2026-12-27; the maps are not redone). Extract, check label positions and upscale again:
  - 25 of the game's own maps, all installed: `rom_17_107` to `110`, `rom_18_39`, `40`, `53` to `57`, `68`, `74`, `79`, `89` to `97`, `123`, `124`. Check whether `specks.py` is still needed.
  - 12 labeled maps, 2 installed: `rom_17_111`, `117`, `rom_18_20`, `21`, `22`, `37`, `38`, `48`, `50`, `114`, `115`, `121`. `repair()` in `maps.py` and `BASE` in `maplist.py` are probably no longer needed; `labels/` and `placed/` were located on wrong images.

## Recently Completed
- [2026-12-27] Upscaled the last 168 labeled maps and corrected icons on 65 of them. Not installed, not seen in-game.
- [2026-12-27] Label texts and icons of the 8 maps of Ifrit's Cauldron. Not upscaled.
- [2026-12-27] Installed 213 maps in the `ffxi-maps-upscaled` overlay (then called `XIVision-HD`): 204 upscaled and 9 sharp ones. Not seen in-game.
- [2026-12-27] Colored specks smoothed on 14 maps (`specks.py`) and the Bastok emblem on North Gustaberg [S] softened. Not seen in-game.
- [2026-12-27] Label texts and icons of 15 maps: Ve'Lugannon Palace and The Shrine of Ru'Avitau. Not upscaled.
- [2026-12-27] All 201 of the game's own maps upscaled and compared with the originals. Not seen in-game.
- [2026-12-26] Timed test map Eastern Altepa Desert `rom_282_122`: 42 seconds of computing, see `WORKFLOW.md`, Measured times. Checked by eye, not in-game. Fixed a line drawn through labels (`labels.py clean`).
- [2026-12-26] List of all maps with the best source (`maplist.py`, `MAPS.md`), repair of 12 damaged maps, label and icon detection, one-command run (`run.py`, `comfy.sh`).
- [2026-12-26] Test maps done: North Gustaberg [S] (equal to the earlier result), Fei'Yin `rom_18_37`, Chocobo Circuit `rom_284_96`, Ship bound for Selbina `rom_18_53`. Checked by eye, not in-game.
- [2026-12-26] `pasteicons.py`: 13 upscaled icons pasted into North Gustaberg [S].
