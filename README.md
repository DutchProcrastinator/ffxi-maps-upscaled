# ffxi-maps-upscaled

The goal: AI-upscaled maps for Final Fantasy XI that aren't included in Remapster.

[XIVision](https://github.com/Mr-Sithel/XIVision) has labeled maps of 512x512 pixels. Remapster has sharp maps of 2048x2048, but not for every area. This project enlarges the 180 XIVision maps that match a game file and have no Remapster version to 2048x2048, for use as an overlay in Windower's XIPivot add-on.

**Status: work in progress.** One map (North Gustaberg [S]) has been through the whole process. Its size is right in-game; its redrawn labels are not confirmed in-game yet.

## How it works
1. `maps.py extract` turns the map DATs into PNGs.
2. `pasteicons.py` and `labels.py` erase the icons and the text, because AI upscalers misshape small shapes and letters.
3. `seedvr2.py` enlarges the maps 4x with SeedVR2 7B, running locally in ComfyUI.
4. `labels.py` draws the text again as real text, at full size.
5. `pasteicons.py` pastes upscaled icons over the small ones (`iconsheet.py` makes the sheet to upscale).
6. `maps.py build` turns the results into DATs.

The commands and findings are in [WORKFLOW.md](WORKFLOW.md).

## Needs
- FFXI with Windower 4, XIPivot, and the Remapster and XIVision overlays
- Python 3 with Pillow, NumPy and SciPy
- ComfyUI with the SeedVR2 7B model and its VAE
- The fonts Tahoma (Wine's version works) and P052, and `fc-match`

## No maps in this repository
Only the tools are here. The maps and icons are game images and are not included; the tools read them from your own installation.

## Project notes
`AGENTS.md` (rules), `TASKS.md` (to do), `DECISIONS.md` (choices), `HANDOFF.md` (where work stopped).

License: GPL-3.0
