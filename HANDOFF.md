# HANDOFF.md

## Resume here

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks. The owner's source order: Remapster (don't redo those), labeled maps, other maps, and the game's own maps if there is no other source. The run of the game's own maps is finished (201 of 201 in `done/`); the 168 labeled maps are next.

**Done (2026-12-27)**
- Labels and icons written for 15 maps, not upscaled yet: Ve'Lugannon Palace and The Shrine of Ru'Avitau (`rom_283_35` to `rom_283_49`). Texts read by eye and scored with `labels.py fit`; the erased maps (`clean/`) were looked at for 8 of them (35, 36, 44 to 49). To finish them: `./comfy.sh`, then `run.py` with these names, about 8 minutes.
- Look at after upscaling them: the white checkered areas (35, 36, 48, 49), which `clean` smooths to an even tint, and the single letters and blue dots, which are left to the plain upscale.
- All 201 of the game's own maps are upscaled, 16 seconds each. Every one was compared with its original by numbers (size, brightness, shifted or changed areas) and seen as a thumbnail; 14 were looked at enlarged. None seen in-game.
- Colored specks on (at most) the 19 low-color city maps and charts (`rom_18_63` to `rom_18_97`, `rom_18_122` to `rom_18_124`), worst on the Sky chart `rom_18_123`, are in the game's own images; upscaling makes them sharper. The burnt hole on `rom_285_45` is original too.

**Done (2026-12-26)**
- `MAPS.md` / `maps.json`: 9 sharp maps from XICombinedMaps to install as they are, 171 labeled maps and 201 of the game's own maps to upscale. 61 placeholders skipped.
- Tools written: `maplist.py`, `maps.py` (extract, repair, build, ready), `detect.py`, `run.py`, `comfy.sh`. Commands in `WORKFLOW.md`, Steps.
- Tested end to end on 5 maps, in `done/` (local only): `rom_285_40` (pixel-identical to the earlier `out/icons/`), `rom_18_37`, `rom_284_96`, `rom_18_53`, and `rom_282_122` (Eastern Altepa Desert, timed: 42 seconds of computing, see `WORKFLOW.md`). Three were looked at closely by eye (`rom_18_37`, `rom_284_96`, `rom_282_122`); none seen in-game.
- DAT encoding tested on all 372 maps. The temporary test DATs were deleted; build them again before installing.
- `labels.py clean` fixed: a label's leader line was drawn through the text ("Quicksand Caves 1"). The two older labeled maps change by at most 1/255 in 70 pixels; their `done/` files were not remade.

**State**
- `src/`, `game/`, `review/` and `xicombined/` (the unpacked zip) are filled, local only.
- Labels written: `rom_285_40`, `rom_18_37`, `rom_282_122` (finished) and `rom_283_35` to `rom_283_49` (not upscaled). The other 153 labeled maps need theirs.
- In the game's `XIVision-HD` overlay now: North Gustaberg [S] with redrawn labels but the old icons, and 5 test maps as rejected Real-ESRGAN versions. None of the maps in `done/` are installed.
- ComfyUI is stopped; nothing runs in the background.

**Findings that matter next**
- `detect.py` finds only what XIVision added; the game's own brown names and titles must be added to `labels/` by hand. It found 8 of 13 icons on North Gustaberg [S]; check its icon names too.
- 20 labeled maps, such as Rabao, equal the game's own, so `detect.py` finds nothing there.
- Without a labels file, the game's own maps get a plain upscale, so small names may come out slightly misshapen. The owner was told this.
- No OCR is installed. The plan told to the owner: Claude reads the texts from `review/*.png` in batches.

- `DRIVE_C` is outside the home folder; its path is in the docs of the sister project `../ffxi-on-linux` (search for `drive_c`). Searching the home folder for it takes over 40 seconds and finds nothing.
- Way of working that went well for labels: read `review/$M.png` (3x, so divide by 3), measure tight ink boxes from the pixels, write both files, run `run.py $M`, then compare enlarged crops of `src/` and `done/` side by side. Missed by `detect.py` on `rom_282_122`: icon `black-1`; wrong: `tiny-dark-green` on a letter p.
- What to leave out of `labels/` and `placed/` (credits, outlined red names, small black dots) is in `WORKFLOW.md`.
- Expected time: labeled maps 1.5 to 2 hours of computing plus at least 1.25 hours of writing labels, and checking on top.

**Open questions for the owner**
1. Install the 9 sharp maps and the 204 finished ones? Offered, not answered.
2. Smooth the colored specks on the low-color maps and upscale those again (about 5 minutes of computing)?
3. Is the Bastok emblem in North Gustaberg [S] fine, or should it be softened?

**From the last conversation (2026-12-27)**
- The owner wants a progress update every 10 minutes or so during long runs, and to know the VRAM and RAM use beforehand (measured: `WORKFLOW.md`, Memory use).
- Questions 1 and 2 were put to the owner together: install everything now (recommended, to judge the maps in-game before doing the labeled ones), or fix the specks first. Not answered.
- Idea for the specks, not tried: smooth the palette dithering before upscaling, as `labels.py clean` does for labeled maps. That step damages arrows, thin lines, crosses and the border, so compare closely. Not every one of the 19 maps was checked for specks; `rom_18_122` looked fine enlarged.
- To redo a finished map, remove its file from both `out/seedvr2-7b/` and `done/`, or `run.py` skips it.
- The owner wants the label writing done separately, in batches, without the full upscaling run.

**Next step:** on a yes to 1, build the DATs and install them (`WORKFLOW.md`, Steps 6 and 7), then have the owner check a few in-game. Separately: write `labels/` and `placed/` for the next batch from `review/` (suggestion: Ifrit's Cauldron `rom_283_50` to `57` and Quicksand Caves `rom_283_58` to `63`), and upscale the 15 maps that have theirs.
