# ffxi-maps-upscaled

The goal: AI-upscaled maps for Final Fantasy XI that aren't included in Remapster.

[XIVision](https://github.com/Mr-Sithel/XIVision) has labeled maps of 512x512 pixels. Remapster has sharp maps of 2048x2048, but not for every area. This project enlarges the maps that Remapster lacks to 2048x2048, for use as an overlay in Windower's XIPivot add-on: 171 labeled maps, and 201 of the game's own maps that have no labeled version. The full list is in [MAPS.md](MAPS.md).

**Status: work in progress.** The tools for the whole list are ready. All 372 maps are upscaled and compared with the originals. 204 of them are installed; none of those are checked in-game yet. North Gustaberg [S] was tried in-game: its size is right; its redrawn labels are not confirmed in-game yet.

The finished maps are meant to be released as a separate map mod, also called `ffxi-maps-upscaled`, not as part of XIVision or another map pack. Many of them build on the labeled maps that XIVision collected from the community.

## How it works
1. `maplist.py` lists the maps the game uses and picks the best source for each.
2. `maps.py extract` turns them into PNGs, and repairs damaged ones.
3. `detect.py` finds the labels and icons; the texts are typed by hand, and `locate.py` finds their positions.
4. `run.py` does the rest: smooth colored specks (`specks.py`), erase icons and text (AI upscalers misshape them), enlarge 4x with SeedVR2 7B in a local ComfyUI (`comfy.sh`), draw the text again as real text, and paste sharp icons.
5. `maps.py build` turns the results into DATs.

The commands and findings are in [WORKFLOW.md](WORKFLOW.md).

## Needs
- FFXI with Windower 4, XIPivot, and the Remapster and XIVision overlays; XICombinedMaps, unpacked
- Python 3 with Pillow, NumPy and SciPy
- ComfyUI with the SeedVR2 7B model and its VAE
- The fonts Tahoma (Wine's version works) and P052, and `fc-match`

## No maps in this repository
Only the tools are here. The maps and icons are game images and are not included; the tools read them from your own installation.

## Credits
- [Remapster](https://remapster.com/): six sharp maps included unchanged, King Ranperre's Tomb (4), Amaryllis Tower in the Horutoto Ruins, and Kazham.
- Moops Remapster Labeled, by Moophorizon (its GitHub page is no longer online): three sharp maps included unchanged, the Lilac, Marguerite and Dahlia Towers in the Horutoto Ruins.
- [XICombinedMaps](https://github.com/CriticalXI/XICombinedMaps), by CriticalXI: the collection those nine maps were taken from, and the source of two labeled Abyssea maps.
- [XIVision](https://github.com/Mr-Sithel/XIVision), by Mr-Sithel, and the community members who made the labeled maps it collects: the source of the other labeled maps.
- Square Enix: Final Fantasy XI and its original maps.

These makers are not involved in this project. The GPL-3.0-or-later license covers the tools in this repository, not the maps.

## Project notes
`AGENTS.md` (rules), `TASKS.md` (to do), `DECISIONS.md` (choices), `HANDOFF.md` (where work stopped).

License: GPL-3.0-or-later
