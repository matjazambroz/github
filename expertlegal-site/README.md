# expertlegal-site

Nova stran Amidas za expertlegal.si (sl + en). Statična, brez ogrodja. Pravila oblikovanja: `DESIGN.md`.

```bash
node build.mjs        # zgradi dist/
npm run serve         # build + lokalni strežnik na :8090
```

- `src/content.mjs` — vsa besedila (sl, en). Ničesar ne dodajaj iz glave, samo dejstva podjetja.
- `build.mjs` — generira HTML in ročno risane SVG ilustracije.
- `css/styles.css`, `js/main.js` — slogi in GSAP/ScrollTrigger gibanje (spoštuje `prefers-reduced-motion`).
- `public/_headers`, `public/robots.txt` — **noindex**. Odstrani ob javni objavi (tudi `<meta name="robots">` v `build.mjs`).
- `functions/api/quote.js` — obrazec za ponudbo (Cloudflare Pages Function, Resend). Potrebuje `RESEND_API_KEY`, `QUOTE_TO`, `QUOTE_FROM`.
- Pisave (Young Serif, Albert Sans) in GSAP so lokalno v `assets/`, brez zunanjih zahtev.

## Objava (Cloudflare Pages)
Build ukaz `node build.mjs`, izhodna mapa `dist`. Preden domena `expertlegal.si` pokaže na Pages, je treba WordPress preseliti
na drug naslov (dogovorjena možnost 1).
