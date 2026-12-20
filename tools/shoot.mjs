// Renders a scene frame by frame with headless Chromium (Playwright). Frames are deterministic: renderFrame(n) draws
// frame n from its number only, so a slow machine gives the same film.
//   npx serve -l 8765 .          (or any static server at the repo root)
//   node tools/shoot.mjs still <scene> <name> <frame> "<query>"   -> out/<scene>/<name>.png
//   node tools/shoot.mjs clip  <scene> <name> "<query>"           -> out/<scene>/<name>/f0000.png ...
//   VW=540 sets the width (height is 16/9 of it). BASE overrides http://127.0.0.1:8765.
// Then: ffmpeg -framerate 30 -i out/stair/film/f%04d.png -i music.mp3 -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac film.mp4
import fs from "fs";
import { chromium } from "playwright";
const [mode, scene, name] = process.argv.slice(2);
if (!mode || !scene || !name) { console.log("usage: node tools/shoot.mjs still|clip <scene> <name> [frame] [query]"); process.exit(1); }
const BASE = process.env.BASE || "http://127.0.0.1:8765";
const D = `out/${scene}/`; fs.mkdirSync(D, { recursive: true });
const b = await chromium.launch({ args: ["--use-angle=metal", "--enable-gpu", "--ignore-gpu-blocklist"] });
const VW = +(process.env.VW || 1080);
const p = await (await b.newContext({ viewport: { width: VW, height: Math.round(VW * 16 / 9) } })).newPage();
p.on("pageerror", e => console.log("err:", e.message));
const q = (mode === "still" ? process.argv[6] : process.argv[5]) || "";
await p.goto(`${BASE}/scenes/${scene}/index.html?${q}`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 60000 });
const t0 = Date.now();
if (mode === "still") {
  const f = +process.argv[5]; await p.evaluate(f => renderFrame(f), f); await p.evaluate(f => renderFrame(f), f);
  await p.screenshot({ path: `${D}${name}.png` });
} else {
  fs.mkdirSync(D + name, { recursive: true }); const N = await p.evaluate(() => FRAMES);
  for (let f = 0; f < N; f++) { await p.evaluate(f => renderFrame(f), f); await p.screenshot({ path: `${D}${name}/f${String(f).padStart(4, "0")}.png` }); }
}
console.log(name, Date.now() - t0, "ms");
await b.close();
