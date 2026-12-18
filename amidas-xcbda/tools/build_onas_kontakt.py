# -*- coding: utf-8 -*-
"""Zgradi strani /o-nas/ in /kontakt/ iz sloga, glave in noge naslovnice (site/index.html).
Podatki so samo tisti, ki so že na naslovnici in v nogi. Slog prevzame iz tools/build_tolmacenje.py.
Zagon iz mape amidas-xcbda (po build_tolmacenje.py in build_storitve.py):
    python -X utf8 tools/build_onas_kontakt.py"""
import os, re, urllib.parse

src = open('site/index.html', encoding='utf-8').read()
tol = open('tools/build_tolmacenje.py', encoding='utf-8').read()


def cut(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i) + len(b)]


style = cut(src, '<style>', '</style>')
menu = cut(src, '<div class="mm"', '<main')[:-len('<main')].replace('href="#', 'href="/#')
header = cut(src, '<header', '</header>').replace('href="#"', 'href="/"').replace('href="#', 'href="/#')
footer = cut(src, '<footer', '</footer>')
css = cut(tol, "css = '''", "</style>'''")[len("css = '''"):-3]
script = cut(tol, "script = '''", "</script>'''")[len("script = '''"):-3]
fonts = re.search(r'<link rel="preconnect".*?display=swap">', src, re.S).group(0)

more_css = '''<style>
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:28px 24px;text-align:center}
.facts b{display:block;font-weight:800;font-size:clamp(40px,6vw,58px);letter-spacing:-.03em;line-height:1;color:#1A1919}
.facts span{display:block;margin-top:8px;font-size:16px;color:var(--ink)}
.cards a{color:var(--link)}
.card p{margin:0 0 8px}
.card .big{font-size:20px;font-weight:600;color:var(--ink)}
.card .big a{color:var(--ink);text-decoration:none}
.card .big a:hover{text-decoration:underline}
.names{display:flex;flex-wrap:wrap;gap:12px 14px;margin:0;padding:0;list-style:none}
.names li{background:#F3F3F3;border-radius:999px;padding:10px 20px;font-weight:600;color:var(--ink);margin:0}
.tn ul{padding-left:22px;margin:0 0 16px}
</style>'''

foot_onas = footer.replace('href="/o-nas/"', 'href="/o-nas/" aria-current="page"')
foot_kontakt = footer.replace('href="/kontakt/"', 'href="/kontakt/" aria-current="page"')

MAIL = 'mailto:amidas@amidas.si?subject=' + urllib.parse.quote('Povpraševanje')


def quote(company):
    """Mnenje stranke dobesedno z naslovnice."""
    i = src.index('>' + company + '<')
    t = re.sub(r'<[^>]+>', '\n', src[i + 1:i + 2500])
    name, text, person = [x.strip() for x in t.split('\n') if x.strip()][:3]
    assert name == company and len(text) > 40, company
    return (f'<section class="sec alt"><div class="tw"><blockquote>»{text}«'
            f'<footer>{person}, {company}</footer></blockquote></div></section>')


def write(slug, title, desc, body, foot):
    html = f'''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<title>{title} | Amidas</title>
{fonts}
{style}
{css}
{more_css}
</head>
<body>
<div class="rt" data-theme="light" style="min-height:100vh;display:flex;flex-direction:column;background:#fff;color:var(--ink);overflow:hidden">
{menu}<main style="flex:1 0 auto">{body}</main>
{foot}
</div>
{script}
</body>
</html>
'''
    os.makedirs('site/' + slug, exist_ok=True)
    open(f'site/{slug}/index.html', 'w', encoding='utf-8').write(html)
    print(slug, 'besed:', len(re.sub(r'<[^>]+>', ' ', body.replace(header, '')).split()))


# ------------------------------------------------------------------ O NAS
onas = f'''
<div class="hero"><div class="tw">{header}
<div class="hg"><div>
<div class="ey" style="margin-bottom:14px">O nas</div>
<h1>35 let prevajamo za slovensko gospodarstvo in državo</h1>
<p>Amidas je prevajalsko podjetje iz Ljubljane. Ustanovili smo ga leta 1991 kot prvo zasebno prevajalsko podjetje v Sloveniji.</p>
<div class="btns"><a class="pill dkp" href="/kontakt/">Kontakt →</a><a class="pill" href="/storitve/">Naše storitve</a></div>
</div>
<img class="hi" src="/img/968b610ef28b842c7e202527719dcd43.jpg" alt="Dva sodelavca ob računalniku v pisarni">
</div></div></div>

<section class="sec"><div class="tw"><div class="tn">
<h2>Naša zgodba</h2>
<p>Leta 1991 smo začeli kot prvo zasebno prevajalsko podjetje v Sloveniji. Od takrat prevajamo, lektoriramo, tolmačimo in opravljamo sodne prevode za podjetja in javne ustanove.</p>
<p>Danes smo soustanovitelji evropskega združenja Eulogia, naša direktorica pa predseduje Združenju prevajalskih podjetij Slovenije. Delo opravlja mreža več kot 300 preverjenih prevajalcev in lektorjev, ki skupaj pokrijejo več kot 60 jezikov.</p>
</div></div></section>

<section class="sec alt"><div class="tw">
<div class="facts">
<div><b>35</b><span>let izkušenj</span></div>
<div><b>300+</b><span>preverjenih prevajalcev in lektorjev</span></div>
<div><b>6.357</b><span>naročil letos</span></div>
<div><b>2</b><span>delovni uri do ponudbe</span></div>
</div></div></section>

<section class="sec"><div class="tw">
<h2>Kako delamo</h2>
<div class="cards">
<article class="card"><h3>Standardi ISO</h3><p>Postopki so urejeni po standardih ISO 9001 in ISO 17100, njihovo izvajanje pa preverja Bureau Veritas.</p></article>
<article class="card"><h3>Ena kontaktna oseba</h3><p>Od povpraševanja do zaključka naročila vas vodi ena oseba, ne glede na jezik in število storitev.</p></article>
<article class="card"><h3>Zaupnost podatkov</h3><p>Pogodba o zaupnosti (NDA) velja za vsa naročila, osebne podatke pa obdelujemo skladno z GDPR.</p></article>
<article class="card"><h3>Redno sodelovanje</h3><p>Za redne naročnike in večje projekte se dogovorimo za ugodnejše cene in prednostno obravnavo.</p></article>
</div></div></section>

<section class="sec alt"><div class="tw">
<h2>Zaupajo nam</h2>
<ul class="names">
<li>Festival Ljubljana</li><li>Pokrajinski muzej Celje</li><li>Postojnska jama d.d.</li><li>Telekom Slovenije</li><li>Fraport Slovenija</li><li>Kozmetika Afrodita d.o.o.</li>
</ul>
<p style="margin-top:22px">Več o tem, kaj o nas pravijo stranke, preberite na <a href="/storitve/#zgodbe-strank">strani Storitve</a>.</p>
</div></section>

{quote('Telekom Slovenije')}

<div class="band"><div class="tw">
<h2>Povejte, kaj potrebujete. Ponudbo prejmete v 2 delovnih urah.</h2>
<div class="btns"><a class="pill pw" href="/kontakt/">Kontakt</a><a href="tel:+38613009680" style="color:#fff;font-weight:800;font-size:18px">+386 1 300 96 80</a></div>
</div></div>
'''
write('o-nas', 'O nas: prvo zasebno prevajalsko podjetje',
      'Amidas je prevajalsko podjetje iz Ljubljane. Ustanovljeno leta 1991 kot prvo zasebno prevajalsko podjetje v Sloveniji, standarda ISO 9001 in ISO 17100.',
      onas, foot_onas)

# ---------------------------------------------------------------- KONTAKT
MAP = 'https://www.openstreetmap.org/search?query=' + urllib.parse.quote('Ukmarjeva ulica 2, Ljubljana')
kontakt = f'''
<div class="hero"><div class="tw">{header}
<div class="hg"><div>
<div class="ey" style="margin-bottom:14px">Kontakt</div>
<h1>Pišite nam ali pokličite</h1>
<p>Povejte, kaj potrebujete. Ponudbo prejmete v 2 delovnih urah, brezplačno in brez obveznosti.</p>
<div class="btns"><a class="pill dkp" href="{MAIL}">Povpraševanje →</a><a class="pill" href="tel:+38613009680">+386 1 300 96 80</a></div>
</div>
<img class="hi" src="/img/948d43640c9879286ab42b7c15cf6b63.jpg" alt="Ekipa podjetja Amidas v pisarni">
</div></div></div>

<section class="sec"><div class="tw">
<h2 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">Kako nas dosežete</h2>
<div class="cards">
<article class="card"><h3>Telefon</h3><p class="big"><a href="tel:+38613009680">+386 1 300 96 80</a></p><p>Pon–pet 8–17</p></article>
<article class="card"><h3>E-pošta</h3><p class="big"><a href="mailto:amidas@amidas.si">amidas@amidas.si</a></p><p>Dokument ali opis projekta pošljite kar po e-pošti.</p></article>
<article class="card"><h3>Naslov</h3><p class="big">AMIDAS d.o.o.</p><p>Ukmarjeva ulica 2<br>1000 Ljubljana<br>Vhod B II, 3. nadstropje</p><p><a href="{MAP}">Pokaži na zemljevidu</a></p></article>
<article class="card"><h3>Podatki podjetja</h3><p class="big">AMIDAS d.o.o.</p><p>ID za DDV SI50375431</p></article>
</div></div></section>

<section class="sec alt"><div class="tw">
<h2>Kako poteka naročilo</h2>
<ol class="steps">
<li><h3>Povpraševanje</h3><p>Pošljite dokument ali opišite, kaj potrebujete. Datotek je lahko več.</p></li>
<li><h3>Ponudba</h3><p>Ceno in rok dobite v 2 delovnih urah, brezplačno in brez obveznosti.</p></li>
<li><h3>Izvedba</h3><p>Delo opravi preverjen in izkušen strokovnjak za vaše področje.</p></li>
<li><h3>Prevzem</h3><p>Gradivo prejmete po e-pošti, prek varne povezave ali po dogovoru.</p></li>
</ol>
</div></section>

<section class="sec"><div class="tw"><div class="tn">
<h2>Kaj navedite v povpraševanju</h2>
<p>Za hitro in točno ponudbo nam sporočite:</p>
<ul>
<li>storitev, ki jo potrebujete (prevajanje, lektoriranje, tolmačenje, sodni prevod ali drugo),</li>
<li>izvorni in ciljni jezik,</li>
<li>obseg (število strani ali dolžino posnetka) in dokument ali besedilo, če ga imate,</li>
<li>želeni rok in namen prevoda.</li>
</ul>
<p>Če česa še ne veste, pišite ali pokličite. Skupaj bomo našli pravo rešitev.</p>
</div></div></section>

<div class="band"><div class="tw">
<h2>Potrebujete ponudbo? Pošljite dokument ali opis projekta, ostalo uredimo mi.</h2>
<div class="btns"><a class="pill pw" href="{MAIL}">Povpraševanje</a><a href="tel:+38613009680" style="color:#fff;font-weight:800;font-size:18px">+386 1 300 96 80</a></div>
</div></div>
'''
write('kontakt', 'Kontakt: povpraševanje in ponudba za prevajanje',
      'Kontakt Amidas d.o.o., Ukmarjeva ulica 2, Ljubljana. Telefon +386 1 300 96 80, amidas@amidas.si. Ponudbo prejmete v 2 delovnih urah.',
      kontakt, foot_kontakt)
import subprocess, sys
subprocess.run([sys.executable, '-X', 'utf8', 'tools/seo_oznake.py'], check=True)
