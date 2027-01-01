# How to install

This is a map mod for Final Fantasy XI: 381 maps of 2048x2048 pixels in the original look, many with community labels. It doesn't change the game's own files.

[Remapster](https://github.com/Remapster/Remapster/releases) now has new maps for the whole game. Use this mod if you prefer the original look, or want the community's labels, such as notorious monsters and quest points.

The steps below are for Windower 4. For Ashita, see [Ashita v4](#ashita-v4-not-tested). For a smaller version, or the maps in Mappy, FFXIDB or Ashita's Minimap plugin, see [Other packs](#other-packs).

## You need
- [Windower 4](https://www.windower.net/)
- The add-on [XIPivot](https://github.com/HealsCodes/XIPivot/releases/tag/v0.4.7): download `XIPivot_Windower_v0.4.7.zip` (newer releases are only for Ashita) and unpack it so that `Windower4\addons\XIPivot\XIPivot.lua` exists. To load it with the game, add the line `lua load xipivot` to `Windower4\scripts\init.txt`.
- Optional: [Remapster](https://github.com/Remapster/Remapster/releases), for the maps that aren't in this mod

## Install
1. Close the game.
2. Download `ffxi-maps-upscaled-v1.2.0.zip` from the [latest release](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/releases/latest).
3. Unpack it in `Windower4\addons\XIPivot\data\DATs\`. Create the `DATs` folder if it isn't there. You should get:

   ```
   Windower4\addons\XIPivot\data\DATs\ffxi-maps-upscaled\ROM\...
   ```
4. Open `Windower4\addons\XIPivot\data\settings.xml` in a text editor and add `ffxi-maps-upscaled` to the overlays. If the file isn't there, create it:

   ```xml
   <?xml version="1.1" ?>
   <settings>
       <global>
           <overlays>remapster,ffxi-maps-upscaled</overlays>
       </global>
   </settings>
   ```

   Only list overlays that have a folder in `DATs`: leave out `remapster` if you don't use it, and keep any others you already had.
5. Start the game and open a map.

## Ashita v4 (not tested)
These steps follow XIPivot's own documentation; nobody has tried this mod with Ashita yet.

1. Close the game.
2. Install [XIPivot for Ashita v4](https://github.com/HealsCodes/XIPivot/releases/latest): download `XIPivot_Ashita_v4_<version>.zip` and unpack it into your Ashita folder.
3. In your profile (an `.ini` file in `config\boot\`), add the line `pivot = 1` under `[ashita.polplugins]`.
4. Download `ffxi-maps-upscaled-v1.2.0.zip` from the [latest release](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/releases/latest) and unpack it in `polplugins\DATs\`. You should get:

   ```
   polplugins\DATs\ffxi-maps-upscaled\ROM\...
   ```
5. In `config\pivot\`, open `pivot.ini` (if it isn't there, rename `pivot.sample.ini`) and add the overlays:

   ```ini
   [overlays]
   0=remapster
   1=ffxi-maps-upscaled
   ```

   The numbers start at 0 and must have no gaps: without Remapster, use `0=ffxi-maps-upscaled`. Keep any other overlays you already had.
6. Start the game and open a map. `/pivot` shows the loaded overlays.

To remove the mod, take it out of `pivot.ini`, number the other overlays again without gaps, and delete its folder.

## Other packs
The [latest release](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/releases/latest) has more ZIPs. You only need the ones for what you use; each has a `README.txt`. Each comes in 2048x2048 (the sharpest) and 1024x1024 (smaller). A pack split into `-part1` and `-part2` is unpacked into the same folder.

| ZIP name contains | For | Maps | Put the files in |
|---|---|---|---|
| `dats-1024` | XIPivot, smaller than the main ZIP | 381 | as in [Install](#install), instead of the main ZIP |
| `mappy` | [Mappy](https://github.com/KenshiDRK/mappy--Kenshi-Version) | 313 | Mappy's `Maps` folder |
| `ffxidb` | FFXIDB minimap plugin of Windower | 353 | `Windower4\plugins\FFXIDB\map\maps\` |
| `ashita` | Minimap plugin of Ashita (**not tested**) | 313 | Ashita's `plugins\minimap\maps\` |
| `images` | wikis and other tools | 381 | anywhere |

Mappy, FFXIDB and the 1024 DATs were tried in one area, Jugner Forest [S]. The Ashita pack has never been tried with Ashita, and it is not checked whether the plugin numbers floors as Mappy does.

## Update from an earlier version
Close the game and unpack the new zip over the old folder; let it replace the files. The XIPivot settings can stay as they are.

## Order of the overlays
If two overlays have the same map, the first one in the list wins. Put `ffxi-maps-upscaled` before XIVision or another map pack that has the same maps. The older Remapster pack has no map in common with this mod, so its place doesn't matter. The new one (`remapster-maps`, from version 0.7.0.1) does: to see the maps of this mod, put `ffxi-maps-upscaled` before it.

## Check or remove (Windower)
- Type `//pivot status` in the game to see which overlays are active.
- To remove the mod, take `ffxi-maps-upscaled` out of `settings.xml` and delete its folder.

## Good to know
- Only a few maps have been tried in the game so far; all maps were compared with the originals outside it. If one looks wrong, please [open an issue](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/issues) with the area's name and a screenshot.
- The maps take up about 1.5 GB.
- Which maps are included: [MAPS.md](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/blob/main/MAPS.md).
