# expertlegal-site

Nova stran Amidas za expertlegal.si (sl + en). Statična, brez ogrodja. Pravila oblikovanja: `DESIGN.md`.

```bash
node build.mjs        # zgradi dist/
npm run serve         # build + lokalni strežnik na :8090
```

- `src/content.mjs` — vsa besedila (sl, en). Ničesar ne dodajaj iz glave, samo dejstva podjetja.
- `build.mjs` — generira HTML in ročno risane SVG ilustracije.
- `css/styles.css`, `js/main.js` — slogi in gibanje brez knjižnic (Web Animations API) (spoštuje `prefers-reduced-motion`).
- `public/_headers`, `public/robots.txt` — **noindex**. Odstrani ob javni objavi (tudi `<meta name="robots">` v `build.mjs`).
- `functions/api/quote.js` — obrazec za ponudbo (Cloudflare Pages Function, Resend). Navodila za nastavitev: `OBRAZEC.md`.
- Pisava (Albert Sans) je lokalno v `assets/`, brez zunanjih zahtev.

## Objava (Cloudflare Worker, trenutno na 12345.expertlegal.si)
Pages ni bil uporaben (nalaganje datotek prek povezave seje je bilo zavrnjeno), zato stran streže Worker z vgrajenimi datotekami.

```bash
node build.mjs && node build-worker.mjs   # dist/ in worker/index.js (generirano, ni v gitu)
npx wrangler deploy                         # wrangler.toml: ime expertlegal-si, domena 12345.expertlegal.si
```

- Obrazec: `npx wrangler secret put RESEND_API_KEY`, spremenljivki `QUOTE_TO` in `QUOTE_FROM` v `wrangler.toml` (`[vars]`) ali v nadzorni plošči. Glej `OBRAZEC.md` (koraki 1 in 2 sta enaka, Pages del preskoči).
- `expertlegal.si` (WordPress) ostane nespremenjen, dokler ni dogovorjene selitve.

## Podstrani
- `data/pages.json` — vsebina 231 podstrani (sl + en), ustvari jo `tools/extract.py` iz prenesene strani (BeautifulSoup).
- `src/subpages.mjs` — predloge podstrani; `node build.mjs` jih izpiše v `dist/<pot>/index.html`.
- `tools/linkcheck.mjs` — preveri notranje povezave v `dist/`.
- `public/logos/` — ISO in logotipi združenj (ELIA, Eulogia, ZPP) za O nas in Kakovost.
- Deploy: Workers Static Assets prek tega žetona ne deluje (nalaganje datotek vrne 401), zato `build-worker.mjs` datoteke vgradi v Worker (ok. 0,7 MB gzip).
