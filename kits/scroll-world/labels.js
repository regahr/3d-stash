// Normal page text that stays with a spot on the farm. Drawn in the same moment as the canvas, so it never trails behind the grass.
import * as T from "three"; const v = new T.Vector3;
export const place = (W, el, x, y, z, ox = 0, oy = 0, ax = .5) => { v.set(x, y, z).project(W.cam); const sx = (v.x * .5 + .5) * W.W, sy = (.5 - v.y * .5) * W.H; el._w ??= el.offsetWidth; const X = Math.round((sx + ox - el._w * ax) * 2) / 2, Y = Math.round((sy + oy) * 2) / 2; if (el._x !== X || el._y !== Y) { el.style.transform = `translate(${X}px,${Y}px)`; el._x = X; el._y = Y } return v.z < 1 };
// only see-through and not clickable, never hidden from screen readers
export const show = (el, o) => { o = o < .004 ? 0 : o > .996 ? 1 : Math.round(o * 250) / 250; if (el._o !== o) { el.style.opacity = o; const off = o < .5; if (el._off !== off) { el.classList.toggle("off", off); el._off = off } el._o = o } };
export const text = (el, t) => { if (el._t !== t) { el.textContent = t; el._t = t; el._w = undefined } };
