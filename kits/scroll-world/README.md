# scroll-world

Small parts for a website that is one 3D world you scroll through. Taken from regahalmaruzty.com. The lessons are in
[`practices/scroll-worlds.md`](../../practices/scroll-worlds.md).

| File | What it does |
|---|---|
| `track.js` | The camera's way: a list of scroll places and camera spots, smooth between them, never overshooting |
| `cam.js` | Camera sums: a spot on the screen to a spot on the ground and back, a smooth path to roll or walk along, fit to the window |
| `labels.js` | Page words that stay with a spot in the world, and fade without being hidden from screen readers |
| `flash.js` | Lightning that stays safe, and a guard against somebody shaking the scroll |
| `util.js` | clamp, mix, smooth step, damping, a random generator that is the same every time |
| `loading/` | The rocking, cracking egg (React and CSS): farm loading, and "opening the page". Change the colours, the words and the drawing. The code that moves the bar is `sign()` in `FarmLoader` of the site |
| `example.html` | The smallest world that uses them. `?jump` has a mistake on purpose |

Try it from the root of this repo: `npm run serve`, then `/kits/scroll-world/example.html`. Test it:
`node tools/scan-jumps.mjs "http://127.0.0.1:8765/kits/scroll-world/example.html?shot"`

Not tried here: the `loading/` files outside a Next.js site.
