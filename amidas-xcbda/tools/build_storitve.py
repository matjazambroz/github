# -*- coding: utf-8 -*-
"""Zgradi podstrani storitev iz sloga, glave in noge naslovnice (site/index.html).
Slog in skripto prevzame iz tools/build_tolmacenje.py.
Zagon iz mape amidas-xcbda: python tools/build_storitve.py"""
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


def quote(company):
    """Mnenje stranke dobesedno z naslovnice."""
    i = src.index('>' + company + '<')
    t = re.sub(r'<[^>]+>', '\n', src[i + 1:i + 2500])
    name, text, person = [x.strip() for x in t.split('\n') if x.strip()][:3]
    assert name == company and len(text) > 40, company
    return (f'<section class="sec alt"><div class="tw"><blockquote>»{text}«'
            f'<footer>{person}, {company}</footer></blockquote></div></section>')


def cards(items):
    return '<div class="cards">' + ''.join(
        f'<article class="card"><h3>{h}</h3>{p}</article>' for h, p in items) + '</div>'


def table(head, rows):
    return ('<div class="scroll"><table><thead><tr>' +
            ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>' +
            ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) +
            '</tbody></table></div>')


def page(slug, name, title, desc, h1, lead, subject, main_h2, main, text, steps, tail, faq, company, cta):
    mail = 'mailto:amidas@amidas.si?subject=' + urllib.parse.quote('Povpraševanje za ' + subject)
    foot = footer.replace(f'href="/{slug}/"', f'href="/{slug}/" aria-current="page"')
    steps_html = ''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in steps)
    faq_html = ''.join(f'<details name="faq"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faq))
    body = f'''
<div class="hero"><div class="tw">{header}
<div class="hg"><div>
<div class="ey" style="margin-bottom:14px"><a href="/storitve/" style="text-decoration:none">Storitve</a> / {name}</div>
<h1>{h1}</h1>
<p>{lead}</p>
<div class="btns"><a class="pill dkp" href="{mail}">Povpraševanje →</a><a class="pill" href="tel:+38613009680">+386 1 300 96 80</a></div>
</div>
<img class="hi" src="/img/948d43640c9879286ab42b7c15cf6b63.jpg" alt="Ekipa podjetja Amidas v pisarni">
</div></div></div>

<section class="sec"><div class="tw">
<h2>{main_h2}</h2>
{main}
</div></section>

<section class="sec alt"><div class="tw"><div class="tn">
{text}
</div></div></section>

<section class="sec"><div class="tw">
<style>.stp h2{{text-align:center;font-size:clamp(30px,5vw,48px);margin-bottom:40px}}.stp .steps{{grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:40px 24px;text-align:center}}
.stp .steps li{{display:flex;flex-direction:column;align-items:center;gap:10px}}.stp .steps li:before{{width:104px;height:104px;font-size:48px;color:#fff;margin-bottom:8px}}
.stp .steps li:nth-child(1):before{{background:#00ADEF}}.stp .steps li:nth-child(2):before{{background:#80CC28}}.stp .steps li:nth-child(3):before{{background:#EC008C}}.stp .steps li:nth-child(4):before{{background:#F1511B}}
.stp .steps h3{{margin:0}}.stp .steps p{{margin:0}}</style>
<div class="stp"><h2>Kako poteka naročilo</h2>
<ol class="steps">{steps_html}</ol></div>
<div class="tn" style="margin-top:36px">
{tail}
</div>
</div></section>

{quote(company) if company else ''}

<section class="sec"><div class="tw"><div class="faqs">
<style>.faqs{{max-width:1000px;margin:0 auto}}.faqs h2{{text-align:center;font-size:clamp(30px,5vw,48px);margin-bottom:32px}}
.faqs summary{{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px}}.faqs summary::-webkit-details-marker{{display:none}}
.faqs summary::after{{content:'+';flex:0 0 auto;width:34px;height:34px;border-radius:50%;background:#00ADEF;color:#1A1919;display:flex;align-items:center;justify-content:center;font-size:22px;line-height:1;font-weight:400}}
.faqs details[open] summary::after{{content:'–'}}.faqs details p{{padding:0 0 24px;margin:0}}</style>
<h2>Pogosta vprašanja</h2>
{faq_html}
</div></div></section>

<div class="band"><div class="tw">
<h2>{cta}</h2>
<div class="btns"><a class="pill pw" href="{mail}">Povpraševanje</a><a href="tel:+38613009680" style="color:#fff;font-weight:800;font-size:18px">+386 1 300 96 80</a></div>
</div></div>
'''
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
    plain = re.sub(r'<[^>]+>', ' ', body.replace(header, ''))
    print(slug, 'besed:', len(plain.split()))


OFFER = ('Ponudba', 'Ceno in rok prejmete v 2 delovnih urah, brezplačno in brez obveznosti.')
NDA = ('Ali podpisujete pogodbo o zaupnosti?',
       'Da. Pogodba o zaupnosti (NDA) velja za vsa naročila, osebne podatke pa obdelujemo skladno z GDPR.')

# ---------------------------------------------------------------- PREVAJANJE
page(
    'prevajanje', 'Prevajanje',
    'Prevajanje: prevajalsko podjetje v Ljubljani',
    'Prevajanje strokovnih besedil in dokumentov v več kot 60 jezikov. Prevajalsko podjetje iz Ljubljane, standarda ISO 9001 in ISO 17100.',
    'Prevajanje besedil in dokumentov v več kot 60 jezikov',
    'Amidas je prevajalsko podjetje iz Ljubljane. Od leta 1991 prevajamo za podjetja in javne ustanove: pogodbe, letna poročila, navodila za uporabo, spletne strani in marketinška besedila. Prevode praviloma opravijo naravni govorci ciljnega jezika.',
    'prevajanje',
    'Kaj prevajamo?',
    cards([
        ('Pravna in uradna besedila', '<p>Pogodbe, splošni pogoji, razpisna dokumentacija, akti in dokumentacija EU. Če potrebujete prevod z uradno veljavo, naročite <a href="/sodni-prevodi/">sodni prevod</a>.</p>'),
        ('Finančna besedila', '<p>Letna poročila, računovodski izkazi, gradiva za skupščine in druga besedila, pri katerih morajo biti izrazi in številke dosledni.</p>'),
        ('Tehnična dokumentacija', '<p>Navodila za uporabo, priročniki, tehnični listi in uporabniški vmesniki. Terminologijo uskladimo z vašo, da je enaka v vseh dokumentih.</p>'),
        ('Marketing in turizem', '<p>Spletne strani, katalogi, letaki, oglasi in besedila za razstave. Kadar gre za nagovor tujega trga, predlagamo <a href="/lokalizacija/">lokalizacijo</a>.</p>'),
    ]),
    '''<h2>Prevajalsko podjetje ali posamezen prevajalec?</h2>
<p>Za krajše enkratno besedilo v enem jeziku je dovolj en prevajalec. Ko pa je jezikov več, je rok kratek ali se besedila ponavljajo iz leta v leto, je pomembno, da nekdo skrbi za celoto. Pri nas vas od povpraševanja do prevzema vodi ena kontaktna oseba, delo pa opravi mreža več kot 300 preverjenih prevajalcev in lektorjev.</p>
<p>Obsežnejša besedila lahko razdelimo med več strokovnjakov. Skupna terminologija in pomnilnik prevodov poskrbita, da besedilo ostane enotno, že prevedenih delov pa naslednjič ni treba prevajati na novo.</p>
<h2 style="margin-top:44px">Kako skrbimo za kakovost</h2>
<p>Postopki so urejeni po standardih ISO 9001 in ISO 17100 za prevajalske storitve, njihovo izvajanje pa preverja Bureau Veritas. Vsak prevod gre skozi roke najmanj treh oseb, preden ga prejmete.</p>
<h2 style="margin-top:44px">Jeziki</h2>
<p>Pokrivamo več kot 60 jezikov, predvsem evropskih. Pogosto prevajamo iz slovenščine v angleščino in nemščino, v slovenščino ter v jezike Balkana. Za redkejši jezik preverimo razpoložljivost prevajalca, preden potrdimo rok.</p>''',
    [('Povpraševanje', 'Pošljite dokument ali opis besedila, jezike in želeni rok. Datotek je lahko več.'), OFFER,
     ('Prevod in pregled', 'Prevajalec, ki pozna področje, prevede besedilo, nato ga pregledamo.'),
     ('Prevzem', 'Prevod prejmete po e-pošti, prek varne povezave ali po dogovoru.')],
    '''<h2>Kako pripravite besedilo za prevod</h2>
<p>Nekaj drobnih stvari skrajša rok in zniža možnost popravkov:</p>
<ul>
<li>pošljite izvirno datoteko (npr. Word), ne le skeniranega PDF-ja;</li>
<li>priložite pretekle prevode, slovar ali seznam izrazov, če jih imate;</li>
<li>povejte, komu je besedilo namenjeno in kje bo objavljeno;</li>
<li>napišite, ali potrebujete britansko ali ameriško angleščino;</li>
<li>spremembe izvirnika sporočite čim prej.</li>
</ul>''',
    [('Koliko stane prevajanje?', 'Cena je odvisna od jezikov, obsega, zahtevnosti, oblike datoteke in roka. Pošljite dokument in pripravimo ponudbo.'),
     ('Kako hitro bom prejel prevod?', 'Običajno opravimo 8 strani na delovni dan. Pri obsežnejših besedilih in krajših rokih delo razdelimo med več strokovnjakov. Točen rok je naveden v ponudbi.'),
     ('Ali lahko prevajate strojno?', 'Da, kadar je besedilo za to primerno. Takrat strojni prevod pregleda in popravi usposobljen prevajalec. Več preberite pod <a href="/strojno-prevajanje/">urejanje strojnih prevodov</a>.'),
     NDA],
    'Postojnska jama d.d.',
    'Imate besedilo za prevod? Pošljite ga in v 2 delovnih urah prejmete ponudbo.')

# ---------------------------------------------------------------- SODNI PREVODI
page(
    'sodni-prevodi', 'Sodni prevodi',
    'Sodni prevodi: sodno overjen prevod listin v Ljubljani',
    'Sodno overjeni prevodi listin, spričeval in pogodb za sodišča, notarje in upravne organe. Za začetek zadošča sken, ponudbo prejmete v 2 delovnih urah.',
    'Sodni prevodi: sodno overjen prevod dokumenta',
    'Sodišče, notar, upravni organ ali tuja ustanova navadnega prevoda pogosto ne sprejme. Takrat dokument prevede in overi sodni tolmač. Pošljite sken, ponudbo pa prejmete v 2 delovnih urah, brezplačno in brez obveznosti.',
    'sodni prevod',
    'Kateri dokumenti potrebujejo sodni prevod?',
    cards([
        ('Osebne listine', '<p>Izpiski iz matičnega registra o rojstvu, poroki in smrti, potrdila o državljanstvu, o nekaznovanosti in o stalnem bivališču.</p>'),
        ('Izobrazba in delo', '<p>Diploma, spričevala, priloga k diplomi in potrdila o zaposlitvi za nostrifikacijo, vpis ali delo v tujini.</p>'),
        ('Podjetja', '<p>Izpisi iz poslovnega oziroma sodnega registra, pogodbe, pooblastila, akti družbe in dokumentacija za javne razpise v tujini.</p>'),
        ('Sodni postopki', '<p>Tožbe, sodbe, sklepi, izvedenska mnenja in druge listine za sodišča, tožilstva in odvetniške pisarne.</p>'),
    ]) +
    '<p style="margin-top:24px">Niste prepričani, ali vaš dokument potrebuje sodni prevod? Vprašajte ustanovo, ki ga bo prejela, ali nam pošljite sken in povejte, kje ga boste uporabili.</p>',
    '''<h2>Kaj je sodno overjen prevod?</h2>
<p>Sodno overjen prevod je prevod listine, ki ga opravi sodni tolmač, imenovan za določen jezik, in ga overi z izjavo o ujemanju z izvirnikom, podpisom in štampiljko. Zato ima uradno veljavo pri sodiščih, notarjih in upravnih organih. Pogovorno mu rečemo tudi sodni, uradni ali overjeni prevod.</p>
<h2 style="margin-top:44px">Kako je videti overjen prevod?</h2>
<p>Po <a href="https://gov.si/assets/ministrstva/MP/DOZPU/SICT/Strokovni-svet-/Splosne-smernice/Splosne-smernice_sodno-tolmacene-in-prevodi.pdf" rel="noopener">smernicah ministrstva za pravosodje</a> je prevod po obliki enak izvirniku: ohrani tabele, poudarke in postavitev. Žige, podpise in rokopisne opombe z izvirnika tolmač zapiše v oglatih oklepajih, da se jasno loči, kaj je v izvirniku in kaj je dodal prevajalec.</p>
<p>Pod prevodom je potrdilo tolmača z imenom, jezikom, datumom in krajem, podpisom in štampiljko. Prevod s potrdilom je z listino zvezan s tribarvno vrvico in zapečaten, zato je overjen prevod fizičen dokument.</p>
<h2 style="margin-top:44px">S čim naj bo prevod zvezan?</h2>
<p>Določi ustanova, ki ji boste prevod predali. Preden naročite, jo vprašajte, ali želi prevod z izvirnikom, overjeno kopijo ali navadno kopijo.</p>''' +
    '<style>.opt{margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}.opt>div{background:#F3F3F3;border-radius:20px;padding:22px 24px}.opt h3{font-size:20px;margin:0 0 12px}.opt dl{margin:0}.opt dt{font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:#1F2A4A;margin-top:10px}.opt dd{margin:2px 0 0;color:var(--ink2)}</style>'
    '<div class="opt">' + ''.join(f'<div><h3>Z {a}</h3><dl><dt>Dostavite</dt><dd>{b}</dd><dt>Kako</dt><dd>{c}</dd></dl></div>' for a, b, c in
          [('izvirnikom', 'izvirni dokument', 'osebno ali po pošti'),
           ('overjeno kopijo', 'overjeno kopijo', 'osebno ali po pošti'),
           ('navadno kopijo', 'razločen sken', 'po e-pošti')]) + '</div>' +
    '''<h2 style="margin-top:44px">Apostille in uporaba v tujini</h2>
<p>Apostille je potrdilo po Haaški konvenciji iz leta 1961, ki potrdi pristnost podpisa in žiga na listini, da jo priznajo tudi druge države podpisnice. Podpis in štampiljko sodnega tolmača na prevodu, namenjenem v tujino, potrjuje ministrstvo za pravosodje. Za izvirno listino poskrbi organ, ki jo je izdal, pogosto pristojno okrajno sodišče. Apostille se praviloma ne prevaja.</p>
<p>Apostille izdajo ministrstvo oziroma sodišča, ne prevajalsko podjetje. Ali ga država prejemnica zahteva in na čem, vam pove ustanova, ki bo dokument prejela.</p>
<h2 style="margin-top:44px">Kdaj sodni prevod ni potreben?</h2>
<p>Za dokument, ki ga potrebujete le za lastno razumevanje, interno rabo ali neuradno komunikacijo, navaden <a href="/prevajanje/">prevod</a> zadošča in je pogosto hitrejši. Če ustanova overitve ne zahteva, je ne potrebujete.</p>''',
    [('Povpraševanje', 'Pošljite sken dokumenta, povejte ciljni jezik in kje boste prevod uporabili.'), OFFER,
     ('Prevod in overitev', 'Sodni tolmač prevede dokument, ga zveže z listino in overi.'),
     ('Prevzem', 'Overjen prevod prevzamete osebno ali ga prejmete po pošti oziroma s kurirjem.')],
    '''<h2>Preden naročite</h2>
<ul>
<li>imena oseb in krajev napišite tako, kot so v potnem listu;</li>
<li>pošljite tudi hrbtno stran dokumenta, če so na njej žigi ali zaznamki;</li>
<li>če potrebujete apostille na izvirniku, ga pridobite pred prevodom;</li>
<li>povejte, v kateri državi in pri kateri ustanovi boste prevod uporabili;</li>
<li>povejte, do kdaj morate dokument oddati.</li>
</ul>
<p>Za ustno tolmačenje pri notarju ali na sodišču glejte stran <a href="/tolmacenje/">tolmačenje</a>. Druge storitve najdete na strani <a href="/storitve/">storitve</a>.</p>''',
    [('Koliko stane sodni prevod?', 'Cena je odvisna od jezika, obsega, vrste dokumenta in roka. Pošljite sken in ponudbo prejmete v 2 delovnih urah, brezplačno in brez obveznosti.'),
     ('Ali lahko sodni prevod dobim po e-pošti?', 'Sodno overjen prevod je fizični dokument z vrvico in štampiljko, zato ga prevzamete osebno ali po pošti. Za naročilo pa je pogosto dovolj sken.'),
     ('Ali je sodni prevod veljaven v tujini?', 'Veljavnost določi država, kjer ga boste uporabili. Nekatere države poleg sodnega prevoda zahtevajo še apostille. Vprašajte ustanovo, ki bo dokument prejela.'),
     ('Ali overjate tudi prevode, ki jih je naredil nekdo drug?', 'Sodni tolmač z izjavo jamči, da se prevod ujema z izvirnikom. Pošljite oba dokumenta in preverimo, kaj je mogoče.'),
     ('Ali sodni tolmač prevede tudi iz tujega jezika v slovenščino?', 'Da. Overjen prevod iz tujega jezika v slovenščino velja v Sloveniji, prevod v tuji jezik pa je namenjen uporabi v tujini. Pri povpraševanju navedite smer prevoda.'),
     NDA],
    None,
    'Potrebujete sodno overjen prevod? Pošljite sken dokumenta.')

# ---------------------------------------------------------------- LEKTORIRANJE
page(
    'lektoriranje', 'Lektoriranje',
    'Lektoriranje in lektura besedil',
    'Lektoriranje slovenskih, angleških in drugih tujejezičnih besedil: slovnica, pravopis, slog in terminologija. Ponudba v 2 delovnih urah.',
    'Lektoriranje slovenskih in tujih besedil',
    'Lektura odpravi napake, ki jih avtor po večkratnem branju ne vidi več. Lektoriramo slovenska, angleška in druga tujejezična besedila za podjetja, javne ustanove, založnike in raziskovalce: od letnih poročil do spletnih strani in strokovnih člankov.',
    'lektoriranje',
    'Kaj zajema lektura?',
    cards([
        ('Lektoriranje slovenskega besedila', '<p>Pravopis, slovnica, skladnja in slog. Lektor opozori na nejasna mesta in ponavljanja ter predlaga boljšo rešitev, vašega sporočila pa ne spreminja.</p>'),
        ('Lektoriranje angleškega besedila', '<p>Za angleška besedila, ki ste jih napisali sami ali jih je kdo prevedel. Posebej koristno pri člankih, predstavitvah, ponudbah in spletnih straneh za tuje trge.</p>'),
        ('Lektura prevodov', '<p>Lektor preveri prevod in po potrebi uskladi izraze z vašo terminologijo, da se bere kot izvirno besedilo.</p>'),
    ]),
    '''<h2>Jeziki lektoriranja</h2>
<p>Lektoriramo albansko, angleško, bolgarsko, bosansko, češko, dansko, francosko, italijansko, kitajsko, korejsko, madžarsko, makedonsko, nemško, nizozemsko, poljsko, portugalsko, romunsko, rusko, slovaško, slovensko, srbsko, špansko, švedsko in ukrajinsko.</p>
<h2 style="margin-top:44px">Lektor, črkovalnik ali umetna inteligenca?</h2>
<p>Programi za preverjanje besedila ujamejo tipkarske in del slovničnih napak. Težje presodijo, ali je stavek dvoumen, ali je izraz v vaši stroki pravilen in ali je slog primeren za bralca. Poleg tega lahko predlagajo popravek, ki spremeni pomen. Zato program uporabite za prvi pregled, besedilo, ki bo javno objavljeno ali podpisano, pa naj prebere lektor.</p>''' +
    table(['Besedilo', 'Na kaj smo posebej pozorni'],
          [['Letna poročila in pogodbe', 'dosledni izrazi, imena, številke in sklici'],
           ['Spletne strani in oglasi', 'jedrnatost, ton in naslovi'],
           ['Strokovni članki in zaključna dela', 'terminologija, jasnost in enotno navajanje'],
           ['Priročniki in navodila', 'nedvoumni koraki in enotno poimenovanje']]),
    [('Povpraševanje', 'Pošljite besedilo, povejte jezik, namen objave in rok.'), OFFER,
     ('Lektura', 'Lektor popravi besedilo in po potrebi doda opombe z vprašanji ali predlogi.'),
     ('Prevzem', 'Prejmete popravljeno besedilo. Če potrebujete vidne popravke (sledenje spremembam), to navedite.')],
    '''<h2>Da bo lektura hitra in uporabna</h2>
<ul>
<li>pošljite končno različico besedila, ne osnutka, ki se še spreminja;</li>
<li>priložite navodila za slog ali primer preteklega besedila;</li>
<li>označite imena, kratice in izraze, ki jih ne želite spreminjati;</li>
<li>po prelomu ali oblikovanju naročite še hiter zadnji pregled.</li>
</ul>''',
    [('Koliko stane lektoriranje?', 'Cena je odvisna od jezika, obsega, zahtevnosti besedila in roka. Pošljite besedilo in pripravimo ponudbo.'),
     ('Koliko časa traja lektura?', 'Običajno opravimo 8 strani na delovni dan. Pri obsežnejših besedilih delo razdelimo med več lektorjev. Točen rok je naveden v ponudbi.'),
     ('Ali lektorirate tudi strojno prevedena besedila?', 'Da. Za strojni prevod je praviloma potrebno več kot lektura, zato priporočamo <a href="/strojno-prevajanje/">urejanje strojnih prevodov</a>.'),
     ('Ali bo lektor spremenil moj slog?', 'Lektor popravi napake in nerodne stavke, vašega sporočila in avtorskega sloga pa ne spreminja brez razloga. Pri večjih posegih doda opombo ali predlog, o katerem odločite sami.'),
     NDA],
    'Pokrajinski muzej Celje',
    'Besedilo gre kmalu v objavo? Naj ga prej prebere lektor.')

# ---------------------------------------------------------------- UREJANJE STROJNIH PREVODOV
page(
    'strojno-prevajanje', 'Urejanje prevodov',
    'Strojno prevajanje in urejanje strojnih prevodov',
    'Strojno prevajanje s pregledom človeka: popravljanje strojnih prevodov in prevodov umetne inteligence, pomnilniki prevodov in nadzor kakovosti.',
    'Urejanje strojnih prevodov in prevodov umetne inteligence',
    'Strojni prevajalnik je hiter, odgovornosti za napake pa ne prevzame. Naši prevajalci pregledajo in popravijo strojne prevode oziroma prevode, ki jih izdela umetna inteligenca, tako da so pravilni, razumljivi in terminološko usklajeni.',
    'urejanje strojnega prevoda',
    'Kdaj se strojno prevajanje izplača?',
    cards([
        ('Velike količine', '<p>Obsežna gradiva, ki jih je treba prevesti v kratkem času, in besedila z veliko ponovitvami.</p>'),
        ('Ustaljena terminologija', '<p>Navodila, priročniki, obrazci in poročila z jasnimi stavki in stalnimi izrazi.</p>'),
        ('Omejen proračun', '<p>Kadar je pomembna predvsem pravilna in razumljiva vsebina, slog pa je drugotnega pomena.</p>'),
    ]),
    '''<h2>Kdaj raje prevod brez stroja</h2>
<p>Pri oglasih, sloganih, umetniških in literarnih besedilih ter pri dokumentih, kjer ima vsaka beseda pravne posledice, je praviloma boljša izbira <a href="/prevajanje/">prevod, ki ga od začetka opravi prevajalec</a>. Pred ponudbo pogledamo besedilo in povemo, kaj priporočamo.</p>
<h2 style="margin-top:44px">Naš postopek</h2>''' +
    table(['Korak', 'Kaj naredimo'],
          [['1. Analiza', 'pregledamo vsebino, obliko in jezik ter po potrebi uredimo strukturo dokumenta'],
           ['2. Terminologija', 'posodobimo slovar ter nastavimo glosar, pomnilnik prevodov in stopnjo formalnosti'],
           ['3. Prevod', 'najprej uporabimo pomnilnik prevodov, preostalo prevede strojni prevajalnik'],
           ['4. Urejanje', 'usposobljen prevajalec ali pregledovalec popravi strojni prevod'],
           ['5. Nadzor in dostava', 'v orodju memoQ preverimo terminologijo, slog in tehnične zahteve']]) +
    '''<h2 style="margin-top:44px">Zaupnost</h2>
<p>Besedil z zaupnimi ali osebnimi podatki ne vnašajte v brezplačne spletne prevajalnike, ne da bi prej preverili, kaj se z njimi zgodi. Pri nas za vsa naročila velja pogodba o zaupnosti.</p>''',
    [('Povpraševanje', 'Pošljite izvirnik in, če ga že imate, tudi strojni prevod.'), OFFER,
     ('Urejanje', 'Prevajalec primerja prevod z izvirnikom in ga popravi.'),
     ('Prevzem', 'Prejmete urejeno besedilo v dogovorjeni obliki.')],
    '''<h2>Imate svoj strojni prevod?</h2>
<p>Lahko ga pošljete v pregled. Najprej preverimo vzorec: če je popravkov toliko, da bi bil nov prevod hitrejši ali boljši, vam to povemo pred začetkom dela.</p>''',
    [('Ali lahko uporabim strojni prevod?', 'Za hitro razumevanje vsebine da. Za objavo, pogodbo ali navodila za uporabnike naj ga prej pregleda prevajalec.'),
     ('Je urejanje cenejše od prevoda?', 'Pogosto, a ne vedno. Odvisno je od kakovosti strojnega prevoda, jezikov in vrste besedila.'),
     ('V čem se urejanje razlikuje od lekture?', 'Lektura popravlja jezik besedila. Urejanje strojnega prevoda zajema tudi primerjavo z izvirnikom: izpuščene dele, napačen pomen in neustrezne izraze.'),
     NDA],
    'Fraport Slovenija',
    'Imate veliko besedila in malo časa? Predlagali vam bomo pravo pot.')

# ---------------------------------------------------------------- LOKALIZACIJA
page(
    'lokalizacija', 'Lokalizacija',
    'Lokalizacija spletnih strani in aplikacij',
    'Lokalizacija spletnih strani, aplikacij in programske opreme: prevod, prilagoditev trgu in preverjanje prikaza. Več kot 60 jezikov.',
    'Lokalizacija spletnih strani, aplikacij in programske opreme',
    'Lokalizacija je prevod, prilagojen trgu. Poleg jezika upoštevamo navade uporabnikov, zapis datumov, valut in enot, dolžino besedila v gumbih in ton nagovora, da vaš izdelek na tujem trgu deluje domače.',
    'lokalizacijo',
    'Kaj lokaliziramo?',
    cards([
        ('Spletne strani in trgovine', '<p>Strani, opisi izdelkov, obrazci, obvestila kupcem ter naslovi in opisi za iskalnike.</p>'),
        ('Aplikacije in programska oprema', '<p>Uporabniški vmesniki, sporočila o napakah, pomoč uporabnikom in opisi v trgovinah z aplikacijami.</p>'),
        ('Marketinška gradiva', '<p>Oglasi, slogani in kampanje, pri katerih dobeseden prevod pogosto ne deluje in je treba sporočilo napisati na novo.</p>'),
    ]),
    '''<h2>Prevod ali lokalizacija?</h2>''' +
    table(['', 'Prevod', 'Lokalizacija'],
          [['Cilj', 'zvesto prenesti vsebino', 'da uporabnik na trgu vsebino sprejme kot domačo'],
           ['Kaj se prilagodi', 'jezik in terminologija', 'tudi datumi, valute, enote, primeri in ton'],
           ['Značilna besedila', 'pogodbe, poročila, navodila', 'spletne strani, aplikacije, kampanje']]) +
    '''<h2 style="margin-top:44px">Lokalizacija in iskalniki</h2>
<p>Kupci v tujini ne iščejo nujno z dobesednim prevodom vaših izrazov. Zato pri spletnih straneh povejte, na katerih trgih želite biti vidni, in nam pošljite ključne besede, če jih že imate. Upoštevati je treba tudi naslove strani in opise, ki se prikažejo v rezultatih iskanja.</p>
<h2 style="margin-top:44px">Naravni govorci</h2>
<p>Prevode praviloma opravijo naravni govorci ciljnega jezika, ki poznajo, kako se ljudje na tem trgu v resnici izražajo.</p>''',
    [('Povpraševanje', 'Opišite izdelek, ciljne trge in obliko datotek.'), OFFER,
     ('Prevod in prilagoditev', 'Delo opravi strokovnjak za jezik in področje, po dogovorjeni terminologiji.'),
     ('Preverjanje', 'Priporočamo še pregled besedil na sami strani ali v aplikaciji, preden jih objavite.')],
    '''<h2>Kaj pripraviti</h2>
<ul>
<li>izvozite besedila v obliki, ki ohrani oznake in ključe;</li>
<li>dodajte posnetke zaslonov, da je jasno, kje se posamezen niz prikaže;</li>
<li>navedite omejitve dolžine za gumbe in menije;</li>
<li>povejte, ali uporabnike tikate ali vikate.</li>
</ul>''',
    [('Koliko stane lokalizacija?', 'Cena je odvisna od jezikov, obsega, oblike datotek in potrebnih prilagoditev. Po pregledu gradiva pripravimo ponudbo.'),
     ('V katere jezike lokalizirate?', 'Pokrivamo več kot 60 jezikov, predvsem evropskih.'),
     ('Ali lahko pozneje prevajate samo spremembe?', 'Da. Pomnilnik prevodov hrani že prevedene dele, zato pri posodobitvah prevajamo predvsem novo in spremenjeno besedilo.'),
     ('Ali je treba lokalizirati vse naenkrat?', 'Ne. Začnete lahko z najpomembnejšimi deli, na primer s prvo stranjo, ključnimi izdelki in nakupnim postopkom, ostalo pa dodate pozneje. Terminologija, ki jo določimo na začetku, ostane enaka.'),
     NDA],
    'Kozmetika Afrodita d.o.o.',
    'Vstopate na nov trg? Pripravimo vašo vsebino zanj.')

# ---------------------------------------------------------------- VSE STORITVE
COMPANIES = ['Festival Ljubljana', 'Pokrajinski muzej Celje', 'Postojnska jama d.d.',
             'Telekom Slovenije', 'Fraport Slovenija', 'Kozmetika Afrodita d.o.o.']

MAIN = [
    ('prevajanje', 'Prevajanje', 'Strokovna, pravna, finančna, tehnična in marketinška besedila v več kot 60 jezikih.'),
    ('sodni-prevodi', 'Sodni prevodi', 'Sodno overjeni prevodi listin za sodišča, notarje, upravne organe, delodajalce in šole.'),
    ('lektoriranje', 'Lektoriranje', 'Jezikovni pregled slovenskih, angleških in drugih besedil pred objavo ali oddajo.'),
    ('tolmacenje', 'Tolmačenje', 'Simultano, konsekutivno in šepetano tolmačenje v živo ali po spletu.'),
    ('strojno-prevajanje', 'Urejanje prevodov', 'Pregled in popravljanje strojnih prevodov in prevodov umetne inteligence.'),
    ('lokalizacija', 'Lokalizacija', 'Prilagoditev spletnih strani, aplikacij in programske opreme za tuje trge.'),
]

MORE = [
    ('transkripcija', 'Transkripcija', 'Zapis govora iz zvočnih in video posnetkov.',
     'Pretipkamo sestanke, intervjuje, obravnave, predavanja in druge posnetke. Po dogovoru besedilo tudi prevedemo. V povpraševanju navedite dolžino posnetka, jezik, število govorcev in ali želite dobeseden ali jezikovno urejen zapis.'),
    ('podnaslavljanje', 'Podnaslavljanje', 'Podnapisi za video vsebine v izvirnem ali tujem jeziku.',
     'Za predstavitvene in izobraževalne filme, intervjuje ter video vsebine na spletu pripravimo časovno usklajene in berljive podnapise. Sporočite dolžino videa, jezike in obliko datoteke, ki jo potrebujete.'),
    ('dtp', 'Oblikovanje in prelom (DTP)', 'Prevod v enaki postavitvi kot izvirnik.',
     'Besedila v drugih jezikih so pogosto daljša od izvirnika. Poskrbimo za prelom, tabele, slike in napise, da je prevedena brošura, katalog ali priročnik pripravljen za objavo ali tisk. Pošljite izvirne datoteke.'),
    ('korektura', 'Korektura', 'Zadnji pregled pred tiskom ali objavo.',
     'Pri korekturi iščemo tipkarske napake, manjkajoče dele, napake pri deljenju besed in druge spodrsljaje, ki nastanejo pri prelomu. Ne nadomešča lekture, temveč ji sledi.'),
    ('preverjanje-kakovosti', 'Preverjanje kakovosti prevoda', 'Ocena prevoda, ki ga je pripravil nekdo drug.',
     'Prevod primerjamo z izvirnikom in preverimo pomen, popolnost, terminologijo in jezik. Dobite pregled napak in priporočilo, ali besedilo zadošča ali potrebuje popravke.'),
    ('terminologija', 'Upravljanje terminologije', 'Enaki izrazi v vseh dokumentih in jezikih.',
     'Iz vaših besedil pripravimo slovar izrazov in ga uporabljamo pri vseh naslednjih naročilih. Koristno je za podjetja in ustanove z veliko dokumentacije in več avtorji.'),
    ('transkreacija', 'Transkreacija', 'Ustvarjalna prilagoditev oglasov in sloganov.',
     'Kadar dobeseden prevod ne deluje, sporočilo v ciljnem jeziku napišemo na novo, z istim namenom in tonom. Primerno za slogane, kampanje in imena izdelkov.'),
    ('snemanje', 'Zvočni posnetki', 'Posnetki besedil v tujih jezikih.',
     'Za predstavitve, vodnike in video vsebine lahko pripravimo zvočni posnetek besedila. Sporočite jezik, dolžino besedila in namen uporabe, da preverimo možnosti.'),
    ('razpisna-dokumentacija', 'Prevajanje razpisne dokumentacije', 'Razpisi, ponudbe in dokazila, pripravljeni do roka za oddajo.',
     'Prevajamo objave razpisov, navodila ponudnikom, tehnične specifikacije, ponudbe, izjave, reference in dokazila. Pravne, finančne in tehnične izraze uskladimo, ohranimo strukturo, tabele in obrazce izvirnika ter po potrebi dodamo sodne prevode prilog.'),
    ('seo', 'SEO optimizacija vsebin', 'Besedila, ki jih razumejo ljudje in iskalniki.',
     'Obstoječa ali nova spletna besedila uredimo tako, da jasno odgovarjajo na vprašanja uporabnikov: naslove, opise, strukturo in ključne izraze. Pri večjezičnih straneh ključnih besed ne prevajamo dobesedno, temveč jih prilagodimo posameznemu trgu.'),
    ('svetovanje', 'Jezikovno svetovanje', 'Kako urediti prevajanje in večjezično komunikacijo.',
     'Pregledamo vaša besedila, postopke in potrebe ter predlagamo, kje je nujen strokovni prevod in kje zadošča drugačen postopek. Pomagamo pri terminologiji, pomnilnikih prevodov, nadzoru kakovosti in pripravi zahtev za jezikovne projekte.'),
]

more_css = '''<style>
.card{display:flex;flex-direction:column;align-items:flex-start}
.card p{flex:1 0 auto}
.more{background:#fff;border:2px solid var(--line);border-radius:24px;padding:28px 26px}
.more h3{font-size:22px;margin-bottom:10px}
.more details{background:none;padding:0;margin:0}
.more summary{display:inline-block;list-style:none;font-size:16px;padding:10px 22px;border:2px solid #1A1919;border-radius:999px}
.more summary::-webkit-details-marker{display:none}
.more details p{margin-top:16px}
.mg{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;align-items:start}
.st{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px}
.st blockquote{background:#F3F3F3;border-radius:24px;padding:30px 28px;margin:0;font-size:17px;text-align:left}
</style>'''

faq = [
    ('Kako hitro prejmem ponudbo?', 'Ponudbo s ceno in rokom prejmete v 2 delovnih urah, brezplačno in brez obveznosti.'),
    ('Koliko časa traja izvedba?', 'Pri prevajanju in lektoriranju običajno opravimo 8 strani na delovni dan, pri obsežnejših besedilih in krajših rokih delo razdelimo med več strokovnjakov. Pri tolmačenju in drugih storitvah se o terminu in roku dogovorimo vnaprej.'),
    ('Katere jezike pokrivate?', 'Več kot 60 jezikov, predvsem evropskih. Pri posamezni storitvi in redkejšem jeziku najprej preverimo razpoložljivost.'),
    ('Ali lahko združim več storitev v enem naročilu?', 'Da. Na primer prevod, lekturo in prelom. Vodi vas ena kontaktna oseba.'),
    NDA,
    ('Po katerih standardih delate?', 'Postopki so urejeni po standardih ISO 9001 in ISO 17100, njihovo izvajanje pa preverja Bureau Veritas.'),
    ('Ne vem, katero storitev potrebujem. Kaj naredim?', 'Pošljite besedilo ali opišite, kaj želite doseči. Predlagali vam bomo ustrezno storitev.'),
]

stories = ''.join(re.search(r'<blockquote>.*?</blockquote>', quote(c), re.S).group(0) for c in COMPANIES)
main_cards = cards([(n, f'<p>{d}</p><a class="pill dkp" href="/{s}/" aria-label="Več o storitvi {n}">Več o storitvi</a>') for s, n, d in MAIN])
more_cards = '<div class="mg">' + ''.join(
    f'<article class="more" id="{s}"><h3>{n}</h3><p>{d}</p><details><summary>Več o storitvi</summary><p>{long}</p>'
    f'<a href="mailto:amidas@amidas.si?subject={urllib.parse.quote("Povpraševanje: " + n)}">Povpraševanje →</a></details></article>'
    for s, n, d, long in MORE) + '</div>'
faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
mail = 'mailto:amidas@amidas.si?subject=' + urllib.parse.quote('Povpraševanje')

body = f'''
<div class="hero"><div class="tw">{header}
<div class="hg"><div>
<div class="ey" style="margin-bottom:14px">Storitve</div>
<h1>Vse jezikovne storitve na enem mestu</h1>
<p>Od prevoda pogodbe do tolmača na konferenci in podnapisov za video. Izberite storitev in s klikom na »Več o storitvi« preberite, kaj zajema in kako poteka.</p>
<div class="btns"><a class="pill dkp" href="{mail}">Povpraševanje →</a><a class="pill" href="#zgodbe-strank">Zgodbe strank</a><a class="pill" href="#pogosta-vprasanja">Pogosta vprašanja</a></div>
</div>
<img class="hi" src="/img/948d43640c9879286ab42b7c15cf6b63.jpg" alt="Ekipa podjetja Amidas v pisarni">
</div></div></div>

<section class="sec"><div class="tw"><h2>Glavne storitve</h2>{main_cards}</div></section>

<section class="sec alt"><div class="tw"><h2>Dodatne storitve</h2>{more_cards}
<p style="margin-top:28px">Potrebujete kaj drugega? Pošljite nam povpraševanje in poiskali bomo rešitev.</p></div></section>

<section class="sec" id="zgodbe-strank"><div class="tw"><h2>Zgodbe strank</h2><div class="st">{stories}</div></div></section>

<section class="sec alt" id="pogosta-vprasanja"><div class="tw"><div class="tn" style="margin:0 auto"><h2>Pogosta vprašanja</h2>{faq_html.replace('<details>', '<details style="background:#fff">')}</div></div></section>

<div class="band"><div class="tw">
<h2>Povejte, kaj potrebujete. Ponudbo prejmete v 2 delovnih urah.</h2>
<div class="btns"><a class="pill pw" href="{mail}">Povpraševanje</a><a href="tel:+38613009680" style="color:#fff;font-weight:800;font-size:18px">+386 1 300 96 80</a></div>
</div></div>
'''

html = f'''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Jezikovne storitve Amidas: prevajanje, sodni prevodi, lektoriranje, tolmačenje, lokalizacija, transkripcija, podnaslavljanje, DTP in drugo.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<title>Jezikovne storitve: prevajanje in lektoriranje | Amidas</title>
{fonts}
{style}
{css}
{more_css}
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
os.makedirs('site/storitve', exist_ok=True)
open('site/storitve/index.html', 'w', encoding='utf-8').write(html)
print('storitve besed:', len(re.sub(r'<[^>]+>', ' ', body.replace(header, '')).split()))
import subprocess, sys
subprocess.run([sys.executable, '-X', 'utf8', 'tools/seo_oznake.py'], check=True)
