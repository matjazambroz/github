#!/usr/bin/env python3
"""Lahka obdelava: obstoječe telo ostane; doda se tldr na začetek, dodatni razdelki (extra) in FAQ na konec.
Povezane članke iz bloka cards (postavke s href) loči v h2 'Sorodni članki' + linkcards.
Uporaba: python3 tools/light.py data/extend/sl-17.py   (LIGHT = [ {path, tldr_h, tldr, extra:[(h,[p|('ul',[..])])], faq_h, faq:[(q,a)]} ])"""
import json, sys, runpy
P = 'data/pages.json'
d = json.load(open(P)); by = {p['path']: p for p in d}
for f in sys.argv[1:]:
    f_en = __import__('os').path.basename(f).startswith('en-')
    for a in runpy.run_path(f)['LIGHT']:
        p = by[(by[a['path']]['alt'] if f_en else a['path'])]; bl = p['sections'][0]['blocks']
        if any(b['t'] == 'tldr' for b in bl): continue
        out = []; related = []
        for b in bl:
            if b['t'] == 'cards':
                main = [c for c in b['items'] if 'href' not in c]
                rel = [c for c in b['items'] if 'href' in c]
                b = dict(b, items=main); out.append(b)
                related += [{'h': c['h'], 'p': c['p'], 'href': c['href'], 'art': c.get('meta', '')} for c in rel]
            else: out.append(b)
        i = next(k for k, b in enumerate(out) if b['t'] == 'h2')
        out.insert(i, {'t': 'tldr', 'h': a['tldr_h'], 'items': a['tldr']})
        # razdelek Sorodni članki / pager ostane na koncu; vstavimo pred njim
        j = next((k for k, b in enumerate(out) if b['t'] == 'h2' and b['x'] in ('Sorodni članki', 'Related articles')), None)
        tail = []
        if j is not None: tail = out[j:]; out = out[:j]
        for h, parts in a.get('extra', []):
            out.append({'t': 'h2', 'x': h})
            for x in parts:
                if isinstance(x, tuple) and x[0] == 'ul': out.append({'t': 'ul', 'checks': False, 'items': x[1]})
                else: out.append({'t': 'p', 'x': x})
        out.append({'t': 'h2', 'x': a['faq_h']})
        out.append({'t': 'faq', 'items': [{'q': q, 'a': [ans], 'ul': []} for q, ans in a['faq']]})
        if tail: out += tail
        elif related:
            out += [{'t': 'h2', 'x': 'Sorodni članki'}, {'t': 'linkcards', 'items': related}]
        p['sections'][0]['blocks'] = out
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1); print('ok')
