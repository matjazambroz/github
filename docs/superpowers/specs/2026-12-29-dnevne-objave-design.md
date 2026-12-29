# Dnevne objave za Amidas (blog in LinkedIn): zasnova

## Namen
Vsak dan nov članek na novi strani Amidas (`amidas-xcbda`) in pripadajoča objava za LinkedIn.
Domneva o namenu (ni še izrecno potrjena): vidnost pri podjetjih in ustanovah, ki naročajo jezikovne storitve.

Ključne besede: prevajanje, sodni prevodi, tolmačenje, lektoriranje, lokalizacija, strojno prevajanje.

## Kaj ni del tega
- Samodejno objavljanje na LinkedIn (uporabnik besedila razporedi sam).
- Javna objava strani, odstranitev prijave ali `noindex`.
- Blog na eSpell ali `amidas-website`.
- Lasten strežnik ali `run.sh`.

## Pristopi
- **A (izbran):** opravila v oblaku Claude, LinkedIn razporedi uporabnik. Deluje takoj, stane nekaj minut na teden.
- **B:** enako, LinkedIn prek API-ja. Zahteva LinkedInovo aplikacijo in odobritev za stran podjetja. Mogoča poznejša nadgradnja.
- **C:** ekipa agentov na lastnem računalniku. Zahteva prižgan računalnik in vzdrževanje.

## Tedenski potek
1. **Četrtek** (opravilo v oblaku): agenti pripravijo sedem člankov za naslednji teden (pon–ned) in odpro pull request.
2. **Uporabnik** pregleda, po potrebi popravi ali izbriše posamezne objave in pull request združi (merge). **Združitev je potrditev.**
3. **Uporabnik** besedila iz `linkedin.md` razporedi v LinkedInu.
4. **Vsak dan zjutraj** (drugo opravilo): sestavi blog iz potrjenih člankov na `main` z datumom do vključno danes in ga naloži na Cloudflare.

Če pull request ni združen, se ne objavi nič. Zamujeni članki se po združitvi objavijo ob naslednjem dnevnem zagonu.

## Ekipa agentov (`.claude/agents/`)
| Agent | Naloga |
|---|---|
| `nacrtovalec` | Izbere sedem tem iz ključnih besed; preveri prejšnje članke, da se teme ne ponavljajo. |
| `raziskovalec` | Za vsako temo zbere dejstva z viri (uradni viri, kadar gre za pravna pravila, npr. sodni prevodi, apostille). |
| `pisec` | Napiše članek (slovenščina, 500–800 besed) in objavo za LinkedIn. |
| `pregledovalec` | Preveri dejstva proti virom, slovenščino in pravila; neustrezno vrne piscu. |

Ločenega usmerjevalnika ni; agente kliče glavna seja po navodilu `playbooks/tedenske-objave.md`.
Pisec uporablja obstoječo veščino `.claude/skills/slovenian`.

## Pravila vsebine
- Brez izmišljenih strank, številk, cen, rokov ali certifikatov; o Amidasu samo to, kar že piše na strani.
- Vsaka pravna ali številčna trditev ima vir, naveden v pull requestu.
- LinkedIn: celotno sporočilo brez povezave na članek, dokler je stran za prijavo.

## Datoteke
- `CLAUDE.md`: pravila in slog; uvozi `memory/MEMORY.md`.
- `memory/MEMORY.md`: že obdelane teme in uporabnikovi popravki.
- `amidas-xcbda/blog/objave/LLLL-MM-DD-naslov.md`: izvorni članek (datum, ključna beseda, naslov, opis, besedilo, viri).
- `amidas-xcbda/blog/linkedin/LLLL-Ttt.md` (`linkedin.md` za teden).
- `amidas-xcbda/tools/build_blog.py`: sestavi `site/blog/` (seznam in članki) v slogu strani, z glavo, nogo in SEO oznakami; v meni doda »Blog«.

## Omejitve in tveganja
- Dnevni zagon naloži celo mapo `site/` z `main` (`deploy2.py`). Ročne spremembe, naložene mimo `main`, se s tem prepišejo.
- Ali opravilo v oblaku lahko nalaga na Cloudflare, je treba preveriti pred prvim razporedom.
- Stran je za Cloudflare Access: članke vidijo samo pooblaščeni, iskalniki nič.
- Skripte `hooks/` v prvi različici niso potrebne; zaščita je potrditev prek pull requesta.

## Preverjanje
- Test za `build_blog.py`: članek s prihodnjim datumom se ne pojavi; pretekli se pojavi na seznamu in ima svojo stran.
- En poskusni teden od priprave do nalaganja, preden se opravili vklopita.

## Prepuščeno izvajalcu
Točni uri opravil, videz seznama člankov (po obstoječem slogu), zgradba skripte.
