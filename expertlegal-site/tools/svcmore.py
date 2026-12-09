#!/usr/bin/env python3
"""Dodatni razdelki za že obdelane storitve: MORE = [dict(path, sl=dict(extra,faq), en=dict(extra,faq))]"""
import json, sys, runpy
P='data/pages.json'; d=json.load(open(P)); by={p['path']:p for p in d}
for f in sys.argv[1:]:
    for a in runpy.run_path(f)['MORE']:
        for lang in ('sl','en'):
            c=a[lang]; p=by[a['path']] if lang=='sl' else by[by[a['path']]['alt']]
            bl=p['sections'][0]['blocks']
            if any(b['t']=='h2' and b['x']==c['extra'][0][0] for b in bl): continue
            for h,parts in c['extra']:
                bl.append({'t':'h2','x':h})
                for x in parts:
                    bl.append({'t':'ul','checks':False,'items':x[1]} if isinstance(x,tuple) else {'t':'p','x':x})
            fq=next(b for s in p['sections'] for b in s['blocks'] if b['t']=='faq')
            fq['items']+=[{'q':q,'a':[x],'ul':[]} for q,x in c['faq']]
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); print('ok')
