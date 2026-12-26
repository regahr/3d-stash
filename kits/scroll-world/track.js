// Camera moments tied to scroll positions. Every channel gets its own smooth curve that never overshoots.
import { clamp } from "./util.js";
export const curve = (xs, ys) => { const n = xs.length, d = [], m = []; for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / Math.max(1e-6, xs[i + 1] - xs[i])); m[0] = 0; m[n - 1] = 0; for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : 2 / (1 / d[i - 1] + 1 / d[i]); let last = 0; return x => { if (x <= xs[0]) return ys[0]; if (x >= xs[n - 1]) return ys[n - 1]; let i = last; if (x < xs[i]) i = 0; while (x > xs[i + 1]) i++; last = i; const h = xs[i + 1] - xs[i], t = (x - xs[i]) / h, t2 = t * t, t3 = t2 * t; return ys[i] * (2 * t3 - 3 * t2 + 1) + m[i] * h * (t3 - 2 * t2 + t) + ys[i + 1] * (3 * t2 - 2 * t3) + m[i + 1] * h * (t3 - t2) } };
const NAMES = ["x", "Y", "z", "pitch", "yaw", "fov"];
// list: [scroll position, { x, y, z, pitch, yaw, fov }] in order; what is left out stays as it was. Height runs as a logarithm
export const track = list => { let last = { x: 0, Y: 0, z: 0, pitch: 0, yaw: 0, fov: 35 }; const xs = [], v = []; for (const [p, { y, ...o }] of list) { xs.push(xs.length && p <= xs.at(-1) ? xs.at(-1) + 1 : p); last = { ...last, ...o, Y: Math.log(y) }; v.push(last) } const [x, Y, z, pitch, yaw, fov] = NAMES.map(n => curve(xs, v.map(o => o[n])));
  return { at(y, S) { S.x = x(y); S.y = Math.exp(Y(y)); S.z = z(y); S.pitch = pitch(y); S.yaw = yaw(y); S.fov = fov(y) } } };
export const seg = (y, a, b) => clamp((y - a) / Math.max(1e-6, b - a));
