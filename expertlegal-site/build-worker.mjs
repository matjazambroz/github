// Generira worker/index.js: Cloudflare Worker, ki streže celotno stran iz dist/ (vgrajeno v skripto)
// in obdeluje POST /api/quote. Uporaba: node build.mjs && node build-worker.mjs
import { readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join, relative, extname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';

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

// Datoteke, ki se spreminjajo, dobijo v imenu zgoščeno vrednost vsebine (npr. /css/styles.1a2b3c4d.css):
// brskalnik jih lahko hrani leto dni (immutable), ob spremembi vsebine pa se ime spremeni.
const sha = (s) => createHash('sha1').update(s).digest('hex');
const fp = (key) => {
  const f = files[key];
  const h = sha(f.body).slice(0, 8);
  const nk = key.replace(/(\.[a-z0-9]+)$/, '.' + h + '$1');
  files[nk] = f; // neprinesena imena ostanejo na voljo (no-cache), starejše strani ne ostanejo brez datotek
  return [key, nk];
};
const ren = [];
ren.push(fp('/assets/menu-art.js'));
files['/js/main.js'].body = files['/js/main.js'].body.split(ren[0][0]).join(ren[0][1]);
ren.push(fp('/js/main.js'));
ren.push(fp('/css/styles.css'));
const HASHED = new Set(ren.map((r) => r[1]));
for (const k of Object.keys(files)) {
  if (!k.endsWith('.html')) continue;
  let b = files[k].body;
  for (const [o, n] of ren) b = b.split(o).join(n);
  files[k] = { ...files[k], body: b };
}
for (const k of Object.keys(files)) files[k].etag = '"' + sha(files[k].body).slice(0, 16) + '"';

const redirects = JSON.parse(readFileSync(join(root, 'redirects.json'), 'utf8'));
const quote = readFileSync(join(root, 'functions/api/quote.js'), 'utf8').replace('export async function onRequestPost(', 'async function onRequestPost(');

// Jezikovne različice strani (iz hreflang povezav): pot -> { jezik strani, poti po jezikih }
const ALT = {};
for (const [k, f] of Object.entries(files)) {
  if (!k.endsWith('.html') || !f.text) continue;
  const lang = (f.body.match(/<html lang="([a-z-]+)"/) || [])[1];
  const alts = {};
  for (const m of f.body.matchAll(/<link rel="alternate" hreflang="([a-z-]+)" href="https?:\/\/[^\/"]+([^"]*)"/g)) alts[m[1]] = m[2];
  if (lang && Object.keys(alts).length > 1) ALT[k.replace(/index\.html$/, '')] = { lang, alts };
}

const mcp = readFileSync(join(root, 'functions/mcp.js'), 'utf8');
const pages = JSON.parse(readFileSync(join(root, 'data/pages.json'), 'utf8'));
const byPath = Object.fromEntries(pages.map((p) => [p.path, p]));
const strip = (x) => String(x).replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').trim();
const info = (p) => {
  const bl = p.sections.flatMap((s) => s.blocks);
  const t = bl.find((b) => b.t === 'tldr'); const h3 = bl.findIndex((b) => b.t === 'h3'); const ul = h3 >= 0 && bl[h3 + 1] && bl[h3 + 1].t === 'ul' ? bl[h3 + 1].items : [];
  const faq = bl.filter((b) => b.t === 'faq').flatMap((b) => b.items).map((f) => ({ q: strip(f.q), a: strip(f.a.join(' ')) }));
  return { path: p.path + '/', name: strip(p.h1), lead: strip(p.lead), tldr: t ? t.items.map(strip) : [], includes: ul.map(strip), faq };
};
const SERVICES = pages.filter((p) => p.kind === 'svc' && p.lang === 'sl' && p.alt && byPath[p.alt]).map((p) => {
  const sl = info(p), en = info(byPath[p.alt]);
  const mk = (i) => ({ name: i.name, lead: i.lead, path: i.path, tldr: i.tldr, includes: i.includes, faq: i.faq });
  return { id: p.path.split('/').pop(), sl: mk(sl), en: mk(en) };
});

const out = `// SAMODEJNO GENERIRANO (build-worker.mjs). Ne urejaj ročno.
const FILES = ${JSON.stringify(files)};
// 301: odstranjene (združene) strani
const REDIRECTS = ${JSON.stringify(redirects)};

${quote}

const SERVICES = ${JSON.stringify(SERVICES)};
const ALT = ${JSON.stringify(ALT)};
${mcp}

const HASHED = new Set(${JSON.stringify([...HASHED])});
const b64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const HEADERS = {
  'X-Robots-Tag': 'noindex, nofollow, noarchive',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'X-Content-Type-Options': 'nosniff',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=()',
};


// samodejna izbira jezika: najprej jeziki naprave (Accept-Language), nato jezik države, sicer angleščina.
// Preusmeri le obiskovalce brez izbire (piškotek amidas-lang) in ne iskalnih ter družabnih robotov.
const SUPPORTED = ['sl', 'en'];
const COUNTRY_LANG = { SI: 'sl' };
const BOT = /bot|crawl|spider|slurp|bingpreview|facebookexternalhit|embedly|whatsapp|telegram|twitter|linkedin|slack|discord|preview|lighthouse|headless/i;
function preferredLang(request) {
  const al = (request.headers.get('accept-language') || '').split(',').map((p) => {
    const [tag, q] = p.trim().split(';q=');
    return { l: tag.toLowerCase().split('-')[0], q: q === undefined ? 1 : parseFloat(q) || 0 };
  }).filter((x) => x.l && x.l !== '*' && x.q > 0).sort((a, b) => b.q - a.q);
  const dev = al.find((x) => SUPPORTED.includes(x.l));
  if (dev) return dev.l;
  const c = COUNTRY_LANG[(request.cf && request.cf.country) || ''];
  return c || 'en';
}
function langRedirect(request, url) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return null;
  if (url.searchParams.has('nolang')) return null;
  if (BOT.test(request.headers.get('user-agent') || '')) return null;
  if (/(?:^|;\\s*)amidas-lang=/.test(request.headers.get('cookie') || '')) return null;
  const p = url.pathname.endsWith('/') ? url.pathname : url.pathname + '/';
  const e = ALT[p];
  if (!e) return null;
  const want = preferredLang(request);
  if (want === e.lang || !e.alts[want]) return null;
  const to = e.alts[want];
  return new Response(null, { status: 302, headers: { location: url.origin + to + url.search, vary: 'Accept-Language, Cookie', 'cache-control': 'no-store', ...HEADERS } });
}

async function handle(request, env, ctx) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (path === '/mcp') return handleMcp(request, env);
    if (path === '/api/quote') {
      if (request.method === 'POST') return onRequestPost({ request, env });
      return new Response('Method Not Allowed', { status: 405, headers: { Allow: 'POST', ...HEADERS } });
    }
    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('Method Not Allowed', { status: 405, headers: HEADERS });
    const lr = langRedirect(request, url);
    if (lr) return lr;
    const rd = REDIRECTS[path.endsWith('/') ? path : path + '/'];
    if (rd) return Response.redirect(url.origin + rd, 301);
    if (path.endsWith('/')) path += 'index.html';
    else if (!FILES[path] && FILES[path + '/index.html']) return Response.redirect(url.origin + path + '/', 301);
    const f = FILES[path];
    if (!f) {
      const nf = FILES['/404.html'];
      return new Response(nf ? nf.body : 'Not found', { status: 404, headers: { 'content-type': nf ? nf.type : 'text/plain; charset=utf-8', 'cache-control': 'no-cache', ...HEADERS } });
    }
    const cache = HASHED.has(path) || path.startsWith('/assets/fonts/') ? 'public, max-age=31536000, immutable'
      : path.startsWith('/assets/') ? 'public, max-age=86400, stale-while-revalidate=604800'
      : 'no-cache';
    const h = { 'content-type': f.type, 'cache-control': cache, etag: f.etag, ...HEADERS };
    const inm = request.headers.get('if-none-match');
    if (inm && inm.split(',').some((t) => t.trim().replace('W/', '') === f.etag)) return new Response(null, { status: 304, headers: h });
    return new Response(request.method === 'HEAD' ? null : f.text ? f.body : b64(f.body), { headers: h });
}

// ob nepričakovani napaki: stran 503 (sl ali en po poti), brez shranjevanja v predpomnilnik
function unavailable(request) {
  let en = false;
  try { en = new URL(request.url).pathname.startsWith('/en/'); } catch (e) {}
  const f = FILES[en ? '/en/503.html' : '/503.html'];
  return new Response(request.method === 'HEAD' ? null : f ? f.body : 'Service Unavailable', { status: 503, headers: { 'content-type': f ? f.type : 'text/plain; charset=utf-8', 'cache-control': 'no-store', 'retry-after': '60', ...HEADERS } });
}

export default {
  async fetch(request, env, ctx) {
    try { return await handle(request, env, ctx); } catch (e) { return unavailable(request); }
  },
};
`;
writeFileSync(join(root, 'worker/index.js'), out);
console.log('worker/index.js', (out.length / 1024).toFixed(0) + ' KB,', Object.keys(files).length, 'datotek');
