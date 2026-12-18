# Amidas – spletna stran (maketa) xcbda.expertlegal.si

Mockup korporativne strani Amidas d.o.o. Gumbi so namenoma nedelujoči.
Objavljena kopija je zaščitena s Cloudflare Access (domena amidas.si + izbrani e-naslovi).

## Mape

| Pot | Kaj je |
|---|---|
| `draft/Main.dc.html` | Osnutek iz Claude Design (artifact `8e3205d9-9349-467a-9aba-eb65ae80d26d`). Vir resnice za videz in besedila. |
| `draft/canvas.json` | Nastavitve platna. |
| `site/` | Statična kopija, ki se nalaga na Cloudflare (`index.html`, `favicon.svg`, `_headers`, `img/`). |
| `site/_extract.json` | Izvlečen DOM iz Claude Design (vhod za `build_site.py`, se ne nalaga). |
| `site/img/` | Slike. Imena (hash) se ujemajo s povezavami `/_blob/<hash>` v osnutku. |
| `tools/build_tolmacenje.py`, `tools/build_storitve.py` | Zgradita podstrani storitev iz sloga, glave in noge v `site/index.html`. |
| `tools/build_onas_kontakt.py` | Zgradi strani `/o-nas/` in `/kontakt/` (zaženi po obeh zgornjih). |
| `tools/seo_oznake.py` | Doda canonical, Open Graph in JSON-LD v vse strani (generatorji ga zaženejo sami). Ob prehodu v živo spremeni `BASE` in odstrani noindex. |
| `build_site.py` | Iz `_extract.json` + CSS iz `draft/Main.dc.html` sestavi `site/index.html` (+ `mobile_extra.js`). |
| `deploy2.py` | Naloži `site/` kot Cloudflare Worker `xcbda-stran` (datoteke vdelane kot base64). |
| `mobile_extra.css`, `mobile_extra.js` | Dodatni mobilni slogi in skripta (spustni meni panog). |
| `tools/zgodovina/` | Stare enkratne skripte za popravke (informativno, imajo trde poti). |

## Opozorila

- `site/index.html` je trenutno **ročno popravljen** (zadnja besedila in stili). `build_site.py` vsebuje iste popravke kot zamenjave, a ga zaženi samo, če veš, kaj delaš, in rezultat primerjaj z obstoječim `index.html`.
- Videz v osnutku in na strani sta ločena: po vsaki spremembi osnutka je treba stran na novo sestaviti in naložiti.

## Nalaganje na Cloudflare

```bash
export CF_API_TOKEN=...   # žeton z Workers Scripts: Edit
python3 deploy2.py
curl -s -o /dev/null -w "%{http_code}\n" https://xcbda.expertlegal.si/   # pričakovano 302 (Access)
```

Račun `f41d8c8de01167b93224bcd609e6a53b`, cona `expertlegal.si`. Domena je vezana na Worker prek `workers/domains`.
