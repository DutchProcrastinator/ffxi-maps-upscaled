# TASKS.md — Project State & Continuity Tracker

## Current Focus
- All 372 maps in `MAPS.md` are upscaled and compared with the originals. All are installed. Released as v1.1.1. Next: fix what turns up in-game.

## Immediate Next Steps
1. The owner tests the maps while playing; fix the ones that look wrong and make a new release.
2. No permission was found for the borrowed maps from XIVision and XICombinedMaps (no license): take a map out if its maker asks.

## Release 1.2.0 (packs built 2027-01-01, not published)
- Built in `dat/release-v1.2.0/` with `packs.py`: DATs in 1024 and 2048 (same content as v1.1.1), image, Mappy, FFXIDB and Ashita Minimap ZIPs in both sizes.
- Works in-game (owner, 2027-01-01, test server, Jugner Forest [S]): Mappy and FFXIDB with the 2048 and the 1024 packs, and the 1024 DATs. Not tried: other zones, several floors.
- The Ashita pack is **not tested**; say so in the release notes and install steps.
- Test them side by side on the test server, together with the owner. Nothing is tried in Mappy, FFXIDB or in-game.
- Mappy names are matched with Mappy's images (`mappy.json`); check in Mappy that markers are at the right place.
- Then publish: add install steps for the new packs to `INSTALL.md` and `README.md`, change the version there, and attach all ZIPs before publishing.

## Active Bugs / Blockers
Found 2027-01-01, side by side with XIVision's maps; all on rebuilt [S] maps, so also in v1.1.x. Not fixed.
- `rom_285_35` Vunkerl Inlet [S]: a broken black line at the Rolanberry exit, and the exit's shape differs from XIVision's.
- `rom_285_77` Crawlers' Nest [S]: one Wooden Gate marker is missing and the Kalsu-Kalasu marker is nearly invisible.
- `rom_285_37` La Vaule [S]: the brown area names are much smaller and fainter.
- `rom_285_54` Sauromugue [S]: the compass is top left instead of bottom right.
- Other rebuilt maps may have small markers missing too: compare marker by marker.

## Recently Completed
- [2026-12-29] Added Ashita v4 install steps to `INSTALL.md`, from XIPivot's documentation. Not tested with Ashita.
- [2026-12-29] Released v1.1.1: the 37 palette maps no longer draw as stripes (issue #1, answered and closed). Not seen in-game by the owner.
- [2026-12-27] Released v1.1.0 on GitHub, with the 35 rebuilt [S] maps. Those are not seen in-game.
- [2026-12-27] Rebuilt 35 [S] maps on Remapster's drawings (`remapster.py`). Compared with the originals by eye. Installed the same day. Not seen in-game.
- [2026-12-27] Added before/after images to `README.md` (`compare.py`, `docs/images/`). No in-game screenshots yet.
- [2026-12-27] Checked North Gustaberg [S] after an in-game report: the mismatch at the Bastok exit is in the game's own map. Left as is.
- [2026-12-27] Released v1.0.0 on GitHub with install instructions (`INSTALL.md`). Not seen in-game.
- [2026-12-27] Installed the last 194 maps (168 labeled, 26 corrected) and turned off the XIVision overlay. All 381 maps are installed. Not seen in-game.
- [2026-12-27] Redid the 37 palette maps after fixing the reader. Compared with the originals by numbers and by eye. Not installed, not seen in-game.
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
