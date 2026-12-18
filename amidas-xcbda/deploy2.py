import os,json,base64,mimetypes,subprocess
A='f41d8c8de01167b93224bcd609e6a53b';NAME='xcbda-stran'
AUTH=['-H','Authorization: Bearer '+os.environ['CF_API_TOKEN']] if os.environ.get('CF_API_TOKEN') else []
B='https://api.cloudflare.com/client/v4/accounts/%s'%A
assets={}
for d,_,fs in os.walk('site'):
    for f in fs:
        if f.startswith('_'):continue
        p=os.path.join(d,f);rel='/'+os.path.relpath(p,'site').replace(os.sep,'/')
        assets[rel]=[mimetypes.guess_type(f)[0] or 'application/octet-stream',base64.b64encode(open(p,'rb').read()).decode()]
js='''const A=%s;
const H={"X-Robots-Tag":"noindex, nofollow","X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer"};
function dec(b){const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u}
export default{fetch(req){let p=new URL(req.url).pathname;if(p==="/index.html")p="/";if(A[p+"/index.html"])return new Response(null,{status:301,headers:{...H,"Location":p+"/"}});const k=p.endsWith("/")?p+"index.html":p;const a=A[k];
if(!a)return new Response("Not found",{status:404,headers:H});
return new Response(dec(a[1]),{headers:{...H,"Content-Type":a[0]+(a[0].startsWith("text/")?"; charset=utf-8":""),"Cache-Control":/\.(html|js|json)$/.test(k)?"no-cache":"public, max-age=3600"}})}}'''%json.dumps(assets)
open('worker2.js','w').write(js);print(len(js))
meta={'main_module':'worker.js','compatibility_date':'2025-01-01'}
r=subprocess.run(['curl','-s',*AUTH,'-X','PUT',B+'/workers/scripts/'+NAME,'-F','metadata='+json.dumps(meta)+';type=application/json','-F','worker.js=@worker2.js;filename=worker.js;type=application/javascript+module'],capture_output=True,text=True)
d=json.loads(r.stdout);print(d.get('success'),d.get('errors'))
r=subprocess.run(['curl','-s',*AUTH,'-X','POST',B+'/workers/scripts/%s/subdomain'%NAME,'-H','Content-Type: application/json','-d','{"enabled":false,"previews_enabled":false}'],capture_output=True,text=True);print(r.stdout[:200])
