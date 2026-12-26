# DECISIONS.md — Architecture Decision Log

- [2026-12-27] The 9 sharp maps from XICombinedMaps go into the released mod, unchanged and with credit — set by the owner. The credit line on the maps names the makers: Remapster (6) and Moops Remapster Labeled (3).
- [2026-12-27] The maps will be distributed as a separate map mod of the owner's own, not as part of XIVision, `XIVision-HD` or another pack — set by the owner. `XIVision-HD` is only the name of the local test overlay.
- [2026-12-27] Smooth the colored specks on 14 low-color maps before upscaling — chosen by the owner from a side-by-side comparison. The specks are in the game's images, but upscaling made them sharp and bright.
- [2026-12-27] Pasted emblems are softened (blur of 2 pixels, 75% strength) — chosen by the owner; the sharp version stood out from the paper.
- [2026-12-26] Only maps that Remapster doesn't include — Remapster's are already 2048x2048.
- [2026-12-26] XIVision's maps are the source — they are labeled, and 180 of them match a game file and have no Remapster version.
- [2026-12-26] Output is 2048x2048 DXT3, laid out like Remapster's files — known to work in the game.
- [2026-12-26] SeedVR2 7B, run locally, instead of Real-ESRGAN — the owner rejected Real-ESRGAN's misshapen letters and smeared paper. SeedVR2 is much sharper and shifts nothing measurably.
- [2026-12-26] Map labels are erased before upscaling and drawn again as text, at the owner's idea — the upscaler misshapes small letters, which shows at the game's zoom.
- [2026-12-26] Icons are upscaled once, on one sheet, and pasted into all maps — the owner upscales the sheet.
- [2026-12-26] The upscaled sheet of 1920x2056 is used as it is, scaled up 1.17x to 4x — its layout matches the original, so making it again is not needed.
- [2026-12-26] Game images are not committed — only the tools, label texts and icon positions are.
- [2026-12-26] Source order, set by the owner: Remapster (not redone), then labeled maps, then other maps, then the game's own maps.
- [2026-12-26] The list covers every map the game uses, not only those in XIVision — 201 maps have no labeled version.
- [2026-12-26] Nine sharp maps from XICombinedMaps are installed as they are, not upscaled.
- [2026-12-26] Damaged XIVision maps are repaired from the game's clean maps — keeps the labels.
- [2026-12-26] Labels and icons are located by comparing XIVision with the game's map — no OCR needed for positions.
- [2026-12-26] Own repository, split off from `ffxi-on-linux` — it is a project with its own goal.
