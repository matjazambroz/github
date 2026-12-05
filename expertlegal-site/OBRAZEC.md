# Navodila: obrazec za ponudbo

Obrazec na strani pošilja na `POST /api/quote`. To je Cloudflare Pages Function (`functions/api/quote.js`), ki
poslano povpraševanje prek **Resend** posreduje na e-poštni naslov podjetja. Dokler spodnji koraki niso narejeni,
obiskovalec vidi sporočilo "Pošiljanje ni uspelo. Pišite nam na amidas@amidas.si …" (funkcija vrne 501).

Potrebuješ: dostop do Cloudflara (domena `expertlegal.si` je tam), račun pri Resendu in dostop do nabiralnika
`amidas@amidas.si`.

## 1. Resend: račun in domena
1. Ustvari račun na resend.com.
2. **Domains → Add Domain** → vpiši `expertlegal.si`. Če ponuja izbiro regije, izberi **EU** (osebni podatki strank).
3. Resend prikaže DNS zapise (običajno SPF/TXT, DKIM/TXT in MX za pošiljanje). Vnesi jih v **Cloudflare → expertlegal.si → DNS**.
   - Zapisi za e-pošto morajo biti **DNS only** (siv oblaček), ne proxied.
   - Obstoječih MX in SPF zapisov za sprejem pošte ne briši. Če že obstaja SPF TXT, ga **združi** (en sam SPF zapis na domeno), ne dodajaj drugega.
4. V Resendu klikni **Verify**. Počakaj, da je domena označena kot verificirana (lahko traja nekaj minut do nekaj ur).

## 2. Resend: API ključ
1. **API Keys → Create API Key**, pravica **Sending access**, omejeno na domeno `expertlegal.si`.
2. Ključ se prikaže samo enkrat. Shrani ga v upravljalnik gesel. **Ne vstavljaj ga v repozitorij, v klepet ali v kodo.**

## 3. Cloudflare Pages: projekt
Dve poti, izberi eno.

**A) Povezava z GitHubom (priporočeno, vsak push v vejo gradi stran)**
1. Cloudflare → **Workers & Pages → Create → Pages → Connect to Git** → repozitorij `matjazambroz/github`.
2. Nastavitve gradnje:
   - Root directory: `expertlegal-site`
   - Build command: `node build.mjs`
   - Build output directory: `dist`
3. Funkcija `functions/api/quote.js` je v korenu mape `expertlegal-site/`, zato jo Pages najde sam.

**B) Ročna objava iz računalnika**
```bash
cd expertlegal-site
node build.mjs
npx wrangler pages deploy dist --project-name expertlegal-si
```
Ukaz zaženi v `expertlegal-site/` (ne v `dist/`), ker `wrangler` funkcije jemlje iz mape `functions/` poleg `dist/`.

## 4. Spremenljivke okolja
Pages → projekt → **Settings → Variables and Secrets** (Production in po želji Preview):

| Ime | Vrsta | Vrednost |
|---|---|---|
| `RESEND_API_KEY` | **Secret** (šifrirano) | ključ iz koraka 2 |
| `QUOTE_TO` | navadna | `amidas@amidas.si` |
| `QUOTE_FROM` | navadna | `Amidas spletna stran <povprasevanje@expertlegal.si>` (naslov mora biti na verificirani domeni) |

Po spremembi spremenljivk je treba stran **ponovno objaviti** (nov deploy), sicer jih funkcija ne vidi.

## 5. Preizkus
1. Na objavljeni strani izpolni obrazec (ime, e-pošta, soglasje) in pošlji. Pričakovano: zelena potrditev in e-pošta v `amidas@amidas.si`.
2. Preveri še **mapo z neželeno pošto**, pri prvem pošiljanju je to pogosto.
3. Odgovori na prejeto sporočilo: `Reply-To` je nastavljen na e-pošto pošiljatelja, odgovor mora iti k stranki.
4. Ročni preizkus brez brskalnika (zamenjaj naslov):
```bash
curl -i -X POST https://<naslov-strani>/api/quote \
  -F name="Test" -F email="test@example.com" -F consent=on -F message="Preizkus"
```
   - `200 {"ok":true}`: vse deluje.
   - `422`: manjka obvezno polje ali soglasje.
   - `501 not-configured`: manjka katera od treh spremenljivk, ali po njihovi nastavitvi stran še ni bila ponovno objavljena.
   - `502 send-failed`: Resend je zavrnil pošiljanje (domena ni verificirana, napačen `QUOTE_FROM` ali ključ).

## Omejitve in kaj je še smiselno
- **Priponk ni.** Obrazec ne sprejema datotek, stranke jih pošljejo po e-pošti. Če jih želite v obrazcu, je treba dodati shranjevanje (npr. Cloudflare R2) in dodatno pravno besedilo o hrambi.
- **Zaščita pred roboti:** zdaj je samo skrito polje (honeypot). Če se pojavi nezaželena pošta, dodaj Cloudflare Turnstile (brezplačno, brez piškotkov za sledenje) in preveri žeton v funkciji.
- **Zasebnost:** besedilo soglasja v obrazcu govori o obdelavi za pripravo ponudbe. Resend je obdelovalec podatkov, zato ga navedite v politiki varstva osebnih podatkov (pravni strani sta še odprti).
- Po objavi pred javnim zagonom **odstrani `noindex`** (glej `README.md`).
