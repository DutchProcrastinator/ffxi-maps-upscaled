# AGENTS.md

`ffxi-maps-upscaled`: AI-upscaled 2048x2048 maps for Final Fantasy XI, for the maps that Remapster doesn't include. Python (Pillow, NumPy, SciPy) and SeedVR2 through ComfyUI.

## Cold start
Read `HANDOFF.md`, `TASKS.md` and `DECISIONS.md` before exploring or editing. Read `WORKFLOW.md` before running or changing a step.

## Rules
- Never commit game images, map DATs, fonts or models. `.gitignore` covers them; check `git status` anyway. Only exception: the example images in `docs/images/`, made by `compare.py`.
- No names, usernames or home folder paths in committed files: use `~` or an argument.
- Make every map the game uses, without Remapster's maps as a source for new work (`DECISIONS.md`).
- Labels, icons and positions must stay as in the original. Compare every result with it.
- Mark what is not tested in-game as such.
- Credit the makers of borrowed maps in `README.md` (Credits); the released mod includes those credits.
- Ask before downloading models or OCR software.
- Install a map by renaming the new file into place, never by writing into the old one: the game may be running.
- Keep this file under 60 lines.

## Verify
`PY` is a Python with Pillow, NumPy and SciPy (ComfyUI's works).
- `"$PY" -B -c "import ast,glob; [ast.parse(open(f).read()) for f in glob.glob('*.py')]"`
- `"$PY" -B iconsheet.py icons/clusters.json` must leave `icons/icons.json` unchanged in Git (needs the maps in `in-all/`).
- `"$PY" -B run.py plan` shows the progress.
- `maps.py build` checks each DAT by reading it back.

## Wrap-up
Verify first. Keep `README.md`, `TASKS.md`, `DECISIONS.md`, `WORKFLOW.md` and `HANDOFF.md` current. Make small commits after verified changes and push to `main`.
