// The egg of the farm, drawn. It rocks while we wait and cracks a little more with every piece that has arrived.
export default function Egg() {
  return (
    <svg className="ld-egg" viewBox="0 0 80 100" aria-hidden="true">
      <path d="M40 4C60 4 76 38 76 61 76 83 60 96 40 96S4 83 4 61C4 38 20 4 40 4Z" fill="#FBF3DC" />
      <path d="M62 24c8 11 14 26 14 37 0 22-16 35-36 35-12 0-22-4-28-12 30 9 56-12 50-60Z" fill="#E3D3A4" />
      <g fill="#C9B27C"><circle cx="27" cy="33" r="2.4" /><circle cx="52" cy="25" r="1.8" /><circle cx="20" cy="66" r="2" /><circle cx="58" cy="76" r="2.6" /><circle cx="38" cy="83" r="1.7" /></g>
      <g fill="none" stroke="#3B3322" strokeWidth="2.6" strokeLinejoin="round" strokeLinecap="round">
        <path className="ld-crack ld-c1" pathLength={1} d="M40 44l-7 7 8 6-5 8" />
        <path className="ld-crack ld-c2" pathLength={1} d="M33 51l-10-4-6 8-11-3" />
        <path className="ld-crack ld-c3" pathLength={1} d="M41 57l11-7 6 8 9-6 7 4" />
      </g>
    </svg>
  );
}
