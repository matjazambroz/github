#!/usr/bin/env python3
"""Doda odstavek na konec razdelka (h2) v pages.json. ADD={path:[(h2, odstavek)]}"""
import json, sys, runpy
P='data/pages.json'; d=json.load(open(P)); by={p['path']:p for p in d}
for path, items in runpy.run_path(sys.argv[1])['ADD'].items():
    bl=by[path]['sections'][0]['blocks']
    for h, txt in items:
        i=next(k for k,b in enumerate(bl) if b['t']=='h2' and b['x']==h)
        j=next((k for k in range(i+1,len(bl)) if bl[k]['t'] in('h2','pager','faq','linkcards')), len(bl))
        bl.insert(j,{'t':'p','x':txt})
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); print('ok')
