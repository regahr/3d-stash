export const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
export const mix = (a, b, t) => a + (b - a) * t;
export const ss = (x, a = 0, b = 1) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x) };
export const damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
export const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a };
// the same little generator as in the chick pen game, so every run is the same
export const rng = seed => { let s = (Math.abs(seed | 0) % 2147483646) + 1; const f = () => (s = 16807 * s % 2147483647) / 2147483647; f.in = (a, b) => a + f() * (b - a); return f };
export const loadImg = src => { const i = new Image; i.src = src; return i.decode().then(() => i) };
