// Preveri notranje povezave v dist/: node tools/linkcheck.mjs
import { readdirSync, readFileSync, statSync, existsSync } from 'node:fs';
import { join } from 'node:path';
const dist = new URL('../dist/', import.meta.url).pathname;
const pages = [];
(function walk(d) { for (const n of readdirSync(d)) { const p = join(d, n); statSync(p).isDirectory() ? walk(p) : n.endsWith('.html') && pages.push(p); } })(dist);
const bad = new Map(); let total = 0;
for (const f of pages) {
  const html = readFileSync(f, 'utf8');
  for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    let u = m[1];
    if (/^(https?:|mailto:|tel:|data:|#)/.test(u)) continue;
    u = u.split('#')[0].split('?')[0]; if (!u) continue;
    total++;
    const p = join(dist, u);
    const ok = existsSync(p) && (statSync(p).isFile() || existsSync(join(p, 'index.html')));
    if (!ok) { const k = u; (bad.get(k) || bad.set(k, []).get(k)).push(f.replace(dist, '')); }
  }
}
console.log(pages.length, 'strani,', total, 'povezav,', bad.size, 'pokvarjenih');
for (const [u, fs] of [...bad].slice(0, 40)) console.log(' ', u, '<-', fs.length, fs[0]);
