# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as a separate map mod called `ffxi-maps-upscaled`, not part of XIVision or another pack.

## Completed (2026-12-27)
- Label texts and icons for the 8 maps of Ifrit's Cauldron (`rom_283_50` to `57`). Fits score 0.64 to 0.95 and `clean/` was checked by eye; not upscaled.
- Recorded the mod's name and separate release, and that the 9 sharp maps go in unchanged with credit (`DECISIONS.md`, `TASKS.md`). `README.md` has a Credits section; the makers were read from the credit line on the maps.
- The local overlay `XIVision-HD` was renamed to `ffxi-maps-upscaled`, in XIPivot's `data/DATs` and `data/settings.xml` (backup: `settings.xml.bak-ffxi-maps-upscaled`). `WORKFLOW.md` and the README of `ffxi-on-linux` match.

## Current state
- 204 of 372 maps are in `done/`: all 201 of the game's own and 3 labeled (`rom_285_40`, `rom_18_37`, `rom_282_122`). Labels and icons are written for 23 more (`rom_283_35` to `57`), not upscaled; 145 still need theirs.
- The overlay holds 218 files: those 204, the 9 sharp ones, and 5 rejected Real-ESRGAN tests (`ROM/17/111`, `282/127`, `283/15`, `283/68`, `285/48`), which must be replaced before a release. The replaced `ROM/285/40.DAT` is in `dat/replaced-2026-12-27/`; `dat/install-2026-12-27/` (853 MB) can be deleted.
- Not tested in-game: the 213 installed maps and the renamed overlay.
- No permission was found for the borrowed maps: XIVision and XICombinedMaps have no license, Moophorizon's page is gone, and Remapster's terms were not checked.
- Everything is committed; ComfyUI is stopped. No known bugs.

## Open questions for the owner
1. How do the installed maps look in-game? Asked to check: no overlay error at launch, North Gustaberg [S], Fei'Yin, Eastern Altepa Desert, the Bastok region map, Chocobo Circuit (small names), King Ranperre's Tomb or Kazham (size), and the map size and position marker on each.
2. Remove the 5 rejected test maps for now, so that XIVision's show? They stay unless the owner says so.
3. Write the next batch of labels first (recommended), or upscale the 23 maps?

## Working notes
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- The owner wants a progress update about every 10 minutes in long runs, VRAM and RAM use told beforehand (`WORKFLOW.md`, Memory use), labels written in separate batches, and side-by-side images with the original for choices about looks.
- Estimate for all remaining work: 4.5 to 7 hours, or 3 to 5 with upscaling during the label writing. The estimate is from when 153 maps, with about 2,440 detected labels, were left; now it is 145.
- Labels: `detect.py` finds only what XIVision added, and nothing on 20 maps that equal the game's own, such as Rabao. Add the game's brown names and titles by hand, and check its icons (it found 8 of 13 on North Gustaberg [S]). No OCR; read `review/*.png` (3x, so divide by 3) and measure tight ink boxes.
- Fast batch: view review images two to a sheet (crop 150,120 to 1440,1350); score all labels with `labels.fit1` in one pool of 12 processes with `OPENBLAS_NUM_THREADS=1`; run `run.before(map)` in 6 threads; look at `clean/`.
- After upscaling the 23 maps, look at the white checkered areas (35, 36, 48, 49, 52, 54, 56, 57), the circled 1 and 2 (53, 50), the red arrows beside a square (50, 51), the single letters and the blue dots.
- To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
- To install: `maps.py build DRIVE_C done <folder> <maps>`, check that Remapster and XiView lack the same paths, copy each file into the overlay as `.part`, rename it, compare checksums.

## Next step
Ask questions 1 and 3; fix in-game problems first. Then labels for Quicksand Caves (from `rom_283_58`): `WORKFLOW.md` (Labels, Icons) and `review/rom_283_58.png` and `.json`. Or upscale: `./comfy.sh` in its own terminal, `"$PY" -B run.py rom_283_35 ... rom_283_57`, and compare `done/` with `src/`.
