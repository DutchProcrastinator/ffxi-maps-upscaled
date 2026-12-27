# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map that Remapster lacks, released as a separate map mod called `ffxi-maps-upscaled`, not part of XIVision or another pack.

## Resume here
Written 2026-12-27, after a test and a bug found by it.

**Reader bug, fixed in `ffximap.py`:** palette maps were read 4 bytes too early. Colors came from the neighboring palette entry (the "damaged" maps and most of the "colored specks") and the drawing sat 4 of 512 pixels too far right. 37 finished maps were made from wrong images and must be redone (list in `TASKS.md`); 27 of them are installed. The code fix is checked by eye and by numbers; no map has been redone.

**Test, waiting for the owner's verdict:** Windurst Waters [S] (`rom_285_48`) on Remapster's drawing, with the [S] map's labels and icon: `review/remapster-base/side-by-side.png`, made by `test_48.py` in the same folder (local only). 35 of the 38 [S] maps have a present-day Remapster map with the same drawing (match 0.94 or higher); not Grauberg [S] and Fort Karugo-Narugo [S] (2). Remapster's own labels, icons and label lines have to be erased by hand-written areas on each map.

**Open questions:** use Remapster's drawings for the 35 maps? Its terms were not checked, and the mod is to be released. Redo the 37 maps? Install the 168? Don't install before a yes; 10 of the 168 are among the 37.

## Current state (2026-12-27)
- All 372 maps are in `done/`. The last 145 were compared with the originals: by numbers for every map, icon and label, and by eye for the worst ones and in an overview.
- Icons on 65 maps were corrected and those maps upscaled again (`WORKFLOW.md`, Icons). `rom_17_111` has a plain upscale made with `adain` (`WORKFLOW.md`, Black turned white).
- 168 labeled maps are built and read back in `dat/build-2026-12-27/`, but not installed: `rom_283_35` to `57` and the last 145.
- The overlay `ffxi-maps-upscaled` holds 218 files: 204 upscaled maps, the 9 sharp ones, and 5 rejected Real-ESRGAN tests (`ROM/17/111`, `282/127`, `283/15`, `283/68`, `285/48`). All 5 are replaced by installing the 168.
- Not tested in-game: every installed map and the renamed overlay.
- `dat/install-2026-12-27/` (853 MB) can be deleted. ComfyUI is stopped.
- No permission was found for the borrowed maps: XIVision and XICombinedMaps have no license, Moophorizon's page is gone, and Remapster's terms were not checked.

## Known small flaws
- The damaged maps (`rom_17_*`, `rom_18_*`) keep specks and pieces of old letters next to some labels, such as "for Aroma Leech" on `rom_18_20`, `21` and `114`.
- Where a text crosses a thin line, the line can fade (`rom_282_127`, "Revelation Rock").
- "??? Quest:" on `rom_285_41` has one color; the original has a brown "???".
- The pink mob circles on `rom_283_48` and `49` are smooth instead of checkered.

## Next step
Install the 168: check that Remapster and XiView lack the same paths, copy each file into the overlay as `.part`, rename it, compare checksums. Keep a copy of the 5 replaced test maps.

## Open questions for the owner
How do the installed maps look in-game? Asked to check: no overlay error at launch, North Gustaberg [S], Fei'Yin, Eastern Altepa Desert, the Bastok region map, Chocobo Circuit (small names), King Ranperre's Tomb or Kazham (size), and the map size and position marker on each.

## Working notes
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- The owner may limit when the graphics card can be used: ask before a new long run. VRAM and RAM use: `WORKFLOW.md`, Memory use. Side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. `run.py` picks its maps at the start.
- Rerunning `locate.py` loses hand corrections: set colors (`rom_17_111`, `17_117`, `18_20`, `18_21`, `18_114`), the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
- To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
