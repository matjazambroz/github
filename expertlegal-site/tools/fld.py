#!/usr/bin/env python3
"""Področja: tldr na začetek sections[0], nova razdelka (vsebina + FAQ) pred 'Strokovni članki'.
FLD = [dict(path, sl=dict(tldr, special_h, special, steps, mistakes, rel, faq), en=...)]"""
import json, sys, runpy
P='data/pages.json'; d=json.load(open(P)); by={p['path']:p for p in d}
H={'sl':dict(tl='Na kratko',steps='Kako poteka prevod na tem področju',mist='Pogoste napake pri naročanju',rel='Povezane storitve',faq='Pogosta vprašanja'),
   'en':dict(tl='In short',steps='How translation works in this field',mist='Common mistakes when ordering',rel='Related services',faq='Frequently asked questions')}
for f in sys.argv[1:]:
    for a in runpy.run_path(f)['FLD']:
        for lang in ('sl','en'):
            c=a[lang]; h=H[lang]; p=by[a['path']] if lang=='sl' else by[by[a['path']]['alt']]
            if any(b['t']=='tldr' for s in p['sections'] for b in s['blocks']): continue
            p['sections'][0]['blocks'].insert(0,{'t':'tldr','h':h['tl'],'items':c['tldr']})
            A=[{'t':'h2','x':c['special_h']}]+[{'t':'p','x':x} for x in c['special']]
            A+=[{'t':'h2','x':h['steps']},{'t':'ul','checks':False,'items':c['steps']}]
            A+=[{'t':'h2','x':h['mist']},{'t':'ul','checks':False,'items':c['mistakes']}]
            A+=[{'t':'h2','x':h['rel']},{'t':'p','x':c['rel']}]
            B=[{'t':'h2','x':h['faq']},{'t':'faq','items':[{'q':q,'a':[x],'ul':[]} for q,x in c['faq']]}]
            i=next((k for k,s in enumerate(p['sections']) if s['blocks'][0]['t']=='h2' and s['blocks'][-1]['t']=='linkcards' and s['blocks'][0]['x'].startswith('Strokovni')),len(p['sections']))
            if lang=='en' and i==len(p['sections']):
                sl=by[a['path']]; src=next(s for s in sl['sections'] if s['blocks'][0]['t']=='h2' and s['blocks'][0]['x'].startswith('Strokovni'))['blocks'][-1]['items']
                items=[]
                for it in src:
                    e=by[by[it['href'].rstrip('/')]['alt']]
                    items.append({'h':e['h1'],'p':e['desc'],'href':e['path']+'/','more':e['h1'],'meta':p['h1']})
                p['sections'].append({'alt':True,'dark':False,'id':'','blocks':[{'t':'h2','x':'Expert articles in this field'},{'t':'p','x':'Practical advice and explanations our clients often need.'},{'t':'link','x':'All articles','href':'/en/knowledge/'},{'t':'linkcards','items':items}]})
            p['sections'][i:i]=[{'alt':True,'dark':False,'id':'','blocks':A},{'alt':False,'dark':False,'id':'','blocks':B}]
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); print('ok')
