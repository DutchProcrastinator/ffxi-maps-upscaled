# TASKS.md — Project State & Continuity Tracker

## Current Focus
- The first 372 maps are upscaled and compared with the originals. All are installed. Released as v1.2.0. Next: fix what turns up in-game.

## Immediate Next Steps
0. The 299 maps without Remapster (`DECISIONS.md`): upscaled and labels redrawn (2027-01-02), 17 labeled maps without a result. Checked and fixed (2027-01-02). Next: put the 35 [S] maps back on their own upscale, release.
1. The owner tests the maps while playing; fix the ones that look wrong and make a new release.
2. No permission was found for the borrowed maps from XIVision and XICombinedMaps (no license): take a map out if its maker asks. Vana'diel Atlas (the origin of many XIVision maps) is credited in `README.md`; its FAQ, seen only as a search summary, allows reuse with a credit and link. The released ZIPs get that credit with the next release. Moop's three maps are replaced by our own (2027-01-02); the released v1.2.0 ZIPs still contain Moop's.


## Active Bugs / Blockers
- Jugner Forest [S] (`rom_285_34`): lines run through the legend at the bottom left and "Claws of the Griffon" is partly broken up. Seen in the installed map (rebuilt on Remapster's drawing), not in-game. Our own upscale in `done/` does not have it, so swapping the [S] maps back fixes it.
- No result in `done/` for 17 maps, all without `labels/`: Dynamis `rom_267_112` to `116` and `118` to `123` (monospaced text in boxes: needs a monospaced style in `labels.py` for `blocks.py`), and `rom_293_0`, `293_1`, `293_6`, `302_66`, `302_78`, `307_19` (Arial legends over pictures, `texts/arial.txt` should do). Using their plain upscale, with softer text, is the other choice.
- Lines can break or fade under a redrawn text: `rom_285_34` (arrow at "Tisaret River"), `rom_285_32` (green arrow at "Eastgate"), `rom_17_31` (blue paths at "Vomp Hill"), `rom_17_27` (coast at "Sands"), `rom_282_127`. Taking the label out of `labels/` keeps the line and leaves the text soft (done for "Stoneserpent Square" on `rom_284_18`).
- Small marks beside some texts: after banner titles (`rom_284_18`, `rom_283_114` to `117`, "Duchy of Jeuno" on `rom_17_47`) and before a few monster names (`rom_283_58`, `283_61`).
- Minor: `rom_283_1` "Kirin" is larger than the original; `rom_283_50` to `57` show "IFRIT'S" where the original has a double mark; some quotes and spaces differ (`rom_284_19`).

## Recently Completed
- [2027-01-01] The Nexus workflow also uploads the optional packs and the changelog (`nexus.py`). Run for v1.2.0: 11 packs and the changelog uploaded; the Nexus page was not looked at.
- [2027-01-01] Released v1.2.0: the seven fixed [S] maps and packs for Mappy, FFXIDB, Ashita Minimap (**not tested**), images and 1024 DATs. Uploaded to Nexus Mods by the workflow. Mappy and FFXIDB tried in one zone, before the map fixes.
- [2027-01-01] Fixed rebuilt [S] maps that differed from XIVision's: Vunkerl Inlet's Rolanberry exit, La Vaule's area names, Sauromugue's compass, and missing or damaged markers on Crawlers' Nest and Garlaige Citadel. DATs installed. Not seen in-game.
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
