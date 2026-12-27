# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as a separate map mod called `ffxi-maps-upscaled`, not part of XIVision or another pack.

## Resume here
Written 2026-12-27, after a test and a bug found by it.

**Reader bug, fixed:** palette maps were read 4 bytes too early (wrong colors, drawing 4 of 512 pixels too far right). The 37 maps made that way are redone and compared with their originals: no shift left, colors right. DATs are in `dat/build-palette-2026-12-27/`. All 37 are installed. The old results are in `out/old-palette-bug/` (can be deleted).

**Test, waiting for the owner's verdict:** Windurst Waters [S] (`rom_285_48`) on Remapster's drawing, with the [S] map's labels and icon: `review/remapster-base/side-by-side.png`, made by `test_48.py` in the same folder (local only). 35 of the 38 [S] maps have a present-day Remapster map with the same drawing (match 0.94 or higher); not Grauberg [S] and Fort Karugo-Narugo [S] (2). Remapster's own labels, icons and label lines have to be erased by hand-written areas on each map.

**Open questions:** use Remapster's drawings for the 35 [S] maps? Remapster asks for credit; it says nothing about changed maps.

## Current state (2026-12-27)
- All 372 maps are in `done/`. The last 145 were compared with the originals: by numbers for every map, icon and label, and by eye for the worst ones and in an overview.
- Icons on 65 maps were corrected and those maps upscaled again (`WORKFLOW.md`, Icons).
- All 381 maps (372 upscaled, 9 sharp) are installed in the overlay `ffxi-maps-upscaled`, checked by checksum. The last 194 (168 labeled, 26 corrected) were installed on 2026-12-27; the 31 files they replaced are in `dat/replaced-by-194-2026-12-27/`. The rejected Real-ESRGAN tests are gone from the overlay.
- XIPivot's active overlays are now `remapster,XiView,ffxi-maps-upscaled`; XIVision was taken out at the owner's request. Its folder is still there, because `maplist.py` and `maps.py extract` read it. Undo: `settings.xml.bak-2026-12-27` next to `settings.xml`.
- Not tested in-game: every installed map and the renamed overlay.
- `dat/install-2026-12-27/` (853 MB) can be deleted. ComfyUI is stopped.
- No permission was found for the borrowed maps: XIVision and XICombinedMaps have no license, Moophorizon's page is gone, and Remapster only asks for credit with a link to its site and Reddit thread (its About page, read 2026-12-27; nothing about bundling).
- Release v1.0.0 is on GitHub: one zip with all 381 maps, `INSTALL.md` and the credits. Local copy in `dat/release-v1.0.0/`.

## Known small flaws
- North Gustaberg [S] (`rom_285_40`), seen in-game: at the Bastok Markets [S] exit the player marker is outside the land. The marker is right (checked with LandSandBoat's coordinates); the game's map doesn't draw the last stretch, and XIVision's arrow starts about 12 original pixels northeast of the exit. Left as is.
- 16 of XIVision's [S] maps are 1 original pixel (4 of ours) higher than the game's: `rom_285_34`, `35`, `40`, `41`, `42`, `44`, `48`, `50`, `53`, `54`, `55`, `73` to `77`. Left as is.
- Where a text crosses a thin line, the line can fade (`rom_282_127`, "Revelation Rock").
- "??? Quest:" on `rom_285_41` has one color; the original has a brown "???".
- The pink mob circles on `rom_283_48` and `49` are smooth instead of checkered.

## Next step
Fix maps that the owner reports while playing; the owner won't check every map separately. A fix means a new release: `WORKFLOW.md`, Release.

## Open questions for the owner
How do the installed maps look in-game? The owner tests them while playing. Worth a look: no overlay error at launch, North Gustaberg [S], Fei'Yin, Eastern Altepa Desert, the Bastok region map, Chocobo Circuit (small names), King Ranperre's Tomb or Kazham (size), and the map size and position marker on each.

## Working notes
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- The owner may limit when the graphics card can be used: ask before a new long run. VRAM and RAM use: `WORKFLOW.md`, Memory use. Side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. `run.py` picks its maps at the start.
- Rerunning `locate.py` loses hand corrections: the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
- To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
