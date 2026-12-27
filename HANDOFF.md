# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as a separate map mod called `ffxi-maps-upscaled`.

## Completed (2026-12-27)
- Rebuilt the 35 [S] maps that share a drawing with a present-day map on Remapster's version (`pairs.py`, `paper.py`, `remapster.py`, `remapster.json`). Left as is: Grauberg [S] and Fort Karugo-Narugo [S], which have no such map.
- Added before/after images to `README.md`, made by `compare.py` in `docs/images/` (the only game images allowed in Git).
- Investigated a report that North Gustaberg [S] (`rom_285_40`) is off at the Bastok Markets [S] exit. Not caused by upscaling; the owner chose to leave it as is. Only docs changed: `HANDOFF.md`, `DECISIONS.md`, `TASKS.md`, `README.md`.
- Earlier that day: all 381 maps (372 upscaled, 9 sharp) installed in the overlay and released as v1.0.0 (zip, `INSTALL.md`, credits; local copy in `dat/release-v1.0.0/`).

## Current state
- No failing checks, no uncommitted changes. XIPivot's overlays: `remapster,XiView,ffxi-maps-upscaled`. XIVision is off, but keep its folder: `maplist.py` and `maps.py extract` read it. Undo: `settings.xml.bak-2026-12-27` next to `settings.xml`.
- Seen in-game: only North Gustaberg [S], in its earlier version. The owner tests the rest while playing.
- No permission was found for the borrowed maps; take a map out if its maker asks.
- Can be deleted: `dat/install-2026-12-27/` (853 MB) and `out/old-palette-bug/`.

## Known small flaws
- `rom_285_40`: at the Bastok exit the player marker is outside the land. The marker is right (checked with LandSandBoat's coordinates); the game's map doesn't draw the last stretch, and XIVision's arrow starts about 12 original pixels northeast of the exit. Left as is.
- 16 of XIVision's [S] maps are 1 original pixel (4 of ours) higher than the game's: `rom_285_34`, `35`, `40`, `41`, `42`, `44`, `48`, `50`, `53`, `54`, `55`, `73` to `77`. Left as is.
- Where a text crosses a thin line, the line can fade (`rom_282_127`, "Revelation Rock").
- "??? Quest:" on `rom_285_41` has one color; the original has a brown "???".
- The pink mob circles on `rom_283_48` and `49` are smooth instead of checkered.

## Next step
Fix maps the owner reports while playing, then make a new release. Files: `WORKFLOW.md` (Steps, Release), and `labels/<map>.json` and `placed/<map>.json` of the map.

**Waiting for the owner:** release the 35 [S] maps rebuilt on Remapster's drawings? They are installed since 2026-12-27, not seen in-game. Comparisons: `review/remapster-base/compare-1.jpg` to `compare-9.jpg` (original above, new below; local only). Remapster asks for credit and says nothing about changed maps. To undo: copy these maps back from `dat/release-v1.0.0/` (the numbers are in `review/remapster-base/pairs.json`). Before a release: change the credits in `README.md`, the example images of Windurst Waters [S], North Gustaberg [S] and Sauromugue Champaign [S], and the version.

## Working notes
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- Ask before a new long run on the graphics card. Use side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
- Rerunning `locate.py` loses hand corrections: the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
