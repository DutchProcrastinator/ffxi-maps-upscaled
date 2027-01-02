# ffxi-maps-upscaled

AI-upscaled versions of Final Fantasy XI's maps that keep the original look and the community's labels.

The labeled maps show more than place names and exits: depending on the map, notorious monsters, teleport spots, gates, quest points, paths and notes. [Remapster](https://github.com/Remapster/Remapster/releases) now has new, redrawn maps for the whole game, with place names and exits; in the ones compared (version 0.7.0.1 beta) those extra labels are not there. Use this mod if you want them.

**[Download the latest release](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/releases/latest)** and follow [INSTALL.md](INSTALL.md). There are also [packs](INSTALL.md#other-packs) in 1024x1024, for Mappy, FFXIDB and Ashita's Minimap plugin (not tested), and as images.

[XIVision](https://github.com/Mr-Sithel/XIVision) has labeled maps of 512x512 pixels. Remapster has sharp maps of 2048x2048, and before version 0.7.0.1 not for every area. This project enlarges the maps it lacked then to 2048x2048, for use as an overlay in the XIPivot add-on for Windower (Ashita should work too, but is [not tested](INSTALL.md#ashita-v4-not-tested)): 171 labeled maps, and 201 of the game's own maps that have no labeled version. [MAPS.md](MAPS.md) lists every map, including the ones not made yet: work is under way on the areas Remapster covers, so that this mod will not need it.

Of these 372 maps, 35 of areas in the past ("[S]") are not enlarged but rebuilt: they use Remapster's sharp drawing of the same area in the present, with the [S] titles, labels and icons on top.

**Status:** all 372 maps are finished and compared with the originals, and released together with 9 maps that were already sharp. Only two have been tried in-game so far: North Gustaberg [S], in its earlier upscaled version, and Jugner Forest [S], one of the rebuilt ones. Their size was right and they showed up well. At North Gustaberg [S]'s exit to Bastok Markets [S] your marker is outside the drawn land; that is in the game's own map too. The other maps are being checked while playing. Problems found while playing can be reported as an [issue](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/issues).

This is a separate map mod, not a part of XIVision or another map pack. Many of the maps build on the labeled maps that XIVision collected from the community.

## Comparisons
Left: the original of 512x512, enlarged to the same size. Right: the map from this project. Click an image to see it larger.

**Eastern Altepa Desert** (labeled map)
![Eastern Altepa Desert: original on the left, upscaled on the right](docs/images/eastern-altepa-desert.jpg)

**Windurst Waters [S]** (rebuilt on Remapster's drawing)
![Windurst Waters [S]: original on the left, rebuilt on the right](docs/images/windurst-waters-s.jpg)

**North Gustaberg [S]** (rebuilt on Remapster's drawing)
![North Gustaberg [S]: original on the left, rebuilt on the right](docs/images/north-gustaberg-s.jpg)

**Bastok** (the game's own map)
![Bastok: original on the left, upscaled on the right](docs/images/bastok.jpg)

**Chocobo Circuit** (the game's own map)
![Chocobo Circuit: original on the left, upscaled on the right](docs/images/chocobo-circuit.jpg)

<details>
<summary>A whole map: Sauromugue Champaign [S], shown at half size</summary>

![The whole rebuilt map of Sauromugue Champaign [S]](docs/images/sauromugue-champaign-s.jpg)

</details>

These are the map images themselves, not in-game screenshots. `compare.py` makes them.

## How it works
1. `maplist.py` lists the maps the game uses and picks the best source for each.
2. `maps.py extract` turns them into PNGs.
3. `detect.py` finds the labels and icons; the texts are typed by hand, and `locate.py` finds their positions.
4. `run.py` does the rest: erase icons and text (AI upscalers misshape them), enlarge 4x with SeedVR2 7B in a local ComfyUI (`comfy.sh`), draw the text again as real text, and paste sharp icons.
5. `remapster.py` rebuilds the 35 [S] maps on Remapster's drawings, after `pairs.py` and `paper.py`.
6. `maps.py build` turns the results into DATs.
7. `packs.py` makes the other release packs from them: smaller DATs, images, and files for Mappy, FFXIDB and Ashita's Minimap plugin.

The commands and findings are in [WORKFLOW.md](WORKFLOW.md).

## Needed to make the maps
To use the maps, see [INSTALL.md](INSTALL.md). This is only for making them yourself.
- FFXI with Windower 4, XIPivot, and the Remapster and XIVision overlays; XICombinedMaps, unpacked
- Python 3 with Pillow, NumPy and SciPy
- ComfyUI with the SeedVR2 7B model and its VAE
- The fonts Tahoma (Wine's version works) and P052, and `fc-match`

## No maps in the repository itself
The repository holds only the tools and the few example images above; the finished maps are in the [releases](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/releases). The tools read the original maps and icons from your own installation.

## Credits
- [Remapster](https://remapster.com/) ([Reddit thread](https://www.reddit.com/r/ffxi/comments/gmxv3a/introducing_the_ffxi_remapster_project/)): six sharp maps included unchanged, King Ranperre's Tomb (4), Amaryllis Tower in the Horutoto Ruins, and Kazham. Its drawings and paper are also the base of 35 [S] maps, changed by this project: present-day labels, icons and some rooms were removed, and the [S] titles, labels and icons added.
- Moops Remapster Labeled, by Moophorizon (the old GitHub page is no longer online; Moop's maps are at [FFXI-HD-hunting-maps](https://github.com/Moop-HorizonXI/FFXI-HD-hunting-maps)): three sharp maps included unchanged in releases up to v1.2.0 and replaced by our own since, the Lilac, Marguerite and Dahlia Towers in the Horutoto Ruins.
- [XICombinedMaps](https://github.com/CriticalXI/XICombinedMaps), by CriticalXI: the collection those maps were taken from, and the source of two labeled Abyssea maps.
- [XIVision](https://github.com/Mr-Sithel/XIVision), by Mr-Sithel, and the community members who made the labeled maps it collects: the source of the other labeled maps.
- [Vana'diel Atlas](https://ffxi-atlas.com/): many of the labeled maps that XIVision collects are the Atlas's, with its name and address printed at the bottom. Elemental information on some of them is from [エレメンタル発行所](http://ffmc.hp.infoseek.co.jp/), as printed there.
- Square Enix: Final Fantasy XI and its original maps.

These makers are not involved in this project. The GPL-3.0-or-later license covers the tools in this repository, not the maps.

## Project notes
`AGENTS.md` (rules), `TASKS.md` (to do), `DECISIONS.md` (choices), `HANDOFF.md` (where work stopped).

License: GPL-3.0-or-later
