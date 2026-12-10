// Statični generator: node build.mjs  ->  dist/index.html (sl), dist/en/index.html (en)
import { mkdirSync, writeFileSync, cpSync, rmSync, existsSync, readFileSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { content } from './src/content.mjs';
import { legal } from './src/legal.mjs';
import { art, services as svcArt, badge } from './src/art.mjs';
import { glyphWords } from './src/glyphs.mjs';
import { makeSubpages, loadPages, SERVICE_SLUGS } from './src/subpages.mjs';
import { makePageArt } from './src/pageart.mjs';

const root = dirname(fileURLToPath(import.meta.url));
const dist = join(root, 'dist');
// CSS vstavljen v HTML naslovnice (brez dodatnega zahtevka, ki bi blokiral izris)
const INLINE_CSS = readFileSync(new URL('./css/styles.css', import.meta.url), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/\s*\n\s*/g, '\n').replace(/\s*([{};,>])\s*/g, '$1').trim();
const SITE = 'https://expertlegal.si';
// pozdravi, ki se izmenjujejo ob številki jezikov (samo okras, skrito bralnikom zaslona)
const GREETINGS = 'Zdravo|Hello|Hallo|Bonjour|Ciao|Hola|Привет|你好|Ahoj|Olá|Γεια σου|Merhaba';

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/* ---------- podmeniji (iz prenesenih podstrani) ---------- */
const allPages = loadPages();
const artFor = makePageArt({ art, svcArt, pages: allPages, content });
// ilustracije v podmenijih se naložijo posebej (assets/menu-art.js), da se ne ponavljajo v vseh straneh
const menuArtReg = new Map();
const regArt = (svg) => { if (!svg) return ''; if (!menuArtReg.has(svg)) menuArtReg.set(svg, 'a' + menuArtReg.size); return menuArtReg.get(svg); };
const strip = (h) => h.replace(/<[^>]+>/g, '');
const SUB_ALL = { sl: { '/storitve/': 'Vse storitve', '/podrocja/': 'Vsa področja', '/zgodbe/': 'Vsi primeri', '/o-nas/': 'O nas' }, en: { '/en/services/': 'All services', '/en/industries/': 'All industries', '/en/case-studies/': 'All case studies', '/en/about/': 'About us' } };
function menuChildren(lang, href) {
  const t = content[lang];
  const P = allPages.filter((p) => p.lang === lang);
  const item = (label, to, path) => ({ label, href: to, art: path ? regArt(artFor({ lang, path })) : '' });
  const hubKey = (href.split('/').filter(Boolean).pop());
  if (['storitve', 'services'].includes(hubKey)) {
    const base = lang === 'en' ? '/en/services/' : '/storitve/';
    return t.services.items.map(([n], i) => item(n, `${base}${SERVICE_SLUGS[lang][i]}/`, `${base}${SERVICE_SLUGS[lang][i]}`));
  }
  if (['podrocja', 'industries'].includes(hubKey)) return P.filter((p) => p.kind === 'fld').map((p) => item(strip(p.h1), p.path + '/', p.path));
  if (['zgodbe', 'case-studies'].includes(hubKey)) return P.filter((p) => p.kind === 'sto').map((p) => item(strip(p.h1), p.path + '/', p.path));
  if (['o-nas', 'about'].includes(hubKey)) {
    const extra = lang === 'sl'
      ? [['Jeziki in sodni prevodi', '/jeziki/'], ['Za nabavo in razpise', '/nabava-in-razpisi/'], ['Uporaba umetne inteligence', '/politika-uporabe-ai/'], ['Kontakt', '/kontakt/']]
      : [['Languages and certified translation', '/en/languages/'], ['Contact', '/en/contact/']];
    return extra.map(([l, h]) => item(l, h, h.replace(/\/$/, '')));
  }
  return null;
}
for (const lang of ['sl', 'en']) {
  content[lang].navLinks = content[lang].navLinks.map(([h, l]) => { const ch = menuChildren(lang, h); return ch ? [h, l, ch] : [h, l]; });
}

/* ---------- ročno risane ilustracije (rahlo neenakomerne črte, določen seed) ---------- */
function rng(seed) {
  let s = seed;
  return () => ((s = (s * 16807) % 2147483647) / 2147483647) * 2 - 1; // -1..1
}
// Zaobljen "ročno narisan" pravokotnik z majhnim odstopanjem točk
function blob(x, y, w, h, seed, j = 2.6) {
  const r = rng(seed), p = (v) => (v + r() * j).toFixed(1);
  const rad = Math.min(w, h) * 0.32;
  const x2 = x + w, y2 = y + h;
  return (
    `M${p(x + rad)} ${p(y)} L${p(x2 - rad)} ${p(y)} Q${p(x2)} ${p(y)} ${p(x2)} ${p(y + rad)} ` +
    `L${p(x2)} ${p(y2 - rad)} Q${p(x2)} ${p(y2)} ${p(x2 - rad)} ${p(y2)} ` +
    `L${p(x + rad * 1.9)} ${p(y2)} L${p(x + rad * 0.6)} ${p(y2 + h * 0.34)} L${p(x + rad * 0.7)} ${p(y2)} ` +
    `Q${p(x)} ${p(y2)} ${p(x)} ${p(y2 - rad)} L${p(x)} ${p(y + rad)} Q${p(x)} ${p(y)} ${p(x + rad)} ${p(y)} Z`
  );
}

const BRAND = ['#00ADEF', '#FBBC09', '#EC008C', '#80CC28', '#F1511B', '#00ADEF', '#FBBC09', '#EC008C', '#80CC28'];
// x, y, w, h, kot — razporeditev oblačkov v viewBox 560 x 560 (različne velikosti)
const SPOTS = [
  [20, 70, 190, 84, -6],
  [290, 10, 240, 104, 4],
  [350, 170, 165, 78, -4],
  [30, 235, 170, 80, 4],
  [205, 330, 170, 80, -5],
  [10, 440, 140, 72, 6],
  [385, 440, 140, 72, -3],
  [215, 197, 108, 66, -3],
  [185, 455, 130, 72, 4],
];

// Besedilo v oblačku: latinica kot <text>, cirilica/kitajščina kot obrisi (brez dodatnih pisav)
function bubbleWord(word, cx, cy, bw, cls) {
  const g = glyphWords[word];
  if (g) {
    const em = g.w / g.u;
    const size = Math.min(bw / 6.3, (bw * 0.78) / em);
    const sc = size / g.u;
    return `<g class="${cls}"><path class="bubble-text" transform="translate(${(cx - (g.w * sc) / 2).toFixed(1)} ${(cy + size * 0.34).toFixed(1)}) scale(${sc.toFixed(5)} ${(-sc).toFixed(5)})" d="${g.d}"/></g>`;
  }
  const size = Math.min(bw / 6.3, (bw * 0.82) / (word.length * 0.56));
  return `<text x="${cx}" y="${(cy + size * 0.34).toFixed(1)}" text-anchor="middle" class="bubble-text ${cls}" style="font-size:${size.toFixed(1)}px">${esc(word)}</text>`;
}

function heroArt(words, words2, label) {
  const bubbles = words
    .map((w, i) => {
      const [x, y, bw, bh, rot] = SPOTS[i];
      const c = BRAND[i];
      const cx = x + bw / 2, cy = y + bh / 2;
      return (
        `<g class="bubble" data-i="${i}" style="--d:${350 + i * 90}ms" transform="rotate(${rot} ${cx} ${cy})">` +
        `<path d="${blob(x + 9, y + 9, bw, bh, 11 + i * 7)}" fill="${c}" opacity=".92"/>` +
        `<path d="${blob(x, y, bw, bh, 31 + i * 5)}" fill="#FFFFFF" stroke="#1A1633" stroke-width="2.4" stroke-linejoin="round"/>` +
        bubbleWord(w, cx, cy, bw, 'bt1') +
        bubbleWord(words2[i], cx, cy, bw, 'bt2') +
        `</g>`
      );
    })
    .join('');
  // ročno risana črtkana pot, ki povezuje oblačke
  const path =
    'M135 150 C 180 205, 250 150, 305 100 S 420 150, 425 255 S 330 330, 285 345 S 120 330, 140 300 S 90 390, 95 410';
  return (
    `<svg class="hero-art" viewBox="0 0 560 560" role="img" aria-label="${esc(label)}" xmlns="http://www.w3.org/2000/svg">` +
    `<path class="route" d="${path}" fill="none" stroke="#1A1633" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2 11"/>` +
    bubbles +
    `</svg>`
  );
}

// Drobni znamenji iz logotipa (pet barv), ročno risane črtice
function marks() {
  const cols = ['#00ADEF', '#FBBC09', '#F1511B', '#80CC28', '#EC008C'];
  const r = rng(5);
  const bars = cols
    .map((c, i) => `<path d="M${i * 34 + 4} ${(12 + r() * 2).toFixed(1)} q 12 ${(-5 + r() * 2).toFixed(1)} 24 ${(r() * 3).toFixed(1)}" stroke="${c}" stroke-width="6" stroke-linecap="round" fill="none"/>`)
    .join('');
  return `<svg class="marks" viewBox="0 0 176 24" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">${bars}</svg>`;
}

const scribble = `<svg class="scribble" viewBox="0 0 400 14" preserveAspectRatio="none" aria-hidden="true"><path d="M3 8 C 55 3, 110 12, 190 6 S 300 10, 397 4" fill="none" stroke="#D4420F" stroke-width="4" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>`;
const arrow = `<svg class="arr" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;


/* ---------- skupni deli ---------- */
const idContactOf = (t) => (t.lang === 'sl' ? 'kontakt' : 'contact');
const legalHref = (t, key) => `${t.path}${legal[t.lang].slugs[key]}/`;

const THEME_ICONS = `<svg class="ic-moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg><svg class="ic-sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3l1.7 1.7M17 17l1.7 1.7M5.3 18.7L7 17M17 7l1.7-1.7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>`;
const themeRow = (t) => `<button class="theme-btn theme-row" type="button" aria-pressed="false" aria-label="${esc(t.themeLabel)}" title="${esc(t.themeLabel)}">${THEME_ICONS}<span class="theme-txt">${esc(t.lang === 'en' ? 'Light / dark theme' : 'Svetla / temna tema')}</span></button>`;

const LANGS = [{ code: 'sl', name: 'Slovenščina' }, { code: 'en', name: 'English' }]; // nov jezik: dodaj vnos, vsebino in alternativne poti
const GLOBE = '<svg class="ic-globe" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 12h18M12 3c2.6 2.7 3.9 5.7 3.9 9S14.6 18.3 12 21c-2.6-2.7-3.9-5.7-3.9-9S9.4 5.7 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>';
let langLinks = {}; // pot trenutne strani v vsakem jeziku, nastavi jo headerHTML, prebere footerHTML
const langList = (t) => `<ul class="lang-list">${LANGS.map((l) => (l.code === t.lang
  ? `<li><span aria-current="true">${l.name}</span></li>`
  : `<li><a href="${langLinks[l.code] || (l.code === 'sl' ? '/' : '/' + l.code + '/')}" data-lang="${l.code}" hreflang="${l.code}" lang="${l.code}">${l.name}</a></li>`)).join('')}</ul>`;
const langRow = (t) => `<div class="lang-row">${GLOBE}<span class="lang-lbl">${t.lang === 'en' ? 'Language' : 'Jezik'}</span>${langList(t)}</div>`;
// namizje: skrajno desno v zgornji navigaciji (v mobilni različici sta v burger meniju)
const barTools = (t) => `<div class="bar-tools"><details class="lang-dd"><summary aria-label="${t.lang === 'en' ? 'Language' : 'Jezik'}">${GLOBE}<span>${t.lang.toUpperCase()}</span></summary>${langList(t)}</details><button class="theme-btn" type="button" aria-pressed="false" aria-label="${esc(t.themeLabel)}" title="${esc(t.themeLabel)}">${THEME_ICONS}</button></div>`;

function headerHTML(t, home, alt = t.altPath, cur = '') {
  const idContact = idContactOf(t);
  const cur_ = (href) => (cur && (cur === href || cur.startsWith(href)) ? ' aria-current="page"' : '');
  const nav = t.navLinks
    .map(([href, label, kids], n) => {
      if (!kids) return `<li><a href="${href}"${cur_(href)}>${esc(label)}</a></li>`;
      const id = `sub-${n}`;
      const all = (SUB_ALL[t.lang] || {})[href];
      const list = kids.map((k) => `<li><a href="${k.href}">${k.art ? `<span class="sub-art" data-art="${k.art}" aria-hidden="true"></span>` : ''}<span class="sub-t">${esc(k.label)}</span></a></li>`).join('');
      const allLink = href.endsWith('/o-nas/') || href.endsWith('/about/') ? '' : `<a class="sub-all" href="${href}">${esc(all || label)} ${arrow}</a>`;
      return `<li class="has-sub${n >= t.navLinks.length - 3 ? " sub-r" : ""}"><a href="${href}"${cur_(href)}>${esc(label)}</a><button class="sub-btn" type="button" aria-expanded="false" aria-controls="${id}" aria-label="${esc(label)}: ${t.lang === 'sl' ? 'podmeni' : 'submenu'}"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 9l7 7 7-7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="sub" id="${id}"><ul class="sub-list${kids.length > 6 ? ' sub-cols' : ''}">${list}</ul>${allLink}</div></li>`;
    })
    .join('');
  const ctaHref = home ? `#${idContact}` : t.subContact;
  const altHref = alt;
  langLinks = { [t.lang]: cur || t.path, [t.altLabel.toLowerCase()]: alt };
  return `<header class="site-header" id="top">
  <div class="wrap bar">
    <a class="logo" href="${t.path}" aria-label="Amidas"><img class="logo-d" src="/assets/amidas-logo-bold-dark.svg" alt="Amidas" width="150" height="38"><img class="logo-w" src="/assets/amidas-logo-bold-white.svg" alt="" width="150" height="38"></a>
    <nav class="nav" id="nav" aria-label="${esc(t.menu)}"><ul>${nav}<li class="nav-lang">${langRow(t)}</li><li class="nav-theme">${themeRow(t)}</li></ul></nav>
    <div class="bar-right">
      <a class="btn btn-sm" href="${ctaHref}">${esc(t.navCta)}</a>
      ${barTools(t)}
      <button class="burger" aria-expanded="false" aria-controls="nav"><span class="sr">${esc(t.menu)}</span><i></i><i></i></button>
    </div>
  </div>
</header>`;
}

function footerHTML(t) {
  const L = legal[t.lang];
  const f = t.footer;
  const links = ['privacy', 'cookies', 'terms'].map((k) => `<a href="${legalHref(t, k)}">${esc(L.names[k])}</a>`).join('');
  const li = (href, label) => `<li><a href="${href}">${esc(label)}</a></li>`;
  const [svc, ind, ...rest] = t.navLinks;
  const aboutKids = (rest[rest.length - 1][2] || []);
  const isContact = (k) => /\/(kontakt|contact)\/$/.test(k.href);
  const contactKid = aboutKids.find(isContact);
  // podjetje: Kakovost, Primeri, Znanje, O nas + podstrani razdelka »O nas« (brez kontakta)
  const company = rest.map(([href, label]) => li(href, label)).join('') + aboutKids.filter((k) => !isContact(k)).map((k) => li(k.href, k.label)).join('');
  const thanks = f.thanks.map((w, i) => `<span${i === 0 ? ' class="th-first"' : ''}>${esc(w)}</span>`).join('');
  return `<footer class="site-footer">
  <div class="wrap">
    <div class="foot-thanks">
      <p class="foot-words" aria-hidden="true">${thanks}</p>
    </div>
    <p class="foot-sign">${esc(f.sign)}</p>
    <div class="foot-top">
      <div class="foot-brand">
        <img class="logo-d" src="/assets/amidas-logo-bold-dark.svg" alt="Amidas" width="150" height="38"><img class="logo-w" src="/assets/amidas-logo-bold-white.svg" alt="" width="150" height="38">
        <p>${esc(f.sinceLine)}</p>
        <p>${esc(f.tagline)}</p>
      </div>
      <a class="btn" href="${t.subContact}">${esc(t.navCta)} ${arrow}</a>
    </div>
    <nav class="foot" aria-label="${esc(f.navTitle)}">
      <details class="foot-col foot-col-svc foot-fold" open>
        <summary class="foot-h">${esc(svc[1])}</summary>
        <ul><li class="foot-all"><a href="${svc[0]}">${esc((SUB_ALL[t.lang] || {})[svc[0]] || svc[1])}</a></li>${(svc[2] || []).map((k) => li(k.href, k.label)).join('')}</ul>
      </details>
      <details class="foot-col foot-fold" open>
        <summary class="foot-h">${esc(ind[1])}</summary>
        <ul><li class="foot-all"><a href="${ind[0]}">${esc((SUB_ALL[t.lang] || {})[ind[0]] || ind[1])}</a></li>${(ind[2] || []).map((k) => li(k.href, k.label)).join('')}</ul>
      </details>
      <div class="foot-col">
        <p class="foot-h">${esc(f.companyTitle)}</p>
        <ul>${company}</ul>
      </div>
      <div class="foot-col foot-contact">
        <p class="foot-h">${esc(f.contactTitle)}</p>
        <ul>
          <li><a href="${t.contact.phoneHref}">${esc(t.contact.phone)}</a></li>
          <li><a href="mailto:${t.contact.email}">${esc(t.contact.email)}</a></li>
          <li class="foot-addr">${t.contact.address.map(esc).join('<br>')}</li>
          ${contactKid ? li(contactKid.href, contactKid.label) : ''}
        </ul>
      </div>
    </nav>
    <div class="foot-bottom">
      <small>${esc(f.legal)}</small>
      <span class="foot-legal">${links}<a class="to-top" href="#">${t.lang === 'en' ? 'Back to top' : 'Nazaj na vrh'} <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M12 20V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></a></span>
    </div>
    <div class="foot-theme">${langRow(t)}${themeRow(t)}</div>
  </div>
</footer>`;
}

function quoteForm(t) {
  const f = t.contact.form;
  const opts = (arr) => arr.map((x) => `<option>${esc(x)}</option>`).join('');
  const serviceOpts = t.services.items.map(([n]) => `<option>${esc(n)}</option>`).join('');
  return `<form class="quote" id="quote" method="post" action="/api/quote" novalidate
      data-ok="${esc(f.ok)}" data-err="${esc(f.err)}" data-req="${esc(f.required)}" data-sending="${esc(f.sending)}">
      <input type="hidden" name="lang" value="${t.lang}">
      <p class="hp" aria-hidden="true"><label>Web <input type="text" name="website" tabindex="-1" autocomplete="off"></label></p>
      <div class="row2">
        <label>${esc(f.name)} *<input name="name" required autocomplete="name"></label>
        <label>${esc(f.company)}<input name="company" autocomplete="organization"></label>
      </div>
      <label>${esc(f.email)} *<input type="email" name="email" required autocomplete="email"></label>
      <label>${esc(f.service)}
        <select name="service"><option value="">${esc(f.servicePh)}</option>${serviceOpts}</select>
      </label>
      <div class="row2">
        <label>${esc(f.from)}<select name="from">${opts(t.contact.langList)}</select></label>
        <label>${esc(f.to)}<select name="to">${opts(t.contact.langList)}</select></label>
      </div>
      <label>${esc(f.message)}<textarea name="message" rows="5" placeholder="${esc(f.messagePh)}"></textarea></label>
      <label class="check"><input type="checkbox" name="consent" required><span>${esc(f.consent)} ${t.lang === 'sl' ? 'Več v' : 'More in the'} <a href="${legalHref(t, 'privacy')}">${esc(legal[t.lang].names.privacy)}</a>.</span></label>
      <button class="btn" type="submit">${esc(f.submit)} ${arrow}</button>
      <p class="form-msg" role="status" aria-live="polite"></p>
    </form>`;
}

/* ---------- stran ---------- */
function page(t, home = true) {
  const ids = t.nav.map(([id]) => id);
  const [idServices, idQuality, idLangs, idCases, idAbout] = ids;
  const idContact = t.lang === 'sl' ? 'kontakt' : 'contact';
  const f = t.contact.form;
  const pad = (n) => String(n).padStart(2, '0');

  const nav = t.nav.map(([id, label]) => `<li><a href="#${id}">${esc(label)}</a></li>`).join('');

  const facts = t.facts
    .map(([n, suf, lab], i) => `<div class="fact"><div class="fact-n"><span class="count" data-to="${n}">${n}</span>${esc(suf)}</div>${i === 2 ? `<span class="fact-hi" aria-hidden="true" data-hi="${esc(GREETINGS)}">${esc(GREETINGS.split('|')[0])}</span>` : ''}<div class="fact-l">${esc(lab)}</div></div>`)
    .join('');

  const who = t.who.cols
    .map(
      (c, i) => `<article class="who-col">
        <div class="spot-wrap">${[art.contract, art.megaphone][i]()}</div>
        <h3>${esc(c.name)}</h3>
        <p class="who-lead">${esc(c.text)}</p>
        <ul class="ticks">${c.items.map((i) => `<li>${esc(i)}</li>`).join('')}</ul>
      </article>`
    )
    .join('');

  const FEATURED = [0, 2, 3, 4];
  const svcHref = (i) => `${t.lang === 'en' ? '/en/services/' : '/storitve/'}${SERVICE_SLUGS[t.lang][i]}/`;
  const svcItem = ([n, d], i, cls) => `<li class="${cls}"><div class="spot-wrap">${svcArt[i]()}</div><h3><a href="${svcHref(i)}">${esc(n)}</a></h3><p>${esc(d)}</p></li>`;
  const moreLink = (k) => `<p class="more-row"><a class="btn-link" href="${t.more[k][1]}">${esc(t.more[k][0])} ${arrow}</a></p>`;
  const svcFeatured = FEATURED.map((i) => svcItem(t.services.items[i], i, 'svc-f')).join('');
  const svcCompact = t.services.items.map((it, i) => (FEATURED.includes(i) ? '' : svcItem(it, i, 'svc-c'))).join('');

  const steps = t.quality.steps
    .map(([n, d], i) => `<li class="step" data-step="${i}"><span class="step-n">${i + 1}</span><div class="spot-wrap">${[art.pen, art.magnifier, art.stamp][i]()}</div><h3>${esc(n)}</h3><p>${esc(d)}</p></li>`)
    .join('');

  const isos = t.quality.isos
    .map(([n, sub, d]) => `<article class="iso"><div class="iso-n">${esc(n)}</div><h3>${esc(sub)}</h3><p>${esc(d)}</p></article>`)
    .join('');

  const fields = t.langs.fields.map((x) => `<li>${esc(x)}</li>`).join('');
  const ribbon = (arr) => {
    const row = arr.map((x) => `<span>${esc(x)}</span>`).join('');
    return `<div class="ribbon-row"><div class="ribbon-track">${row}${row}</div></div>`;
  };

  const caseArt = [art.music, art.museum, art.cave];
  const caseHTML = (c, ci, cls) => `<article class="case ${cls}">
        <div class="case-meta"><div class="spot-wrap">${caseArt[ci]()}</div><div class="case-client">${esc(c.client)}</div><div class="case-sector">${esc(c.sector)}</div></div>
        <div class="case-body">
          <h3>${t.caseHref[ci] ? `<a href="${t.caseHref[ci]}">${esc(c.title)}</a>` : esc(c.title)}</h3>
          <p>${esc(c.text)}</p>
          ${c.quote ? `<blockquote>${esc(c.quote)}</blockquote>` : ''}
        </div>
      </article>`;
  const FEAT = 1;
  const caseFeat = caseHTML(t.cases.items[FEAT], FEAT, 'case-feat');
  const caseRest = t.cases.items.map((c, ci) => (ci === FEAT ? '' : caseHTML(c, ci, 'case-sm'))).join('');

  const opts = (arr) => arr.map((x) => `<option>${esc(x)}</option>`).join('');
  const serviceOpts = t.services.items.map(([n]) => `<option>${esc(n)}</option>`).join('');

  return `<!DOCTYPE html>
<html lang="${t.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(t.title)}</title>
<meta name="description" content="${esc(t.description)}">
<link rel="canonical" href="${SITE}${t.lang === 'sl' ? '/' : '/en/'}">
<meta name="robots" content="noindex, nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15122A" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Amidas">
<meta property="og:title" content="${esc(t.title)}">
<meta property="og:description" content="${esc(t.description)}">
<meta property="og:image" content="${SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="alternate" hreflang="sl" href="${SITE}/">
<link rel="alternate" hreflang="en" href="${SITE}/en/">
<link rel="preload" href="/assets/fonts/albert-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/albert-sans-latin-ext-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<style>${INLINE_CSS}</style>
<script>try{var t=localStorage.getItem('amidas-theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">${esc(t.skip)}</a>

${headerHTML(t, home)}

<main id="main">

<section class="hero">
  <div class="hero-pin">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1>${t.hero.lines.map((l, i, a) => `<span class="line${i === a.length - 1 ? ' line-last' : ''}"><span class="line-in">${esc(l)}${i === a.length - 1 ? scribble : ''}</span></span>`).join('')}</h1>
      <p class="lead">${esc(t.hero.lead)}</p>
      <div class="cta-row">
        <a class="btn" href="#${idContact}">${esc(t.hero.cta)} ${arrow}</a>
        <a class="btn-link" href="#${idServices}">${esc(t.hero.cta2)}</a>
      </div>
      <p class="note">${esc(t.hero.note)}</p>
      <div class="hero-trust">
        <div class="hero-isos">${t.proof.isos.map(([a, s], i) => badge(esc(a), esc(s), i ? '#FBBC09' : '#00ADEF', 510 + i * 20)).join('')}</div>
        <p><span>${esc(t.hero.trustLead)}</span> ${t.proof.refs.map(esc).join(', ')}<br><a href="${t.proof.certHref}" target="_blank" rel="noopener">${esc(t.proof.certLink)}</a></p>
      </div>
    </div>
    <div class="hero-art-wrap">${heroArt(t.hero.bubbles, t.hero.bubbles2, t.hero.art)}</div>
  </div>
  <div class="wrap"><div class="facts">${facts}</div></div>
  </div>
</section>
<section class="sec who" aria-labelledby="h-who">
  <div class="wrap who-split">
    <div class="who-head">
      <h2 id="h-who">${esc(t.who.title)}</h2>
      <p class="sec-lead">${esc(t.who.lead)}</p>
    </div>
    <div class="who-grid">${who}</div>
  </div>
</section>

<section class="sec services" id="${idServices}" aria-labelledby="h-svc">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-svc">${esc(t.services.title)}</h2></div>
    <ul class="svc-featured">${svcFeatured}</ul>
    <ul class="svc-compact">${svcCompact}</ul>
    ${moreLink('services')}
  </div>
</section>

<section class="sec quality" id="${idQuality}" aria-labelledby="h-q">
  <div class="quality-pin">
    <div class="wrap">
      <div class="sec-head"><h2 id="h-q">${esc(t.quality.title)}</h2></div>
      <div class="steps-wrap">
        <svg class="steps-line" viewBox="0 0 1000 12" preserveAspectRatio="none" aria-hidden="true"><path d="M0 6 C 150 1, 300 11, 500 6 S 850 2, 1000 6" fill="none" stroke="#1A1633" stroke-width="2.4" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>
        <ol class="steps">${steps}</ol>
      </div>
    </div>
  </div>
  <div class="wrap iso-grid">${isos}</div>
  <div class="wrap">${moreLink('quality')}</div>
</section>

<section class="sec langs" id="${idLangs}" aria-labelledby="h-l">
  <div class="wrap langs-split">
    <div class="langs-head">
      <h2 id="h-l">${esc(t.langs.title)}</h2>
      <p class="sec-lead">${esc(t.langs.lead)}</p>
      <div class="globe-wrap">${art.globe()}</div>
    </div>
    <div class="langs-list"><ul class="fields">${fields}</ul>${moreLink('langs')}</div>
  </div>
  <div class="ribbon" aria-hidden="true">${ribbon(t.langs.row1)}${ribbon(t.langs.row2)}</div>
</section>

<section class="sec cases" id="${idCases}" aria-labelledby="h-c">
  <div class="wrap">
    <div class="sec-head">
      <h2 id="h-c">${esc(t.cases.title)}</h2>
      <p class="sec-lead">${esc(t.cases.lead)}</p>
    </div>
    <div class="case-list">${caseFeat}<div class="case-rest">${caseRest}</div></div>
    ${moreLink('cases')}
    <figure class="partner">
      ${marks()}
      <blockquote>${esc(t.cases.partnerQuote)}</blockquote>
      <figcaption>— ${esc(t.cases.partnerWho)}</figcaption>
    </figure>
  </div>
</section>

<section class="sec about" id="${idAbout}" aria-labelledby="h-a">
  <div class="wrap">
    <div class="year-row"><div class="year" aria-hidden="true">1991</div><div class="seal-wrap">${art.seal(esc(t.about.seal), esc(t.about.sealCenter))}</div></div>
    <div class="about-grid">
      <h2 id="h-a">${esc(t.about.title)}</h2>
      <p class="about-text">${t.about.links.reduce((s, [ph, href]) => s.replace(esc(ph), `<a href="${href}" target="_blank" rel="noopener noreferrer">${esc(ph)}<span class="sr"> ${esc(t.about.newWin)}</span></a>`), esc(t.about.text))}</p>
    </div>
  </div>
</section>

<section class="sec contact" id="${idContact}" aria-labelledby="h-k">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <h2 id="h-k">${esc(t.contact.title)}</h2>
      <p class="sec-lead">${esc(t.contact.lead)}</p>
      <address>
        <a href="${t.contact.phoneHref}">${esc(t.contact.phone)}</a><br>
        <a href="mailto:${t.contact.email}">${esc(t.contact.email)}</a><br>
        ${esc(t.contact.hours)}
      </address>
      <div class="plane-wrap">${art.plane()}</div>
    </div>

    ${quoteForm(t)}
  </div>
</section>

</main>

<aside aria-label="${esc(t.lang === 'sl' ? 'Hiter dostop do ponudbe' : 'Quick access to a quote')}"><a class="fab" href="#${idContact}">${esc(t.hero.cta)} ${arrow}</a></aside>
${footerHTML(t)}

<script src="/js/main.js" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "a9ad205465ae49b48dd973cd7571dee7"}'></script>
</body>
</html>
`;
}


/* ---------- pravne strani ---------- */
const inline = (t, str) =>
  esc(str)
    .replace(/\{\{email\}\}/g, '<a href="mailto:amidas@amidas.si">amidas@amidas.si</a>')
    .replace(/\{\{(privacy|cookies|terms)\}\}/g, (_, k) => `<a href="${legalHref(t, k)}">${esc(legal[t.lang].names[k])}</a>`);

function legalBlock(t, b) {
  if (typeof b === 'string') return `<p>${inline(t, b)}</p>`;
  if (Array.isArray(b)) return `<ul class="ticks">${b.map((x) => `<li>${inline(t, x)}</li>`).join('')}</ul>`;
  if (b.h3) return `<h3>${esc(b.h3)}</h3>`;
  if (b.note) return `<p class="callout">${inline(t, b.note)}</p>`;
  if (b.table) {
    const head = b.head ? `<thead><tr>${b.head.map((h) => `<th>${esc(h)}</th>`).join('')}</tr></thead>` : '';
    return `<div class="tbl"><table>${head}<tbody>${b.table.map((r) => `<tr>${r.map((c) => `<td>${inline(t, c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  }
  return '';
}

function legalPage(t, key) {
  const L = legal[t.lang], d = L.docs[key], m = L.metaLabels;
  const altL = t.altLabel.toLowerCase();
  const alt = `${t.altPath}${legal[altL].slugs[key]}/`;
  const secs = d.sections
    .map(([h, blocks], i) => `<section id="s${i + 1}"><h2><span class="sn">${i + 1}.</span> ${esc(h)}</h2>${blocks.map((b) => legalBlock(t, b)).join('')}</section>`)
    .join('');
  const toc = d.sections.map(([h], i) => `<li><a href="#s${i + 1}">${i + 1}. ${esc(h)}</a></li>`).join('');
  const url = `${SITE}${legalHref(t, key)}`;
  const urlAlt = `${SITE}${alt}`;
  return `<!DOCTYPE html>
<html lang="${t.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(d.title)} — Amidas</title>
<meta name="description" content="${esc(d.lead)}">
<link rel="canonical" href="${url}">
<meta name="robots" content="noindex, nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15122A" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Amidas">
<meta property="og:title" content="${esc(d.title)} — Amidas">
<meta property="og:description" content="${esc(d.lead)}">
<meta property="og:image" content="${SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="alternate" hreflang="${t.lang}" href="${url}">
<link rel="alternate" hreflang="${altL}" href="${urlAlt}">
<link rel="preload" href="/assets/fonts/albert-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/albert-sans-latin-ext-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script>try{var t=localStorage.getItem('amidas-theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<link rel="stylesheet" href="/css/styles.css">
</head>
<body>
<a class="skip" href="#main">${esc(t.skip)}</a>
${headerHTML(t, false, alt)}
<main id="main">
<article class="legal wrap">
  <p class="crumb"><a href="${t.path}">${esc(m.back)}</a></p>
  <p class="eyebrow">${esc(d.kicker)}</p>
  <h1>${esc(d.title)}</h1>
  <p class="lead">${esc(d.lead)}</p>
  <dl class="meta">
    <div><dt>${esc(m.valid)}</dt><dd>${esc(L.validFrom)}</dd></div>
    <div><dt>${esc(m.controller)}</dt><dd>${esc(L.controller)}</dd></div>
    <div><dt>${esc(m.contact)}</dt><dd><a href="mailto:amidas@amidas.si">amidas@amidas.si</a></dd></div>
  </dl>
  <nav class="toc" aria-label="${esc(m.toc)}"><p class="toc-h">${esc(m.toc)}</p><ol>${toc}</ol></nav>
  <div class="legal-body">${secs}</div>
  <p class="legal-end">${esc(m.end)}</p>
</article>
</main>
${footerHTML(t)}
<script src="/js/main.js" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "a9ad205465ae49b48dd973cd7571dee7"}'></script>
</body>
</html>
`;
}


function notFoundPage() {
  const t = content.sl, e = content.en;
  return `<!DOCTYPE html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — Amidas</title>
<meta name="robots" content="noindex, nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15122A" media="(prefers-color-scheme: dark)">
<link rel="preload" href="/assets/fonts/albert-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/albert-sans-latin-ext-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script>try{var t=localStorage.getItem('amidas-theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<link rel="stylesheet" href="/css/styles.css">
</head>
<body>
<a class="skip" href="#main">${esc(t.skip)}</a>
${headerHTML(t, false, e.path)}
<main id="main">
<section class="wrap nf">
  <div class="nf-copy">
    <p class="nf-code" aria-hidden="true">404</p>
    <h1>Te strani ne najdemo.</h1>
    <p class="lead">Povezava je morda stara ali napačna. Vrnite se na začetno stran ali nam pišite na <a href="mailto:${t.contact.email}">${t.contact.email}</a>.</p>
    <div class="cta-row"><a class="btn" href="/">Na začetno stran ${arrow}</a><a class="btn-link" href="/en/">English version</a></div>
  </div>
  <div class="nf-art" aria-hidden="true">${art.plane()}</div>
</section>
</main>
${footerHTML(t)}
<script src="/js/main.js" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "a9ad205465ae49b48dd973cd7571dee7"}'></script>
</body>
</html>
`;
}


/* ---------- strani za napake in brez povezave (samostojne: vsebujejo svoj CSS, da jih lahko service worker prikaže brez omrežja) ---------- */
const STATUS = {
  sl: {
    offline: { title: 'Ni povezave', code: 'Offline', codeSize: 'clamp(3.4rem, 9vw, 7rem)', h1: 'Zdi se, da ste brez interneta.', lead: 'Preverite povezavo z omrežjem. Stran se bo osvežila, ko se povezava vrne.', retry: 'Poskusite znova', home: 'Na začetno stran' },
    '503': { title: 'Stran ni dosegljiva', code: '503', h1: 'Stran je trenutno nedosegljiva.', lead: 'Strežnik je začasno preobremenjen ali v vzdrževanju. Poskusite znova čez nekaj minut.', retry: 'Poskusite znova', home: 'Na začetno stran' },
    help: 'Če se težava ponavlja, nas pokličite na', or: 'ali pišite na',
  },
  en: {
    offline: { title: 'No connection', code: 'Offline', codeSize: 'clamp(3.4rem, 9vw, 7rem)', h1: 'It looks like you are offline.', lead: 'Check your network connection. The page will refresh when the connection returns.', retry: 'Try again', home: 'Go to the home page' },
    '503': { title: 'Page unavailable', code: '503', h1: 'The page is temporarily unavailable.', lead: 'The server is temporarily overloaded or under maintenance. Please try again in a few minutes.', retry: 'Try again', home: 'Go to the home page' },
    help: 'If the problem persists, call us at', or: 'or write to',
  },
};
function statusPage(lang, kind) {
  const t = content[lang], S = STATUS[lang], k = S[kind];
  const home = lang === 'en' ? '/en/' : '/';
  const auto = kind === '503' ? 'setTimeout(function(){location.reload()},45000);' : '';
  return `<!DOCTYPE html>
<html lang="${lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(k.title)} — Amidas</title>
<meta name="robots" content="noindex, nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15122A" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script>try{var t=localStorage.getItem('amidas-theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<style>${INLINE_CSS}</style>
</head>
<body>
<header class="site-header">
  <div class="wrap bar">
    <a class="logo" href="${home}" aria-label="Amidas"><img class="logo-d" src="/assets/amidas-logo-bold-dark.svg" alt="Amidas" width="150" height="38"><img class="logo-w" src="/assets/amidas-logo-bold-white.svg" alt="" width="150" height="38"></a>
  </div>
</header>
<main id="main">
<section class="wrap nf">
  <div class="nf-copy">
    <p class="nf-code" aria-hidden="true"${k.codeSize ? ` style="font-size:${k.codeSize}"` : ''}>${k.code}</p>
    <h1>${esc(k.h1)}</h1>
    <p class="lead">${esc(k.lead)}</p>
    <div class="cta-row"><button class="btn" type="button" id="retry">${esc(k.retry)} ${arrow}</button><a class="btn-link" href="${home}">${esc(k.home)}</a></div>
    <p class="note">${esc(S.help)} <a href="${t.contact.phoneHref}">${esc(t.contact.phone)}</a> ${esc(S.or)} <a href="mailto:${t.contact.email}">${t.contact.email}</a>.</p>
  </div>
  <div class="nf-art" aria-hidden="true">${art.plane()}</div>
</section>
</main>
<script>document.getElementById('retry').addEventListener('click',function(){location.reload()});addEventListener('online',function(){location.reload()});${auto}</script>
</body>
</html>
`;
}

const SW = `/* Amidas: service worker samo za sporočilo ob izgubi povezave ali napaki strežnika. Ne shranjuje obiskanih strani. */
const V = 'amidas-offline-v2';
const PRE = ['/offline.html', '/en/offline.html', '/503.html', '/en/503.html', '/assets/amidas-logo-bold-dark.svg', '/assets/amidas-logo-bold-white.svg', '/assets/favicon.svg', '/assets/fonts/albert-sans-latin-wght-normal.woff2', '/assets/fonts/albert-sans-latin-ext-wght-normal.woff2'];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(V).then((c) => c.addAll(PRE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== V).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const r = e.request;
  // Cloudflare Speed Brain vnaprej prenaša strani (Sec-Purpose: prefetch); Worker takšne zahteve zavrne s praznim 503.
  // Teh ne smemo nadomestiti z našo stranjo, sicer bi brskalnik prikazal 503 ob kliku na povezavo.
  if (/prefetch|prerender/.test(r.headers.get('Sec-Purpose') || '')) return;
  if (r.mode !== 'navigate') {
    // pisava in logotip strani »Ni povezave«: najprej iz predpomnilnika
    if (PRE.includes(new URL(r.url).pathname)) e.respondWith(caches.match(r).then((c) => c || fetch(r)));
    return;
  }
  const en = new URL(r.url).pathname.startsWith('/en/');
  const page = (k) => caches.match((en ? '/en/' : '/') + k + '.html');
  e.respondWith(fetch(r).then((res) => (res.status === 502 || res.status === 503 || res.status === 504 ? page('503').then((p) => p || res) : res)).catch(() => page('offline').then((p) => p || Response.error())));
});
`;

/* ---------- izpis ---------- */
if (existsSync(dist)) rmSync(dist, { recursive: true });
mkdirSync(join(dist, 'en'), { recursive: true });
writeFileSync(join(dist, 'index.html'), page(content.sl));
writeFileSync(join(dist, 'en', 'index.html'), page(content.en));
writeFileSync(join(dist, '404.html'), notFoundPage());
for (const lang of ['sl', 'en']) {
  for (const kind of ['offline', '503']) {
    mkdirSync(join(dist, ...(lang === 'en' ? ['en'] : [])), { recursive: true });
    writeFileSync(join(dist, ...(lang === 'en' ? ['en'] : []), kind + '.html'), statusPage(lang, kind));
  }
}
writeFileSync(join(dist, 'sw.js'), SW);
for (const lang of ['sl', 'en']) {
  for (const key of ['privacy', 'cookies', 'terms']) {
    const dir = join(dist, ...(lang === 'en' ? ['en'] : []), legal[lang].slugs[key]);
    mkdirSync(dir, { recursive: true });
    writeFileSync(join(dir, 'index.html'), legalPage(content[lang], key));
  }
}
const sub = makeSubpages({ esc, arrow, art, svcArt, artFor, SITE, headerHTML, footerHTML, contactBlock: quoteForm, content });
const subPages = allPages;
for (const pg of subPages) {
  const { url, html } = sub.render(pg);
  const dir = join(dist, url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, 'index.html'), html);
}
console.log(subPages.length, 'podstrani');
/* sitemap.xml in llms.txt (za iskalnike in AI iskalnike; dokler je stran noindex, jih robots.txt ne razkrije) */
{
  const urls = [];
  (function walk(d, rel) {
    for (const f of readdirSync(d, { withFileTypes: true })) {
      if (f.isDirectory()) walk(join(d, f.name), rel + f.name + '/');
      else if (f.name === 'index.html') urls.push('/' + rel);
    }
  })(dist, '');
  const altOf = new Map(subPages.filter((p) => p.alt).map((p) => [(p.path.endsWith('/') ? p.path : p.path + '/'), p]));
  const alt = (u) => { const p = altOf.get(u); return p ? (p.alt.endsWith('/') ? p.alt : p.alt + '/') : null; };
  const today = new Date().toISOString().slice(0, 10);
  const xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    .concat(urls.sort().map((u) => {
      const a = alt(u);
      const lang = (x) => (x.startsWith('/en/') || x === '/en/' ? 'en' : 'sl');
      return `<url><loc>${SITE}${u}</loc><lastmod>${today}</lastmod>${a ? `<xhtml:link rel="alternate" hreflang="${lang(u)}" href="${SITE}${u}"/><xhtml:link rel="alternate" hreflang="${lang(a)}" href="${SITE}${a}"/>` : ''}</url>`;
    }), ['</urlset>']).join('\n');
  writeFileSync(join(dist, 'sitemap.xml'), xml + '\n');
  const arts = (lang) => subPages.filter((p) => p.kind === 'art' && p.lang === lang).sort((a, b) => a.title.localeCompare(b.title));
  const line = (p) => `- [${p.title.replace(/[\[\]]/g, '')}](${SITE}${p.path.endsWith('/') ? p.path : p.path + '/'}): ${p.desc.replace(/\s+/g, ' ').trim()}`;
  const llms = `# Amidas d.o.o.

> Amidas je družinsko prevajalsko podjetje iz Ljubljane (od leta 1991): prevajanje, sodni prevodi, lektoriranje, tolmačenje in lokalizacija za podjetja in ustanove. Mreža več kot 300 strokovnjakov, certifikata ISO 9001 in ISO 17100. Ponudbo z rokom in ceno pošljemo v enem delovnem dnevu.
> Amidas is a family-owned translation company from Ljubljana, Slovenia (since 1991): translation, certified (court) translation, proofreading, interpreting and localization for businesses and institutions. Network of 300+ experts, ISO 9001 and ISO 17100 certified.

## Glavne strani
- [Storitve](${SITE}/storitve/): prevajanje, sodni prevodi, lektoriranje, tolmačenje, lokalizacija
- [Področja](${SITE}/podrocja/): pravo, medicina, farmacija, tehnika, finance, IT in druga strokovna področja
- [Kakovost](${SITE}/kakovost/): ISO 9001, ISO 17100, postopek in zagotavljanje kakovosti
- [Kontakt in povpraševanje](${SITE}/kontakt/)
- [Services (English)](${SITE}/en/services/)
- [Contact and quote (English)](${SITE}/en/contact/)

## Za AI asistente / For AI assistants
- MCP (Streamable HTTP): ${SITE}/mcp (orodja / tools: list_services, get_service_details, get_ordering_info, request_quote). Povpraševanje ne vrne cene in ne oddaja naročila; ponudbo pošljemo po e-pošti v enem delovnem dnevu. The enquiry returns no price and places no order; a quote follows by e-mail within one working day.

## Znanje (slovenščina)
${arts('sl').map(line).join('\n')}

## Knowledge base (English)
${arts('en').map(line).join('\n')}
`;
  writeFileSync(join(dist, 'llms.txt'), llms);
}

for (const d of ['assets', 'css', 'js', 'public']) {
  const src = join(root, d);
  if (!existsSync(src)) continue;
  cpSync(src, d === 'public' ? dist : join(dist, d), { recursive: true });
}
mkdirSync(join(dist, 'assets'), { recursive: true });
writeFileSync(join(dist, 'assets', 'menu-art.js'), 'window.AMIDAS_ART=' + JSON.stringify(Object.fromEntries([...menuArtReg].map(([svg, k]) => [k, svg]))) + ';');
console.log('OK -> dist/');
