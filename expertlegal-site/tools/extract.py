#!/usr/bin/env python3
"""Pretvori prenesene strani (HTML) v blokovni model data/pages.json.
Uporaba: python3 tools/extract.py <mapa_s_stranmi> <sitemap.xml>"""
import sys, re, json, glob, os
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup, NavigableString

SRC = sys.argv[1]
SITEMAP = sys.argv[2]
OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'pages.json')
BASE = 'https://1234.expertlegal.si'

def clean_path(p):
    p = re.sub(r'\.html$', '', p)
    p = re.sub(r'/index$', '/', p)
    if p == '': p = '/'
    return p

def fix_href(href, page_path):
    if not href: return href
    if href.startswith(('mailto:', 'tel:', 'javascript:')): return href
    if href.startswith('#'): return href
    u = urljoin(BASE + page_path + '.html', href)
    pu = urlparse(u)
    if pu.netloc and pu.netloc != urlparse(BASE).netloc:
        return u
    p = clean_path(pu.path)
    if p != '/' and not p.endswith('/'): p += '/'
    return p + (('#' + pu.fragment) if pu.fragment else '')

ALLOWED = {'a', 'strong', 'b', 'em', 'i', 'br', 'span', 'small', 'sup', 'sub'}

def inline(el, page_path):
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            out.append(str(c).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))
        elif c.name in ('svg', 'script', 'style'):
            continue
        elif c.name in ALLOWED:
            inner = inline(c, page_path)
            if c.name == 'a':
                h = fix_href(c.get('href', ''), page_path)
                ext = h.startswith('http')
                out.append(f'<a href="{h}"' + (' target="_blank" rel="noopener noreferrer"' if ext else '') + f'>{inner}</a>')
            elif c.name == 'br':
                out.append('<br>')
            elif c.name == 'span':
                if 'bad' in c.get('class', []):
                    out.append(f'<span class="bad">{inner}</span>')
                else:
                    out.append(inner)
            else:
                out.append(f'<{c.name}>{inner}</{c.name}>')
        else:
            out.append(inline(c, page_path))
    return re.sub(r'\s+', ' ', ''.join(out)).strip()

def text(el):
    for s in el.find_all(['svg']): s.decompose()
    return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).strip()

def card(el, pp):
    c = {}
    h = el.find(['h3', 'h2', 'h4'])
    if h:
        c['h'] = re.sub(r'</?a[^>]*>', '', inline(h, pp))
    ps = []
    langs = []
    for p in el.find_all('p'):
        cl = p.get('class', [])
        if 'lang-row' in cl:
            st = p.find('strong'); sp = p.find('span')
            langs.append({'x': text(st) if st else '', 'note': text(sp) if sp else ''}); continue
        if 'who' in cl: c['who'] = inline(p, pp); continue
        if 'pfs' in cl and 'sum' not in c:
            c['p'] = inline(p, pp); continue
        ps.append(inline(p, pp))
    if langs: c['langs'] = langs
    if ps: c['ps'] = ps
    if 'p' not in c and ps and 'h' in c:
        c['p'] = ps.pop(0); c['ps'] = ps
        if not ps: del c['ps']
    ul = el.find('ul')
    if ul: c['ul'] = [inline(li, pp) for li in ul.find_all('li')]
    a = el.find('a', class_=['more', 'ctitle'])
    if a: c['href'] = fix_href(a.get('href'), pp); c['more'] = text(BeautifulSoup(str(a), 'lxml'))
    elif el.name == 'a': c['href'] = fix_href(el.get('href'), pp)
    m = el.find(class_='meta')
    if m and text(BeautifulSoup(str(m), 'lxml')): c['meta'] = text(BeautifulSoup(str(m), 'lxml'))
    for cls in ('pfc', 'art', 'arm', 'tlb'):
        e = el.find(class_=cls)
        if e: c[cls] = text(BeautifulSoup(str(e), 'lxml'))
    yr = el.find(class_='yr')
    if yr: c['yr'] = text(BeautifulSoup(str(yr), 'lxml'))
    n = el.find(class_='num') or el.find(class_='pfn')
    if n: c['n'] = text(BeautifulSoup(str(n), 'lxml'))
    img = el.find('img')
    if img: c['img'] = {'src': img.get('src'), 'alt': img.get('alt', '')}
    return c

def parse(el, pp, out):
    for ch in el.children:
        if isinstance(ch, NavigableString): continue
        n = ch.name; cl = set(ch.get('class', []))
        if n in ('svg', 'script', 'style', 'br', 'form', 'nav', 'button', 'input'): continue
        if 'eyebrow' in cl or 'pgi' in cl or 'marq' in cl or 'crumb' in cl: continue
        if n == 'h2': out.append({'t': 'h2', 'x': inline(ch, pp)}); continue
        if n in ('h3', 'h4'): out.append({'t': 'h3', 'x': inline(ch, pp)}); continue
        if n == 'p':
            if 'tagline' in cl: out.append({'t': 'tag', 'x': inline(ch, pp)})
            elif 'lang-row' in cl:
                s = ch.find('strong'); sp = ch.find('span')
                out.append({'t': 'lang', 'x': text(s) if s else '', 'note': text(sp) if sp else ''})
            elif ch.find('a') and len(ch.find_all(True)) == 1 and len(ch.get_text(strip=True)) < 40:
                a = ch.find('a')
                out.append({'t': 'link', 'x': text(a), 'href': fix_href(a.get('href'), pp)})
            else:
                x = inline(ch, pp)
                if x: out.append({'t': 'p', 'x': x})
            continue
        if n in ('ul', 'ol'):
            items = [inline(li, pp) for li in ch.find_all('li', recursive=False)]
            out.append({'t': 'ul', 'checks': 'checks' in cl, 'items': items}); continue
        if n == 'blockquote':
            out.append({'t': 'quote', 'x': inline(ch, pp)}); continue
        if n == 'table' or 'lvl-wrap' in cl:
            tb = ch if n == 'table' else ch.find('table')
            if tb:
                cap = tb.find('caption')
                th_ = tb.find('thead')
                head = [inline(th, pp) for th in th_.find_all('th')] if th_ else []
                rows = []
                for tr in (tb.find('tbody') or tb).find_all('tr'):
                    cells = [inline(c_, pp) for c_ in tr.find_all(['th', 'td'])]
                    if cells: rows.append(cells)
                out.append({'t': 'table', 'cap': text(cap) if cap else '', 'head': head, 'rows': rows})
            continue
        if n == 'img':
            out.append({'t': 'img', 'src': ch.get('src'), 'alt': ch.get('alt', '')}); continue
        if n == 'a' and 'btn' in cl:
            out.append({'t': 'btn', 'x': text(ch).replace(' →', '').strip(), 'href': fix_href(ch.get('href'), pp), 'ghost': 'ghostbtn' in cl}); continue
        if 'faq' in cl:
            items = []
            for d in ch.find_all('details'):
                s = d.find('summary')
                body = [inline(p, pp) for p in d.find_all('p')]
                ul = d.find('ul')
                items.append({'q': inline(s, pp), 'a': body, 'ul': [inline(li, pp) for li in ul.find_all('li')] if ul else []})
            out.append({'t': 'faq', 'items': items}); continue
        if 'stats' in cl:
            out.append({'t': 'stats', 'items': [{'v': text(s.find('b')), 'l': text(s.find('span'))} for s in ch.find_all(class_='stat') if s.find('b')]}); continue
        if 'chips' in cl:
            out.append({'t': 'chips', 'items': [text(s) for s in ch.find_all('span')]}); continue
        if 'pager' in cl:
            items = []
            for a in ch.find_all('a'):
                sm_ = a.find('small'); lbl = text(sm_) if sm_ else ''
                full = text(a)
                title = full[len(lbl):].strip() if lbl and full.startswith(lbl) else full
                items.append({'href': fix_href(a.get('href'), pp), 'dir': 'prev' if lbl.startswith(('Prej', 'Prev')) else 'next', 'lbl': lbl, 'x': title})
            out.append({'t': 'pager', 'items': items}); continue
        if 'pcta' in cl or 'box' in cl:
            h = ch.find(['h2', 'h3']); p = ch.find('p'); a = ch.find('a', class_='btn')
            out.append({'t': 'cta', 'h': inline(h, pp) if h else '', 'p': inline(p, pp) if p else '', 'btn': text(a).replace(' →', '').strip() if a else '', 'href': fix_href(a.get('href'), pp) if a else ''}); continue
        if 'cta' in cl:
            continue
        if 'tl' in cl and ch.find(class_='tli'):
            out.append({'t': 'timeline', 'items': [card(a, pp) for a in ch.find_all(class_='tli')]}); continue
        if cl & {'grid', 'pfields', 'w8grid', 'stack', 'cards', 'arg'} or (n == 'div' and 'mv' in cl):
            kids = [k for k in ch.find_all(['div', 'article', 'a'], recursive=False)]
            kids = [k for k in kids if k.find(['h3', 'h2']) or k.name == 'a']
            if kids:
                cs = [card(k, pp) for k in kids]
                linked = all('href' in c for c in cs)
                kind = 'steps' if 'stack' in cl else ('linkcards' if linked else 'cards')
                out.append({'t': kind, 'items': cs, 'why': 'why' in cl, 'vals': 'vals' in cl, 'w8': 'w8grid' in cl, 'mv': 'mv' in cl}); continue
        parse(ch, pp, out)

def parse_page(path_file, lang):
    s = open(path_file).read()
    b = BeautifulSoup(s, 'lxml')
    rel = os.path.relpath(path_file, SRC).replace(os.sep, '/')
    pp = '/' + re.sub(r'\.html$', '', rel)
    pp = re.sub(r'/index$', '/', pp)
    if pp == '/index': pp = '/'
    d = b.find('meta', attrs={'name': 'description'})
    main = b.find('main')
    mcls = main.get('class', []) if main else []
    pg = {'path': pp, 'lang': lang, 'title': b.title.string.split(' | ')[0].strip() if b.title and b.title.string else '',
          'desc': d['content'] if d else '', 'kind': next((c[2:] for c in mcls if c.startswith('t-')), 'sp')}
    hd = main.find('header', class_='pg')
    pg['crumbs'] = [{'x': text(a), 'href': fix_href(a.get('href'), pp)} for a in hd.select('.crumb a')]
    pg['h1'] = inline(hd.find('h1'), pp)
    lead = hd.find('p', class_='lead'); pg['lead'] = inline(lead, pp) if lead else ''
    ch = hd.find(class_='chips'); pg['chips'] = [text(x) for x in ch.find_all('span')] if ch else []
    st = hd.find(class_='stats'); pg['stats'] = [{'v': text(x.find('b')), 'l': text(x.find('span'))} for x in st.find_all(class_='stat') if x.find('b')] if st else []
    bt = hd.select('.cta a')
    pg['headBtns'] = [{'x': text(a), 'href': fix_href(a.get('href'), pp)} for a in bt]
    secs = []
    for sec in main.find_all('section', recursive=False):
        cl = sec.get('class', [])
        if 'marq' in cl: continue
        if 'rel' in cl:
            h = sec.find('h2')
            items = []
            for li in sec.select('ul.rl > li'):
                a = li.find('a')
                b_ = li.find('b'); d_ = li.find(class_='rld')
                items.append({'h': text(b_) if b_ else text(a), 'p': text(d_) if d_ else '', 'href': fix_href(a.get('href'), pp)})
            pg['related'] = {'h': inline(h, pp) if h else '', 'items': items}
            continue
        blocks = []
        parse(sec, pp, blocks)
        if not blocks: continue
        # CTA sekcijo si zapomnimo posebej
        if len(blocks) == 1 and blocks[0]['t'] == 'cta':
            pg['cta'] = blocks[0]; continue
        secs.append({'alt': 'alt' in cl, 'dark': 'dark' in cl, 'id': sec.get('id', ''), 'blocks': blocks})
    pg['sections'] = secs
    return pg

# sitemap: pari sl/en
alt = {}
sm = open(SITEMAP).read()
for u in re.findall(r'<url>.*?</url>', sm, re.S):
    loc = re.search(r'<loc>([^<]+)</loc>', u).group(1)
    hl = dict(re.findall(r'hreflang="(\w+)" href="([^"]+)"', u))
    if 'sl' in hl and 'en' in hl:
        sp = urlparse(hl['sl']).path or '/'; ep = urlparse(hl['en']).path
        alt[sp] = ep; alt[ep] = sp

pages = []
for f in sorted(glob.glob(SRC + '/**/*.html', recursive=True)):
    rel = os.path.relpath(f, SRC)
    lang = 'en' if rel.startswith('en/') else 'sl'
    if lang == 'en' and rel == 'en/index.html': continue
    if rel == 'index.html': continue
    try:
        pg = parse_page(f, lang)
    except Exception as e:
        print('NAPAKA', rel, e); continue
    pg['alt'] = alt.get(pg['path'].rstrip('/') or '/', alt.get(pg['path'], ''))
    pages.append(pg)

json.dump(pages, open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(pages), 'strani ->', OUT)
