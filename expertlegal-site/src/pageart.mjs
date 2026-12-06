// Izbira ročno risane ilustracije za podstran ali element menija
import { SERVICE_SLUGS } from './subpages.mjs';

export function makePageArt({ art, svcArt, pages, content }) {
  // kategorija članka po povezavi (iz zbirne strani Znanje)
  const catOf = {};
  for (const p of pages) {
    for (const s of p.sections) for (const b of s.blocks) {
      if (b.t !== 'linkcards') continue;
      for (const c of b.items) { const k = c.art || c.meta || c.pfc; if (k && !catOf[c.href]) catOf[c.href] = k; }
    }
  }
  const catArt = (cat) => {
    const c = (cat || '').toLowerCase();
    if (/prav|law|uradn|official/.test(c)) return art.stamp();
    if (/medic|pharm|farm/.test(c)) return art.magnifier();
    if (/finan|bank|bančn/.test(c)) return art.contract();
    if (/\bit\b|software|programsk|lokaliz/.test(c)) return svcArt[6]();
    if (/market|turiz|tourism|kultur/.test(c)) return art.megaphone();
    if (/tehnik|engineer|manufact|proizvod/.test(c)) return svcArt[1]();
    if (/znanost|science|izobra|educat/.test(c)) return art.pen();
    if (/eu\b|javna|public|uprava|administr/.test(c)) return art.globe();
    return svcArt[10]();
  };
  const hubArt = (lang, seg) => {
    const t = content[lang];
    const m = {
      storitve: () => svcArt[0](), services: () => svcArt[0](),
      podrocja: () => art.globe(), industries: () => art.globe(),
      zgodbe: () => art.museum(), 'case-studies': () => art.museum(),
      znanje: () => svcArt[9](), knowledge: () => svcArt[9](),
      'o-nas': () => art.seal(t.about.seal, t.about.sealCenter), about: () => art.seal(t.about.seal, t.about.sealCenter),
      kakovost: () => art.stamp(), quality: () => art.stamp(),
      jeziki: () => art.globe(), languages: () => art.globe(),
      kontakt: () => art.plane(), contact: () => art.plane(),
      'nabava-in-razpisi': () => svcArt[11](),
      'politika-uporabe-ai': () => svcArt[1](),
    };
    return m[seg] ? m[seg]() : '';
  };
  const FIELD = { pravo: 'stamp', law: 'stamp', 'finance-in-bancnistvo': 'contract', 'finance-banking': 'contract', 'marketing-in-turizem': 'megaphone', 'marketing-tourism-culture': 'megaphone', 'znanost-in-izobrazevanje': 'pen', 'science-education': 'pen', 'medicina-farmacija': 'magnifier', 'medicine-pharma': 'magnifier', 'eu-in-javna-uprava': 'globe', 'eu-public-administration': 'globe' };

  /** @param {{lang:string,path:string,kind?:string}} pg */
  return function artFor(pg) {
    const segs = pg.path.split('/').filter(Boolean);
    const rest = pg.lang === 'en' ? segs.slice(1) : segs;
    const slug = rest[rest.length - 1];
    const hub = rest[0];
    if (rest.length === 1) return hubArt(pg.lang, hub);
    if (['storitve', 'services'].includes(hub)) {
      const i = SERVICE_SLUGS[pg.lang].indexOf(slug);
      return i >= 0 ? svcArt[i]() : svcArt[0]();
    }
    if (['podrocja', 'industries'].includes(hub)) {
      if (/^(it-in|it-software)/.test(slug)) return svcArt[6]();
      if (/^(tehnika|engineering)/.test(slug)) return svcArt[1]();
      return FIELD[slug] ? art[FIELD[slug]]() : art.globe();
    }
    if (['zgodbe', 'case-studies'].includes(hub)) {
      if (/festival|glasb/.test(slug)) return art.music();
      if (/muzej/.test(slug)) return art.museum();
      if (/postojn|cave/.test(slug)) return art.cave();
      return art.contract();
    }
    if (['znanje', 'knowledge'].includes(hub)) return catArt(catOf[pg.path.endsWith('/') ? pg.path : pg.path + '/']);
    return '';
  };
}
