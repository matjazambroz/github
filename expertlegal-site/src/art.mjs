// Ročno risane ilustracije (SVG). Obris v tintni barvi, ploskev v barvi znamke rahlo zamaknjena.
// Črte imajo majhno neenakomernost (določen seed), da ne izgledajo vektorsko "pravilno".
const INK = '#1A1633';
const C = { blue: '#00ADEF', yellow: '#FBBC09', pink: '#EC008C', green: '#80CC28', orange: '#F1511B' };

function rng(seed) {
  let s = seed;
  return () => ((s = (s * 16807) % 2147483647) / 2147483647) * 2 - 1;
}
const f = (n) => n.toFixed(1);

// Zaprta gladka oblika skozi točke (kvadratne krivulje med sredinami)
function smooth(pts) {
  const n = pts.length, mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  let d = '';
  const m0 = mid(pts[0], pts[1]);
  d += `M${f(m0[0])} ${f(m0[1])}`;
  for (let i = 1; i <= n; i++) {
    const p = pts[i % n], m = mid(p, pts[(i + 1) % n]);
    d += ` Q${f(p[0])} ${f(p[1])} ${f(m[0])} ${f(m[1])}`;
  }
  return d + 'Z';
}
function circle(cx, cy, rx, ry, seed, j = 1.6, n = 12) {
  const r = rng(seed);
  const pts = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2;
    pts.push([cx + Math.cos(a) * (rx + r() * j), cy + Math.sin(a) * (ry + r() * j)]);
  }
  return smooth(pts);
}
// Mnogokotnik z majhnim odstopanjem točk
function poly(pts, seed, j = 1.4, close = true) {
  const r = rng(seed);
  return pts.map((p, i) => `${i ? 'L' : 'M'}${f(p[0] + r() * j)} ${f(p[1] + r() * j)}`).join(' ') + (close ? 'Z' : '');
}
function rect(x, y, w, h, seed, j = 1.2) {
  return poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], seed, j);
}
function line(x1, y1, x2, y2, seed, j = 1.2) {
  const r = rng(seed);
  const mx = (x1 + x2) / 2 + r() * 1.6, my = (y1 + y2) / 2 + r() * 1.6;
  return `M${f(x1 + r() * j)} ${f(y1 + r() * j)} Q${f(mx)} ${f(my)} ${f(x2 + r() * j)} ${f(y2 + r() * j)}`;
}

// Gradniki
const ink = (d, extra = '') => `<path class="ink" pathLength="1" d="${d}" fill="${extra || 'none'}" stroke="${INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>`;
const solid = (d) => ink(d, '#FFFFFF');
const tint = (d, color, dx = 7, dy = 7) => `<path class="tint" d="${d}" fill="${color}" transform="translate(${dx} ${dy})"/>`;
const svg = (vb, cls, body, label = '') => `<svg class="${cls}" viewBox="${vb}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">${body}</svg>`;

const SPOT = '0 0 120 120';

export const art = {
  // nabava: dokument s kljukico
  contract() {
    const p = [[26, 12], [78, 12], [96, 30], [96, 108], [26, 108]];
    return svg(SPOT, 'spot', [
      tint(poly(p, 3), C.blue),
      solid(poly(p, 4)),
      ink(poly([[78, 12], [78, 30], [96, 30]], 5, 1, false)),
      ink(line(38, 48, 84, 48, 6)), ink(line(38, 62, 84, 62, 7)), ink(line(38, 76, 64, 76, 8)),
      ink(poly([[68, 92], [76, 100], [90, 84]], 9, 1.2, false)),
    ].join(''));
  },
  // komunikacije: megafon
  megaphone() {
    const body = [[22, 48], [40, 48], [88, 22], [88, 98], [40, 72], [22, 72]];
    return svg(SPOT, 'spot', [
      tint(poly(body, 11), C.orange),
      solid(poly(body, 12)),
      solid(poly([[28, 72], [42, 72], [48, 100], [34, 100]], 13)),
      ink(line(98, 42, 98, 78, 14, 3)), ink(`M104 30 Q 118 60 104 92`),
    ].join(''));
  },
  // prevod: svinčnik
  pen() {
    return svg(SPOT, 'spot', [
      `<g transform="rotate(-38 60 58)">`,
      tint(poly([[20, 46], [92, 46], [112, 60], [92, 74], [20, 74]], 21), C.yellow, 6, 8),
      solid(poly([[20, 46], [92, 46], [112, 60], [92, 74], [20, 74]], 22)),
      ink(poly([[92, 46], [92, 74]], 23, 1, false)),
      ink(poly([[28, 46], [28, 74]], 24, 1, false)),
      `</g>`,
      ink(`M14 108 q 14 -12 28 0 t 28 0 t 28 0`),
    ].join(''));
  },
  // revizija: lupa nad besedilom
  magnifier() {
    return svg(SPOT, 'spot', [
      tint(circle(52, 50, 30, 30, 31), C.green),
      solid(circle(52, 50, 30, 30, 32)),
      `<g transform="rotate(45 86 88)">${solid(poly([[72, 82], [108, 82], [108, 94], [72, 94]], 33))}</g>`,
      ink(line(36, 42, 66, 42, 34)), ink(line(36, 54, 60, 54, 35)), ink(line(36, 66, 56, 66, 36)),
    ].join(''));
  },
  // končni pregled: žig
  stamp() {
    return svg(SPOT, 'spot', [
      tint(rect(26, 56, 68, 20, 41), C.pink, 6, 6),
      solid(poly([[50, 14], [72, 14], [72, 40], [82, 56], [40, 56], [50, 40]], 42)),
      solid(rect(26, 56, 68, 20, 43)),
      ink(line(20, 100, 100, 100, 44)),
      ink(poly([[44, 90], [52, 96], [64, 84]], 45, 1, false)),
    ].join(''));
  },
  // jeziki: globus z letalom
  globe() {
    return svg('0 0 220 200', 'globe', [
      tint(circle(100, 108, 72, 72, 51), C.blue, 9, 9),
      solid(circle(100, 108, 72, 72, 52)),
      ink(circle(100, 108, 30, 72, 53, 1.2)),
      ink(line(100, 36, 100, 180, 54, 1)),
      ink(`M30 90 Q100 74 170 90`), ink(`M30 128 Q100 146 170 128`),
      // papirnato letalo
      solid(poly([[150, 30], [208, 10], [186, 52], [176, 38]], 55)),
      ink(poly([[176, 38], [208, 10]], 56, 1, false)),
      `<path class="trail" d="M112 18 Q 128 6 146 28" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2 8"/>`,
    ].join(''));
  },
  // primer: glasba
  music() {
    return svg(SPOT, 'spot', [
      tint(circle(36, 90, 17, 12, 61), C.pink, 6, 6),
      solid(circle(36, 90, 17, 12, 62)), solid(circle(84, 80, 17, 12, 63)),
      ink(line(51, 88, 51, 32, 64)), ink(line(99, 78, 99, 24, 65)),
      solid(poly([[51, 32], [99, 24], [99, 38], [51, 46]], 66)),
    ].join(''));
  },
  // primer: muzej
  museum() {
    return svg(SPOT, 'spot', [
      tint(rect(14, 44, 92, 62, 71), C.yellow, 6, 6),
      solid(poly([[12, 46], [60, 14], [108, 46]], 72)),
      solid(rect(14, 46, 92, 10, 73)),
      ...[24, 46, 68, 90].map((x, i) => solid(rect(x, 60, 10, 34, 74 + i))),
      solid(rect(10, 94, 100, 12, 79)),
    ].join(''));
  },
  // primer: jama
  cave() {
    const arch = 'M10 108 L10 64 Q60 -16 110 64 L110 108 Z';
    return svg(SPOT, 'spot', [
      tint(arch, C.green, 6, 6),
      solid(arch),
      ...[[26, 38], [50, 22], [74, 26], [92, 44]].map(([x, y], i) => solid(poly([[x - 7, y + 8], [x + 7, y + 8], [x, y + 36]], 81 + i, 1))),
      ...[[34, 108], [64, 108]].map(([x], i) => solid(poly([[x - 8, 108], [x + 8, 108], [x, 82]], 91 + i, 1))),
    ].join(''));
  },
  // kontakt: papirnato letalo
  plane() {
    return svg('0 0 220 130', 'plane', [
      tint(poly([[14, 62], [204, 10], [128, 114], [104, 76]], 101), C.orange, 8, 8),
      solid(poly([[14, 62], [204, 10], [128, 114], [104, 76]], 102)),
      ink(poly([[104, 76], [204, 10]], 103, 1, false)),
      ink(poly([[104, 76], [100, 104], [128, 114]], 104, 1, false)),
      `<path class="trail" d="M4 112 Q 36 128 58 96 T 88 86" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2 8"/>`,
    ].join(''));
  },
  // o nas: žig
  seal(text, center) {
    return svg('0 0 170 170', 'seal', [
      `<path class="tint" d="${circle(85, 85, 70, 70, 111, 1.8)}" fill="${C.blue}" transform="translate(7 7)"/>`,
      ink(circle(85, 85, 70, 70, 112, 1.8), '#FFFFFF'),
      ink(circle(85, 85, 46, 46, 113, 1.4)),
      `<defs><path id="seal-arc" d="M85 85 m-58 0 a58 58 0 1 1 116 0 a58 58 0 1 1 -116 0"/></defs>`,
      `<text class="seal-t" fill="${INK}" textLength="362" lengthAdjust="spacing"><textPath href="#seal-arc" startOffset="0">${text}</textPath></text>`,
      `<text class="seal-y" x="85" y="96" text-anchor="middle" fill="${INK}">${center}</text>`,
    ].join(''));
  },
};
