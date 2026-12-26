import { clamp, mix } from "./util.js";
// a spot on the screen -> the spot on the grass under it, for a given camera. ppu = pixels per unit there, fs = how flat things on the ground look
export const under = (W, c, fx, fy) => { const t = Math.tan(c.fov * Math.PI / 360), ax = (fx - .5) * 2 * t * W.W / W.H, ay = (.5 - fy) * 2 * t, cp = Math.cos(c.pitch), sp = Math.sin(c.pitch), dy = sp + ay * cp, dz = -cp + ay * sp, k = -c.y / dy; return { x: c.x + ax * k, z: c.z + dz * k, ppu: W.H / (2 * t) / k, fs: -dy / Math.hypot(dz, dy) } };
// beside a column of words: the line on the ground (x) right of which nobody stands behind them, for a camera looking down like c
export const beside = (W, c, sel) => under(W, { fov: 35, z: 0, ...c }, Math.min(.95, (document.querySelector(sel).getBoundingClientRect().right + 26) / W.W), .06).x + .2;
// and back: a spot on the grass -> where it is on the screen, in pixels
export const onScreen = (W, c, x, z) => { const t = Math.tan(c.fov * Math.PI / 360), cp = Math.cos(c.pitch), sp = Math.sin(c.pitch), dy = -c.y, dz = z - c.z, w = dy * sp - dz * cp, up = dy * cp + dz * sp; return [((x - c.x) / w / t * W.H / W.W * .5 + .5) * W.W, (.5 - up / w / t * .5) * W.H] };
// a smooth way through points on the ground, measured in length
export const way = pts => { const P = [], n = pts.length; for (let i = 0; i < n - 1; i++) { const a = pts[Math.max(0, i - 1)], b = pts[i], c = pts[i + 1], d = pts[Math.min(n - 1, i + 2)]; for (let k = 0; k < 40; k++) { const t = k / 40, t2 = t * t, t3 = t2 * t, f = j => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t2 + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t3); P.push([f(0), f(1)]) } } P.push(pts[n - 1].slice(0, 2)); const L = new Float32Array(P.length); for (let i = 1; i < P.length; i++) L[i] = L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); const o = { x: 0, z: 0, h: 0 };
  return { len: L.at(-1), knots: pts.map((_, i) => L[Math.min(P.length - 1, i * 40)]), at(l, out = o) { l = clamp(l, 0, L[P.length - 1]); let a = 0, b = P.length - 1; while (b - a > 1) { const m = (a + b) >> 1; L[m] <= l ? a = m : b = m } const t = (l - L[a]) / Math.max(1e-6, L[b] - L[a]); out.x = mix(P[a][0], P[b][0], t); out.z = mix(P[a][1], P[b][1], t); const i = Math.max(0, a - 2), j = Math.min(P.length - 1, b + 2); out.h = Math.atan2(P[j][0] - P[i][0], P[j][1] - P[i][1]); return out } } };

const T35 = 2 * Math.tan(17.5 * Math.PI / 180);
// where a piece of text begins and ends inside its pinned screen, in pixels
export const textBox = sel => { const e = document.querySelector(sel); return [e.offsetTop, e.offsetTop + e.offsetHeight] };
// pitch that puts something `down` radians below the horizon at the height fy of the screen (0 top, 1 bottom)
export const aim = (down, fy) => -(down - Math.atan((fy - .5) * T35));
// phone: the hill starts `gap` pixels under a piece of text, however short the screen is
export const phoneTilt = (W, sel = ".hi", gap = 46, max = .70) => { const b = textBox(sel)[1], fy = Math.max(.587, (b + gap) / W.H); return Math.atan((Math.min(fy, max) - .5) * T35) * 180 / Math.PI - Math.atan(291 / (540 / Math.tan(17.5 * Math.PI / 180))) * 180 / Math.PI };
// how much further back a scene has to be to fit: phones by the height left between title and caption, laptops by the shape of the window
export const fit = (W, title, say) => { if (!W.phone) return Math.max(1, 1.50 / (W.W / W.H)); const a = textBox(title)[1], b = textBox(say)[0]; return clamp(488 / 844 * W.H / Math.max(150, b - a) * 1.0, .92, 1.9) };
