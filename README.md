# 3d-stash

Rega's own stash of 3D scenes, free assets and best practices for making short films (Instagram Reels and other
vertical video) with three.js and Blender. The sister of [2d-stash](https://github.com/regahr/2d-stash).

## What is here

See everything with a picture in the **[catalogue](CATALOGUE.md)**.

| Folder | What it holds |
|---|---|
| `practices/3d-worlds.md` | The playbook: order of work, what makes a scene look real, camera, how to pick and pose 3D people, rendering, music. |
| `practices/scroll-worlds.md` | The playbook for a website that is one 3D world you scroll through: order of work, rules, traps and checks. |
| `kits/scroll-world/` | Small parts for such a site: camera way, words that stay with a spot, safe lightning, a loading sign, and an example. |
| `scenes/alley/` | A rainy night alley, built up in 8 steps (`?step=1..8`). `&real=1` uses the photo textures and real models. |
| `scenes/stair/` | A dark room with one lit stair per person. People climb, small robots help. `?film=2` is the whole 31-second story; `?shot=wide\|side\|close` and `?who=` are the tests. |
| `scenes/night-bedroom/` | A bedroom at night seen through one person's eyes, made in Blender with code only. Has its own README. |
| `assets/hands/` | 7 hands made from maths, as GLB. |
| `assets/textures/` | Brick and asphalt photo textures from Poly Haven. |
| `assets/props/` | Bin, bags, crates, boxes, can, air-con unit, power box, wall lamp, from Poly Haven. |
| `assets/people/` | 9 rigged people from Quaternius (5 men, 4 women), ready to pose. |
| `lib/` | three.js r169 and the add-ons the scenes use (bloom, mirror, GLTF loader, skeleton clone). |
| `tools/` | `shoot.mjs` renders frames, `scan-jumps.mjs` finds jumps and black moments in a scroll page, `fetch-demo-people.sh` gets the three.js demo people, `glbinfo.py` lists a model's bones and clips, `export_hands.py` and `preview_props.py` make the hand files and catalogue pictures in Blender. |
| `looks/` | The Halve logo, used by the stair scene's robot badge and end card. |
| `previews/` | What the scenes look like: the alley's 8 steps, before and after, a walk; the people lineup; the stair rough; the hands, props and night bedroom for the catalogue. |

## Run it

```sh
npm install                 # Playwright, only needed to render
npm run people              # the stair robot uses Xbot from the three.js demos (not stored here)
npm run serve               # any static server at the repo root works
open http://127.0.0.1:8765/scenes/alley/index.html?step=8&real=1
open "http://127.0.0.1:8765/scenes/stair/index.html?film=2&w=540"
```

Render a film, then add music:

```sh
VW=540 node tools/shoot.mjs clip stair film "film=2&w=540"
ffmpeg -framerate 30 -i out/stair/film/f%04d.png -i music.mp3 -shortest \
  -c:v libx264 -pix_fmt yuv420p -c:a aac stair.mp4
```

Every frame is drawn from its number only, so the film is the same on any machine.

## Licence

The scenes, tools and playbook are licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0), full text
in `LICENSE`. Credit: "regahr, 3d-stash" with a link to this repo.

Third-party files keep their own licences, listed in `CREDITS.md`: the textures, props and people are CC0 (free for
anything), three.js is MIT.

The Halve name, logo and app are not covered by this licence. They appear only in the stair scene and in the night
bedroom previews; all rights reserved.

No music is included. The stair rough in `previews/` uses "Inspired" by Kevin MacLeod (incompetech.com), licensed
under CC BY 4.0.
