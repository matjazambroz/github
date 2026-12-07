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

// Ikone storitev (12), enak slog kot ostale ilustracije
const gear = (cx, cy, ro, ri, teeth, seed) => {
  const pts = [];
  for (let i = 0; i < teeth * 2; i++) {
    const ang = (i / (teeth * 2)) * Math.PI * 2, r = i % 2 ? ri : ro;
    const a2 = ang + (i % 2 ? 0 : 0);
    pts.push([cx + Math.cos(a2) * r, cy + Math.sin(a2) * r]);
  }
  return poly(pts, seed, 1.2);
};

export const services = [
  // 0 prevajanje: dva govorna oblačka
  () => svg(SPOT, 'spot', [
    tint(poly([[8, 14], [74, 14], [74, 54], [34, 54], [20, 68], [22, 54], [8, 54]], 201), C.blue),
    solid(poly([[8, 14], [74, 14], [74, 54], [34, 54], [20, 68], [22, 54], [8, 54]], 202)),
    tint(poly([[46, 56], [112, 56], [112, 96], [100, 96], [102, 110], [86, 96], [46, 96]], 203), C.yellow),
    solid(poly([[46, 56], [112, 56], [112, 96], [100, 96], [102, 110], [86, 96], [46, 96]], 204)),
    `<text x="41" y="43" text-anchor="middle" class="svg-t">A</text>`,
    `<text x="79" y="86" text-anchor="middle" class="svg-t">Ž</text>`,
  ].join('')),
  // 1 strojno prevajanje: zobnik
  () => svg(SPOT, 'spot', [
    tint(gear(56, 60, 40, 31, 8, 211), C.orange),
    solid(gear(56, 60, 40, 31, 8, 212)),
    ink(circle(56, 60, 13, 13, 213)),
    ink(line(92, 100, 114, 100, 214)), ink(line(92, 110, 108, 110, 215)),
  ].join('')),
  // 2 lektoriranje: besedilo z oznako
  () => svg(SPOT, 'spot', [
    tint(rect(18, 12, 72, 96, 221), C.pink),
    solid(rect(18, 12, 72, 96, 222)),
    ink(line(30, 34, 78, 34, 223)), ink(line(30, 50, 78, 50, 224)), ink(line(30, 66, 64, 66, 225)),
    ink(`M30 74 q 6 -6 12 0 t 12 0 t 12 0`),
    solid(circle(86, 92, 18, 18, 226)),
    ink(poly([[77, 92], [84, 99], [96, 85]], 227, 1, false)),
  ].join('')),
  // 3 sodni prevodi: listina z žigom in trakovoma
  () => svg(SPOT, 'spot', [
    tint(rect(14, 14, 78, 86, 231), C.yellow),
    solid(rect(14, 14, 78, 86, 232)),
    ink(line(26, 32, 80, 32, 233)), ink(line(26, 46, 80, 46, 234)), ink(line(26, 60, 58, 60, 235)),
    solid(poly([[78, 86], [70, 112], [82, 106], [90, 116], [96, 88]], 236)),
    solid(circle(84, 78, 16, 16, 237)),
    ink(circle(84, 78, 9, 9, 238)),
  ].join('')),
  // 4 tolmačenje: mikrofon
  () => svg(SPOT, 'spot', [
    tint(circle(60, 40, 17, 28, 241), C.pink),
    solid(circle(60, 40, 17, 28, 242)),
    ink(`M32 54 Q 32 88 60 88 Q 88 88 88 54`),
    ink(line(60, 88, 60, 108, 243)), ink(line(42, 108, 78, 108, 244)),
    ink(line(102, 26, 102, 54, 245, 2)), ink(`M110 18 Q 120 40 110 62`),
  ].join('')),
  // 5 transkripcija: zvok v besedilo
  () => svg(SPOT, 'spot', [
    tint(rect(66, 24, 46, 72, 251), C.green),
    ...[[10, 52, 44], [20, 40, 68], [30, 30, 90], [40, 44, 70], [50, 56, 54]].map(([x, h0, h], i) => ink(line(x, 60 - h / 3, x, 60 + h / 3, 252 + i, 1))),
    solid(rect(66, 24, 46, 72, 258)),
    ink(line(74, 40, 104, 40, 259)), ink(line(74, 54, 104, 54, 260)), ink(line(74, 68, 94, 68, 261)),
  ].join('')),
  // 6 lokalizacija: oznaka na zemljevidu
  () => svg(SPOT, 'spot', [
    tint(`M60 108 Q 22 66 22 46 Q 22 14 60 14 Q 98 14 98 46 Q 98 66 60 108Z`, C.orange),
    solid(`M60 108 Q 22 66 22 46 Q 22 14 60 14 Q 98 14 98 46 Q 98 66 60 108Z`),
    ink(circle(60, 46, 14, 14, 271)),
    ink(`M14 106 q 14 -8 28 0 t 28 0 t 28 0`),
  ].join('')),
  // 7 kreativni prevodi: žarnica
  () => svg(SPOT, 'spot', [
    tint(circle(60, 46, 28, 30, 281), C.yellow),
    solid(circle(60, 46, 28, 30, 282)),
    solid(rect(46, 78, 28, 16, 283)), ink(line(50, 104, 70, 104, 284)),
    ink(line(60, 6, 60, 0, 285)), ink(line(14, 22, 8, 16, 286)), ink(line(106, 22, 112, 16, 287)), ink(line(6, 50, 0, 50, 288)), ink(line(114, 50, 120, 50, 289)),
    ink(`M50 52 L 56 40 L 64 52 L 70 40`),
  ].join('')),
  // 8 SEO: stolpci z lupo
  () => svg(SPOT, 'spot', [
    tint(rect(14, 68, 18, 38, 291), C.blue), tint(rect(40, 52, 18, 54, 292), C.blue), tint(rect(66, 34, 18, 72, 293), C.blue),
    solid(rect(14, 68, 18, 38, 294)), solid(rect(40, 52, 18, 54, 295)), solid(rect(66, 34, 18, 72, 296)),
    solid(circle(88, 32, 18, 18, 297)),
    `<g transform="rotate(45 104 52)">${solid(poly([[96, 46], [118, 46], [118, 56], [96, 56]], 298))}</g>`,
  ].join('')),
  // 9 terminologija: odprta knjiga
  () => svg(SPOT, 'spot', [
    tint(poly([[10, 28], [58, 36], [58, 100], [10, 92]], 301), C.green),
    solid(poly([[10, 28], [58, 36], [58, 100], [10, 92]], 302)),
    solid(poly([[62, 36], [110, 28], [110, 92], [62, 100]], 303)),
    ink(line(20, 46, 48, 50, 304)), ink(line(20, 60, 48, 64, 305)), ink(line(72, 50, 100, 46, 306)), ink(line(72, 64, 100, 60, 307)),
    ink(poly([[60, 36], [60, 100]], 308, 1, false)),
  ].join('')),
  // 10 jezikovno svetovanje: kažipot
  () => svg(SPOT, 'spot', [
    ink(line(60, 8, 60, 112, 311)),
    tint(poly([[22, 22], [86, 22], [100, 34], [86, 46], [22, 46]], 312), C.pink),
    solid(poly([[22, 22], [86, 22], [100, 34], [86, 46], [22, 46]], 313)),
    solid(poly([[98, 58], [34, 58], [20, 70], [34, 82], [98, 82]], 314)),
    ink(line(30, 34, 76, 34, 315)), ink(line(44, 70, 88, 70, 316)),
  ].join('')),
  // 11 razpisna dokumentacija: mapa z zastavico
  () => svg(SPOT, 'spot', [
    tint(poly([[10, 40], [44, 40], [52, 30], [110, 30], [110, 104], [10, 104]], 321), C.blue),
    solid(poly([[10, 40], [44, 40], [52, 30], [110, 30], [110, 104], [10, 104]], 322)),
    ink(line(26, 62, 94, 62, 323)), ink(line(26, 76, 94, 76, 324)), ink(line(26, 90, 66, 90, 325)),
    ink(line(84, 28, 84, 4, 326)),
    solid(poly([[84, 4], [108, 10], [84, 18]], 327)),
  ].join('')),
];

// Značka (okrogla, ročno risana) za ISO v pasu zaupanja
export function badge(top, bottom, color = C.blue, seed = 401) {
  return svg('0 0 150 150', 'badge', [
    `<path class="tint" d="${circle(75, 75, 60, 60, seed, 1.6)}" fill="${color}" transform="translate(6 6)"/>`,
    ink(circle(75, 75, 60, 60, seed + 1, 1.6), '#FFFFFF'),
    ink(circle(75, 75, 50, 50, seed + 2, 1.2)),
    `<text x="75" y="72" text-anchor="middle" class="badge-t">${top}</text>`,
    `<text x="75" y="92" text-anchor="middle" class="badge-s">${bottom}</text>`,
  ].join(''));
}

// Božiček, ki visi na girlandi (izvirna risba; sezonski dodatek na naslovnici)
const SK = '#F7C9A3', COAT = '#F1511B', COAT_D = '#C93C0D', FUR = '#FFFEFA', DARK = '#2B2540';
const thick = (d, w, color) =>
  `<path class="ink" pathLength="1" d="${d}" fill="none" stroke="${INK}" stroke-width="${w + 5}" stroke-linecap="round"/>` +
  `<path class="tint" d="${d}" fill="none" stroke="${color}" stroke-width="${w}" stroke-linecap="round" transform="translate(0 0)"/>`;
const bez = (t) => [(1 - t) ** 2 * 0 + 2 * (1 - t) * t * 210 + t * t * 420, (1 - t) ** 2 * 2 + 2 * (1 - t) * t * 90 + t * t * 2];
export function santa() {
  const curve = 'M0 2 Q210 90 420 2';
  // iglice ob girlandi
  const r = rng(77);
  let needles = '';
  for (let i = 1; i < 40; i++) {
    const t = i / 40, [x, y] = bez(t);
    const a = (t < 0.5 ? 1 : -1) * 0.25 + r() * 0.5;
    needles += `<path d="M${f(x)} ${f(y)} l${f(Math.sin(a) * 9 - 3)} ${f(10 + r() * 3)}" fill="none" stroke="${INK}" stroke-width="2" stroke-linecap="round"/>`;
  }
  // bunkice na girlandi
  const baubles = [[0.11, C.pink], [0.25, C.yellow], [0.75, C.blue], [0.89, C.green]]
    .map(([t, col], i) => {
      const [x, y] = bez(t);
      return `<path d="M${f(x)} ${f(y + 4)} V${f(y + 20)}" stroke="${INK}" stroke-width="2" fill="none"/>` +
        `<path class="ink" pathLength="1" d="${circle(x, y + 30, 9, 10, 300 + i, 0.8, 10)}" fill="${col}" stroke="${INK}" stroke-width="2.4"/>` +
        `<path d="M${f(x - 3)} ${f(y + 22)} h6" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>`;
    })
    .join('');
  // lučke: dve skupini (a/b), ki se izmenično prižigata
  const lights = [[0.05, C.yellow], [0.17, C.blue], [0.185, null], [0.32, C.pink], [0.40, C.green], [0.5, C.yellow], [0.6, C.blue], [0.68, C.pink], [0.82, C.green], [0.95, C.yellow]]
    .filter(([, col]) => col)
    .map(([t, col], i) => {
      const [x, y] = bez(t);
      const g = i % 2 ? 'b' : 'a';
      return `<g class="lamp lamp-${g}"><path d="M${f(x)} ${f(y + 3)} V${f(y + 9)}" stroke="${INK}" stroke-width="2" fill="none"/>` +
        `<circle class="lamp-glow" cx="${f(x)}" cy="${f(y + 16)}" r="11" fill="${col}" opacity="0"/>` +
        `<circle class="lamp-bulb" cx="${f(x)}" cy="${f(y + 16)}" r="5" fill="${col}" stroke="${INK}" stroke-width="2"/></g>`;
    })
    .join('');
  const pin = (x) => `<path class="ink" pathLength="1" d="${circle(x, 3, 6, 6, 310 + x, 0.6, 9)}" fill="${C.yellow}" stroke="${INK}" stroke-width="2.4"/>`;
  const leg = (cls, hip, d, boot) =>
    `<g class="${cls}" data-hip="${hip}"><path class="ink" pathLength="1" d="${d}" fill="${COAT_D}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>` +
    `<path class="ink" pathLength="1" d="${boot}" fill="${DARK}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/></g>`;
  const body = [
    leg('leg-l', '196 204', poly([[186, 204], [208, 204], [206, 240], [186, 240]], 321), poly([[181, 238], [208, 238], [212, 256], [177, 256]], 322, 1)),
    leg('leg-r', '224 204', poly([[212, 204], [234, 204], [236, 240], [214, 240]], 323), poly([[210, 238], [238, 238], [243, 256], [208, 256]], 324, 1)),
    tint(poly([[186, 146], [234, 146], [240, 206], [180, 206]], 325), C.yellow, 5, 5),
    `<path class="ink" pathLength="1" d="${poly([[186, 146], [234, 146], [240, 206], [180, 206]], 326)}" fill="${COAT}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>`,
    `<path class="ink" pathLength="1" d="${rect(205, 148, 10, 56, 327, 0.6)}" fill="${FUR}" stroke="${INK}" stroke-width="2"/>`,
    `<path class="ink" pathLength="1" d="${rect(178, 198, 64, 10, 328, 0.8)}" fill="${FUR}" stroke="${INK}" stroke-width="2.4"/>`,
    `<path class="ink" pathLength="1" d="${rect(183, 172, 54, 9, 329, 0.6)}" fill="${DARK}" stroke="${INK}" stroke-width="2.2"/>`,
    `<path class="ink" pathLength="1" d="${rect(202, 169, 16, 15, 330, 0.5)}" fill="${C.yellow}" stroke="${INK}" stroke-width="2.2"/>`,
    thick('M190 152 Q158 112 180 54', 11, COAT),
    thick('M230 152 Q262 112 240 54', 11, COAT),
    `<path class="ink" pathLength="1" d="${circle(210, 118, 21, 20, 331, 0.8, 12)}" fill="${SK}" stroke="${INK}" stroke-width="2.4"/>`,
    `<circle cx="198" cy="123" r="4.2" fill="${C.pink}" opacity=".35"/><circle cx="222" cy="123" r="4.2" fill="${C.pink}" opacity=".35"/>`,
    `<circle cx="203" cy="112" r="2.3" fill="${DARK}"/><circle cx="217" cy="112" r="2.3" fill="${DARK}"/>`,
    `<path d="M199 106 q4 -3 8 -1 M213 105 q4 -2 8 1" fill="none" stroke="${INK}" stroke-width="2" stroke-linecap="round"/>`,
    `<path class="ink" pathLength="1" d="${smooth([[189, 118], [190, 140], [201, 155], [210, 160], [219, 155], [230, 140], [231, 118], [221, 129], [210, 131], [199, 129]])}" fill="${FUR}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>`,
    `<ellipse cx="203" cy="127" rx="7.5" ry="4" fill="${FUR}" stroke="${INK}" stroke-width="2"/><ellipse cx="217" cy="127" rx="7.5" ry="4" fill="${FUR}" stroke="${INK}" stroke-width="2"/>`,
    `<circle cx="210" cy="121" r="4.4" fill="#F58A8A" stroke="${INK}" stroke-width="1.8"/>`,
    `<path class="ink" pathLength="1" d="${poly([[187, 106], [233, 106], [231, 92], [239, 80], [227, 72], [208, 72], [194, 84]], 332)}" fill="${COAT}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>`,
    `<path class="ink" pathLength="1" d="${rect(183, 101, 54, 11, 333, 0.8)}" fill="${FUR}" stroke="${INK}" stroke-width="2.4"/>`,
    `<path class="ink" pathLength="1" d="${circle(241, 82, 7.5, 7.5, 334, 0.8, 10)}" fill="${FUR}" stroke="${INK}" stroke-width="2.4"/>`,
    `<path class="ink" pathLength="1" d="${circle(180, 49, 8, 7.5, 335, 0.6, 10)}" fill="${FUR}" stroke="${INK}" stroke-width="2.4"/>`,
    `<path class="ink" pathLength="1" d="${circle(240, 49, 8, 7.5, 336, 0.6, 10)}" fill="${FUR}" stroke="${INK}" stroke-width="2.4"/>`,
  ].join('');
  return svg('-4 -8 428 276', 'santa-art', [
    thick(curve, 12, C.green), needles, lights, baubles, pin(2), pin(418),
    `<g class="santa-swing">${body}</g>`,
  ].join(''));
}
