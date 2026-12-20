# Building 3D worlds and scenes for short films, with three.js

Written from one research run (December 2026). Two scenes came out of it: a rainy alley built up in 8 steps from a
Blender reference, and a stair room with people and helper robots. These are the lessons, in the order you will need
them.

## 1. Order of work

1. Story on paper first. Each shot gets one sentence a stranger could say back. If you can't write it, the shot is
   wrong. Never brainstorm inside three.js.
2. Build the world in steps, and look at each step on its own: shapes, flat colour, texture, wet look, night lights,
   fog, rain, final glow. Each step must earn its place. The alley sheet in `previews/` shows what each one gives.
3. Test the hardest part before the full film. For a film with people, that is the people. Make small tests (3 stills,
   one 7-second clip) and show them before the whole story.
4. Low-res rough of the whole story next, with the real music, only to judge the motion. Polish comes after.
5. A revision changes only what was pointed at.

## 2. What makes it look real

- Real photo textures beat textures drawn by code. Up close, code-drawn brick looks like a game. Poly Haven
  (polyhaven.com) is free for anything (CC0).
- Real models beat shapes made of boxes. Bags, crates and bins made of boxes look fake at once. Poly Haven again.
- Wet ground (a mirror under a rough layer) and warm lamp light in fog give most of the mood for little work.
- Fog should drift in patches, not one even haze.
- Rain must thin out near the lens. Drops right in front of the camera read as white sticks.
- What three.js can't fake well: light bouncing into shadow sides. The dark side of things stays flat. Blender's
  path tracing does this; we accept the gap or add soft fill lights by hand.
- Finish: a soft bloom on bright things, ACES tone mapping, fine static grain and a soft vignette. Clamp bad pixel
  values before the bloom, or one broken pixel blooms into a white blob.

## 3. Camera

- Calm. Few moves, each with a reason.
- A walking camera feels human when it sits at eye height (about 1.6 m), starts from standing, walks at a normal pace
  (about 2 steps a second), and dips softly and sways a little on each step.
- Every move is a function of time (seconds), never of frame steps. Moves start fast and settle long.
- The last moment holds dead still.
- Check the camera isn't inside something. In the stair room one shot sat inside a stair and showed nothing.

## 4. People: picking a model

Most free people are not usable. Check four things before you build with one:

1. Rigged or not. Without a skeleton inside, a person can't move. Most free people are statues.
2. The licence. Free to look at is not always free for a public video. Quaternius people are free for anything (CC0).
   The three.js demo people (Mixamo, Ready Player Me) have unclear terms, so this repo does not store them.
   Meshy models shared by link are personal use only.
3. The look. Real, cartoon or game-like. Mixing styles in one room looks wrong. Take all people from one pack.
4. The skeleton layout. Each maker lays out the bones a bit differently, so every new model costs some fitting work.

A face matters. A head turn on a faceless figure is hard to notice; with a face it reads at once.

Where to search: CodePawl asset-gate (assets.codepawl.com) searches many free libraries and gives each result's
licence. Its plain web search works without installing anything:
`https://assets.codepawl.com/api/search?q=man&rigged=true&glb_only=true`.

## 5. People: posing them in code

The stair scene poses every person by code, no animation files. What worked:

- A two-bone reach solver for each arm and leg: give it where the hand or foot must be, and a direction for the elbow
  or knee.
- Feet stay flat on the step. Hands hang from the shoulder by the arm's real length.
- Head, neck and spine turn in world space, so "look at the robot" means the same on every model.
- Map every maker's bone names to one set of names (we used Mixamo's). Note: the GLTF loader strips `:` and `.` from
  bone names, so `mixamorig:Hips` arrives as `mixamorigHips`.
- The Quaternius trap: its legs hang on a body bone, not on the hips, and the feet are loose bones, not children of
  the shins. Raise the hips and the legs stay behind. The fix finds the lowest bone that carries both legs and moves
  that, and places loose feet by their rest offset from the shin. Any new model should pass a "step up" test first:
  the knee bends, the foot lands on the step, the body rises.
- Less stiff, for little work: opposite arm swing, hips shift onto the standing foot, the chest turns a little with
  each step, a slight forward lean when climbing.
- Still weak after all that: hands look like mittens. Fingers need real poses or real motion capture.
- People drawn or posed by code hit a ceiling. If the same kind of flaw comes back twice, stop patching and change the
  method: real motion capture, a better rigged model, or silhouettes.

## 6. Rendering

- Make every frame from its number only (`renderFrame(n)` at 30 frames a second). Nothing depends on real time, so a
  slow machine gives the same film.
- Render with headless Chromium through Playwright (`tools/shoot.mjs`). On a Mac pass `--use-angle=metal` for the GPU.
- Stitch the frames with ffmpeg and add the music there.
- Low res first (540 wide) for motion checks. Full res only when the motion is approved.
- Before showing anything: a contact sheet of the whole film, plus the frames around each human action and each cut.

## 7. Music

Real tracks by real musicians only, with a free licence and a credit. Never music or sounds made by code or AI. Use a
different track per film series, so two films don't share one sound.

## 8. What went right

- Showing each build step with an honest "what it gives, what still looks fake" line.
- Small tests of the hardest part (people) before the whole story.
- A low-res rough with real music to judge motion before any polish.
- Fixing the skeleton problem once in code, so the next model should not hit it.
