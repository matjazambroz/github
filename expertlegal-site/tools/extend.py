#!/usr/bin/env python3
"""Združi razširjeno vsebino članka v data/pages.json.
Uporaba: python3 tools/extend.py data/extend/sl-01.py [...]
Vsaka datoteka definira ARTICLES = [ {path, tldr_h, tldr, body:[(h2, [odstavki ali ('ul',[...]) ]), ...], faq_h, faq:[(q, a)]}, ... ]
Telo (pred blokom pager) se v celoti zamenja z: povzetek (tldr) + razdelki + FAQ."""
import json, sys, runpy
P = 'data/pages.json'
d = json.load(open(P))
by = {p['path']: p for p in d}
for f in sys.argv[1:]:
    f_en = __import__('os').path.basename(f).startswith('en-')
    for a in runpy.run_path(f)['ARTICLES']:
        p = by[(by[a['path']]['alt'] if f_en else a['path'])]
        blocks = p['sections'][0]['blocks']
        i = next(k for k, b in enumerate(blocks) if b['t'] == 'pager')
        new = [{'t': 'tldr', 'h': a['tldr_h'], 'items': a['tldr']}]
        for h, parts in a['body']:
            new.append({'t': 'h2', 'x': h})
            for x in parts:
                if isinstance(x, tuple) and x[0] == 'ul': new.append({'t': 'ul', 'checks': False, 'items': x[1]})
                elif isinstance(x, tuple) and x[0] == 'h3': new.append({'t': 'h3', 'x': x[1]})
                else: new.append({'t': 'p', 'x': x})
        new.append({'t': 'h2', 'x': a['faq_h']})
        new.append({'t': 'faq', 'items': [{'q': q, 'a': [ans], 'ul': []} for q, ans in a['faq']]})
        p['sections'][0]['blocks'] = new + blocks[i:]
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok')
