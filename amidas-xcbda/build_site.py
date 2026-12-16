import json,re,os
R=json.load(open('site/_extract.json'))
src=open('draft/Main.dc.html').read()
css=re.search(r'<helmet>\s*<style>(.*?)</style>',src,re.S).group(1)
ext={'948d43640c9879286ab42b7c15cf6b63':'jpg','4011230a5fc320ec089ad690d5d503b1':'jpg','968b610ef28b842c7e202527719dcd43':'jpg','502d887cbf5467052cb883cbc869601e':'svg','9efa13e23a5c23c5f3946e662b4f8a96':'svg','47369c18e4621c0bbcc7910cc98900e4':'svg'}
def fix(h):
    h=re.sub(r'/_blob/([0-9a-f]+)',lambda m:'/img/%s.%s'%(m[1],ext.get(m[1],'png')),h)
    h=re.sub(r'\sdata-dc-tpl="\d+"','',h)
    return h
root=fix(R['root']).replace('Več datotek hkrati je v redu.','Datotek je lahko več.'); menu=fix(R['menu'])
# menu: hidden initially, placed first inside root
menu=re.sub(r'(<div class="mm"[^>]*?style="[^"]*?)display:\s*flex',r'\1display:none',menu,1); assert 'display:none' in menu[:600] or 'display: none' in menu[:600], menu[:400]
root=re.sub(r'(<div class="rt"[^>]*>)',lambda m:m[1]+menu,root,1)
root,n1=re.subn(r'<div style="([^"]*)">(<div role="tablist")',r'<div class="zw" style="\1">\2',root)
root,n2=re.subn(r'(<section id="zgodbe"[^>]*>)<div style=',r'\1<div class="zp" style=',root)
root,n3=re.subn(r'<div style="(flex: 0 0 auto; width: 200px; height: 200px;)',r'<div class="lc" style="\1',root)
i1=root.index('<section'); i2=root.index('<footer')
root=root[:i1]+'<main style="display:flex;flex-direction:column;width:100%;flex:1 0 auto">'+root[i1:i2]+'</main>'+root[i2:]
root,n4=re.subn(r'<div class="ey" style="color: rgb\(26, 25, 25\);">Od leta 1991[^<]*</div>','',root)
root=root.replace('let izkušenj, od leta 1991','let izkušenj')
root=root.replace('Vse jezikovne storitve pri enem partnerju','Vaš partner za vse jezikovne storitve')
root=root.replace('Strojno prevajanje z naknadnim urejanjem','Urejanje prevodov')
root=root.replace('Sporočilo, ki na vsakem trgu deluje, kot da je bilo ustvarjeno prav tam.','Ustvarjalno prilagajanje oglasov, sloganov in drugih sporočil ciljnemu trgu, da delujejo, kot da so nastali prav tam.')

root=root.replace('Ne samo prevesti, temveč prilagoditi: spletne strani, aplikacije in dokumentacijo za tuje trge.','Prilagoditev prevodov za tuje trge: spletne strani, aplikacije, programska oprema.')
root=root.replace('Strojni prevod, ki ga pregleda in popravi prevajalec. Za velike količine besedil.','Pregled in popravljanje strojnih prevodov oz. prevodov, ki jih izdela umetna inteligenca.')
root=root.replace('Strokovni prevodi, ki se v ciljnem jeziku berejo naravno, kot da bi bili tam tudi napisani. Terminologija je povsod enotna.','Prevodi strokovnih besedil z upoštevanjem vaše terminologije in visoko natančnostjo.')
root=root.replace('Overjeni prevodi sodnih tolmačev z uradno veljavo. Za sodišča, notarje in upravne organe.','Sodno overjeni prevodi dokumentov za sodišča, notarje in upravne organe.')
root=root.replace('Besedilo, ki teče naravno in naredi vtis. Jezikovni pregled za brezhibno poslovno komunikacijo.','Jezikovni pregled za brezhibno komunikacijo, kjer si ne želite napak in zdrsov.')
root=root.replace('Tolmačenje v živo za konference, pogajanja in poslovna srečanja.','Tolmačenje v živo ali po spletu za konference, pogajanja in poslovna srečanja.')
root=root.replace('<a class="pill" style="background: rgb(31, 42, 74); border-color: rgb(31, 42, 74); color: rgb(255, 255, 255);">Oglejte si vse storitve</a>','')
root=root.replace('Potrebujete kaj drugega? Oglejte si vse naše jezikovne storitve in izberite tisto, ki ustreza vašemu projektu.','Potrebujete kaj drugega? Pošljite nam povpraševanje in gotovo najdemo rešitev za vas.')
root=root.replace('justify-content: flex-start; gap: 16px 28px;"><p style="margin: 0px; color: var(--ink2); font-size: 18px;">Potrebujete','justify-content: center; gap: 16px 28px;"><p style="margin: 0px; color: var(--ink2); font-size: 18px; text-align: center;">Potrebujete')
root=root.replace('Zahtevajte ponudbo','Pošlji povpraševanje')
root=root.replace('background: linear-gradient(135deg, rgb(91, 42, 134) 0%, rgb(160, 43, 110) 55%, rgb(216, 27, 96) 100%); color: rgb(255, 255, 255);','background: rgb(31, 42, 74); color: rgb(255, 255, 255);').replace('linear-gradient(rgba(60, 30, 100, 0.15) 0%, rgba(60, 30, 100, 0.85) 100%)','linear-gradient(rgba(31, 42, 74, 0.15) 0%, rgba(31, 42, 74, 0.85) 100%)')
root=root.replace('flex: 1 1 360px; min-width: 0px; min-height: 520px; position: relative; overflow: hidden; border-radius: 20px','flex: 1 1 360px; min-width: 0px; min-height: 364px; position: relative; overflow: hidden; border-radius: 20px')
root=root.replace('flex: 1 1 360px; min-width: 0px; min-height: 364px;','flex: 0 1 368px; align-self: center; min-width: 0px; min-height: 364px;')
root=root.replace('gap: 48px 72px; align-items: stretch;"><div style="flex: 1.2 1 420px; min-width: 0px;','gap: 48px 72px; align-items: stretch; justify-content: space-between;"><div style="flex: 0 1 550px; min-width: 0px;')
root=re.sub(r'width: 104px; height: 104px;(.{0,200}?)<svg width="72" height="72"',lambda m:'width: 73px; height: 73px;'+m.group(1)+'<svg width="50" height="50"',root,flags=re.S)
root=root.replace('skladno z GDPR.</p></div></div>','skladno z GDPR.</p></div></div>'+'<div style="display:flex;gap:28px;align-items:center"><div style="flex:1 1 auto;min-width:0"><h3 style="font-size:clamp(22px,2.6vw,28px);color:#fff">Prednosti rednega sodelovanja</h3><p style="margin:8px 0 0;font-size:18px;color:#fff">Za redne naročnike in večje projekte se dogovorimo za ugodnejše cene in prednostno obravnavo.</p></div><div aria-hidden="true" style="flex:none;width:73px;height:73px;border-radius:50% 50% 50% 4px;background:#fff;display:flex;align-items:center;justify-content:center"><svg width="50" height="50" viewBox="0 0 72 72" fill="none" stroke="#00678F" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M44 26L28 46"/><circle cx="29" cy="28" r="4"/><circle cx="43" cy="44" r="4"/><circle cx="36" cy="36" r="30" stroke-width="2" stroke-dasharray="1 7"/></svg></div></div>',1)
root=root.replace('<circle cx="36" cy="36" r="16"></circle><ellipse cx="36" cy="36" rx="7" ry="16"></ellipse><path d="M20 36h32M23 27h26M23 45h26"></path>','<path transform="translate(22 22) scale(1.17)" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.1" d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path>')
root=root.replace('Od povpraševanja do prevzema vas vodi','Od povpraševanja do zaključka naročila vas vodi')
root=re.sub(r'(width: 104px; height: 104px; border-radius: 50%; background: )rgb\(26, 25, 25\)(; color: rgb\(255, 255, 255\); display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 48px;)',r'\1rgb(241, 81, 27)\2',root)
for _k,_c in (('1','rgb(0, 173, 239)'),('2','rgb(128, 204, 40)'),('3','rgb(236, 0, 140)')):
    root=re.sub(r'(width: 104px; height: 104px; border-radius: 50%; background: )rgb\(241, 81, 27\)(; color: rgb\(255, 255, 255\); display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 48px; margin-bottom: 8px;">'+_k+'<)',lambda m,_c=_c:m.group(1)+_c+m.group(2),root)
root=root.replace('<h3 style="font-size: 19px;">Pošljete povpraševanje</h3>','<h3 style="font-size: 19px;">Povpraševanje</h3>')
root=root.replace('<h3 style="font-size: 19px;">Prejmete ponudbo</h3>','<h3 style="font-size: 19px;">Ponudba</h3>')
root=root.replace('<h3 style="font-size: 19px;">Potrdite in izvedemo</h3>','<h3 style="font-size: 19px;">Izvedba</h3>')
root=root.replace('<h3 style="font-size: 19px;">Prevzamete gradivo</h3>','<h3 style="font-size: 19px;">Prevzem</h3>')
root=root.replace('Delo opravi strokovnjak za vaše področje, pri prevodih in lektoriranju ga pregleda še drugi jezikoslovec.','Delo opravi preverjen in izkušen strokovnjak za vaše področje.')
root=root.replace('Gradivo prejmete po e-pošti ali prek varne povezave. Sodne prevode lahko prevzamete tudi osebno.<','Gradivo prejmete po e-pošti, prek varne povezave ali po dogovoru.<')
root=root.replace('>Okvirna pogodba</a>','>Pošlji povpraševanje</a>')
root=root.replace('>Pošlji povpraševanje','>Povpraševanje').replace('>Pošljite povpraševanje</a>','>Povpraševanje</a>')
root=root.replace('>Začnimo sodelovati</h3>','>Stopite v stik z nami</h3>')
root=root.replace('Delo opravi strokovnjak za vaše področje, pri prevodih in lektoriranju ga pregleda še drugi usposobljeni jezikoslovec, postopke pa preverja Bureau Veritas.','Delo opravi preverjen in izkušen strokovnjak za vaše področje, postopke pa preverja Bureau Veritas.')
root=root.replace('Gradivo prejmete po e-pošti ali prek varne povezave, sodne prevode pa lahko prevzamete tudi osebno ali po pošti.','Gradivo prejmete po e-pošti, prek varne povezave ali po dogovoru.')
root=root.replace('<strong style="color: var(--ink);">Okvirne pogodbe in popusti za podjetja.</strong> Prevajate redno ali v večjem obsegu? Dogovorimo se za stalne pogoje, popust na večja ali redna naročila in eno kontaktno osebo za vse projekte.','Imate enkratno naročilo ali večje potrebe po jezikovnih storitvah? Pošljite povpraševanje in opišite svoje potrebe.')
root=root.replace('padding: clamp(56px, 9vw, 104px) 28px clamp(32px, 4vw, 48px);','padding: clamp(56px, 9vw, 104px) 28px calc(24px + clamp(40px, 7vw, 80px));')
root=root.replace('Kar nas največkrat vprašate','Pogosta vprašanja')
root=root.replace('Kako smo pomagali strankam','Kaj o nas pravijo stranke?')
root=root.replace('amidas@amidas.si · +386 1 300 96 80<br>','<a href="mailto:amidas@amidas.si" style="color:inherit;font-weight:600;text-decoration:none">amidas@amidas.si</a> · <a href="tel:+38613009680" style="color:inherit;font-weight:600;text-decoration:none">+386 1 300 96 80</a><br>')
root=root.replace('Več kot 60 jezikov<br>Predvsem evropski','Več kot 60 jezikov')
root=root.replace('Kreativni prevodi (transkreacija)','Transkreacija').replace('Prevajanje<br>Kreativni prevodi<br>','Prevajanje<br>Transkreacija<br>')
import re as _re
root=_re.sub(r'<div style="background: rgb\(213, 234, 244\)[^>]*><h3[^>]*><span class="sc-interp">(Transkreacija|Prevajanje razpisne dokumentacije)</span></h3>.*?Več o storitvi</a></div>','',root,flags=_re.S)
root=root.replace('<br>Transkreacija<br>','<br>').replace('Tolmačenje<br>Razpisna dokumentacija<','Tolmačenje<')
print('classes',n1,n2,n3,'ey',n4)
# count-up marks
def mark(m):
    t=m[2]; n=re.match(r'\d+',t).group(0); s=t[len(n):]
    return m[1]+'<span class="sc-interp" data-n="%s" data-s="%s">%s</span>'%(n,s,t)
root=re.sub(r'(tabular-nums;[^"]*">)<span class="sc-interp">([^<]*)</span>',mark,root)
assert root.count('data-n=')==4,root.count('data-n=')
tabs=[fix(t) for t in R['tabs']]
faq=[fix(a) for a in R['faq']]
js='''
(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var TABS=%s,FAQ=%s;
// menu
var mm=$('.mm');
$('.bg').addEventListener('click',function(){mm.style.display='flex'});
$$('button,a',mm).forEach(function(e){e.addEventListener('click',function(){mm.style.display='none'})});
// tabs
var tb=$$('[role=tab]'),panel=$('[role=tabpanel]'),sOn=tb[0].getAttribute('style'),sOff=tb[1].getAttribute('style');
tb.forEach(function(b,i){b.addEventListener('click',function(){tb.forEach(function(x,j){x.setAttribute('style',j===i?sOn:sOff);x.setAttribute('aria-selected',j===i?'true':'false')});panel.innerHTML=TABS[i]})});
// faq
var fb=$$('#faq button');
function setF(i,open){var b=fb[i],item=b.parentElement,a=item.children[1];if(a)item.removeChild(a);b.setAttribute('aria-expanded',open?'true':'false');b.lastElementChild.textContent=open?'\\u2013':'+';if(open){var d=document.createElement('div');d.style.cssText='padding:0 0 24px;color:var(--ink2)';d.innerHTML=FAQ[i];item.appendChild(d)}}
fb.forEach(function(b,i){b.addEventListener('click',function(){var was=b.getAttribute('aria-expanded')==='true';fb.forEach(function(_,j){if(j!==i)setF(j,false)});setF(i,!was)})});
// carousel (neskoncna zanka)
var track=$('.cc > div'),orig=$$('.sl',track),n=orig.length,pos=1,lk=false,TR='transform .5s ease';
var cf=orig[0].cloneNode(true),cl=orig[n-1].cloneNode(true);
track.insertBefore(cl,orig[0]);track.appendChild(cf);
var all=$$('.sl',track);
function show(){track.style.transform='translateX('+(-pos*100)+'%%)';all.forEach(function(s,j){s.setAttribute('aria-hidden',j===pos?'false':'true')})}
track.style.transition='none';show();
function slide(d){if(lk)return;lk=true;pos+=d;track.style.transition=TR;show();setTimeout(function(){if(pos===0||pos===n+1){pos=pos===0?n:1;track.style.transition='none';show();void track.offsetWidth;}lk=false},520)}
$('[aria-label="Prejšnja zgodba"]').addEventListener('click',function(){slide(-1)});
$('[aria-label="Naslednja zgodba"]').addEventListener('click',function(){slide(1)});
var last=Date.now(),hold=false,cr=$('.cr');
['click'].forEach(function(ev){cr.addEventListener(ev,function(){last=Date.now()})});
cr.addEventListener('mouseenter',function(){hold=true});cr.addEventListener('mouseleave',function(){hold=false;last=Date.now()});
cr.addEventListener('focusin',function(){hold=true});cr.addEventListener('focusout',function(){hold=false;last=Date.now()});
if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){setInterval(function(){if(document.hidden||hold||Date.now()-last<(window.innerWidth<=760?8000:13500))return;last=Date.now();slide(1)},1000)}
// count-up
var facts=$$('#dejstva [data-n]');
function paint(p){facts.forEach(function(e){e.textContent=Math.round(+e.dataset.n*p)+e.dataset.s})}
if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)&&'IntersectionObserver' in window){
 paint(0);var done=false;
 new IntersectionObserver(function(en,ob){en.forEach(function(x){if(x.isIntersecting&&!done){done=true;ob.disconnect();var t0=performance.now();(function step(t){var p=Math.min(1,(t-t0)/1800);paint(1-Math.pow(1-p,3));if(p<1)requestAnimationFrame(step)})(t0)}})},{threshold:.4}).observe($('#dejstva'));
}
})();
'''%(json.dumps(tabs,ensure_ascii=False),json.dumps(faq,ensure_ascii=False))
html='''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Amidas d.o.o.: prevajanje, lektoriranje, tolmačenje in sodni prevodi v več kot 60 jezikov. Prevajamo v uspeh.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<title>Amidas – Prevajamo v uspeh (predlog)</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;600;800&display=swap">
<style>%s</style>
</head>
<body>
%s
<script>%s</script>
<script>%s</script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "e9892638cbd84311a05187275b5a4338"}'></script>
</body>
</html>
'''%(css,root,js,open('mobile_extra.js').read())
open('site/index.html','w').write(html)
open('site/_headers','w').write('/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: no-referrer\n')
print(len(html))
