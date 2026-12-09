import json,sys
d=json.load(open('data/pages.json'))
def texts(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from texts(x)
    elif isinstance(o,dict):
        if o.get('t') in('pager','linkcards'):return
        for k,v in o.items():
            if k in('t','href','id','alt','dark','icon','art','more','meta','dir','lbl'):continue
            yield from texts(v)
for p in d:
    if (p['kind']=='art' or p['kind'] in ('svc','fld') and __import__('os').environ.get('SVC')) and (len(sys.argv)<2 or any(a in p['path'] for a in sys.argv[1:])):
        print(sum(len(t.split()) for t in texts([p['lead'],p['sections']])),p['path'])
