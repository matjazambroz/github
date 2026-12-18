"""Doda v vse site/**/index.html (idempotentno) skripto urejevalnika /layout.js ter SEO oznake: canonical, Open Graph,
Twitter card in JSON-LD (Organization, Service, BreadcrumbList, FAQPage).

Zaženi po build_tolmacenje.py, build_storitve.py in build_onas_kontakt.py (to jih zaženejo same).
OB PREHODU V ŽIVO: spremeni BASE na pravo domeno in odstrani noindex.
"""
import glob, html, json, os, re, sys

BASE = 'https://xcbda.expertlegal.si'
OG_IMAGE = BASE + '/img/968b610ef28b842c7e202527719dcd43.jpg'
ORG = {
    '@type': 'Organization', '@id': BASE + '/#org', 'name': 'AMIDAS d.o.o.', 'url': BASE + '/',
    'logo': BASE + '/img/47369c18e4621c0bbcc7910cc98900e4.svg', 'telephone': '+38613009680',
    'email': 'amidas@amidas.si', 'vatID': 'SI50375431', 'foundingDate': '1991',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Ukmarjeva ulica 2', 'postalCode': '1000',
                'addressLocality': 'Ljubljana', 'addressCountry': 'SI'},
}
SERVICES = {'prevajanje', 'sodni-prevodi', 'lektoriranje', 'strojno-prevajanje', 'lokalizacija', 'tolmacenje'}


def clean(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def process(path):
    s = open(path, encoding='utf-8', newline='').read()
    if 'src="/layout.js' not in s:
        assert s.count('</body>') == 1, path
        s = s.replace('</body>', '<script src="/layout.js?v=5" defer></script>' + ('\r\n' if '\r\n' in s else '\n') + '</body>')
        open(path, 'w', encoding='utf-8', newline='').write(s)
    if 'rel="canonical"' in s:
        return False
    rel = os.path.relpath(os.path.dirname(path), 'site').replace(os.sep, '/')
    slug = '' if rel == '.' else rel
    url = BASE + '/' + (slug + '/' if slug else '')
    title = clean(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    nl = '\r\n' if '\r\n' in s else '\n'
    esc = lambda x: html.escape(x, quote=True)
    tags = [
        f'<link rel="canonical" href="{url}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:locale" content="sl_SI">',
        '<meta property="og:site_name" content="Amidas">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{OG_IMAGE}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    graph = [ORG]
    if slug:
        h1 = clean(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Domov', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': title.split(' | ')[0], 'item': url}]})
        if slug in SERVICES:
            graph.append({'@type': 'Service', 'name': h1, 'description': desc, 'url': url,
                          'provider': {'@id': BASE + '/#org'}, 'areaServed': 'SI',
                          'serviceType': title.split(':')[0].split(' | ')[0]})
        qa = [(clean(q), clean(a)) for q, a in re.findall(r'<details[^>]*><summary>(.*?)</summary><p>(.*?)</p>', s, re.S)
              if clean(q) != 'Več o storitvi']
        if qa:
            graph.append({'@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]})
    else:
        graph.append({'@type': 'WebSite', '@id': BASE + '/#site', 'url': BASE + '/', 'name': 'Amidas',
                      'inLanguage': 'sl', 'publisher': {'@id': BASE + '/#org'}})
    ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph},
                                                            ensure_ascii=False, separators=(',', ':')) + '</script>'
    assert s.count('</head>') == 1, path
    s = s.replace('</head>', nl.join(tags) + nl + ld + nl + '</head>')
    open(path, 'w', encoding='utf-8', newline='').write(s)
    return True


if __name__ == '__main__':
    for p in sorted(glob.glob('site/**/index.html', recursive=True)):
        print(('dodano ' if process(p) else 'že ima ') + p)
