// Walks a scroll-driven 3D page from top to bottom and names every place where the picture jumps or goes black.
//   node tools/scan-jumps.mjs <url> [phone]      e.g. "http://127.0.0.1:8765/kits/scroll-world/example.html?shot"
// The page offers window.SHOT = { canvas, length: () => pixels, draw: y => {} }, and with ?shot does not run its own loop.
// Compares small areas, not the whole picture: a jump inside a doorway is tiny on the screen, but the eye goes there.
// A hit is a place to LOOK at, not always a mistake: a character that turns its head is one too.
import { chromium } from "playwright";
const [, , url, size] = process.argv, b = await chromium.launch({ args: ["--use-angle=metal", "--enable-gpu"] }), p = await b.newPage({ viewport: size === "phone" ? { width: 390, height: 844 } : { width: 1512, height: 766 } });
await p.goto(url); await p.waitForFunction(() => window.SHOT, null, { timeout: 30000 });
const r = await p.evaluate(async () => { const w = 128, h = 80, t = document.createElement("canvas"); t.width = w; t.height = h; const g = t.getContext("2d", { willReadFrequently: true }), st = innerHeight * .008, end = SHOT.length(), out = []; let last = null;
  for (let y = 0; y <= end; y += st) { SHOT.draw(y); g.drawImage(SHOT.canvas, 0, 0, w, h); const q = g.getImageData(0, 0, w, h).data, cur = new Float32Array(w * h), box = new Float32Array(160); let sum = 0; for (let k = 0; k < w * h; k++) { const v = cur[k] = (q[k * 4] + q[k * 4 + 1] + q[k * 4 + 2]) / 3; sum += v; if (last) box[(k / w >> 3) * 16 + (k % w >> 3)] += Math.abs(v - last[k]) / 64 } last = cur; out.push([y / end, Math.max(...box), sum / (w * h)]); if (out.length % 60 === 0) await new Promise(r => setTimeout(r)) } return out });
const jumps = []; for (let i = 3; i < r.length - 3; i++) { const near = Math.max(...[-3, -2, 2, 3].map(k => r[i + k][1])); if (r[i][1] > 20 && r[i][1] > near * 2.2) jumps.push({ at: +(r[i][0] * 100).toFixed(1) + "%", change: +r[i][1].toFixed(0), usual: +near.toFixed(0) }) }
const dark = r.filter(x => x[2] < 10).map(x => +(x[0] * 100).toFixed(1) + "%"); console.log(r.length, "pictures.", jumps.length ? "Jumps:" : "No jumps.", ...jumps, dark.length ? `Black from ${dark[0]} to ${dark.at(-1)}` : "Never black."); await b.close();
