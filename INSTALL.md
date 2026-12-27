# How to install

This is a map mod for Final Fantasy XI: 381 maps of 2048x2048 pixels that Remapster doesn't include. It doesn't change the game's own files.

## You need
- [Windower 4](https://www.windower.net/)
- The add-on [XIPivot](https://github.com/HealsCodes/XIPivot/releases/tag/v0.4.7): download `XIPivot_Windower_v0.4.7.zip` (newer releases are only for Ashita) and unpack it so that `Windower4\addons\XIPivot\XIPivot.lua` exists. To load it with the game, add the line `lua load xipivot` to `Windower4\scripts\init.txt`.
- Recommended: [Remapster](https://remapster.com/), for the maps that aren't in this mod

## Install
1. Close the game.
2. Download `ffxi-maps-upscaled-v1.1.0.zip` from the [latest release](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/releases/latest).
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

## Update from an earlier version
Close the game and unpack the new zip over the old folder; let it replace the files. `settings.xml` can stay as it is.

## Order of the overlays
If two overlays have the same map, the first one in the list wins. Put `ffxi-maps-upscaled` before XIVision or another map pack that has the same maps. The order with Remapster doesn't matter: the two have no map in common.

## Check or remove
- Type `//pivot status` in the game to see which overlays are active.
- To remove the mod, take `ffxi-maps-upscaled` out of `settings.xml` and delete its folder.

## Good to know
- Only one map has been tried in the game so far, in its v1.0.0 version; all maps were compared with the originals outside it. If one looks wrong, please [open an issue](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/issues) with the area's name and a screenshot.
- Ashita also has a version of XIPivot that uses overlay folders, but this mod was not tested with Ashita.
- The maps take up about 1.5 GB.
- Which maps are included: [MAPS.md](https://github.com/DutchProcrastinator/ffxi-maps-upscaled/blob/main/MAPS.md).
