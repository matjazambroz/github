# -*- coding: utf-8 -*-
"""Zgradi site/tolmacenje/index.html iz sloga, glave in noge naslovnice (site/index.html).
Zagon iz mape amidas-xcbda: python tools/build_tolmacenje.py"""
import os, re

src = open('site/index.html', encoding='utf-8').read()

def cut(a, b):
    i = src.index(a)
    return src[i:src.index(b, i) + len(b)]

style = cut('<style>', '</style>')
menu = cut('<div class="mm"', '<main')[:-len('<main')]
header = cut('<header', '</header>')
footer = cut('<footer', '</footer>')

# sidra naslovnice morajo s podstrani voditi na naslovnico
menu = menu.replace('href="#', 'href="/#')
header = header.replace('href="#"', 'href="/"').replace('href="#', 'href="/#')
footer = footer.replace('<br>Tolmačenje</div>', '<br><a href="/tolmacenje/" style="color:inherit;font-weight:600" aria-current="page">Tolmačenje</a></div>')

MAIL = 'mailto:amidas@amidas.si?subject=Povpra%C5%A1evanje%20za%20tolma%C4%8Denje'

css = '''<style>
.tw{max-width:1280px;margin:0 auto;padding:0 28px;box-sizing:border-box}
.tn{max-width:820px}
.sec{padding:clamp(44px,7vw,80px) 0}
.alt{background:#F7F7F7}
.sec h2{font-size:clamp(28px,3.6vw,40px);margin-bottom:22px}
.sec p{margin:0 0 16px;color:var(--ink2)}
.sec li{margin-bottom:8px;color:var(--ink2)}
.hero{background:#F7F7F7}
.hg{display:flex;flex-wrap:wrap;gap:36px 56px;align-items:center;padding:clamp(20px,4vw,48px) 0 clamp(48px,7vw,88px)}
.hg>div:first-child{flex:1 1 440px;min-width:0}
.hg h1{font-size:clamp(34px,5.2vw,58px);margin-bottom:22px}
.hg p{font-size:20px;margin:0 0 26px;max-width:580px}
.hi{flex:1 1 320px;max-width:520px;aspect-ratio:3/2;object-fit:cover;width:100%;border-radius:24px}
.btns{display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center}
.dkp{background:#1F2A4A;border-color:#1F2A4A;color:#fff}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}
.card{background:#D5EAF4;border-radius:24px;padding:32px 28px}
.card h3{font-size:26px;margin-bottom:14px}
.scroll{overflow-x:auto;margin-top:32px}
table{border-collapse:collapse;width:100%;min-width:640px;font-size:16px}
th,td{text-align:left;padding:14px 16px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:800;color:#1F2A4A}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:24px;list-style:none;padding:0;margin:0;counter-reset:s}
.steps li{counter-increment:s}
.steps li:before{content:counter(s);display:flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:50%;background:#00ADEF;color:#1A1919;font-weight:800;margin-bottom:14px}
.steps h3{font-size:20px;margin-bottom:8px;color:var(--ink)}
blockquote{margin:0 auto;max-width:820px;text-align:center;font-size:clamp(20px,2.4vw,26px);line-height:1.45}
blockquote footer{font-size:16px;font-weight:600;margin-top:18px;color:var(--ink3)}
details{background:#F3F3F3;border-radius:22px;padding:0 26px;margin-bottom:12px}
summary{cursor:pointer;font-weight:800;font-size:19px;padding:22px 0}
details p{padding-bottom:6px}
.band{background:#2F3C5B;color:#fff}
.band .tw{display:flex;flex-wrap:wrap;gap:28px 48px;align-items:center;justify-content:space-between;padding-top:clamp(48px,7vw,84px);padding-bottom:clamp(48px,7vw,84px)}
.band h2{font-size:clamp(26px,3.8vw,40px);max-width:720px}
</style>'''

body = f'''
<div class="hero"><div class="tw">{header}
<div class="hg"><div>
<div class="ey" style="margin-bottom:14px"><a href="/storitve/" style="text-decoration:none">Storitve</a> / Tolmačenje</div>
<h1>Tolmačenje: simultano, konsekutivno in šepetano</h1>
<p>Ko mora sporočilo priti do poslušalcev takoj, potrebujete tolmača. Amidas zagotavlja tolmačenje za konference, pogajanja, sestanke ter kulturne in izobraževalne dogodke po vsej Sloveniji. Tolmač vas lahko spremlja tudi na poti v tujino.</p>
<div class="btns"><a class="pill dkp" href="{MAIL}">Povpraševanje →</a><a class="pill" href="tel:+38613009680">+386 1 300 96 80</a></div>
</div>
<img class="hi" src="/img/948d43640c9879286ab42b7c15cf6b63.jpg" alt="Ekipa podjetja Amidas v pisarni">
</div></div></div>

<section class="sec"><div class="tw">
<h2>Katero tolmačenje potrebujete?</h2>
<div class="cards">
<article class="card"><h3>Simultano tolmačenje</h3>
<p>Tolmač tolmači sočasno z govorcem. Dela v kabini, udeleženci pa prevod poslušajo prek slušalk. Dogodek zato teče brez premorov, hkrati lahko poteka tolmačenje v več jezikov.</p>
<p><strong>Primerno za</strong> konference, kongrese, okrogle mize in večje dogodke. Pri daljšem programu praviloma delata dva tolmača, ki se izmenjujeta, saj delo zahteva veliko zbranosti.</p></article>
<article class="card"><h3>Konsekutivno tolmačenje</h3>
<p>Tolmač je ob govorcu. Ta pove krajši del, tolmač pa ga nato prenese v drugi jezik. Kabine in slušalk ne potrebujete, vendar se govor zaradi tolmačenja opazno podaljša, kar upoštevajte pri programu.</p>
<p><strong>Primerno za</strong> poslovne sestanke, pogajanja, oglede proizvodnje, otvoritve in novinarske konference.</p></article>
<article class="card"><h3>Šepetano tolmačenje</h3>
<p>Tolmač je ob poslušalcu in mu sproti šepeta prevod. Govorca ne prekinja in ne potrebuje kabine.</p>
<p><strong>Primerno za</strong> enega ali dva udeleženca, ki ne razumeta jezika, v katerem poteka sestanek ali predstavitev.</p></article>
</div>
<div class="scroll"><table>
<thead><tr><th scope="col">Vrsta</th><th scope="col">Kdaj tolmač govori</th><th scope="col">Oprema</th><th scope="col">Število poslušalcev</th></tr></thead>
<tbody>
<tr><th scope="row">Simultano</th><td>sočasno z govorcem</td><td>kabina in slušalke</td><td>velike skupine</td></tr>
<tr><th scope="row">Konsekutivno</th><td>za govorcem, po delih</td><td>praviloma ni potrebna</td><td>manjše in srednje skupine</td></tr>
<tr><th scope="row">Šepetano</th><td>sočasno, tiho ob poslušalcu</td><td>ni potrebna</td><td>ena ali dve osebi</td></tr>
</tbody></table></div>
<p style="margin-top:22px">Niste prepričani? Opišite nam dogodek in predlagali vam bomo vrsto tolmačenja.</p>
</div></section>

<section class="sec alt"><div class="tw"><div class="tn">
<h2>Kaj je tolmačenje?</h2>
<p>Tolmačenje je ustno prenašanje sporočila iz enega jezika v drugega. Od prevajanja se razlikuje predvsem po času: prevajalec dela s pisnim besedilom, lahko preverja izraze in besedilo popravi, tolmač pa se odloča v trenutku, ko govorec govori.</p>
<p>Dober tolmač zato ne pozna le obeh jezikov. Poznati mora tudi temo, izrazje in okoliščine dogodka. Naši tolmači so strokovno usposobljeni konferenčni tolmači z dolgoletnimi izkušnjami.</p>
<h2 style="margin-top:44px">Tolmačenje po spletu</h2>
<p>Tolmačimo v živo ali po spletu. Za spletni dogodek nam sporočite, katero orodje boste uporabljali, koliko bo udeležencev in ali poslušalci potrebujejo ločen zvočni kanal za tolmačenje. Pred začetkom je smiselno opraviti kratek preizkus zvoka.</p>
<h2 style="margin-top:44px">Pri notarju, na sodišču in v uradnih postopkih</h2>
<p>Za postopke pred sodiščem, pri notarju ali upravnem organu je praviloma potreben sodni tolmač. V povpraševanju navedite, za kateri postopek gre, kateri jezik potrebujete in kdaj je termin, da preverimo razpoložljivost.</p>
</div></div></section>

<section class="sec"><div class="tw">
<style>.stp h2{{text-align:center;font-size:clamp(30px,5vw,48px);margin-bottom:40px}}.stp .steps{{grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:40px 24px;text-align:center}}
.stp .steps li{{display:flex;flex-direction:column;align-items:center;gap:10px}}.stp .steps li:before{{width:104px;height:104px;font-size:48px;color:#fff;margin-bottom:8px}}
.stp .steps li:nth-child(1):before{{background:#00ADEF}}.stp .steps li:nth-child(2):before{{background:#80CC28}}.stp .steps li:nth-child(3):before{{background:#EC008C}}.stp .steps li:nth-child(4):before{{background:#F1511B}}
.stp .steps h3{{margin:0}}.stp .steps p{{margin:0}}</style>
<div class="stp"><h2>Kako poteka naročilo</h2>
<ol class="steps">
<li><h3>Povpraševanje</h3><p>Sporočite jezika, datum, kraj, predvideno trajanje, temo in število udeležencev.</p></li>
<li><h3>Ponudba</h3><p>Ponudbo prejmete brezplačno in brez obveznosti. Po potrditvi rezerviramo tolmača.</p></li>
<li><h3>Gradivo za pripravo</h3><p>Pošljite program, predstavitve, govore in seznam imen. Tolmač se tako pripravi na vaše izrazje.</p></li>
<li><h3>Dogodek</h3><p>Tolmač pride na dogodek ali se mu pridruži po spletu, vi pa se posvetite udeležencem.</p></li>
</ol></div>
<div class="tn" style="margin-top:36px">
<h2>Vi nam gradivo, mi vam zadovoljne udeležence</h2>
<p>Kakovost tolmačenja je v veliki meri odvisna od priprave. Pomaga že nekaj preprostih korakov:</p>
<ul>
<li>gradivo pošljite čim prej, tudi če še ni dokončno;</li>
<li>opozorite na kratice, interne izraze in lastna imena;</li>
<li>govorce prosite, naj govorijo razločno in ne prehitro;</li>
<li>posnetke, ki jih nameravate predvajati, pošljite vnaprej;</li>
<li>preverite, ali ima prizorišče prostor za kabino in ustrezno ozvočenje.</li>
</ul>
</div>
</div></section>

<section class="sec alt"><div class="tw">
<blockquote>»Slovenskih glasbenih dnevov, ki jih organizira Festival Ljubljana, se udeležijo strokovnjaki muzikologi s celega sveta. Že vrsto let nam Amidas zagotavlja izvrstne tolmače, ki poskrbijo, da dogodek poteka nemoteno in se lahko med seboj vsi razumemo.«
<footer>Maruša Šinkovič, Festival Ljubljana</footer></blockquote>
</div></section>

<section class="sec"><div class="tw"><div class="faqs">
<style>.faqs{{max-width:1000px;margin:0 auto}}.faqs h2{{text-align:center;font-size:clamp(30px,5vw,48px);margin-bottom:32px}}
.faqs summary{{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px}}.faqs summary::-webkit-details-marker{{display:none}}
.faqs summary::after{{content:'+';flex:0 0 auto;width:34px;height:34px;border-radius:50%;background:#00ADEF;color:#1A1919;display:flex;align-items:center;justify-content:center;font-size:22px;line-height:1;font-weight:400}}
.faqs details[open] summary::after{{content:'–'}}.faqs details p{{padding:0 0 24px;margin:0}}</style>
<h2>Pogosta vprašanja</h2>
<details name="faq" open><summary>Koliko stane tolmačenje?</summary><p>Cena je odvisna od jezikov, vrste tolmačenja, trajanja, kraja in zahtevnosti teme. Pošljite nam te podatke in pripravimo ponudbo.</p></details>
<details name="faq"><summary>Kako zgodaj moram naročiti tolmača?</summary><p>Čim prej. Termin dogovorimo vnaprej, pri večjih dogodkih in manj pogostih jezikih pa je zgodnja rezervacija še posebej pomembna.</p></details>
<details name="faq"><summary>Katere jezike tolmačite?</summary><p>Amidas pokriva več kot 60 jezikov, predvsem evropskih. Za jezik, ki ga potrebujete, preverimo razpoložljivost tolmača na vaš datum.</p></details>
<details name="faq"><summary>Ali potrebujem posebno opremo?</summary><p>Za simultano tolmačenje so potrebni kabina, mikrofoni in slušalke. Pri konsekutivnem in šepetanem tolmačenju posebna oprema praviloma ni potrebna. V povpraševanju napišite, kaj ima prizorišče že na voljo.</p></details>
<details name="faq"><summary>Ali tolmač potrebuje gradivo vnaprej?</summary><p>Da, priporočamo. Tema govora, predstavitve in seznam strokovnih izrazov omogočajo, da se tolmač dobro pripravi.</p></details>
</div></div></section>

<div class="band"><div class="tw">
<h2>Pripravljate dogodek z udeleženci, ki govorijo različne jezike?</h2>
<div class="btns"><a class="pill pw" href="{MAIL}">Povpraševanje</a><a href="tel:+38613009680" style="color:#fff;font-weight:800;font-size:18px">+386 1 300 96 80</a></div>
</div></div>
'''

script = '''<script>(function(){
var m=document.querySelector('.mm'),o=document.querySelector('.bg'),c=m.querySelector('button');
o.addEventListener('click',function(){m.style.display='flex';c.focus()});
m.addEventListener('click',function(e){if(e.target.closest('a,button'))m.style.display='none'});
document.addEventListener('keydown',function(e){if(e.key==='Escape')m.style.display='none'});
})();</script>'''

fonts = re.search(r'<link rel="preconnect".*?display=swap">', src, re.S).group(0)
page = f'''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Profesionalno tolmačenje po vsej Sloveniji in v tujini. Simultano, konsekutivno in šepetano tolmačenje za konference in dogodke.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<title>Tolmačenje: simultano, konsekutivno in šepetano | Amidas</title>
{fonts}
{style}
{css}
</head>
<body>
<div class="rt" data-theme="light" style="min-height:100vh;display:flex;flex-direction:column;background:#fff;color:var(--ink);overflow:hidden">
{menu}<main style="flex:1 0 auto">{body}</main>
{footer}
</div>
{script}
</body>
</html>
'''
os.makedirs('site/tolmacenje', exist_ok=True)
open('site/tolmacenje/index.html', 'w', encoding='utf-8').write(page)

text = re.sub(r'<[^>]+>', ' ', body.replace(header, ''))
print('besed v vsebini:', len(text.split()))
import subprocess, sys
subprocess.run([sys.executable, '-X', 'utf8', 'tools/seo_oznake.py'], check=True)
