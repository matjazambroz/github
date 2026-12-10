// Izris podstrani iz data/pages.json (prenesena vsebina, pretvorjena v blokovni model: tools/extract.py)
import { readFileSync } from 'node:fs';

const STR = {
  sl: {
    home: 'Domov',
    crumbs: 'Drobtinice',
    catNav: 'Brskajte po kategorijah',
    filterPh: 'Poiščite članek …',
    filterAria: 'Filtriraj članke',
    all: 'Vsi',
    shown: (n, m) => `Prikazanih ${n} od ${m}`,
    none: 'Ni zadetkov. Poskusite z drugo besedo.',
    ctaH: 'Potrebujete ponudbo?',
    ctaP: 'Pošljite dokument ali opis projekta. Ceno in rok prejmete v enem delovnem dnevu.',
    ctaBtn: 'Pošljite povpraševanje',
    contact: '/kontakt/',
    pager: 'Prejšnji in naslednji članek',
    quote: 'Navedek stranke',
    tableHint: 'Tabelo lahko podrsate vodoravno',
    min: (n) => `${n} min branja`,
    toc: 'V članku',
    featRead: 'Preberite članek',
  },
  en: {
    home: 'Home',
    crumbs: 'Breadcrumb',
    catNav: 'Browse by category',
    filterPh: 'Search articles …',
    filterAria: 'Filter articles',
    all: 'All',
    shown: (n, m) => `Showing ${n} of ${m}`,
    none: 'No results. Try another word.',
    ctaH: 'Need a quote?',
    ctaP: 'Send a document or a project description. You get the price and deadline within one working day.',
    ctaBtn: 'Send an enquiry',
    contact: '/en/contact/',
    pager: 'Previous and next article',
    quote: 'Client quote',
    tableHint: 'Scroll the table sideways',
    min: (n) => `${n} min read`,
    toc: 'In this article',
    featRead: 'Read the article',
  },
};

// pet slovenskih/angleških storitev, ki imajo ročno ilustracijo na domači strani (po vrstnem redu na domači strani)
// naslov podstrani: besede so ovite v maske že v HTML, da se uvodna animacija (CSS) zažene ob prvem izrisu in ne čaka na JS
const esc = (x) => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const wordCount0 = (h) => (/[<&]/.test(h) ? 4 : h.trim().split(/\s+/).length);
function h1Words(h) {
  if (/[<&]/.test(h)) return `<h1 class="h1-plain">${h}</h1>`;
  const w = h.trim().split(/\s+/);
  return `<h1 aria-label="${esc(h.trim())}">${w.map((x, i) => `<span class="w-mask" aria-hidden="true"><span class="w-in" style="--i:${i}">${esc(x)}</span></span>`).join(' ')}</h1>`;
}

export const SERVICE_SLUGS = {
  sl: ['prevajanje', 'strojno-prevajanje', 'lektoriranje', 'sodni-prevodi', 'tolmacenje', 'transkripcija', 'lokalizacija', 'kreativni-prevod', 'seo-optimizacija-vsebin', 'upravljanje-terminologije', 'svetovanje', 'prevajanje-razpisne-dokumentacije'],
  en: ['translation', 'machine-translation', 'proofreading', 'certified-translation', 'interpreting', 'transcription', 'localization', 'creative-translation', 'seo-content-optimization', 'terminology-management', 'language-consulting', 'tender-documentation-translation'],
};

export function loadPages() {
  const all = JSON.parse(readFileSync(new URL('../data/pages.json', import.meta.url), 'utf8'));
  // zakonska besedila ostanejo v src/legal.mjs (ista vsebina, z vgrajenimi povezavami)
  const skip = new Set(['/piskotki', '/splosni-pogoji', '/varstvo-podatkov']);
  return all.filter((p) => !skip.has(p.path));
}

export const urlOf = (pg) => (pg.path.endsWith('/') ? pg.path : pg.path + '/');
export const hubOf = (pg) => {
  const p = pg.path.split('/').filter(Boolean);
  return pg.lang === 'en' ? p[1] : p[0];
};

export function makeSubpages({ esc, arrow, art, svcArt, artFor, SITE, headerHTML, footerHTML, contactBlock, content }) {
  const pad = (n) => String(n).padStart(2, '0');

  /* ---- čas branja, kazalo, izpostavljen članek ---- */
  const allPages = loadPages();
  const pageByPath = new Map(allPages.map((p) => [p.path.replace(/\/$/, ''), p]));
  const SKIP_KEYS = new Set(['href', 'more', 'meta', 'dir', 'lbl', 't', 'art', 'n', 'mo', 'id']);
  const wordCount = (o) => {
    if (typeof o === 'string') return o.replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
    if (Array.isArray(o)) return o.reduce((a, x) => a + wordCount(x), 0);
    if (o && typeof o === 'object') {
      if (o.t === 'pager' || o.t === 'linkcards' || o.href) return 0;
      return Object.entries(o).reduce((a, [k, v]) => a + (SKIP_KEYS.has(k) ? 0 : wordCount(v)), 0);
    }
    return 0;
  };
  const readMin = (pg) => Math.max(1, Math.round((wordCount(pg.sections) + wordCount(pg.lead)) / 200));
  const readOf = (href) => {
    const p = pageByPath.get(String(href || '').replace(/\/$/, ''));
    return p && p.kind === 'art' ? readMin(p) : 0;
  };
  const stripTags = (x) => String(x || '').replace(/<[^>]+>/g, '').trim();
  // naslovom v članku dodamo sidra in sestavimo kazalo (samo dolgi članki)
  function prepToc(pg, s) {
    if (pg.kind !== 'art') return '';
    const items = [];
    for (const sec of pg.sections) {
      sec.blocks.forEach((b, i) => {
        const next = sec.blocks[i + 1];
        if (b.t === 'h2' && i > 0 && !(next && next.t === 'linkcards')) {
          b.id = `k${items.length + 1}`; items.push({ id: b.id, x: stripTags(b.x) });
        }
        if (b.t === 'cards' && !b.mv) b.items.forEach((c) => { if (c.h && !c.href) { c.id = `k${items.length + 1}`; items.push({ id: c.id, x: stripTags(c.h) }); } });
      });
    }
    if (items.length < 5) return '';
    return `<details class="toc" open><summary>${esc(s.toc)}</summary><nav aria-label="${esc(s.toc)}"><ol>${items.map((x) => `<li><a href="#${x.id}">${esc(x.x)}</a></li>`).join('')}</ol></nav></details>`;
  }
  // izpostavljen članek: prvi izmed izpostavljenih na zbirni strani Znanje, ki ima dovolj vsebine
  const featuredSl = () => {
    const hub = pageByPath.get('/znanje');
    const items = hub ? hub.sections.flatMap((sec) => sec.blocks).filter((b) => b.t === 'linkcards' && b.items.length <= 8).flatMap((b) => b.items) : [];
    return items.map((i) => pageByPath.get(i.href.replace(/\/$/, ''))).find((p) => p && readMin(p) >= 3);
  };
  function featuredHTML(pg, s) {
    const f = featuredSl();
    return featCard(pg.lang === 'en' && f ? pageByPath.get(String(f.alt).replace(/\/$/, '')) : f, s, 2);
  }
  function featCard(f, s, hl = 3) {
    if (!f) return '';
    const a = artFor(f);
    const lead = stripTags(f.lead);
    return `<article class="feat"><div class="feat-art" aria-hidden="true">${a || ''}</div><div class="feat-b"><h${hl}><a href="${urlOf(f)}">${esc(f.title)}</a></h${hl}><p>${esc(lead)}</p><p class="feat-m">${esc(s.min(readMin(f)))}</p><a class="btn-link" href="${urlOf(f)}">${esc(s.featRead)} ${arrow}</a></div></article>`;
  }

  const rowArrow = `<svg class="ra" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

  /* ---- bloki ---- */
  function cardsHTML(b) {
    if (b.mv) {
      return `<div class="mv">${b.items.map((c, i) => `<article class="mv-c${i === 0 ? ' mv-1' : ''}"><h2>${c.h}</h2>${c.p ? `<p>${c.p}</p>` : ''}</article>`).join('')}</div>`;
    }
    const logos = b.items.some((c) => c.img);
    const li = b.items
      .map((c, i) => {
        const num = c.n || pad(i + 1);
        const logo = c.img ? `<div class="logo-tile"><img src="${esc(c.img.src)}" alt="${esc(c.img.alt)}" loading="lazy"></div>` : '';
        const langs = c.langs
          ? `<ul class="lang-list">${c.langs.map((l) => `<li><strong>${esc(l.x)}</strong><span>${esc(l.note)}</span></li>`).join('')}</ul>`
          : '';
        const ps = (c.p ? [c.p] : []).concat(c.ps || []).map((p) => `<p>${p}</p>`).join('');
        const ul = c.ul ? `<ul class="plain">${c.ul.map((x) => `<li>${x}</li>`).join('')}</ul>` : '';
        const who = c.who ? `<p class="by">${c.who}</p>` : '';
        const head = c.h ? `<h3${c.id ? ` id="${c.id}"` : ''}>${c.h.replace(/^\s*0\d\s+/, '')}</h3>` : '';
        return `<li>${logos ? '' : `<span class="rn" aria-hidden="true">${num}</span>`}<div class="rb">${logo}${head}${ps}${langs}${ul}${who}</div></li>`;
      })
      .join('');
    return `<ol class="rows${logos ? ' rows-logos' : ''}">${li}</ol>`;
  }

  function linkRows(b, opts = {}) {
    const li = b.items
      .map((c, i) => {
        const cat = c.art || c.pfc || c.meta || '';
        const rm = readOf(c.href);
        const time = rm ? (opts.lang === 'en' ? `${rm} min read` : `${rm} min branja`) : (c.arm || '');
        const ul = c.ul ? `<span class="ld-ul">${c.ul.map((x) => `<span>${x}</span>`).join('')}</span>` : '';
        const attrs = opts.filter ? ` data-cat="${esc(c.art || '')}" data-q="${esc(((c.h || '') + ' ' + (c.p || '')).replace(/<[^>]+>/g, '').toLowerCase())}"` : '';
        const lead = opts.art && c.href ? artFor({ lang: opts.lang, path: c.href }) : '';
        return `<li${attrs}><a href="${c.href}">${lead ? `<span class="la" aria-hidden="true">${lead}</span>` : `<span class="ln" aria-hidden="true">${esc(c.n || pad(i + 1))}</span>`}<span class="lt"><b>${c.h || ''}</b>${c.p ? `<span class="ld">${c.p}</span>` : ''}${ul}</span><span class="lm">${cat ? `<span>${esc(cat)}</span>` : ''}${time ? `<span>${esc(time)}</span>` : ''}</span>${rowArrow}</a></li>`;
      })
      .join('');
    return `<ul class="lrows${opts.art ? ' lrows-art' : ''}"${opts.filter ? ' id="artlist"' : ''}>${li}</ul>`;
  }

  // kategorije člankov (znanje): povezave na zbirno stran s prednastavljenim filtrom
  const KH = { sl: '/znanje', en: '/en/knowledge' };
  const catInfo = {};
  for (const l of ['sl', 'en']) {
    const hub = loadPages().find((p) => p.path === KH[l]);
    const items = hub ? hub.sections.flatMap((x) => x.blocks).filter((b) => b.t === 'linkcards' && b.items.length > 20).flatMap((b) => b.items) : [];
    catInfo[l] = { cats: [...new Set(items.map((c) => c.art).filter(Boolean))], of: Object.fromEntries(items.map((c) => [c.href.replace(/\/$/, ''), c.art])) };
  }
  function catNav(pg, s) {
    if (pg.kind !== 'art') return '';
    const ci = catInfo[pg.lang]; if (!ci || !ci.cats.length || !pg.path.startsWith(KH[pg.lang] + '/')) return '';
    const cur = ci.of[pg.path];
    const links = ci.cats.map((c) => `<a href="${KH[pg.lang]}/?k=${encodeURIComponent(c)}"${c === cur ? ' aria-current="true"' : ''}>${esc(c)}</a>`).join('');
    return `<section class="ps"><div class="wrap"><nav class="catnav" aria-label="${esc(s.catNav)}"><h2 class="in">${esc(s.catNav)}</h2><div class="fchips">${links}</div></nav></div></section>`;
  }

  function filterUI(s, items) {
    const cats = [...new Set(items.map((c) => c.art).filter(Boolean))];
    const counts = Object.fromEntries(cats.map((c) => [c, items.filter((i) => i.art === c).length]));
    const chips = [`<button type="button" aria-pressed="true" data-f="">${esc(s.all)} <small>${items.length}</small></button>`]
      .concat(cats.map((c) => `<button type="button" aria-pressed="false" data-f="${esc(c)}">${esc(c)} <small>${counts[c]}</small></button>`))
      .join('');
    return `<div class="flt" id="artfilter" role="group" aria-label="${esc(s.filterAria)}" data-shown="${esc(s.shown('{n}', '{m}'))}" data-none="${esc(s.none)}">
      <input type="search" id="artq" placeholder="${esc(s.filterPh)}" aria-label="${esc(s.filterPh.replace(' …', ''))}" autocomplete="off">
      <div class="fchips">${chips}</div>
      <p class="fcnt" id="artcnt" role="status" aria-live="polite">${esc(s.shown(items.length, items.length))}</p>
    </div>`;
  }

  function table(b, s) {
    const head = b.head.length ? `<thead><tr>${b.head.map((h) => `<th scope="col">${h}</th>`).join('')}</tr></thead>` : '';
    const body = b.rows.map((r) => `<tr>${r.map((c, i) => (i === 0 ? `<th scope="row">${c}</th>` : `<td>${c}</td>`)).join('')}</tr>`).join('');
    return `<div class="tbl" role="region" tabindex="0" aria-label="${esc(b.cap || s.tableHint)}"><table>${b.cap ? `<caption>${esc(b.cap)}</caption>` : ''}${head}<tbody>${body}</tbody></table></div>`;
  }

  function block(b, s, ctx) {
    switch (b.t) {
      case 'h2': return `<h2 class="in"${b.id ? ` id="${b.id}"` : ''}>${b.x}</h2>`;
      case 'h3': return `<h3 class="sub3">${b.x}</h3>`;
      case 'p': return `<p>${b.x}</p>`;
      case 'tag': return `<p class="tagline">${b.x}</p>`;
      case 'ul': return `<ul class="${b.checks ? 'checks' : 'plain'}">${b.items.map((x) => `<li>${x}</li>`).join('')}</ul>`;
      case 'quote': return `<blockquote class="bq">${b.x}</blockquote>`;
      case 'cards': return cardsHTML(b);
      case 'linkcards': return ctx.filter && b.items.length > 20 ? (ctx.feat || '') + filterUI(s, b.items) + linkRows(b, { filter: true, lang: ctx.lang }) + `<p class="none" hidden>${esc(s.none)}</p>` : ctx.knowHub && b.items.length <= 8 ? (() => { const f = featuredSl(); const rest = b.items.filter((i) => !f || i.href.replace(/\/$/, '') !== f.path); return featCard(f, s) + linkRows({ ...b, items: rest }, { art: true, lang: ctx.lang }); })() : linkRows(b, { art: ctx.hubArt, lang: ctx.lang });
      case 'faq':
        return `<div class="faq">${b.items.map((f) => `<details><summary>${f.q}</summary><div>${f.a.map((p) => `<p>${p}</p>`).join('')}${f.ul.length ? `<ul class="plain">${f.ul.map((x) => `<li>${x}</li>`).join('')}</ul>` : ''}</div></details>`).join('')}</div>`;
      case 'tldr': return `<aside class="tldr" aria-label="${esc(b.h)}"><h2>${esc(b.h)}</h2><ul class="plain">${b.items.map((x) => `<li>${x}</li>`).join('')}</ul></aside>`;
      case 'table': return table(b, s);
      case 'stats': return `<dl class="stats">${b.items.map((x) => `<div><dt>${esc(x.l)}</dt><dd>${esc(x.v)}</dd></div>`).join('')}</dl>`;
      case 'steps': return `<ol class="rows steps-s">${b.items.map((c, i) => `<li><span class="rn" aria-hidden="true">${pad(i + 1)}</span><div class="rb"><h3>${c.h}</h3><p>${c.p || ''}</p></div></li>`).join('')}</ol>`;
      case 'timeline':
        return `<ol class="tl">${b.items.map((c) => `<li><span class="yr">${esc(c.yr || '')}</span><div class="rb"><h3>${c.h}</h3><p>${c.p || ''}</p>${c.tlb ? `<p class="tlb">${esc(c.tlb)}</p>` : ''}</div></li>`).join('')}</ol>`;
      case 'pager':
        return `<nav class="pager" aria-label="${esc(s.pager)}">${b.items.map((p) => `<a class="pg-${p.dir}" href="${p.href}"><small>${esc(p.lbl)}</small><span>${p.x}</span></a>`).join('')}</nav>`;
      case 'btn': return `<p class="act"><a class="${b.ghost ? 'btn-link' : 'btn'}" href="${b.href}">${esc(b.x)}${b.ghost ? '' : ' ' + arrow}</a></p>`;
      case 'link': return `<p class="act"><a class="btn-link" href="${b.href}"${b.href.startsWith('http') ? ' target="_blank" rel="noopener noreferrer"' : ''}>${esc(b.x)} ${arrow}</a></p>`;
      case 'img':
        if (/iso-(light|dark)/.test(b.src)) return `<div class="iso-badge"><img class="iso-l" src="/logos/iso-light.svg" alt="${esc(b.alt)}" width="220" height="220" loading="lazy"><img class="iso-d" src="/logos/iso-dark.svg" alt="" width="220" height="220" loading="lazy"></div>`;
        return `<div class="logo-tile"><img src="${esc(b.src)}" alt="${esc(b.alt)}" loading="lazy"></div>`;
      default: return '';
    }
  }

  function section(sec, s, ctx) {
    let bs = sec.blocks;
    // dva zaporedna enaka ISO logotipa (svetel/temen) združimo v eno značko
    bs = bs.filter((b, i) => !(b.t === 'img' && /iso-dark/.test(b.src) && bs[i - 1] && bs[i - 1].t === 'img'));
    let title = '';
    if (bs[0] && bs[0].t === 'h2' && bs.length > 1) {
      title = `<h2>${bs[0].x}</h2>`;
      bs = bs.slice(1);
    }
    if (ctx.kind === 'sto' && bs.length === 2 && bs[0].t === 'p' && bs[1].t === 'tag') {
      return `<section class="ps ps-q"><div class="wrap"><figure class="bq-fig"><blockquote class="bq">${bs[0].x}</blockquote><figcaption>${bs[1].x}</figcaption></figure></div></section>`;
    }
    const body = bs.map((b) => block(b, s, ctx)).join('\n');
    const toc = ctx.toc && !ctx.tocDone ? ctx.toc : '';
    if (toc) ctx.tocDone = true;
    return `<section class="ps"${sec.id ? ` id="${esc(sec.id)}"` : ''}><div class="wrap ps-grid"><div class="ps-t">${title}${toc}</div><div class="ps-b">${body}</div></div></section>`;
  }

  /* ---- glava strani ---- */
  const PAGE_ART = (pg) => artFor(pg);

  function head(pg, s) {
    const crumbs = [{ x: s.home, href: pg.lang === 'en' ? '/en/' : '/' }]
      .concat(pg.crumbs.filter((c) => c.href !== '/' && c.href !== '/en/' && c.x !== s.home))
      .map((c) => `<li><a href="${c.href}">${esc(c.x)}</a></li>`)
      .join('');
    const chips = pg.kind === 'art' ? [s.min(readMin(pg))].concat(pg.chips) : pg.chips;
    const facts = chips.length ? `<ul class="ph-facts">${chips.map((c) => `<li>${esc(c)}</li>`).join('')}</ul>` : '';
    const stats = pg.stats.length ? `<dl class="stats ph-stats">${pg.stats.map((x) => `<div><dt>${esc(x.l)}</dt><dd>${esc(x.v)}</dd></div>`).join('')}</dl>` : '';
    const btns = pg.headBtns.length
      ? `<div class="cta-row">${pg.headBtns.map((b, i) => `<a class="${i === 0 ? 'btn' : 'btn-link'}" href="${b.href}">${esc(b.x.replace(/\s*→$/, ''))}${i === 0 ? ' ' + arrow : ''}</a>`).join('')}</div>`
      : '';
    const a = PAGE_ART(pg);
    return `<header class="ph"><div class="wrap">
  <nav class="crumbs" aria-label="${esc(s.crumbs)}"><ol>${crumbs}</ol></nav>
  <div class="ph-grid${a ? ' has-art' : ''}">
    <div class="ph-copy" style="--wn:${wordCount0(pg.h1)}">${h1Words(pg.h1)}${pg.lead ? `<p class="ph-lead">${pg.lead}</p>` : ''}${facts}${btns}</div>
    ${a ? `<div class="ph-art spot-wrap" aria-hidden="true">${a}</div>` : ''}
  </div>
  ${stats}
</div></header>`;
  }

  function relatedHTML(r) {
    return `<section class="ps ps-rel"><div class="wrap ps-grid"><div class="ps-t"><h2>${r.h}</h2></div><div class="ps-b"><ul class="lrows lrows-s">${r.items.map((c) => `<li><a href="${c.href}"><span class="lt"><b>${esc(c.h)}</b>${c.p ? `<span class="ld">${esc(c.p)}</span>` : ''}</span>${rowArrow}</a></li>`).join('')}</ul></div></div></section>`;
  }

  function ctaHTML(pg, s) {
    const c = pg.cta || {};
    const h = c.h || s.ctaH, p = c.p || s.ctaP, btn = c.btn || s.ctaBtn, href = c.href && !c.href.startsWith('#') ? c.href : s.contact;
    return `<section class="ps-cta" id="povprasevanje"><div class="wrap"><div class="cta-band"><div><h2>${h}</h2><p>${p}</p></div><a class="btn" href="${href}">${esc(btn)} ${arrow}</a></div></div></section>`;
  }

  /* ---- cela stran ---- */
  // opis za iskalnike: 70–160 znakov; prekratek opis dopolnimo z uvodom, predolgega skrajšamo na konec stavka/besede
  function fitDesc(desc, lead) {
    const stem = (desc || '').replace(/[….\s]+$/, '');
    // opis, ki je le začetek uvoda, nadomestimo z uvodom (ima več vsebine)
    const teaser = desc && desc.length < 100 && lead && lead.length > desc.length + 20 && lead.startsWith(stem);
    let d = (desc && desc.length >= 70 && !teaser) ? desc : (lead || desc || '');
    if (d.length <= 160) return d;
    const cut = d.slice(0, 160);
    const stop = Math.max(cut.lastIndexOf('. '), cut.lastIndexOf('? '));
    if (stop >= 70) return cut.slice(0, stop + 1);
    return cut.slice(0, cut.lastIndexOf(' ')).replace(/[,;:\s]+$/, '') + '…';
  }


  /* ---- strukturirani podatki (iskalniki in AI iskalniki): Article, BreadcrumbList, FAQPage ---- */
  const BUILD_DATE = new Date().toISOString().slice(0, 10);
  const plain = (x) => String(x || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
  function jsonLd(pg, s, url, descr) {
    if (pg.kind !== 'art' && pg.kind !== 'svc' && !pg.sections.some((sec) => sec.blocks.some((b) => b.t === 'faq'))) return '';
    const org = { '@type': 'Organization', name: 'Amidas d.o.o.', url: SITE + '/', logo: SITE + '/assets/og.png' };
    const crumbs = [{ x: s.home, href: pg.lang === 'en' ? '/en/' : '/' }].concat(pg.crumbs.filter((c) => c.href !== '/' && c.href !== '/en/' && c.x !== s.home)).concat([{ x: pg.h1, href: url }]);
    const faq = pg.sections.flatMap((sec) => sec.blocks).filter((b) => b.t === 'faq').flatMap((b) => b.items);
    const main = pg.kind === 'svc'
      ? { '@type': 'Service', name: plain(pg.h1), description: plain(descr), serviceType: plain(pg.h1), inLanguage: pg.lang, url: SITE + url, provider: org, areaServed: [{ '@type': 'Place', name: 'Slovenia' }, { '@type': 'Country', name: 'European Union' }] }
      : pg.kind !== 'art' ? { '@type': 'WebPage', name: plain(pg.h1), description: plain(descr), inLanguage: pg.lang, url: SITE + url, publisher: org }
      : { '@type': 'Article', headline: plain(pg.h1), description: plain(descr), inLanguage: pg.lang, mainEntityOfPage: SITE + url, dateModified: BUILD_DATE, author: org, publisher: org, image: SITE + '/assets/og.png', wordCount: wordCount(pg.sections) + wordCount(pg.lead) };
    const graph = [
      main,
      { '@type': 'BreadcrumbList', itemListElement: crumbs.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: plain(c.x), item: SITE + c.href })) },
    ];
    if (faq.length) graph.push({ '@type': 'FAQPage', mainEntity: faq.map((f) => ({ '@type': 'Question', name: plain(f.q), acceptedAnswer: { '@type': 'Answer', text: plain(f.a.join(' ') + ' ' + (f.ul || []).join('. ')) } })) });
    return `<script type="application/ld+json">${JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }).replace(/</g, '\\u003c')}</script>`;
  }

  function render(pg) {
    const t = content[pg.lang];
    const s = STR[pg.lang];
    const url = urlOf(pg);
    const filterPage = pg.sections.some((sec) => sec.blocks.some((b) => b.t === 'linkcards' && b.items.length > 20));
    const isContact = pg.path === '/kontakt' || pg.path === '/en/contact';
    const title = pg.title.length + 9 > 60 ? pg.title : `${pg.title} — Amidas`;
    const descr = fitDesc(pg.desc, pg.lead.replace(/<[^>]+>/g, ''));
    const altUrl = pg.alt ? (pg.alt.endsWith('/') ? pg.alt : pg.alt + '/') : (pg.lang === 'sl' ? '/en/' : '/');
    const hl = (l, u) => `<link rel="alternate" hreflang="${l}" href="${SITE}${u}">`;
    const alts = pg.alt ? hl(pg.lang, url) + hl(pg.lang === 'sl' ? 'en' : 'sl', altUrl) : '';
    let main;
    if (isContact) {
      const info = pg.sections.flatMap((sec) => sec.blocks).filter((b) => ['h3', 'p'].includes(b.t)).map((b) => (b.t === 'h3' ? `<h2 class="in">${b.x}</h2>` : `<p>${b.x}</p>`)).join('');
      main = `${head(pg, s)}
<section class="ps ps-contact"><div class="wrap contact-grid">
  <div class="contact-info"><address class="cinfo">${info}</address></div>
  ${contactBlock(t)}
</div></section>`;
    } else {
      const sctx = { toc: prepToc(pg, s), feat: filterPage && pg.lang === 'en' ? featuredHTML(pg, s) : '', knowHub: pg.path === '/znanje' };
      const body = pg.sections.map((sec) => section(sec, s, { ...sctx, filter: filterPage, kind: pg.kind, lang: pg.lang, hubArt: ['/storitve', '/podrocja', '/zgodbe', '/en/services', '/en/industries', '/en/case-studies'].includes(pg.path) })).join('\n');
      main = `${head(pg, s)}\n${body}\n${catNav(pg, s)}\n${pg.related ? relatedHTML(pg.related) : ''}\n${ctaHTML(pg, s)}`;
    }
    const html = `<!DOCTYPE html>
<html lang="${pg.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(descr)}">
<meta name="robots" content="noindex, nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15122A" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Amidas">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(descr)}">
<meta property="og:url" content="${SITE}${url}">
<meta property="og:image" content="${SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="${SITE}${url}">
${alts}
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/albert-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/albert-sans-latin-ext-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script>try{var t=localStorage.getItem('amidas-theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>
<link rel="stylesheet" href="/css/styles.css">
${jsonLd(pg, s, url, descr)}
</head>
<body class="subpage k-${pg.kind}">
<a class="skip" href="#main">${esc(t.skip)}</a>
${headerHTML(t, false, altUrl, url)}
${pg.kind === 'art' ? '<div class="read-bar" aria-hidden="true"></div>' : ''}
<main id="main">
${main}
</main>
${footerHTML(t)}
<script src="/js/main.js" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "a9ad205465ae49b48dd973cd7571dee7"}'></script>
</body>
</html>
`;
    return { url, html };
  }

  return { render };
}
