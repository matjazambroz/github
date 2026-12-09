#!/usr/bin/env python3
"""Storitvene strani: tldr na začetek, dodatni razdelki na konec sections[0], dodatna FAQ v obstoječi faq blok.
Uporaba: python3 tools/svc.py data/extend/svc-01.py  (SVC = [dict(path, sl=dict(tldr_h,tldr,extra,faq), en=dict(...))])"""
import json, sys, runpy
P = 'data/pages.json'
d = json.load(open(P)); by = {p['path']: p for p in d}
for f in sys.argv[1:]:
    for a in runpy.run_path(f)['SVC']:
        for lang in ('sl', 'en'):
            c = a[lang]; p = by[a['path']] if lang == 'sl' else by[by[a['path']]['alt']]
            bl = p['sections'][0]['blocks']
            if any(b['t'] == 'tldr' for b in bl): continue
            bl.insert(0, {'t': 'tldr', 'h': c['tldr_h'], 'items': c['tldr']})
            for h, parts in c['extra']:
                bl.append({'t': 'h2', 'x': h})
                for x in parts:
                    if isinstance(x, tuple) and x[0] == 'ul': bl.append({'t': 'ul', 'checks': False, 'items': x[1]})
                    else: bl.append({'t': 'p', 'x': x})
            fq = next(b for s in p['sections'] for b in s['blocks'] if b['t'] == 'faq')
            fq['items'] += [{'q': q, 'a': [ans], 'ul': []} for q, ans in c['faq']]
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1); print('ok')
