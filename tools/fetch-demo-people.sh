#!/bin/sh
# Downloads the rigged demo people that ship with three.js (r169) into assets/people/demo/.
# They are not stored in this repo: Xbot, Michelle and Soldier were made with Mixamo, readyplayer.me with
# Ready Player Me, and their terms for public videos are not clear. The stair scene's robot uses Xbot.
set -e
D="$(cd "$(dirname "$0")/.." && pwd)/assets/people/demo"; mkdir -p "$D"
for m in Xbot Michelle Soldier readyplayer.me; do
  curl -fsSL -o "$D/$m.glb" "https://raw.githubusercontent.com/mrdoob/three.js/r169/examples/models/gltf/$m.glb"
  echo "got $m.glb"
done
