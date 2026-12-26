#!/bin/bash
# comfy.sh [COMFYUI FOLDER]   start a separate, temporary ComfyUI on port 8199 for seedvr2.py. Stop it with Ctrl+C.
set -e
C=${1:-$(ls -d "$HOME"/ComfyUI-Installs/*/ComfyUI | head -1)}; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; mkdir "$T"/{in,out,user,temp}
printf 'shared:\n  base_path: %s/ComfyUI-Shared/models\n  vae: vae\n  diffusion_models: diffusion_models\n' "$HOME" > "$T/paths.yaml"
cd "$C"
.venv/bin/python main.py --listen 127.0.0.1 --port 8199 --disable-auto-launch --disable-all-custom-nodes --disable-api-nodes --extra-model-paths-config "$T/paths.yaml" --input-directory "$T/in" --output-directory "$T/out" --user-directory "$T/user" --temp-directory "$T/temp" --database-url sqlite:///:memory:
