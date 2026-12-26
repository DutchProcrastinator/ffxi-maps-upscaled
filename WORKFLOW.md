# Workflow

How a map goes from 512x512 to 2048x2048, and what was learned on the way. Run everything in the project folder.

- `DRIVE_C`: the `drive_c` folder of the Wine prefix with the game and Windower.
- `PY`: ComfyUI's Python, `~/ComfyUI-Installs/*/ComfyUI/.venv/bin/python` (has NumPy and SciPy).
- `M`: a map name, such as `rom_285_40` for `ROM/285/40.DAT`.

## Steps
0. `"$PY" -B maps.py extract DRIVE_C in [dat...]`: DATs to PNGs, for example `rom/285/40.dat`. Without names: all 180 maps.
1. `python3 -B seedvr2.py in out/seedvr2-7b`: plain upscale. Needs ComfyUI (below).
2. `"$PY" -B labels.py fit in/$M.png labels/$M.json fitted/$M.json`: match font, size, position and color of each label.
3. `"$PY" -B pasteicons.py erase in/$M.png placed/$M.json noicons/$M.png`: remove the small icons.
4. `"$PY" -B labels.py clean noicons/$M.png fitted/$M.json clean/$M.png`: erase the labels and smooth the palette dithering.
5. `python3 -B seedvr2.py clean out/seedvr2-7b-noicons`: upscale the clean map.
6. `"$PY" -B labels.py draw out/seedvr2-7b-noicons/$M.png fitted/$M.json out/labeled/$M.png noicons/$M.png out/seedvr2-7b/$M.png`: draw the labels at full size. Arrows, lines, crosses and the border come from the plain upscale, because smoothing damages them.
7. `"$PY" -B pasteicons.py paste out/labeled/$M.png placed/$M.json out/icons/$M.png in/$M.png`: paste the upscaled icons.
8. `"$PY" -B maps.py build DRIVE_C in out/icons <temporary folder>`: PNGs to DATs.
9. Rename each DAT into place in XIPivot's `data/DATs/XIVision-HD`, listed before `XIVision` in `data/settings.xml`. This is safe while the game runs; reopen the map to see it.

Create the output folders of `labels.py` and `pasteicons.py` first.

`seedvr2.py` skips finished maps: delete the old output to redo one. Two upscales take about 35 seconds per map.

## ComfyUI
`seedvr2.py` expects ComfyUI on port 8199. A separate temporary one leaves your own settings alone. In the installed ComfyUI folder:

```bash
T=$(mktemp -d); mkdir $T/{in,out,user,temp}
printf 'shared:\n  base_path: %s/ComfyUI-Shared/models\n  vae: vae\n  diffusion_models: diffusion_models\n' "$HOME" > $T/paths.yaml
.venv/bin/python main.py --listen 127.0.0.1 --port 8199 --disable-auto-launch --disable-all-custom-nodes --disable-api-nodes --extra-model-paths-config $T/paths.yaml --input-directory $T/in --output-directory $T/out --user-directory $T/user --temp-directory $T/temp --database-url sqlite:///:memory:
```

- Models: `diffusion_models/seedvr2_7b_int8_convrot.safetensors` and `vae/seedvr2_ema_vae_fp16.safetensors`.
- The "Tiled VAE decoding" out-of-memory warning is harmless.
- Color setting `wavelet`; the default `lab` turned blue labels purple.

## Labels
- `labels/<map>.json`: a list of `[style, text, x0, y0, x1, y1]`, in pixels of the original, box around the ink. Styles: `sans`, `bold`, `serif`, `italic`.
- XIVision's own labels are Tahoma, 10 pixels. The game's old-style names are close to P052, not identical.
- `EDGE` in `labels.py` must stay above the coastlines' contrast. Smoothing only away from edges gives whiskers along the coast.
- Tested on North Gustaberg [S] only. Other maps may need a different `EDGE`, font size or `FRAME` (border width).
- Known flaws there: slightly softer coastlines, and the worn "15" on the right border looks like "19".

## Icons
- `"$PY" -B iconsheet.py icons/clusters.json` makes `icons/icons.png` (560x600, 184 icons at original size, cells of 40 pixels, paper color RGB 222,196,136), `icons/icons.json` (cell, box, source map and source box) and `icons/preview.png` (with names). It needs all maps in `in-all/`.
- `icons/icons-upscaled.jpeg`: the owner's upscaled sheet, 1920x2056 (3.43x; 4x would be 2240x2400). Measured against the original: 183 of 184 icons are within 1 original pixel (up to 4 pixels on the finished map), 135 within half a pixel. Paste each icon by its own measured center, not by the cell position. `square-gray-blue` is off by 1.3.
- Upscaled badly, by eye: `red-1` (spikes), the soft rings and `dot-orange-outlined` (ragged edges), `gem-start` and `gem-nm` (still pixels), `cross-gate`, `triangle-yellow`, `door-orange-v` and `crystal-purple` (leftovers beside the icon).
- `placed/<map>.json`: a list of `[name, center x, center y, [x0, y0, x1, y1]]`, in pixels of the original; the box is the area to erase. North Gustaberg [S] was placed by hand, from the pixels.
- The sheet's crosses don't match the thin X marks of North Gustaberg [S], so those come from the plain upscale.
- For the blue quest star use `quest-blue`: `quest-star` was cut from a spot where the creek hides half of it.
- Not on the sheet, to be drawn separately: arrows, label lines, letters, large colored areas and mob circles.
- The numbers in Arrapago Remnants' yellow room tiles are unreadable in the originals.
- Many markers are only 3 to 8 pixels wide.

## Map files
- `ffximap.py` reads 8-bit palette and DXT3 maps and writes DXT3. `ROM/242/60` to `62.DAT` are unsupported; they are not among the 180.
- The record after the image also stores the size. Left at 512x512, the game draws the map 4x too large. `encode()` changes it; apart from the image, the output equals Remapster's byte for byte (checked on `ROM/282/123.DAT`).
- Many `rom_17_*` and `rom_18_*` maps have dark speckles in XIVision's own files. The game's own versions of the three compared (`ROM/18/11`, `15`, `21`) are clean.

## Tried and dropped
- Real-ESRGAN: misshapen letters and smeared paper.
- Plain SeedVR2 without redrawn labels: wrong letters in small labels ("Llewellyn" became "Llewallyn") and diagonal stripes from the dithering.
- Gemini through Antigravity's CLI: crisp, correct text on Rabao, but only 1024x1024 and an unknown quota.
