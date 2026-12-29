# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as a separate map mod called `ffxi-maps-upscaled`.

## Completed (2026-12-27)
- Released v1.1.0 (local copy in `dat/release-v1.1.0/`), with new example images from `compare.py`.
- Rebuilt the 35 [S] maps that share a drawing with a present-day map on Remapster's version (`pairs.py`, `paper.py`, `remapster.py`, `remapster.json`). Left as is: Grauberg [S] and Fort Karugo-Narugo [S], which have no such map.
- Added before/after images to `README.md`, made by `compare.py` in `docs/images/` (the only game images allowed in Git).
- Investigated a report that North Gustaberg [S] (`rom_285_40`) is off at the Bastok Markets [S] exit. Not caused by upscaling; the owner chose to leave it as is. Only docs changed: `HANDOFF.md`, `DECISIONS.md`, `TASKS.md`, `README.md`.
- Earlier that day: all 381 maps (372 upscaled, 9 sharp) installed in the overlay and released as v1.0.0 (zip, `INSTALL.md`, credits; local copy in `dat/release-v1.0.0/`).

## Current state
- 2026-12-29: released v1.1.1 (local copy in `dat/release-v1.1.1/`), fixing issue #1: the 37 palette maps kept the palette byte. Installed maps are patched, not seen in-game. No reply posted on the issue.
- No failing checks, no uncommitted changes. XIPivot's overlays: `remapster,XiView,ffxi-maps-upscaled`. XIVision is off, but keep its folder: `maplist.py` and `maps.py extract` read it. Undo: `settings.xml.bak-2026-12-27` next to `settings.xml`.
- Seen in-game: only North Gustaberg [S], in its earlier version. The owner tests the rest while playing.
- No permission was found for the borrowed maps; take a map out if its maker asks.
- Cleaned up on 2026-12-29: build folders, overlay backups, upscaler tests and unpacked release copies are in the trash (5.6 GB). `dat/` then held only the release zips.

## Known small flaws
- `rom_285_40`: at the Bastok exit the player marker is outside the land. The marker is right (checked with LandSandBoat's coordinates); the game's map doesn't draw the last stretch, and XIVision's arrow starts about 12 original pixels northeast of the exit. Left as is.
- 16 of XIVision's [S] maps are 1 original pixel (4 of ours) higher than the game's: `rom_285_34`, `35`, `40`, `41`, `42`, `44`, `48`, `50`, `53`, `54`, `55`, `73` to `77`. Left as is.
- Where a text crosses a thin line, the line can fade (`rom_282_127`, "Revelation Rock").
- "??? Quest:" on `rom_285_41` has one color; the original has a brown "???".
- The pink mob circles on `rom_283_48` and `49` are smooth instead of checkered.

## Next step
Fix maps the owner reports while playing, then make a new release. Files: `WORKFLOW.md` (Steps, Release), and `labels/<map>.json` and `placed/<map>.json` of the map.

**The 35 rebuilt [S] maps:** installed and released in v1.1.0, not seen in-game. Comparisons: `review/remapster-base/compare-1.jpg` to `compare-9.jpg` (local only). Remapster asks for credit (given) and says nothing about changed maps; take them out if it asks. To go back: the earlier versions are in `dat/release-v1.0.0/`, their numbers in `review/remapster-base/pairs.json`. To change one: `remapster.json`, then `remapster.py build <number>`.

## Working notes
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- Ask before a new long run on the graphics card. Use side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
- Rerunning `locate.py` loses hand corrections: the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
