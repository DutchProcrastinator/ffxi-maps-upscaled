# HANDOFF.md

**Goal:** sharp 2048x2048 versions of every map the game uses, released as the map mod `ffxi-maps-upscaled`.

## Resume here
- **Goal (owner, 2027-01-01):** make every map the game uses with our own method, so the mod needs nothing from Remapster; labeled and original-look is what sets it apart.
- **Done 2027-01-02:** Moop's three towers replaced by our own (installed, committed, pushed, not seen in-game); Moop's issue closed; the daily check on it removed.
- **Redraw finished (2027-01-02):** labels of the other maps typed (`texts/field-0..3.txt`) and redrawn: 414 of 431 labeled and all 243 game maps are in `done/`. Not installed, not seen in-game.
- **Checked and fixed (2027-01-02):** wrong, swapped and miscolored labels, leftovers of erased text and badly pasted icons; what is left is in `TASKS.md`. This also changed some of the 372 released maps in `done/`, so the installed overlay is behind. The temporary ComfyUI is stopped.
- **Then:** put the 35 [S] maps back on their own upscale instead of Remapster's drawing; release (drops the README credits for maps no longer shipped).

## Completed (2027-01-01)
- Released v1.2.0: seven fixed [S] maps (`remapster.json`) and new packs (`packs.py`, `mappy.json`).
- The Nexus workflow now uploads the optional packs and the changelog too (`nexus.py`, `.github/workflows/nexus.yml`). Run for v1.2.0 without errors (run 53126700498): all 12 ZIPs are on Nexus.

## Current State
- No failing checks or broken builds. The local release ZIPs are deleted (`WORKFLOW.md`, Release); get one with `gh release download <tag>`.
- **Not looked at:** the Nexus mod page after the upload.
- **Not done (manual, on the site, optional):** the page description and the current main file's description do not say that the optional files are not all needed.
- **Not verified in-game:** the seven fixed [S] maps (`!zone 98` Sauromugue [S], `!zone 171` Crawlers' Nest [S]), the other rebuilt [S] maps, the patched palette maps; Mappy and FFXIDB outside Jugner Forest [S]. Ashita is not tried at all.
- **Comparing with Remapster (2027-01-01):** Remapster 0.7.0.1 beta covers the maps this project was made for; the owner keeps the project as the original-look alternative. README, INSTALL.md and the repository description present ours as the labeled, original-look alternative (compared three maps: Remapster's have place names and exits, no monster, teleport or quest labels). Installed: overlay `remapster-maps` first in XIPivot, so it hides ours in the map window (put `ffxi-maps-upscaled` first to see ours), and the `remapster` addon in `scripts/init.txt`. FFXIDB removed from Windower's autoload. Backups: `*.bak-2027-01-01`. Not seen in-game.
- **Installed in the game:** XIPivot overlays `remapster-maps,remapster,XiView,ffxi-maps-upscaled` (undo: `settings.xml.bak-2026-12-27`) and `Windower4/plugins/FFXIDB/map/maps/` on 2048 (folder was empty before). `drive_c/Mappy/` is a test folder with 1024 PNGs; delete it to undo. XIVision is off, but keep its folder: `maplist.py` and `maps.py extract` read it.
- Vana'diel Atlas was added to the README credits after the v1.2.0 release, so the released ZIPs lack it until the next one. An old Atlas pack (`ffxiatlasmaps-forpivot.zip`) was compared with XIVision on 2027-01-01: 698 of 699 maps identical, nothing to take from it.
- No permission was found for the borrowed maps; take a map out if its maker (or Remapster) asks. Moop's three tower maps were replaced by our own on 2027-01-02 (built and installed, not seen in-game) and the request on Moop's repository was closed. The released v1.2.0 ZIPs still contain Moop's.


## Known small flaws (left as is)
- `rom_285_40`: at the Bastok exit the player marker is outside the land; the game's own map is like that.
- 16 of XIVision's [S] maps are 1 original pixel higher than the game's: `rom_285_34`, `35`, `40`, `41`, `42`, `44`, `48`, `50`, `53`, `54`, `55`, `73` to `77`.
- A thin line can fade under a text (`rom_282_127`); "??? Quest:" on `rom_285_41` has one color; mob circles on `rom_283_48` and `49` are smooth.

## Next Step
First see "Resume here".

Otherwise: Fix maps the owner or users report, then make a new release. Files: `WORKFLOW.md` (Steps, Release), `remapster.json`, `labels/<map>.json` with `placed/<map>.json`.

## Working notes
- A rebuilt [S] map: change `remapster.json`, then `remapster.py build <number>`. Comparisons: `review/remapster-base/` (local); earlier versions: `gh release download v1.0.0`.
- `DRIVE_C`: its path is in the docs of `../ffxi-on-linux` (search for `drive_c`); don't search the home folder.
- Test server: `../lsb-test-server/server.sh start|stop|status|sql "..."|gm <char>`; stopped.
- Mappy starts while the game runs with `flatpak enter <lumoria instance> env <WINE* and LD_LIBRARY_PATH of xiloader.exe> <ge-proton>/files/bin/wine C:\\Mappy\\mappy.exe`; it needs `Maps/map.ini` from Mappy's repository.
- Ask before a new long run on the graphics card. Use side-by-side images with the original for choices about looks.
- Never run two jobs over the same maps. To redo a map, remove it from both `out/seedvr2-7b/` and `done/`.
- Rerunning `locate.py` loses hand corrections: the `l` on `rom_283_44` and `46`, label boxes on `rom_285_41` and `42`, and the icons taken out of `placed/`.
