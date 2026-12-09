# DESIGN.md — Amidas (expertlegal.si)

Pravila, ne spec. Kdor spreminja stran, se jih drži.

## Za koga
Velika podjetja, ki že poslujejo na mednarodnih trgih ali se tja odpravljajo (nabava, marketing, komunikacije,
pravo). Bralec je profesionalec, ki nima časa. Stran mora v 10 sekundah povedati, kaj Amidas dela, zakaj mu je
mogoče zaupati (35 let, ISO 9001, ISO 17100) in kako dobi ponudbo.

## Občutek
Topel, človeški, miren. Kot dober svetovalec, ne kot platforma. Brez "AI" estetike: brez gradientov na
naslovih, steklenih kartic, ikon v krogcih, neona, enakih kartic v mreži, stock fotografij.

Reference: Sandberg (toplina, ena barva za akcijo), Translated (ročne ilustracije, ljudje). wxrks.com je
vzet samo kot referenca za **drzno tipografijo**, ne za temno temo.

## Barve (tokeni v css/styles.css)
| Token | Vrednost | Raba |
|---|---|---|
| `--paper` | `#FFFFFF` | podlaga strani |
| `--paper-2` | `#F4ECDD` | topli peščeni razdelek (Kakovost), polja obrazca `#F9F4EA` |
| `--ink` | `#1A1633` | besedilo, obrobe ilustracij, noga |
| `--accent` | `#D4420F` | **edina** barva za gumbe (kontrast z belo ≥ 4.5) |
| blagovna znamka | `#00ADEF #80CC28 #EC008C #F1511B #FBBC09` | samo v ilustracijah in drobnih znamenjih iz logotipa |

Ena barva za akcijo. Pet barvnih znamenj logotipa se pojavi samo kot ročno risan okras, nikoli kot ozadje razdelkov.

## Tema (svetla / temna)
Privzeto sledi sistemu (`prefers-color-scheme`), v glavi je gumb za ročni preklop. Ročna izbira se shrani v `localStorage` (ključ `amidas-theme`; inline skript v `<head>` jo nastavi pred izrisom, brez utripanja). Brez izbire velja sistemska tema. To je edina shramba na strani in je opisana v Politiki piškotkov (sl in en). Vse barve so tokeni v `:root`; temna paleta je topla (vijoličasta črnina, ne čista črna), ilustracije se prilagodijo prek `svg [stroke]/[fill]` pravil, logotip je v dveh različicah (`.logo-d`, `.logo-w`).

## Tipografija
- Naslovi in besedilo: **Albert Sans** (ena družina, kot je želel naročnik). Naslovi teža 700, tesen razmik (−0,025 em); hierarhijo dela velikost in teža, ne druga pisava.
- Besedilo 18 px / 1.6 (podobno kot pri Sandbergu).
- Pisava je gostovana lokalno (brez Google Fonts, GDPR).
- Velik naslov (h1) 4–5 rem, levo poravnan. Brez centriranih blokov razen kratkih izjav.

## Postavitev
- Brez majhnih velikih črk ("kickerjev") nad naslovi in brez kremaste podlage: Impeccable ju šteje za znak generiranih strani.
- Levo poravnano, asimetrično, veliko praznega prostora.
- Struktura z vodoravnimi tankimi črtami in številkami, ne s karticami in senčenjem.
- Največja širina 1240 px; preizkus pri 1440, 1024 in 390 px.

## Slike
Fotografij ni. Vizualni element so **ročno risane SVG ilustracije** (obris v `--ink`, ploskev v barvi znamke,
rahlo neenakomerne črte) in tipografija. Nič stock fotografij, nič generiranih slik.

## Gibanje (Web Animations API + IntersectionObserver, brez knjižnic)
Samo kjer pojasni spremembo ali vodi pogled:
1. Hero: v prvem zaslonu so naslov z ročno risano podčrtavo, CTA, znački ISO + reference in številke (brez pripenjanja). Naslov se razkrije po vrsticah, oblački se poženejo in rahlo lebdijo. Pozdravi (Zdravo, Hello …) se na namizju po uvodni animaciji sami spremenijo v zahvale (Hvala, Thank you …); na telefonu se spremenijo ob drsenju. Hero ni pripet.
   Ilustracije po razdelkih (dokument, megafon, svinčnik, lupa, žig, globus, glasba, muzej, jama, letalo, žig 35 let) se ob vstopu v pogled narišejo (`src/art.mjs`).
2. Številke štejejo do vrednosti ob vstopu v pogled.
3. Kakovost: pripeta sekcija, črta se riše ob drsenju, trije koraki se prižgejo po vrsti.
4. Jeziki: dva pasova se premikata v nasprotni smeri glede na drsenje.
5. Vrstice storitev se razkrijejo ob vstopu.
Vse spoštuje `prefers-reduced-motion` (brez animacij, vsebina takoj vidna). Brez JS je vsa vsebina vidna.

## Ton besedila
Vi-oblika (poslovna publika), a človeško: kratki stavki, konkretne številke, brez korporativnega
polnila ("celostne rešitve", "vrhunski standardi"). Samo dejstva, ki jih podjetje lahko dokaže.

## Tehnično
- Statična stran (HTML/CSS/JS), gradi jo `build.mjs`, gostuje na Cloudflare Pages.
- `noindex` povsod: `<meta name="robots">`, `X-Robots-Tag` v `_headers`, `robots.txt`. **Odstrani ob javni objavi.**
- Jezika: `/` (sl), `/en/` (en), s `hreflang`.
- Brez piškotkov in sledilnikov, zato brez piškotnega obvestila.
- Obrazec: `POST /api/quote` (Cloudflare Pages Function, `functions/api/quote.js`).

## Podstrani (prenesena vsebina)
Vsebina je prenesena iz 1234.expertlegal.si (sl in en, 231 podstrani) v `data/pages.json` (`python3 tools/extract.py <mapa> <sitemap.xml>`), izris pa je v `src/subpages.mjs`. Vrste: storitve, področja, zgodbe, članki (Znanje), zbirne strani, O nas, Kakovost, Jeziki, Kontakt, Za nabavo, UI politika. Zakonska besedila ostanejo v `src/legal.mjs`.
- Glava strani: drobtinice, velik naslov, uvod, (dejstva v vrsti, številke), ilustracija samo pri storitvah, področjih in zgodbah.
- Razdelek = levo naslov (lepljiv), desno vsebina; razdelke ločijo tanke črte, ne podlage.
- Kartice iz izvirnika so **vrstice s številko in črto** (ne mreža enakih kartic); seznami povezav so vrstice s puščico; vprašanja so `details`.
- Zbirna stran Znanje ima iskanje in filter po področju (`js/main.js`, brez knjižnic).
- Navigacija vodi na podstrani (`navLinks` v `src/content.mjs`); domača stran ostane pregled s povezavami "Vse storitve" ipd.
- Preverjanje: `node tools/linkcheck.mjs` (notranje povezave), `npx impeccable detect dist`.

## Znanje in gibanje (dodatek)
- Članki imajo čas branja (okoli 200 besed na minuto) v glavi in na seznamu; dolgi članki (5+ naslovov) imajo kazalo v levem stolpcu z oznako trenutnega razdelka (`aria-current`). Na telefonu je kazalo zaprto.
- Zbirna stran Znanje izpostavi prvi izpostavljeni članek z vsaj 3 minute branja (velika kartica z ilustracijo); angleška stran izpostavi njegov par.
- Prehodi med stranmi: CSS View Transitions (`@view-transition`), samo če gibanje ni zmanjšano; glava ima lasten `view-transition-name`, da ostane na mestu.
- Pozdravi ob številki jezikov (`.fact-hi`) se menjujejo vsakih 2,4 s; skrito bralnikom zaslona, pri zmanjšanem gibanju statično.
- Postopek v razdelku Kakovost: na telefonu se povezava med koraki nariše (`--ln`), številka se prižge ob vstopu v pogled; na namizju ostaja pripeta sekcija.
