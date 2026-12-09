import json,sys
d={p['path']:p for p in json.load(open('data/pages.json'))}
for s in sys.argv[1:]:
    p=d[s if s.startswith('/') else '/znanje/'+s]
    print('###',p['path'],'|',p['title'],'|',p['desc'],'| ALT',p['alt'])
    print('H1:',p['h1'],'| LEAD:',p['lead'])
    for b in p['sections'][0]['blocks']:
        if b['t']=='pager':break
        print(b['t'],'-',b.get('x') or b.get('items'))
