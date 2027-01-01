# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as the map mod `ffxi-maps-upscaled`.

## Resume here
- **Goal:** v1.2.0 is released (2027-01-01, GitHub with 12 ZIPs, and Nexus Mods with the 2048 DAT ZIP). Now: fix what the owner or users report. Nothing else was asked for.
- **In progress:** nothing; no background jobs.
- **Nexus packs:** `nexus.py` is tested against a fake API only. Not run yet for v1.2.0: `gh workflow run nexus.yml -f tag=v1.2.0 -f changelog=true` (publishes 11 optional files; ask the owner first).
- **Not verified:** the seven fixed [S] maps in-game (`!zone 98` Sauromugue [S], `!zone 171` Crawlers' Nest [S] on the test server); the Ashita pack; Mappy and FFXIDB outside Jugner Forest [S].
- **Not done:** the Nexus page description does not mention the other packs (manual edit on the site, optional).
- **Test server:** `../lsb-test-server/server.sh start|stop|status|sql "..."|gm <char>`; stopped.
- **Test folders:** `Windower4/plugins/FFXIDB/map/maps/` (was empty) and `drive_c/Mappy/` hold the 1024 PNGs; delete them to undo. The overlay is on 2048. The test server is stopped.
- **Mappy:** starts while the game runs with `flatpak enter <lumoria instance> env <WINE* and LD_LIBRARY_PATH of xiloader.exe> <ge-proton>/files/bin/wine C:\\Mappy\\mappy.exe`; it needs `Maps/map.ini` from Mappy's repository.
- **Other tools:** ximap and boussole read the DATs through Pivot, not tried.

## Completed (2027-01-01)
- Fixed seven rebuilt [S] maps by hand in `remapster.json` (`remapster.py build 35 37 54 73 74 75 77`), compared with XIVision's by eye and by a marker check (`review/side-by-side/`, local).
- Built the 1.2.0 packs with the new `packs.py` into `dat/release-v1.2.0/` (ignored by Git). Every ZIP read back: sizes, counts and difference with the DATs. Mappy names are in `mappy.json`, matched with Mappy's images (the download was removed afterwards). Released later that day.

## Completed (2026-12-29)
- Added Ashita v4 install steps, marked as not tested, from XIPivot's documentation and Ashita's example profile: `INSTALL.md`, `README.md`, `TASKS.md`.
- Released v1.1.1, fixing issue #1 (palette maps drew as stripes): `ffximap.py`. Issue answered and closed.

## Current state
- No failing checks known. The release zips are in `dat/`.
- Not tried with Ashita. Seen in-game under Windower: only North Gustaberg [S], in its earlier version. The patched palette maps and the 35 rebuilt [S] maps are not seen in-game.
- XIPivot's overlays: `remapster,XiView,ffxi-maps-upscaled`. XIVision is off, but keep its folder: `maplist.py` and `maps.py extract` read it. Undo: `settings.xml.bak-2026-12-27` next to `settings.xml`.
- No permission was found for the borrowed maps; take a map out if its maker (or Remapster) asks.

## Known small flaws (left as is)
- `rom_285_40`: at the Bastok exit the player marker is outside the land; the game's own map is like that.
- 16 of XIVision's [S] maps are 1 original pixel higher than the game's: `rom_285_34`, `35`, `40`, `41`, `42`, `44`, `48`, `50`, `53`, `54`, `55`, `73` to `77`.
- A thin line can fade under a text (`rom_282_127`); "??? Quest:" on `rom_285_41` has one color; the mob circles on `rom_283_48` and `49` are smooth, not checkered.

## Next step
Fix maps the owner reports while playing, then make a new release. Files: `WORKFLOW.md` (Steps, Release), `remapster.json`, `labels/<map>.json`, `placed/<map>.json`.

## Working notes
- A rebuilt [S] map: change `remapster.json`, then `remapster.py build <number>`. Comparisons are in `review/remapster-base/` (local); earlier versions are in `dat/release-v1.0.0/`.
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- Ask before a new long run on the graphics card. Use side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
- Rerunning `locate.py` loses hand corrections: the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
