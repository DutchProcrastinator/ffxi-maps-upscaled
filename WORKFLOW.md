# Workflow

How a map goes from 512x512 to 2048x2048, and what was learned on the way. Run everything in the project folder.

- `DRIVE_C`: the `drive_c` folder of the Wine prefix with the game and Windower.
- `PY`: ComfyUI's Python, `~/ComfyUI-Installs/*/ComfyUI/.venv/bin/python` (has NumPy and SciPy).
- `COMBINED`: the `2048x2048` folder of the unpacked XICombinedMaps (`xicombined/`, local only).
- `M`: a map name, such as `rom_285_40` for `ROM/285/40.DAT`.

## Steps
1. `"$PY" -B maplist.py DRIVE_C COMBINED`: write the list, `maps.json` and `MAPS.md`. Only needed again when a map pack or the game changes.
2. `"$PY" -B maps.py extract DRIVE_C COMBINED`: every source map to `src/`, the game's version to `game/`.
3. `"$PY" -B detect.py`: find XIVision's labels and icons. Look at `review/$M.png` and type the texts into a list; `"$PY" -B locate.py LIST` finds them on the maps and writes `labels/$M.json` and `placed/$M.json` (formats below).
4. `./comfy.sh`: start ComfyUI. Leave it running in its own terminal; stop it with Ctrl+C.
5. `"$PY" -B run.py`: do everything that can be done, into `done/`. `run.py plan` shows the progress; `run.py --limit 10` or `run.py $M` does a part. It can be stopped and started again.
6. `"$PY" -B maps.py build DRIVE_C done <temporary folder>`: PNGs to DATs. `maps.py ready COMBINED <temporary folder>` adds the 9 maps that are already sharp.
7. Rename each DAT into place in XIPivot's `data/DATs/ffxi-maps-upscaled`, listed in `data/settings.xml` (before `XIVision`, if that is active). This is safe while the game runs; reopen the map to see it. Not tested: whether a running game picks up files that are new in the overlay, or needs a restart first.

### [S] maps on Remapster's drawing
35 of the [S] maps have the same drawing as a present-day map that Remapster has. They are rebuilt on it, instead of on the upscale:
1. `"$PY" -B pairs.py DRIVE_C`: find the present-day map of each [S] map (by comparing the game's own versions) and write Remapster's version to `review/remapster-base/remap/`.
2. `"$PY" -B paper.py DRIVE_C`: Remapster's empty paper, from what all its maps have in common.
3. `"$PY" -B remapster.py build [map number...]`: erase the present-day labels and icons, put XIVision's labels, icons and lines on top, and add the [S] title. Results in `review/remapster-base/new/`. All maps: about 25 seconds.

- What to erase, move or draw again is in `remapster.json`, by hand; the keys are explained at the top of `remapster.py`. `remapster.py view` shows the numbered parts and coordinates.
- Windurst Waters [S] (`rom_285_48`) is not in it: that is the first test, made by a script that is only local.
- Under an icon the ground is filled in and the hidden lines are drawn by hand after the [S] original, so those bits are approximate.
- Extra rooms that the [S] original lacks are removed; Remapster's extra terrain detail stays. Title, compass and brown place names mostly keep Remapster's position.
- Remapster's transparency goes from 0 to 128, not 255. The color outside the paper is arbitrary, so it is made black.
- 16 of XIVision's maps are 1 original pixel too high; here that is corrected.

### Release
Copy the overlay's `ROM` folder to `dat/release-<version>/ffxi-maps-upscaled/`, with `README.txt` made from `INSTALL.md` and the credits in `README.md`. Pack it with `7z a -tzip -mx=5 -mmt=on` (11 seconds, 576 MB; `zip -9` takes far longer), change the version in `INSTALL.md`, and add the zip to a GitHub release. Publishing the release uploads the zip to Nexus Mods (`.github/workflows/nexus.yml`); the zip must be named `ffxi-maps-upscaled-<tag>.zip` and be attached before publishing.

Once the release's files are confirmed on GitHub (same SHA-256) and on Nexus Mods (the workflow run succeeded), delete the local ZIPs and the unpacked pack folders in `dat/release-<version>/`: a release takes about 17 GB. `gh release download <tag>` gets a ZIP back.

### Other packs (1.2.0)
`"$PY" -B packs.py v1.2.0 <zip with the 2048 DATs> dat/release-v1.2.0` makes the 1024 DATs, the image ZIPs and the Mappy, FFXIDB and Ashita ZIPs, in 2048 and 1024 (about 3 minutes; the folder must not exist yet). Packs over 1900 MiB are split into `-part1`, `-part2`, because GitHub takes files up to 2 GiB. The PNGs are lossless from `done/` or `review/remapster-base/new/`; in v1.2.0 the 9 sharp maps came from their DATs. On Nexus Mods the 2048 DAT zip is the main file; `nexus.py` adds the other zips as optional files, each with a description, and posts the "New in" list of the release notes as the changelog. If the run fails after the main zip, start the workflow by hand with the tag: by default it uploads only the packs that are not there yet. Tick `changelog` only if it was not added. A pack that a release no longer has must be archived on Nexus by hand.

- FFXIDB file names follow [Remapster's scripts](https://github.com/AkadenTK/remapster_maps/tree/master/scripts): `<zone>_<map>.png` (into `Windower4/plugins/FFXIDB/map/maps/`). The map number is the one in the DAT's id; in the zones with only one map it is 0.
- Mappy numbers floors its own way: mostly counted from 0, sometimes in another order than the game (Periqia). `mappy.json` gives our map for each Mappy name (zone in hex), matched on 2027-01-01 by comparing pictures with [Mappy's images](https://github.com/KenshiDRK/mappy--Kenshi-Version/tree/master/Maps) and, for the weak matches, by eye. Where Mappy has no image of its own for a map, or shows something else (combined floors, "NO MAP"), the pack has no file: 313 names for 310 maps.
- Ashita's Minimap plugin takes GIFs named like Mappy's files (seen in [XI-Minimaps](https://github.com/Mr-Sithel/XI-Minimaps), not in the plugin's docs), so the `ashita` pack is the `mappy` pack as GIF: 255 colors plus one transparent. **Not tested with Ashita**; say so in its README and in the release notes. Not checked either: whether the plugin numbers floors like Mappy.
- The world maps, city overviews and sky charts are only in the image and DAT packs.
- Remapster's pack 1 and pack 2 are two batches of zones (`scripts/zone_whitelist.ps1`), not two styles.

One upscale takes about 16 seconds; a labeled map needs two. All 201 of the game's own maps: about an hour. All 171 labeled maps: about an hour and a half, once their labels are written.

### Memory use
Measured during the run of the game's own maps, on a 24 GB graphics card: ComfyUI takes 2 to 16 GB of VRAM, changing within each map, and 2.5 GB of RAM with short peaks of 10 to 11 GB. The graphics card is 90 to 100% busy.

### Measured times
Eastern Altepa Desert (`rom_282_122`, 14 labels, 5 icons), 2026-12-26, each step run on its own:

| Step | Seconds |
|---|---|
| Start ComfyUI (once) | 4.1 |
| `maps.py extract` | 0.5 |
| `detect.py` | 0.7 |
| Write labels and icons, first version (Claude) | 27 |
| Plain upscale, including loading the model | 18.1 |
| `labels.py fit` | 0.9 |
| `pasteicons.py erase` | 0.3 |
| `labels.py clean` | 0.9 |
| Clean upscale | 16.2 |
| `labels.py draw` | 2.9 |
| `pasteicons.py paste` | 1.1 |
| `maps.py build` | 0.6 |

About 42 seconds of computing, of which 34 on the two upscales. Checking and correcting the result comes on top and was not timed separately.

### What run.py does with a labeled map
1. `seedvr2.py src out/seedvr2-7b`: plain upscale.
2. `labels.py fit`: match font, size, position and color of each label (`fitted/`).
3. `pasteicons.py erase`: remove the small icons (`noicons/`).
4. `labels.py clean`: erase the labels and smooth the palette dithering (`clean/`).
5. `seedvr2.py clean out/seedvr2-7b-noicons`: upscale the clean map.
6. `labels.py draw`: draw the labels at full size (`out/labeled/`). Arrows, lines, crosses and the border come from the plain upscale, because smoothing damages them.
7. `pasteicons.py paste`: paste the upscaled icons (`done/`).

A labeled map without `labels/$M.json` only gets its plain upscale, not a result. The game's own maps, and the 20 of XIVision's that equal them, are finished after the plain upscale.

## Sources
- The game's file tables (`VTABLE`, `FTABLE`) decide which DATs are in use. The packs' `ROM2` to `ROM5` maps are old copies: the game has the same map ids under `ROM/` and no longer uses the old paths.
- XICombinedMaps contains Remapster's maps, 9 sharp maps that Remapster lacks (King Ranperre's Tomb, Outer Horutoto Ruins, Kazham), and 171 maps of 512x512. Of those, 169 equal XIVision's. The other two (`rom_258_126`, `rom_258_127`, Abyssea) have more labels, so they are used from there. Its conquest map (`ROM/17/23`) is a red "Quality Test" and is not used.
- `rom_18_114` and `rom_18_121` show another floor's map in XIVision (the same picture as `rom_18_20` and `rom_18_37`); kept that way.
- 20 of XIVision's maps, such as Rabao, equal the game's own: they have no added labels, so `detect.py` finds nothing there.
- The packs' `Default-MAPS` equals the game's maps wherever both exist.

## Detection
- Checked against the hand-placed North Gustaberg [S]: 8 of its 13 icons found, each within 1.5 pixels. Missed: icons touching a line or the coast, the X marks and the emblem. Look-alikes can get a wrong name (`tiny-blue` for `quest-blue`), and paper cracks can show up as an icon.
- It only finds what XIVision added. The game's own brown names and titles must be added by hand.

## Finding typed texts (`locate.py`)
- The list's format is at the top of `locate.py`. It searches each text over the whole map, about 1 second per map, so no positions need measuring. It also finds the game's brown names.
- It overwrites `labels/` and `placed/` of the maps in the list: corrections made by hand (colors, removed labels) are lost. Give map names to redo only those, and never the same map in two runs at once.
- Names that differ in one or two characters (Banishing Gate #1, #2, #3) score the same everywhere and can end up in each other's place. It swaps them if that scores better and prints `check by eye`; give them a position with `@x,y` if they are wrong.
- Always compare a preview with the original: a wrong place can still score 0.6 to 0.8.

## Running text (`blocks.py`)
- The upscaler misshapes small Arial text: "Archaic" became "Archaio" and RDM became "ROM". Arrapago Remnants (`rom_285_15` to `21`), Silver Sea Remnants (`27` to `29`) and the green names on Windurst Waters [S] (`48`) therefore have all their text as labels, drawn in Liberation Sans. The texts are in `texts/arial.txt`, with the original's own spelling ("reccomended").
- `"$PY" -B blocks.py texts/arial.txt [map...]` places them line by line from the start of each block, about 1 second per map. Run it after `locate.py`, which overwrites the labels.
- Sizes in pixels: `arial7` 6.75, `arial8` 8, `arial5b` 5.35 (the job tags on the rooms). A `match` of only 0.3 to 0.6 is normal here: neighboring lines are inside the measuring window.
- The larger text on the assault maps (Mamool Ja Training Grounds) comes out well from the plain upscale.

## Labels
- After `locate.py`, compare every label with the original: a text can land on another one, or two near-equal texts swap ("Stable"/"Unstable"). Red names can come out black; set the color by hand.
- `clean` and `draw` also take out pixels in the label's color just outside the fitted letters (`leftovers` in `labels.py`). Keep it narrow for titles: an untyped "[S]" follows closely.
- Widely spaced words ("T axim") can be typed as two labels.
- `labels/<map>.json`: a list of `[style, text, x0, y0, x1, y1]`, in pixels of the original, box around the ink. Styles: `sans`, `bold`, `serif`, `italic`. An optional seventh item `[r, g, b]` sets the color, where it can't be measured.
- XIVision's own labels are Tahoma, 10 pixels. The game's old-style names are close to P052, not identical.
- `EDGE` in `labels.py` must stay above the coastlines' contrast. Smoothing only away from edges gives whiskers along the coast.
- Tested on North Gustaberg [S] and Fei'Yin (`rom_18_37`) only; Fei'Yin's bold labels are a slightly different font than the original's. Other maps may need a different `EDGE`, font size or `FRAME` (border width).
- Leave texts in other fonts out of `labels/`, such as the credits at the bottom and the red names with a white outline: they come out well from the plain upscale. A `match` below about 0.6 from `labels.py fit` on such a text is a sign of this.
- `clean` ignores samples much darker than the grid line when it restores the grid behind a label; otherwise a label's own leader line gets drawn through the text.
- Known flaws there: slightly softer coastlines, and the worn "15" on the right border looks like "19".

- The game's brown names have the same size on every map, so measure one and reuse it. With the top left of the ink at x, y: "Ru'Aun" is `[x, y, x+44, y+10]`, "Gardens" below it `[x+1, y+17, x+49, y+27]`; a banner title is 10 high. Automatic ink boxes catch grid lines and the banner; `fit` then gives a match below 0.5.
- Pink names without an outline fit as `bold` (match 0.74 to 0.82). Leave the outlined small capitals (Byakko, Kirin) and single letters (A to H, a to q) out: they are a different font or size.
- `fit`, `erase` and `clean` need no ComfyUI: `run.before(map)` does all three, to check labels before upscaling.

- A single small `l` can turn into an arrow in the upscale (`rom_283_44`, `46`). There it is a `bold` label with a set color, twice with a small shift to get the full height.
- Circled numbers (as in "Yhoator Jungle ②") are not in Tahoma: write the text without the number and leave that to the plain upscale. The same goes for the bold P in "Drop P" and "Land P".

## Icons
- Do this check for every new batch (it was skipped for one until 2027-01-02).
- After detection, compare each icon in `done/` with `src/` and with the plain upscale (mean difference in its box, plus 2 pixels). If the result is 4 or more levels worse than the plain upscale, take the icon out of `placed/`. On 2026-12-27 this removed 191 icons from 65 maps. Always taken out: `dot-lime`, `square-glow`, `ring-white`, `ring-gray`, `cross-gate`, `square-gray-blue`, and `door-brown-h` (found inside text on Arrapago Remnants). Circled numbers stay, because the plain upscale garbles some.
- `run.py` does not notice a changed `placed/` file: name the map and remove it from `done/` first.
- `"$PY" -B iconsheet.py icons/clusters.json` makes `icons/icons.png` (560x600, 184 icons at original size, cells of 40 pixels, paper color RGB 222,196,136), `icons/icons.json` (cell, box, source map and source box) and `icons/preview.png` (with names). It needs all maps in `in-all/`.
- `icons/icons-upscaled.jpeg`: the owner's upscaled sheet, 1920x2056 (3.43x; 4x would be 2240x2400). Measured against the original: 183 of 184 icons are within 1 original pixel (up to 4 pixels on the finished map), 135 within half a pixel. Paste each icon by its own measured center, not by the cell position. `square-gray-blue` is off by 1.3.
- Upscaled badly, by eye: `red-1` (spikes), the soft rings and `dot-orange-outlined` (ragged edges), `gem-start` and `gem-nm` (still pixels), `cross-gate`, `triangle-yellow`, `door-orange-v` and `crystal-purple` (leftovers beside the icon).
- `placed/<map>.json`: a list of `[name, center x, center y, [x0, y0, x1, y1]]`, in pixels of the original; the box is the area to erase. North Gustaberg [S] was placed by hand, from the pixels.
- `detect.py` calls the round white 6, 7 and 9 `white-empty`, the letter H `ladder-5`, and misses the blue dots, which are not on the sheet. Its erase boxes for round numbers are too wide next to a name or arrow and leave smudges: use the center plus and minus 7.
- The sheet's crosses don't match the thin X marks of North Gustaberg [S], so those come from the plain upscale.
- Leave small black dots at the end of a label line out of `placed/`: `dot-black-small` pastes ragged and erasing it cuts the line. The plain upscale draws them well.
- For the blue quest star use `quest-blue`: `quest-star` was cut from a spot where the creek hides half of it.
- An arrow that touches a square is lost if the erase box covers it: make the box stop at the arrow (`rom_283_50`, `51`).
- Not on the sheet, to be drawn separately: arrows, label lines, letters, large colored areas and mob circles.
- The numbers in Arrapago Remnants' yellow room tiles are unreadable in the originals.
- Many markers are only 3 to 8 pixels wide.

## Map files
- In a palette map, a 4-byte field (always 10) comes before the palette. Until 2026-12-27 `ffximap.py` missed it, which gave wrong colors and a shift of 4 pixels. The 37 maps made that way were redone the same day; their texts are in `texts/palette.txt`.
- The byte before the texture name (offset `0x30`) says how the pixels are stored: `0xB1` palette, `0xA1` DXT. Up to v1.1.0 `encode()` kept the palette byte, so the game drew those 37 maps as vertical stripes. `decode()` looks for `3TXD` and doesn't notice.
- `ffximap.py` reads 8-bit palette and DXT3 maps and writes DXT3. `ROM/242/60` to `62.DAT` are unsupported; they are not among the 180.
- The record after the image also stores the size. Left at 512x512, the game draws the map 4x too large. `encode()` changes it; apart from the image, the output equals Remapster's byte for byte (checked on `ROM/282/123.DAT`).

## Tried and dropped
- Real-ESRGAN: misshapen letters and smeared paper.
- Plain SeedVR2 without redrawn labels: wrong letters in small labels ("Llewellyn" became "Llewallyn") and diagonal stripes from the dithering.
- Gemini through Antigravity's CLI: crisp, correct text on Rabao, but only 1024x1024 and an unknown quota.
