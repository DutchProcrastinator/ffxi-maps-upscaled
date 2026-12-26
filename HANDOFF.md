# HANDOFF.md

## Resume here

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks. The owner's source order: Remapster (don't redo those), labeled maps, other maps, and the game's own maps if there is no other source. The run of the game's own maps is finished (201 of 201 in `done/`); of the 168 labeled maps left, 15 have their labels written and 153 don't.

**Done (2026-12-27)**
- Labels and icons written for 15 maps, not upscaled yet: Ve'Lugannon Palace and The Shrine of Ru'Avitau (`rom_283_35` to `rom_283_49`). Texts read by eye and scored with `labels.py fit`; the erased maps (`clean/`) were looked at for 8 of them (35, 36, 44 to 49). To finish them: `./comfy.sh`, then `run.py` with these names, about 8 minutes.
- Look at after upscaling them: the white checkered areas (35, 36, 48, 49), which `clean` smooths to an even tint, and the single letters and blue dots, which are left to the plain upscale.
- All 201 of the game's own maps are upscaled, 16 seconds each. Every one was compared with its original by numbers (size, brightness, shifted or changed areas) and seen as a thumbnail; 14 were looked at enlarged. None seen in-game.
- The colored specks on 14 low-color maps are smoothed (`specks.py`, see `WORKFLOW.md`, Colored specks), and the Bastok emblem on North Gustaberg [S] is softened; the owner chose both from the images in `compare-choices/` (local only). The other 5 low-color maps measured almost no specks. The burnt hole on `rom_285_45` is original too.

**Done (2026-12-26)**
- `MAPS.md` / `maps.json`: 9 sharp maps from XICombinedMaps to install as they are, 171 labeled maps and 201 of the game's own maps to upscale. 61 placeholders skipped.
- Tools written: `maplist.py`, `maps.py` (extract, repair, build, ready), `detect.py`, `run.py`, `comfy.sh`. Commands in `WORKFLOW.md`, Steps.
- Tested end to end on 5 maps, in `done/` (local only): `rom_285_40` (pixel-identical to the earlier `out/icons/`, except the emblem since 2026-12-27), `rom_18_37`, `rom_284_96`, `rom_18_53`, and `rom_282_122` (Eastern Altepa Desert, timed: 42 seconds of computing, see `WORKFLOW.md`). Three were looked at closely by eye (`rom_18_37`, `rom_284_96`, `rom_282_122`); none seen in-game.
- DAT encoding tested on all 372 maps. The installed maps' DATs are in `dat/install-2026-12-27/` (853 MB, local only, can be deleted).
- `labels.py clean` fixed: a label's leader line was drawn through the text ("Quicksand Caves 1"). The two older labeled maps change by at most 1/255 in 70 pixels; their `done/` files were not remade.

**State**
- `src/`, `game/`, `review/` and `xicombined/` (the unpacked zip) are filled, local only.
- Labels written: `rom_285_40`, `rom_18_37`, `rom_282_122` (finished) and `rom_283_35` to `rom_283_49` (not upscaled). The other 153 labeled maps need theirs.
- In the game's `ffxi-maps-upscaled` overlay now (called `XIVision-HD` until 2026-12-27; not started in-game since the rename): 5 test maps as rejected Real-ESRGAN versions. Installed on 2026-12-27: the 204 maps in `done/` and the 9 sharp ones, each identical to its build. The one replaced file (`ROM/285/40.DAT`) is kept in `dat/replaced-2026-12-27/`; the 5 rejected test maps (`ROM/17/111`, `282/127`, `283/15`, `283/68`, `285/48`) are still there until their labeled versions are done.
- ComfyUI is stopped; nothing runs in the background.

**Findings that matter next**
- `detect.py` finds only what XIVision added; the game's own brown names and titles must be added to `labels/` by hand. It found 8 of 13 icons on North Gustaberg [S]; check its icon names too.
- 20 labeled maps, such as Rabao, equal the game's own, so `detect.py` finds nothing there.
- Without a labels file, the game's own maps get a plain upscale, so small names may come out slightly misshapen. The owner was told this.
- No OCR is installed. The plan told to the owner: Claude reads the texts from `review/*.png` in batches.

- `DRIVE_C` is outside the home folder; its path is in the docs of the sister project `../ffxi-on-linux` (search for `drive_c`). Searching the home folder for it takes over 40 seconds and finds nothing.
- Way of working that went well for labels: read `review/$M.png` (3x, so divide by 3), measure tight ink boxes from the pixels, write both files, run `run.py $M`, then compare enlarged crops of `src/` and `done/` side by side. Missed by `detect.py` on `rom_282_122`: icon `black-1`; wrong: `tiny-dark-green` on a letter p.
- What to leave out of `labels/` and `placed/` (credits, outlined red names, small black dots) is in `WORKFLOW.md`.

**Open questions for the owner**
1. How do the installed maps look in-game? Asked to check: North Gustaberg [S], Fei'Yin, Eastern Altepa Desert, the Bastok region map, Chocobo Circuit (small names), King Ranperre's Tomb or Kazham (size), and on each the map size and the position marker. Told: restart the game if an old map still shows.
2. Remove the 5 rejected test maps from the overlay for now, so that XIVision's normal maps show (Ranguemont Pass, Western Altepa Desert, Den of Rancor, Rabao, Windurst Waters [S])? Offered; they stay unless the owner says so.
3. Write the next batch of labels (recommended), or upscale the 15 maps first?

**Distribution:** a separate map mod of the owner's own, not part of XIVision or another pack (set by the owner on 2026-12-27). It is called `ffxi-maps-upscaled`, like the repository and the overlay. The 9 sharp maps go in with credit (`README.md`, Credits). See `TASKS.md`, step 5.

**From the last conversation (2026-12-27)**
- The owner wants a progress update every 10 minutes or so during long runs, and to know the VRAM and RAM use beforehand (measured: `WORKFLOW.md`, Memory use).
- Estimate given for all remaining work: 4.5 to 7 hours, or 3 to 5 with upscaling during the label writing. The 153 maps left have about 2,440 detected labels, 16 each; the 15 done had about 4 each.
- To redo a finished map, remove its file from both `out/seedvr2-7b/` and `done/`, or `run.py` skips it.
- The owner wants the label writing done separately, in batches, without the full upscaling run.
- For choices about looks, the owner wants side-by-side example images to compare, with the original included.
- To install later batches: `maps.py build DRIVE_C done <folder> <maps>`, check that Remapster and XiView don't have the same paths (they go first), copy each file into `ffxi-maps-upscaled` as `.part` and rename it, then compare checksums. XIPivot's settings already list the overlay.
- Fast way for a batch: view the review images two to a sheet (crop 150,120 to 1440,1350 of the 3x image); score all labels of all maps with `labels.fit1` in one pool of 12 processes (55 labels: 2 seconds, with `OPENBLAS_NUM_THREADS=1`) instead of `labels.py fit` map by map; save the files; run `run.before(map)` in 6 threads (15 maps: 6 seconds); look at `clean/`.
- Keep commands short: run independent slow parts at the same time, without skipping checks.

**Next step:** ask open questions 1 and 3, unless the owner already said. Labels: start with `review/rom_283_50.png` and `.json` (Ifrit's Cauldron, `rom_283_50` to `57`, then Quicksand Caves, `rom_283_58` to `63`), using `WORKFLOW.md`, Labels and Icons. Upscaling: `./comfy.sh` in its own terminal, then `"$PY" -B run.py rom_283_35 ... rom_283_49`, and compare `done/` with `src/`. If the owner finds a problem in-game, fix that first.
