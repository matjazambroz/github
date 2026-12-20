"""Gradi /espell/: kopija naslovnice v slogu espell.com (barve, pisava, razporeditev).

Besedila, logotipe, zgodbe in vprašanja vzame iz site/index.html (nič ročno).
Slike (webp) so v site/espell/img in so z espell.com: samo za interni predogled.
Zagon: python -X utf8 tools/build_espell.py
"""
import re, html, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
S = (R / 'site/index.html').read_text(encoding='utf-8')
txt = lambda x: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x))).strip()
esc = html.escape

# --- logotipi iz naslovnice
lg = re.search(r'<ul[^>]*>(?:(?!</ul>).)*data-n=.*?</ul>', S, flags=re.S).group(0)
LOGOS = re.findall(r'<li[^>]*data-n="([^"]*)"[^>]*>.*?<img[^>]*src="([^"]+)"', lg, flags=re.S)
assert len(LOGOS) == 25, len(LOGOS)

# --- zgodbe
zg = re.search(r'<section id="zgodbe".*?</section>', S, flags=re.S).group(0)
STORIES = []
for b in zg.split('class="sl"')[1:]:
    h = re.search(r'<h3[^>]*>(.*?)</h3>', b, flags=re.S)
    p = re.search(r'<p[^>]*>(.*?)</p>', b, flags=re.S)
    who = re.findall(r'font-size: ?16px[^>]*>(.*?)</div>', b, flags=re.S)
    if h and p and who:
        STORIES.append((txt(h.group(1)), txt(p.group(1)), txt(who[-1])))
assert len(STORIES) >= 2, STORIES

# --- vprašanja
fq = re.search(r'<section id="faq".*?</section>', S, flags=re.S).group(0)
QS = [txt(m) for m in re.findall(r'<button type="button" aria-expanded[^>]*>\s*<span><span class="sc-interp">(.*?)</span>', fq, flags=re.S)]
import json
ANS = [txt(x) for x in json.JSONDecoder().raw_decode(S[S.index('FAQ=') + 4:])[0]]
assert len(QS) == len(ANS) >= 5, (len(QS), len(ANS))
FAQ = list(zip(QS, ANS))

SERV = [('Urejanje prevodov', 'Pregled in popravljanje strojnih prevodov oz. prevodov, ki jih izdela umetna inteligenca.', '/strojno-prevajanje/'),
        ('Lokalizacija', 'Prilagoditev prevodov za tuje trge: spletne strani, aplikacije, programska oprema.', '/lokalizacija/'),
        ('Prevajanje', 'Prevodi strokovnih besedil z upoštevanjem vaše terminologije in visoko natančnostjo.', '/prevajanje/'),
        ('Sodni prevodi', 'Sodno overjeni prevodi dokumentov za sodišča, notarje in upravne organe.', '/sodni-prevodi/'),
        ('Lektoriranje', 'Jezikovni pregled za brezhibno komunikacijo, kjer si ne želite napak in zdrsov.', '/lektoriranje/'),
        ('Tolmačenje', 'Tolmačenje v živo ali po spletu za konference, pogajanja in poslovna srečanja.', '/tolmacenje/')]
for n, d, _ in SERV:
    assert n in S and d in S, n  # besedila so z naslovnice

PAN = [('Javni sektor in državni organi', 'javni-sektor', 'Zanesljiv dobavitelj za ministrstva, urade, sodišča in javne zavode. Pripravimo vse, kar potrebujete za presojo, razpise in redna naročila.'),
       ('Industrija in energetika', 'industrija', 'Tehnična besedila, prevedena s poznavanjem stroke. Prevaja prevajalec, ki pozna stroko in ga izberemo glede na vaše besedilo.'),
       ('Turizem, kultura in dogodki', 'turizem', 'Besedila in tolmačenje za goste, obiskovalce in nastopajoče. Muzeji, festivali in turistične ustanove nam zaupajo prevode in lektoriranje.'),
       ('Finance in zavarovalništvo', 'finance', 'Zaupni dokumenti, prevedeni dosledno in varno. Prevodi pogodb, poročil in dokumentacije z enotno terminologijo.'),
       ('Izobraževanje in znanost', 'znanost', 'Znanstvena in izobraževalna besedila na ravni stroke. Prevajamo in lektoriramo za fakultete, inštitute in raziskovalne projekte.'),
       ('Marketing in komunikacije', 'marketing', 'Besedila, ki v vsakem jeziku zvenijo kot vaša blagovna znamka. Naravni govorci ciljnega jezika sporočilo prilagodijo trgu, ne le prevedejo besed.'),
       ('Pravne službe, odvetništvo', 'pravo', 'Zanesljivi prevodi za pravne službe in odvetništvo. Za odvetniške pisarne prevajajo prevajalci, ki poznajo pravno terminologijo.')]
for n, _, d in PAN:
    assert n in S, n
    assert d.split('. ')[0] in S, d

PAN.append(('Tehnologija in komunikacije', 'tehnologija', 'Digitalne platforme, komunikacijske storitve in pametne naprave potrebujejo večjezično vsebino, ki deluje naravno v vsakem jeziku. Pomagamo pri lokalizaciji, prevodih in jezikovnem nadzoru kakovosti.'))

STEPS = [('Povpraševanje', 'Naložite dokument ali opišite, kaj potrebujete. Datotek je lahko več.'),
         ('Ponudba', 'Ceno in rok dobite v 2 delovnih urah, brezplačno in brez obveznosti.'),
         ('Izvedba', 'Delo opravi preverjen in izkušen strokovnjak za vaše področje.'),
         ('Prevzem', 'Gradivo prejmete po e-pošti, prek varne povezave ali po dogovoru.')]
for a, b in STEPS:
    assert b in S, b

FACTS = [('35', 'let izkušenj'), ('300+', 'preverjenih prevajalcev in lektorjev'), ('6.357', 'naročil letos'), ('2', 'delovni uri do ponudbe')]
for a, b in FACTS:
    assert b in S, b

BLOG = [('blog-1', 'Tolmačenje', 'Tolmačenje: kako se pripraviti na konferenco', 'Katero tolmačenje izbrati, kaj poslati tolmaču vnaprej, kakšne kabine in opremo potrebujete ter kontrolni seznam za organizatorje.', '/espell/blog/tolmacenje-priprava-na-konferenco/'),
        ('blog-2', 'Lektoriranje', 'Lektoriranje: zakaj ga ne preskočite pred objavo', 'Kaj lektor popravi, kdaj zadošča avtomatsko preverjanje in kdaj ne, ter kaj poslati lektorju, da bo delo hitro in natančno.', '/espell/blog/lektoriranje-pred-objavo/'),
        ('blog-3', 'Prevajanje', 'Prevajanje strokovnih besedil: kaj pripraviti vnaprej', 'Kontrolni seznam za naročnike: končna različica, izvorne datoteke, slovar izrazov, predhodni prevodi in dobro opisan namen besedila.', '/espell/blog/prevajanje-strokovnih-besedil-priprava/')]

LOGO_IMG = '/img/47369c18e4621c0bbcc7910cc98900e4.svg'
ARR = '<span class="ico ico-angle-right"></span>'

CSS = r"""
:root{--bg:#fff;--txt:#211d1e;--pri:#7a4bc0;--hvr:#5f3699;--btn:#7a4bc0;--btnh:#5f3699;--card:#f7f7f7;--lp:#eee6ff;--brd:#ccc;--dim:#595857;--dark:#211d1e;--panel:#fff;--panelt:#7a4bc0;--logobg:transparent;--pad:2rem;color-scheme:light}
[data-theme="dark"]{--bg:#151213;--txt:#f3eff1;--pri:#b794ee;--hvr:#cdb0ff;--card:#231f20;--lp:#2b2340;--brd:#403a3c;--dim:#bdb7ba;--panel:#231f20;--panelt:#cdb0ff;--logobg:#fff;color-scheme:dark}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#151213;--txt:#f3eff1;--pri:#b794ee;--hvr:#cdb0ff;--card:#231f20;--lp:#2b2340;--brd:#403a3c;--dim:#bdb7ba;--panel:#231f20;--panelt:#cdb0ff;--logobg:#fff;color-scheme:dark}}
*{box-sizing:border-box;word-break:break-word;scroll-margin-top:7rem}
html{scroll-behavior:smooth;scroll-padding-top:6rem}
.skip{position:absolute;left:-9999px;top:0;z-index:100;background:#fff;color:#211d1e;padding:.75em 1.25em;border-radius:0 0 .5em .5em;font-weight:600}.skip:focus{left:1rem}
.sr{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
main:focus{outline:none}
body{margin:0;font-family:'Red Hat Text',system-ui,sans-serif;background:var(--bg);color:var(--txt);font-size:16px;line-height:1.25;min-height:100vh;min-width:20rem;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
header,main,footer{width:100%}main{line-height:1.5;flex:1 1}
h1,h2,h3,h4,h5,h6{line-height:1.25;margin-top:0;margin-bottom:.5em;padding:0;font-weight:500}
h1{font-size:clamp(2rem,1.4rem + 2.4vw,2.5rem)}h2{font-size:clamp(1.5rem,1.2rem + 1.2vw,2rem)}h3{font-size:1.5em}h6{font-size:1.25em}
p,ul,ol{margin:1em 0}a{color:inherit;text-decoration:none}a:hover{text-decoration:underline}
img{max-width:100%;height:auto;vertical-align:top}figure{margin:0}
ul.menu,ul.menu ul,ul.menu li,footer ul,footer li{margin:0;padding:0;list-style:none}
.cw{max-width:80rem;margin:0 auto;padding:0 1rem}
:focus-visible{outline:3px solid var(--hvr);outline-offset:2px}
.ico{display:inline-block;line-height:1;position:relative;width:1em;height:1em}
.ico-angle-right::before{content:'';position:absolute;top:.2em;left:.1em;display:block;border-left:2px solid;border-bottom:2px solid;width:.5em;height:.5em;transform:rotate(-135deg)}
.btn{color:#fff;background:var(--btn);border-radius:3em;display:inline-flex;gap:.5em;text-decoration:none!important;padding:.75em 1.5em;justify-content:center;align-items:center;text-align:center;font:500 1em/1.25 inherit;font-family:inherit;min-width:8em;border:1px solid var(--btn);cursor:pointer}
.btn:hover{background:var(--btnh);border-color:var(--btnh);color:#fff}
.btn.out{background:none;color:inherit;border-color:var(--pri)}.btn.out:hover{border-color:var(--hvr);color:var(--hvr)}
.btn.wh{background:none;color:#fff;border-color:#fff}.btn.wh:hover{background:#fff;color:var(--dark);border-color:#fff}
.btn:has(.ico){justify-content:space-between}
/* header */
header{position:fixed;top:0;left:0;width:100%;z-index:10;color:#fff}
header .cw,header .menu{display:flex;align-items:center}
header .cw{gap:1.5em;min-height:5em}header .pad{flex:1 1}
header .logo img{display:block;height:2.5em;width:auto;filter:grayscale(1) brightness(0) invert(1);object-fit:contain}
header .logo:hover img{filter:none}
header .menu{gap:var(--pad)}header .menu a{display:inline-block;padding:.5em 0}
body.scroll-y header{background:var(--dark)}
header{transition:transform .3s ease,background .3s}header.away{transform:translateY(-100%)}
.tt,.menu-toggle{font:inherit;background:none;border:1px solid rgba(255,255,255,.6);color:#fff;border-radius:3em;cursor:pointer;min-width:0;width:2.75em;height:2.75em;padding:0;display:inline-flex;align-items:center;justify-content:center}
.tt:hover,.menu-toggle:hover{background:#fff;color:var(--dark)}
.menu-toggle{font-size:1.25rem;display:none}
.ico-menu{display:block;width:calc(1em - 4px);height:4px;margin:calc(.5em - 2px) 0;position:relative}
.ico-menu:before,.ico-menu:after{content:'';position:absolute;left:-2px;width:100%}
.ico-menu,.ico-menu:before,.ico-menu:after{border:2px solid;transition:transform .2s}
.ico-menu:before{top:-.375em}.ico-menu:after{bottom:-.375em}
.open .ico-menu{transform:rotate(45deg)}.open .ico-menu:before{top:-2px}.open .ico-menu:after{transform:rotate(-90deg);bottom:-2px}
header .tel{font-weight:500;white-space:nowrap;display:inline-block;padding:.75em 0}
.sub-menu{list-style:none;margin:0;padding:0}.sub-menu a:hover{text-decoration:underline}
 .mega span,.mega img{display:none}
@media (min-width:80em){
 header .logo{margin-right:1.5em}
 header .menu>.has-sub{position:static}
 header .menu>.has-sub>a{padding-right:2em}
 header .menu>.has-sub>a::after{content:'';position:absolute;right:.2em;top:calc(50% - .5em);display:block;border-left:2px solid;border-bottom:2px solid;width:.5em;height:.5em;transform:rotate(-45deg)}
 header .menu>.has-sub>.sub-menu{position:absolute;z-index:10;left:0;right:0;top:100%;background:var(--panel);color:var(--panelt);padding:2em max(1.5em,calc((100% - 78em)/2)) 2.5em;box-shadow:0 1em 1.5em #0003;border-radius:0 0 1.5em 1.5em;display:grid;gap:1.5em 2em;list-style:none;margin:0}
 .m-pan{grid-template-columns:repeat(4,1fr)}.m-sv{grid-template-columns:repeat(3,1fr)}
 .mega a{display:block;height:100%;padding:.25em}
 .mega img{display:block;width:100%;aspect-ratio:2/1;object-fit:cover;border-radius:.75em;margin-bottom:.6em}
 .mega b{display:block;font-weight:600;font-size:1.0625em;margin-bottom:.25em}
 .mega span{display:block;font-size:.875em;color:var(--dim);line-height:1.45}
 .mega a:hover b{color:var(--pri);text-decoration:underline}
 header .menu>.has-sub:not(.open)>.sub-menu{display:none}
}
@media (max-width:79.99em){
 .menu-toggle{display:inline-flex}
 header:not(.open) .menu{display:none}
 header .menu{position:absolute;z-index:10;top:5em;left:0;width:100%;flex-direction:column;align-items:flex-start;gap:var(--pad);padding:.75em 1.5em 3em;background:var(--panel);color:var(--panelt);min-height:50vh;border-bottom:1px solid var(--brd);overflow:auto;max-height:calc(100vh - 5em)}
 header .menu>li{width:100%}
 header .menu>.has-sub>a{pointer-events:none;color:var(--txt);text-transform:uppercase;font-size:1.125em}
}
@media (max-width:40em){header .tel{display:none}}
@media (max-width:30em){header .logo img{height:2em}header .cw{gap:.75em}}
/* hero */
.main-header{background:var(--dark);color:#fff;margin:0 0 6em;padding:14em 0 6em;position:relative;overflow:hidden;clip-path:ellipse(150% 100% at 50% 0%)}
.main-header .cw{position:relative;z-index:1;max-width:40em}
.main-header .post-image{position:absolute;top:-5em;left:0;right:0;bottom:0;filter:brightness(.8)}
.main-header .post-image img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.main-header .post-desc{margin-bottom:1.5em;font-size:1.125em}
.main-header .acts{display:flex;gap:1em;flex-wrap:wrap}
@media (min-width:80em){.main-header{clip-path:ellipse(100% 100% at 50% 0%)}}
@media (max-width:40em){.main-header{clip-path:ellipse(200% 100% at 50% 0%)}h1{font-size:2em}}
/* body */
.main-body>section{margin:0 0 6rem}
.main-body h2.c{text-align:center}
.over{display:inline-block;margin:0 0 .5rem;text-transform:uppercase;font-weight:600;font-size:.875em;background:var(--pri);color:var(--bg);padding:.25em .5em;border-radius:.5em}
.pur{color:var(--pri);font-weight:600;letter-spacing:.04em;text-transform:uppercase;font-size:1.25em;margin-bottom:.25em}
.logos{overflow:hidden;margin:2em 0 6rem;border-radius:.75em;background:var(--logobg);padding:1em 0}
.logos .lt{text-align:center;color:var(--dim);font-size:.875em;text-transform:uppercase;letter-spacing:.08em;font-weight:600;margin:0 0 1em}
.logos ul{display:flex;gap:3.5em;align-items:center;width:max-content;margin:0;padding:0;list-style:none;animation:lgs 45s linear infinite}
.logos:hover ul{animation-play-state:paused}
.logos li{margin:0;padding:0;flex:none}
.logos img{height:3.5em;width:auto;max-width:9em;object-fit:contain;display:block}
@keyframes lgs{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.logos ul{animation:none;flex-wrap:wrap;width:auto;justify-content:center}}
.content-list{display:grid;justify-content:center;gap:1.5em;grid-template-columns:repeat(auto-fill,min(100%,18.375em));margin:0}
.list-item{max-width:40em;display:flex;flex-direction:column;justify-content:stretch;background:var(--card);padding:1em;border-radius:.75em}
.list-item .post-image{margin:-1em -1em 1em}
.list-item .post-image img{border-radius:.75em .75em 0 0;aspect-ratio:3/2;object-fit:cover;width:100%}
.list-item .post-title{flex:1 1;font-size:1.125em}
.list-item .post-desc{height:4.5em;overflow:hidden;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;line-clamp:3}
.post-more a{display:inline-flex;gap:1em;align-items:center;margin-top:1em;font-weight:500;color:var(--pri)}
.post-more a:hover{color:var(--hvr)}
.list-item.pn .post-desc{height:6em;-webkit-line-clamp:4;line-clamp:4}
.list-item.sv{background:var(--lp)}
.content-list.sl3{grid-template-columns:repeat(3,1fr)}
@media (max-width:60em){.content-list.sl3{grid-template-columns:repeat(2,1fr)}}
@media (max-width:38em){.content-list.sl3{grid-template-columns:1fr}}
.list-item.sv .post-desc{height:auto;display:block;-webkit-line-clamp:unset}
.content-list.l-normal{grid-template-columns:repeat(auto-fill,min(100%,22em));gap:2em}
.content-list.l-normal .list-item{background:none;padding:0}
.content-list.l-normal .post-image{margin:0 0 1em}
.content-list.l-normal .post-image img{border-radius:.75em}
.content-list.l-normal .post-desc{height:4.5em}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(11em,1fr));gap:var(--pad);text-align:center;background:var(--dark);color:#fff;border-radius:.75em;padding:3em 2em}
.facts b{display:block;font-size:3em;font-weight:500;color:#b794ee;line-height:1.1}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(14em,1fr));gap:1.5em;counter-reset:s}
.step{background:var(--lp);border-radius:.75em;padding:1.5em}
.step i{font-style:normal;display:flex;align-items:center;justify-content:center;width:2.5em;height:2.5em;border-radius:50%;background:var(--btn);color:#fff;font-weight:600;margin-bottom:1em}
.step h3{font-size:1.25em}.step p{margin:0}
.quotes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,26em),1fr));gap:3em var(--pad)}
blockquote{position:relative;margin:0;padding:0 0 0 5rem;min-height:4rem;line-height:1.35;font-size:1.25em;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
blockquote::before{content:'\201c';display:flex;align-items:center;font-size:6rem;color:var(--pri);font-weight:900;position:absolute;top:0;left:0;height:calc(100% - .5em);width:4rem;border-right:4px solid;padding-top:.5em}
blockquote cite{font-style:normal;font-size:.8em;color:var(--dim);margin-top:1em}blockquote cite b{color:var(--txt);font-weight:600}
.company{display:flex;gap:var(--pad);background:var(--card);padding:2em;border-radius:.75em}
.company>div{flex:1 1;min-width:0}.company .img{display:flex;align-items:flex-end;justify-content:center}
.company .img img{margin-bottom:-2em;max-height:24em;width:auto}
.company .bts{display:flex;flex-direction:column;gap:1em;margin-top:2em}
@media (max-width:60em){.company{flex-direction:column}}
.faq{max-width:48rem;margin:0 auto}
.faq details{border-bottom:1px solid var(--brd);padding:1em 0}
.faq summary{padding:.35em 0;min-height:2.75em;align-items:center;cursor:pointer;font-weight:500;font-size:1.125em;list-style:none;display:flex;justify-content:space-between;gap:1em}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:'+';color:var(--pri);font-size:1.5em;line-height:1}
.faq details[open] summary::after{content:'\2013'}
.faq p{margin:.75em 0 0}
.main-body h2.wide a{color:inherit}
.cta{background:var(--lp);border-radius:.75em;padding:clamp(2em,5vw,3em) clamp(1.25em,3vw,2em);display:flex;flex-wrap:wrap;gap:1.5em 3em;align-items:center;justify-content:space-between}
.cta h2{margin:0;max-width:34rem}
.cta .acts{display:flex;gap:1em;align-items:center;flex-wrap:wrap}
.cta .acts a:not(.btn){font-weight:600;color:var(--pri)}
/* footer */
footer{background:var(--dark);color:#fff;margin-top:clamp(8em,12vw,12em);padding:0 0 4em;position:relative}
footer::before{content:'';height:6em;display:block;clip-path:ellipse(75% 6em at 50% 100%);background:var(--dark);position:absolute;top:-6em;left:0;width:100%}
@media (min-width:80em){footer::before{clip-path:ellipse(60% 6em at 50% 100%)}}
footer .cols{display:flex;flex-wrap:wrap;gap:var(--pad);padding-top:2em}
footer .cols>div{flex:1 1 11em}
footer h6{text-transform:uppercase;font-size:1em;font-weight:600;margin:0 0 .5em}
footer a{display:inline-block;padding:.35em 0}footer a:hover{color:#b794ee}
footer .outro{display:flex;align-items:center;justify-content:space-between;gap:var(--pad);flex-wrap:wrap;margin-top:3em;color:#b794ee}
footer .outro img{height:2.5em;width:auto;filter:brightness(0) invert(1)}
footer address{font-style:normal;line-height:1.6}
.main-header.sub{padding:clamp(8em,14vw,11em) 0 clamp(3em,6vw,5em);margin-bottom:clamp(2.5em,5vw,4em)}
.crumb{font-size:.875em;margin:0 0 .5em}.crumb a{text-decoration:underline;display:inline-block;padding:.75em .15em}
.prose{max-width:40em;margin:0 auto clamp(3rem,6vw,5rem);line-height:1.65}.prose h2{margin:2em 0 .5em;font-size:clamp(1.25rem,1.05rem + .9vw,1.5rem)}.prose p{margin:0 0 1em}.prose ul{margin:0 0 1.25em;padding-left:1.25em}.prose li{margin:.3em 0}
.prose ol{margin:0 0 1.25em;padding-left:1.4em}.prose details{border-top:1px solid var(--brd);padding:.7em 0}.prose details:last-of-type{border-bottom:1px solid var(--brd)}.prose summary{cursor:pointer;font-weight:600;padding:.7em 0;min-height:2.75em;display:flex;align-items:center}.prose details p{margin:.6em 0 0}
.prose a{color:var(--pri);text-decoration:underline}.pq{margin:1.5em 0;padding:1em 1.25em;border-left:4px solid var(--pri);background:var(--panel);border-radius:.5em}.pq::before,.pq::after{display:none!important;content:none!important}.pq span{display:block;font-size:1.125em;padding:0;margin:0}.pq cite{display:block;margin-top:.5em;font-style:normal;font-size:.875em;color:var(--dim)}
.ctaline{margin:1.5em 0 0}.ctaline a{font-weight:600}
.sub-links{max-width:46em;margin:0 auto clamp(3rem,6vw,5rem)}.sub-links h2{font-size:1.25em;margin:0 0 .75em}.chips{display:flex;flex-wrap:wrap;gap:.6em}
.chips a{border:1px solid var(--brd);border-radius:3em;padding:.75em 1.1em;background:var(--panel);display:inline-block}.chips a:hover{border-color:var(--pri);color:var(--pri)}
.note{font-size:.8em;color:var(--dim);text-align:center;margin:-3rem 0 4rem}

/* vsebinske podstrani: kazalo, vprašanja, citat, kartice storitev */
.toc{background:var(--lp);border-radius:.75em;padding:1.1em 1.5em;margin:0 0 2em}
.toc-t{font-weight:600;margin:0 0 .4em;font-size:1em}
.toc ol{margin:0;padding-left:1.25em}.toc li{margin:.15em 0}
.toc a{display:inline-block;padding:.25em 0;color:var(--txt);text-decoration:underline;text-decoration-color:var(--pri);text-underline-offset:.2em}.toc a:hover{color:var(--pri)}
.prose summary{list-style:none;justify-content:space-between;gap:1em;transition:color .2s}
.prose summary::-webkit-details-marker{display:none}
.prose summary::after{content:'+';color:var(--pri);font-size:1.5em;line-height:1;flex:none;transition:transform .2s}
.prose details[open] summary::after{content:'\2013'}
.prose summary:hover{color:var(--pri)}
.prose details{border-radius:.25em}.prose details[open]{background:var(--card);padding-left:1em;padding-right:1em}
.pq{background:#6a3fb0;color:#fff;border:0;border-radius:.75em;padding:1.75em 2em}.pq span{font-size:1.625em;line-height:1.4;font-weight:500;font-style:italic}.pq cite{color:#e9ddff}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:1rem}
.cards a{display:flex;flex-direction:column;gap:.35em;border:1px solid var(--brd);border-radius:.75em;padding:1em 1.1em;background:var(--panel);transition:border-color .2s,transform .2s}
.cards a b{font-weight:600}.cards a span{font-size:.9375em;color:var(--dim);line-height:1.45}
.cards a:hover,.cards a:focus-visible{border-color:var(--pri);text-decoration:none}.cards a:hover b{color:var(--pri)}
@media (prefers-reduced-motion:no-preference){.cards a:hover{transform:translateY(-2px)}}
.ctaline{font-size:1.125em}
"""

def li(label, href):
    return f'<li><a href="{href}">{esc(label)}</a></li>'

def mega(n, d, u, img=None):
    im = f'<img src="/espell/img/{img}.webp" alt="" loading="lazy" width="800" height="533">' if img else ''
    return f'<li><a href="{u}">{im}<b>{esc(n)}</b><span>{esc(d.split(". ")[0].rstrip("."))}.</span></a></li>'

menu = ('<ul class="menu" id="menu">'
        '<li class="has-sub"><a href="/espell/#panoge">Panoge</a><ul class="sub-menu mega m-pan">' + ''.join(mega(n, d, f'/espell/panoge/{i}/', i) for n, i, d in PAN) + '</ul></li>'
        '<li class="has-sub"><a href="/storitve/">Storitve</a><ul class="sub-menu mega m-sv">' + ''.join(mega(n, d, u) for n, d, u in SERV) + '</ul></li>'
        '<li><a href="/espell/#blog">Blog</a></li><li><a href="/o-nas/">O nas</a></li><li><a href="/kontakt/">Kontakt</a></li></ul>')

logos_html = ''.join(f'<li><img src="{u}" alt="{esc(n)}" loading="lazy"></li>' for n, u in LOGOS)
logos_html = logos_html + logos_html.replace('<li>', '<li aria-hidden="true">').replace(' alt="', ' data-a="').replace('loading="lazy"', 'loading="lazy" alt=""')

serv_html = ''.join(
    f'<article class="list-item sv"><h3 class="post-title">{esc(n)}</h3><div class="post-desc">{esc(d)}</div>'
    f'<div class="post-more"><a href="{u}">Več o storitvi {ARR}</a></div></article>' for n, d, u in SERV)
pan_html = ''.join(
    f'<article class="list-item pn"><div class="post-image"><a href="/espell/panoge/{i}/" tabindex="-1" aria-hidden="true"><img src="/espell/img/{i}.webp" alt="" loading="lazy" width="800" height="533"></a></div>'
    f'<h3 class="post-title"><a href="/espell/panoge/{i}/">{esc(n)}</a></h3><div class="post-desc">{esc(d)}</div>'
    f'<div class="post-more"><a href="/espell/panoge/{i}/">Več {ARR}</a></div></article>' for n, i, d in PAN)
facts_html = ''.join(f'<div><b>{a}</b>{esc(b)}</div>' for a, b in FACTS)
steps_html = ''.join(f'<div class="step"><i>{k}</i><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for k, (a, b) in enumerate(STEPS, 1))
quotes_html = ''.join(f'<blockquote><span>{esc(p)}</span><cite><b>{esc(w)}</b>, {esc(n)}</cite></blockquote>' for n, p, w in STORIES[:4])
faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
blog_html = ''.join(
    f'<article class="list-item"><div class="post-image"><a href="{u}" tabindex="-1" aria-hidden="true"><img src="/espell/img/{i}.webp" alt="" loading="lazy" width="800" height="534"></a></div>'
    f'<div class="post-overline"><div class="over">{o}</div></div><h3 class="post-title"><a href="{u}">{esc(t)}</a></h3><div class="post-desc">{esc(d)}</div>'
    f'<div class="post-more"><a href="{u}">Preberite več {ARR}</a></div></article>' for i, o, t, d, u in BLOG)


TOGGLE = ('<button class="tt" id="tt" type="button" aria-label="Preklopi svetlo in temno temo" title="Svetla / temna tema">'
          '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>')

PAGE = f'''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Amidas v slogu espell (osnutek)</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Text:wght@300..700&display=swap">
<script src="/espell/espell.js?v=4"></script>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Preskoči na vsebino</a>
<header id="hd"><nav class="cw">
<a class="logo" href="/"><img src="{LOGO_IMG}" alt="AMIDAS d.o.o." width="340" height="86"></a>
{menu}
<div class="pad"></div>
<a class="tel" href="tel:+38613009680">+386 1 300 96 80</a>
{TOGGLE}
<button class="menu-toggle" id="mt" type="button" aria-label="Meni" aria-expanded="false" aria-controls="menu"><span class="ico-menu"></span></button>
</nav></header>
<main role="main" id="main" tabindex="-1">
<div class="main-header"><div class="post-image"><img src="/espell/img/hero.webp" alt="" width="1440" height="680" fetchpriority="high"></div>
<div class="cw"><h1>Večjezična komunikacija, ki učinkuje.</h1>
<div class="post-desc">Podprta s pametno tehnologijo. Zgrajena za učinkovitost. Prilagojena vsakemu trgu.</div>
<div class="acts"><a class="btn" href="/kontakt/">Povpraševanje {ARR}</a><a class="btn wh" href="/storitve/">Poglejte storitve</a></div></div></div>
<div class="main-body cw">
<p class="note">Osnutek: videz po espell.com. Slike so njihove, le za interni predogled.</p>
<div class="logos" aria-label="Zaupajo nam"><ul>{logos_html}</ul></div>
<section id="panoge"><h2 class="sr">Panoge</h2><div class="content-list">{pan_html}</div></section>
<section id="dejstva"><div class="facts">{facts_html}</div></section>
<section id="potek"><h2 class="c">Potek naročila v štirih korakih</h2><div class="steps">{steps_html}</div></section>
<section id="zgodbe"><h2 class="c">Kaj o nas pravijo stranke?</h2><div class="quotes">{quotes_html}</div></section>
<section id="onas"><div class="company"><div><div class="pur">O nas</div><h2>35 let prevajamo za slovensko gospodarstvo in državo</h2>
<p>Podjetje smo ustanovili leta 1991 kot prvo zasebno prevajalsko podjetje v Sloveniji. Danes smo soustanovitelji evropskega združenja Eulogia, naša direktorica pa predseduje Združenju prevajalskih podjetij Slovenije.</p>
<div class="bts"><a class="btn out" href="/o-nas/">O nas {ARR}</a><a class="btn out" href="/#potek">Potek naročila {ARR}</a><a class="btn out" href="/#zgodbe">Zgodbe {ARR}</a><a class="btn out" href="/kontakt/">Kontakt {ARR}</a></div></div>
<div class="img"><img src="/espell/img/o-nas.webp" alt="" width="483" height="465" loading="lazy"></div></div></section>
<section id="faq"><h2 class="c">Pogosta vprašanja</h2><div class="faq">{faq_html}</div></section>
<section id="blog"><h2 class="wide"><a href="#blog">Blog</a></h2><div class="content-list l-normal">{blog_html}</div></section>
<section id="povprasevanje"><div class="cta"><h2>Potrebujete ponudbo? Pošljite dokument ali opis projekta, ostalo uredimo mi.</h2><div class="acts"><a class="btn" href="/kontakt/">Povpraševanje {ARR}</a><a href="tel:+38613009680">+386 1 300 96 80</a></div></div></section>
</div></main>
<footer><div class="cw"><div class="cols">
<div><h6>Storitve</h6><ul>{''.join(li(n, u) for n, _, u in SERV)}</ul></div>
<div><h6>O podjetju</h6><ul>{li('Potek naročila', '/#potek')}{li('Zgodbe', '/#zgodbe')}{li('O nas', '/o-nas/')}{li('Kontakt', '/kontakt/')}</ul></div>
<div><h6>Kontakt</h6><address>AMIDAS d.o.o.<br>Ukmarjeva ulica 2, 1000 Ljubljana<br>Vhod B II, 3. nadstropje<br>Pon–pet 8–17<br><a href="mailto:amidas@amidas.si">amidas@amidas.si</a><br><a href="tel:+38613009680">+386 1 300 96 80</a><br>ID za DDV SI50375431</address></div>
</div><div class="outro"><a href="/"><img src="{LOGO_IMG}" alt="AMIDAS d.o.o." width="340" height="86"></a><div>AMIDAS d.o.o. 2026 <span>© Vse pravice pridržane.</span></div></div></div></footer>
</body>
</html>
'''

JS = r'''(function(){
var d=document,r=d.documentElement,K='xcbda-espell-theme';
try{var t=localStorage.getItem(K);if(t)r.setAttribute('data-theme',t)}catch(e){}
function ready(f){d.readyState==='loading'?d.addEventListener('DOMContentLoaded',f):f()}
ready(function(){
 var hd=d.getElementById('hd'),tt=d.getElementById('tt'),mt=d.getElementById('mt');
 var ly=window.scrollY||0;
 function sc(){var y=window.scrollY||0;d.body.classList.toggle('scroll-y',y>40);
  if(hd.classList.contains('open')||hd.querySelector('.has-sub.open')||y<=80){hd.classList.remove('away')}
  else if(y>ly+4){hd.classList.add('away')}else if(y<ly-4){hd.classList.remove('away')}
  ly=y}
 sc();window.addEventListener('scroll',sc,{passive:true});
 function dark(){var a=r.getAttribute('data-theme');return a?a==='dark':window.matchMedia('(prefers-color-scheme: dark)').matches}
 function ps(){tt.setAttribute('aria-pressed',dark()?'true':'false')}ps();
 tt.addEventListener('click',function(){var n=dark()?'light':'dark';r.setAttribute('data-theme',n);try{localStorage.setItem(K,n)}catch(e){}ps()});
 mt.addEventListener('click',function(){var o=hd.classList.toggle('open');mt.setAttribute('aria-expanded',o?'true':'false')});
 var subs=[].slice.call(d.querySelectorAll('.has-sub'));
 subs.forEach(function(li){
  li.addEventListener('mouseenter',function(){if(window.innerWidth>=1280){subs.forEach(function(x){x.classList.remove('open')});li.classList.add('open')}});
  li.addEventListener('focusin',function(){if(window.innerWidth>=1280){subs.forEach(function(x){x.classList.remove('open')});li.classList.add('open')}});
  li.addEventListener('focusout',function(e){if(!li.contains(e.relatedTarget)){li.classList.remove('open')}});
  li.querySelector('a').addEventListener('click',function(e){if(window.innerWidth>=1280&&li.querySelector('.sub-menu')&&this.getAttribute('href')==='/espell/#panoge'&&!li.classList.contains('open')){e.preventDefault();li.classList.add('open')}});
 });
 hd.addEventListener('mouseleave',function(){subs.forEach(function(x){x.classList.remove('open')})});
 d.addEventListener('keydown',function(e){if(e.key==='Escape'){hd.classList.remove('open');subs.forEach(function(x){x.classList.remove('open')})}});
 d.querySelectorAll('.menu a[href^="#"],.menu a[href^="/"]').forEach(function(a){a.addEventListener('click',function(){hd.classList.remove('open')})});
});
})();
'''

out = R / 'site/espell'
out.mkdir(parents=True, exist_ok=True)
(out / 'index.html').write_text(PAGE, encoding='utf-8')
(out / 'espell.js').write_text(JS, encoding='utf-8')
print('OK', len(PAGE), 'logotipov', len(LOGOS), 'zgodb', len(STORIES), 'vprašanj', len(FAQ))


# --- podstrani panog
import sys
sys.path.insert(0, str(R / 'tools'))
from espell_panoge_besedila import PAGES
def md(t):
    t = esc(t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    return t

import re as _re, unicodedata as _ud
def _slug(t, used):
    t = _re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', t)
    t = _ud.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    t = _re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:48] or 'razdelek'
    b, n = t, 2
    while t in used:
        t = f'{b}-{n}'; n += 1
    used.add(t)
    return t
def _toc(items):
    hs = [v for k, v in items if k == 'h2']
    used = set(); ids = {}
    for v in hs:
        ids[v] = _slug(v, used)
    if len(hs) < 4:
        return '', ids
    lis = ''.join('<li><a href="#' + ids[v] + '">' + esc(_re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', v)) + '</a></li>' for v in hs)
    return f'<nav class="toc" aria-labelledby="toc-t"><p class="toc-t" id="toc-t">Na tej strani</p><ol>{lis}</ol></nav>', ids

head, rest = PAGE.split('<main role="main" id="main" tabindex="-1">', 1)
tail = '</main>' + rest.split('</main>', 1)[1]
for n, i, d in PAN:
    pg = PAGES[i]
    body = ''
    faq_items = []
    toc, ids = _toc(pg['body'])
    body = toc
    for k, v in pg['body']:
        if k == 'h2': body += f'<h2 id="{ids[v]}">{md(v)}</h2>'
        elif k == 'p': body += f'<p>{md(v)}</p>'
        elif k == 'ul': body += '<ul>' + ''.join(f'<li>{md(x)}</li>' for x in v) + '</ul>'
        elif k == 'ol': body += '<ol>' + ''.join(f'<li>{md(x)}</li>' for x in v) + '</ol>'
        elif k == 'quote': body += f'<blockquote class="pq"><span>„{esc(v[0])}“</span><cite>{esc(v[1])}</cite></blockquote>'
        elif k == 'faq':
            faq_items = v
            body += ''.join(f'<details><summary>{esc(q)}</summary><p>{md(a)}</p></details>' for q, a in v)
        elif k == 'cta': body += f'<p class="ctaline"><b>{md(v)}</b></p>'
    others = ''.join(f'<a href="/espell/panoge/{j}/">{esc(m)}</a>' for m, j, _ in PAN if j != i)
    svc = ''.join(f'<a href="{u}"><b>{esc(m)}</b><span>{esc(dd)}</span></a>' for m, dd, u in SERV)
    main = (f'<main role="main" id="main" tabindex="-1"><div class="main-header sub"><div class="post-image"><img src="/espell/img/{i}.webp" alt="" width="800" height="533" fetchpriority="high"></div>'
            f'<div class="cw"><p class="crumb"><a href="/espell/">Domov</a> / <a href="/espell/#panoge">Panoge</a></p><h1>{esc(pg["h1"])}</h1><div class="post-desc">{esc(pg["lead"])}</div>'
            f'<div class="acts"><a class="btn" href="/kontakt/">Povpraševanje {ARR}</a></div></div></div>'
            f'<div class="main-body cw"><article class="prose">{body}</article>'
            f'<div class="sub-links"><h2>Storitve</h2><div class="cards">{svc}</div></div>'
            f'<div class="sub-links"><h2>Druge panoge</h2><div class="chips">{others}</div></div>'
            f'<section id="povprasevanje"><div class="cta"><h2>Potrebujete ponudbo? Pošljite dokument ali opis projekta, ostalo uredimo mi.</h2><div class="acts"><a class="btn" href="/kontakt/">Povpraševanje {ARR}</a><a href="tel:+38613009680">+386 1 300 96 80</a></div></div></section>')
    h = head.replace('<title>Amidas v slogu espell (osnutek)</title>', f'<title>{esc(pg.get("meta_title") or pg["h1"] + " (osnutek)")}</title>')
    if pg.get('meta_desc'):
        h = h.replace('<meta name="robots"', f'<meta name="description" content="{esc(pg["meta_desc"])}">\n<meta name="robots"', 1)
    # strukturirani podatki: Organization, Service, BreadcrumbList (+ FAQPage). BASE zamenjajte ob prehodu na javni naslov.
    BASE = 'https://xcbda.expertlegal.si'
    org = {"@type": "Organization", "name": "AMIDAS d.o.o.", "alternateName": "Amidas, prevajalsko podjetje", "foundingDate": "1991",
           "telephone": "+386 1 300 96 80", "url": BASE + "/espell/"}
    ld = [{"@context": "https://schema.org", **org},
          {"@context": "https://schema.org", "@type": "Service", "name": pg["h1"], "serviceType": "Prevajanje: " + n.lower(),
           "description": pg.get("meta_desc") or pg["lead"], "inLanguage": "sl", "url": f"{BASE}/espell/panoge/{i}/",
           "provider": org, "areaServed": {"@type": "Country", "name": "Slovenija"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Domov", "item": BASE + "/espell/"},
              {"@type": "ListItem", "position": 2, "name": "Panoge", "item": BASE + "/espell/#panoge"},
              {"@type": "ListItem", "position": 3, "name": n, "item": f"{BASE}/espell/panoge/{i}/"}]}]
    if faq_items:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', a)}} for q, a in faq_items]})
    h = h.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n' for x in ld) + '</head>', 1)
    pg_html = h + main + tail
    d_out = R / 'site/espell/panoge' / i
    d_out.mkdir(parents=True, exist_ok=True)
    (d_out / 'index.html').write_text(pg_html, encoding='utf-8')
print('podstrani', len(PAN))


# --- članki bloga
from espell_blog_besedila import POSTS
for slug, po in POSTS.items():
    body = ''
    faq_items = []
    toc, ids = _toc(po['body'])
    body = toc
    for k, v in po['body']:
        if k == 'h2': body += f'<h2 id="{ids[v]}">{md(v)}</h2>'
        elif k == 'p': body += f'<p>{md(v)}</p>'
        elif k == 'ul': body += '<ul>' + ''.join(f'<li>{md(x)}</li>' for x in v) + '</ul>'
        elif k == 'ol': body += '<ol>' + ''.join(f'<li>{md(x)}</li>' for x in v) + '</ol>'
        elif k == 'faq':
            faq_items = v
            body += ''.join(f'<details><summary>{esc(q)}</summary><p>{md(a)}</p></details>' for q, a in v)
        elif k == 'cta': body += f'<p class="ctaline"><b>{md(v)}</b></p>'
    svc = ''.join(f'<a href="{u}"><b>{esc(m)}</b><span>{esc(dd)}</span></a>' for m, dd, u in SERV)
    main = (f'<main role="main" id="main" tabindex="-1"><div class="main-header sub"><div class="post-image"><img src="/espell/img/{po["img"]}.webp" alt="" width="800" height="534" fetchpriority="high"></div>'
            f'<div class="cw"><p class="crumb"><a href="/espell/">Domov</a> / <a href="/espell/#blog">Blog</a> / {esc(po["tag"])} · {po["date_txt"]}</p><h1>{esc(po["h1"])}</h1><div class="post-desc">{esc(po["lead"])}</div></div></div>'
            f'<div class="main-body cw"><article class="prose">{body}</article>'
            f'<div class="sub-links"><h2>Storitve</h2><div class="cards">{svc}</div></div>'
            f'<section id="povprasevanje"><div class="cta"><h2>Potrebujete ponudbo? Pošljite dokument ali opis projekta, ostalo uredimo mi.</h2><div class="acts"><a class="btn" href="/kontakt/">Povpraševanje {ARR}</a><a href="tel:+38613009680">+386 1 300 96 80</a></div></div></section>')
    h = head.replace('<title>Amidas v slogu espell (osnutek)</title>', f'<title>{esc(po["meta_title"])}</title>')
    h = h.replace('<meta name="robots"', f'<meta name="description" content="{esc(po["meta_desc"])}">\n<meta name="robots"', 1)
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": po['h1'], "datePublished": po['date'], "dateModified": po['date'], "inLanguage": "sl",
           "author": {"@type": "Organization", "name": "AMIDAS d.o.o."}, "publisher": {"@type": "Organization", "name": "AMIDAS d.o.o."}}]
    if faq_items:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', a)}} for q, a in faq_items]})
    h = h.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n' for x in ld) + '</head>', 1)
    d_out = R / 'site/espell/blog' / slug
    d_out.mkdir(parents=True, exist_ok=True)
    (d_out / 'index.html').write_text(h + main + tail, encoding='utf-8')
print('članki', len(POSTS))
