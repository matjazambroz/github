// Generira worker/index.js: Cloudflare Worker, ki streže celotno stran iz dist/ (vgrajeno v skripto)
// in obdeluje POST /api/quote. Uporaba: node build.mjs && node build-worker.mjs
import { readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join, relative, extname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('.', import.meta.url));
const dist = join(root, 'dist');
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.txt': 'text/plain; charset=utf-8' };
const TEXT = new Set(['.html', '.css', '.js', '.svg', '.txt']);

const files = {};
(function walk(d) {
  for (const n of readdirSync(d)) {
    const p = join(d, n);
    if (statSync(p).isDirectory()) { walk(p); continue; }
    if (n === '_headers') continue;
    const key = '/' + relative(dist, p).split('\\').join('/');
    const ext = extname(n);
    files[key] = { type: TYPES[ext] || 'application/octet-stream', text: TEXT.has(ext), body: TEXT.has(ext) ? readFileSync(p, 'utf8') : readFileSync(p).toString('base64') };
  }
})(dist);

const redirects = JSON.parse(readFileSync(join(root, 'redirects.json'), 'utf8'));
const quote = readFileSync(join(root, 'functions/api/quote.js'), 'utf8').replace('export async function onRequestPost(', 'async function onRequestPost(');

const out = `// SAMODEJNO GENERIRANO (build-worker.mjs). Ne urejaj ročno.
const FILES = ${JSON.stringify(files)};
// 301: odstranjene (združene) strani
const REDIRECTS = ${JSON.stringify(redirects)};

${quote}

const b64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const HEADERS = {
  'X-Robots-Tag': 'noindex, nofollow, noarchive',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'X-Content-Type-Options': 'nosniff',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=()',
};

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (path === '/api/quote') {
      if (request.method === 'POST') return onRequestPost({ request, env });
      return new Response('Method Not Allowed', { status: 405, headers: { Allow: 'POST', ...HEADERS } });
    }
    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('Method Not Allowed', { status: 405, headers: HEADERS });
    const rd = REDIRECTS[path.endsWith('/') ? path : path + '/'];
    if (rd) return Response.redirect(url.origin + rd, 301);
    if (path.endsWith('/')) path += 'index.html';
    else if (!FILES[path] && FILES[path + '/index.html']) return Response.redirect(url.origin + path + '/', 301);
    const f = FILES[path];
    if (!f) {
      const nf = FILES['/404.html'];
      return new Response(nf ? nf.body : 'Not found', { status: 404, headers: { 'content-type': nf ? nf.type : 'text/plain; charset=utf-8', 'cache-control': 'no-cache', ...HEADERS } });
    }
    const cache = path.startsWith('/assets/') ? 'public, max-age=31536000, immutable' : 'no-cache';
    return new Response(request.method === 'HEAD' ? null : f.text ? f.body : b64(f.body), { headers: { 'content-type': f.type, 'cache-control': cache, ...HEADERS } });
  },
};
`;
writeFileSync(join(root, 'worker/index.js'), out);
console.log('worker/index.js', (out.length / 1024).toFixed(0) + ' KB,', Object.keys(files).length, 'datotek');
