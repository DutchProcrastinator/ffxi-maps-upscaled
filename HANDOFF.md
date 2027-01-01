# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as the map mod `ffxi-maps-upscaled`.

## Resume here
- **Goal:** release 1.2.0, with packs for other mods (agreed scope and state: `TASKS.md`). The packs are built; don't publish before the owner and Claude have tested them side by side on the test server.
- **Done:** `packs.py` and `mappy.json` are committed and pushed; the ZIPs in `dat/release-v1.2.0/` were built with them and read back. The first Mappy naming (the game's map numbers) was wrong and is fixed; 20 random names were checked by eye.
- **Not verified:** nothing is tried in Mappy, FFXIDB or in-game. In Mappy, check that the position marker lands right, especially on [S] maps rebuilt on Remapster's drawings.
- **In progress:** nothing; only this note is uncommitted. No background jobs.
- **Testing (started 2027-01-01):** the 353 FFXIDB 2048 PNGs are in `Windower4/plugins/FFXIDB/map/maps/` (empty before; delete them to undo); the test server was started (`../lsb-test-server/server.sh stop`). Then: 1024 set, 1024 DATs, Mappy.
- **Now in place (2027-01-01):** the 1024 FFXIDB and Mappy PNGs; both work, and so do the 1024 DATs (owner). The overlay is back on 2048. Next: publish (`TASKS.md`).
- **Other tools:** the Ashita Minimap pack is built (`dat/release-v1.2.0/*-ashita-*.zip`), not tested; ximap and boussole read the DATs through Pivot, not tried.
- **Mappy:** v1.6.0 with our 2048 maps is copied to `drive_c/Mappy/` (delete to undo). It starts while the game runs with `flatpak enter <lumoria instance> env <WINE* and LD_LIBRARY_PATH of xiloader.exe> <ge-proton>/files/bin/wine C:\\Mappy\\mappy.exe`; it works (owner, Jugner Forest [S]), as does FFXIDB there. It needs `Maps/map.ini` from Mappy's repository.
- **Open questions:** none.
- **Note:** commit `12cc312` (daily Bluesky post workflow) appeared during the session and is not from this work.
- **Next step:** when the owner wants to test, plan the side-by-side test of the packs (`TASKS.md`, `WORKFLOW.md` "Other packs").

## Completed (2027-01-01)
- Built the 1.2.0 packs with the new `packs.py` into `dat/release-v1.2.0/` (ignored by Git). Every ZIP read back: sizes, counts and difference with the DATs. Mappy names are in `mappy.json`, matched with Mappy's images (the download was removed afterwards). Not published, not tried in Mappy, FFXIDB or in-game.

## Completed (2026-12-29)
- Added Ashita v4 install steps, marked as not tested, from XIPivot's documentation and Ashita's example profile: `INSTALL.md`, `README.md`, `TASKS.md`.
- Released v1.1.1, fixing issue #1 (palette maps drew as stripes): `ffximap.py`. Issue answered and closed.

## Current state
- No failing checks known. The release zips are in `dat/`; the Ashita steps are only in the repository, not in a release.
- Not tried with Ashita. Seen in-game under Windower: only North Gustaberg [S], in its earlier version. The patched palette maps and the 35 rebuilt [S] maps are not seen in-game.
- XIPivot's overlays: `remapster,XiView,ffxi-maps-upscaled`. XIVision is off, but keep its folder: `maplist.py` and `maps.py extract` read it. Undo: `settings.xml.bak-2026-12-27` next to `settings.xml`.
- No permission was found for the borrowed maps; take a map out if its maker (or Remapster) asks.

**Open (2027-01-01):** flaws on rebuilt [S] maps, see `TASKS.md`; ask whether to fix before publishing 1.2.0. Side-by-side sheets: `review/side-by-side/` (local). The test server is stopped.

## Known small flaws (left as is)
- `rom_285_40`: at the Bastok exit the player marker is outside the land; the game's own map is like that.
- 16 of XIVision's [S] maps are 1 original pixel higher than the game's: `rom_285_34`, `35`, `40`, `41`, `42`, `44`, `48`, `50`, `53`, `54`, `55`, `73` to `77`.
- A thin line can fade under a text (`rom_282_127`); "??? Quest:" on `rom_285_41` has one color; the mob circles on `rom_283_48` and `49` are smooth, not checkered.

## Next step
Test the 1.2.0 packs with the owner, see `TASKS.md`; don't publish before that. Also: fix maps the owner reports while playing, then make a new release. Files: `WORKFLOW.md` (Steps, Release), `labels/<map>.json`, `placed/<map>.json`.

## Working notes
- A rebuilt [S] map: change `remapster.json`, then `remapster.py build <number>`. Comparisons are in `review/remapster-base/` (local); earlier versions are in `dat/release-v1.0.0/`.
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- Ask before a new long run on the graphics card. Use side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
- Rerunning `locate.py` loses hand corrections: the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
