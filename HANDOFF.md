# HANDOFF.md

## Resume here

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks. The owner's source order: Remapster (don't redo those), labeled maps, other maps, and the game's own maps if there is no other source. The last request was to make the list and prepare all tools; both are finished.

**Done (2026-12-26)**
- `MAPS.md` / `maps.json`: 9 sharp maps from XICombinedMaps to install as they are, 171 labeled maps and 201 of the game's own maps to upscale. 61 placeholders skipped.
- Tools written: `maplist.py`, `maps.py` (extract, repair, build, ready), `detect.py`, `run.py`, `comfy.sh`. Commands in `WORKFLOW.md`, Steps.
- Tested end to end on 5 maps, in `done/` (local only): `rom_285_40` (pixel-identical to the earlier `out/icons/`), `rom_18_37`, `rom_284_96`, `rom_18_53`, and `rom_282_122` (Eastern Altepa Desert, timed: 42 seconds of computing, see `WORKFLOW.md`). Three were looked at closely by eye (`rom_18_37`, `rom_284_96`, `rom_282_122`); none seen in-game.
- DAT encoding tested on all 372 maps. The temporary test DATs were deleted; build them again before installing.
- Committed and pushed.

**State**
- `src/`, `game/`, `review/` and `xicombined/` (the unpacked zip) are filled, local only.
- Labels written: `rom_285_40`, `rom_18_37`, `rom_282_122`. The other 168 labeled maps need theirs.
- In the game's `XIVision-HD` overlay now: North Gustaberg [S] with redrawn labels but the old icons, and 5 test maps as rejected Real-ESRGAN versions. Nothing was installed this session.
- ComfyUI is stopped; nothing runs in the background.

**Findings that matter next**
- `detect.py` finds only what XIVision added; the game's own brown names and titles must be added to `labels/` by hand. It found 8 of 13 icons on North Gustaberg [S]; check its icon names too.
- 20 labeled maps, such as Rabao, equal the game's own, so `detect.py` finds nothing there.
- Without a labels file, the game's own maps get a plain upscale, so small names may come out slightly misshapen. The owner was told this.
- No OCR is installed. The plan told to the owner: Claude reads the texts from `review/*.png` in batches.

**Open questions for the owner**
1. Start the run of the 201 game maps (about an hour), or write labels first? Asked, not answered.
2. Install the 9 sharp maps and the 5 finished ones? Offered, not answered.
3. Is the Bastok emblem in North Gustaberg [S] fine, or should it be softened?

**Next step:** on a yes to 1, start `./comfy.sh` in the background, then `"$PY" -B run.py` in the background. It goes through all maps in list order: labeled maps without a labels file get a plain upscale first (about 45 minutes extra), which is needed later anyway. To do only the game's maps, pass their names from `maps.json` (`source` is `game`). Otherwise write `labels/` and `placed/` for a first batch from `review/`.
