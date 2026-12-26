# TASKS.md — Project State & Continuity Tracker

## Current Focus
- Paste the upscaled icons into the maps, starting with Rabao.

## Immediate Next Steps
1. Write the paste step: cut `icons/icons-upscaled.jpeg` apart with `icons/icons.json`, make the flat background transparent, find each icon on the maps and paste it at 4x its position. Test on Rabao (`rom_283_68`, four shop icons).
2. Redraw icons that upscaled badly; plain dots, squares and rings can be drawn as shapes.
3. Check North Gustaberg [S] in-game (the owner): clean text, no stripes, coastlines not too soft, position marker in the right place.
4. If good: do the 5 test maps the same way, replacing the rejected Real-ESRGAN versions, then get the labels of the other 174 maps (OCR with review, or a vision model).
5. Decide on the damaged `rom_17_*` and `rom_18_*` maps: the game's own maps as the base, with XIVision's labels and markers added again?

## Active Bugs / Blockers
- Many `rom_17_*` and `rom_18_*` maps have dark speckles in XIVision's own files.

## Recently Completed
- [2026-12-26] Icon sheet upscaled by the owner: 1920x2056 (3.43x), layout intact.
- [2026-12-26] Initialized project scaffold and repository; tools moved here from `ffxi-on-linux`.
