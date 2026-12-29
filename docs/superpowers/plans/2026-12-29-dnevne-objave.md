# Dnevne objave za Amidas Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Vsak teden sedem potrjenih člankov in LinkedIn besedil; vsak dan se en članek objavi na strani xcbda.

**Architecture:** Članki so datoteke Markdown v `amidas-xcbda/blog/objave/`. `tools/build_blog.py` iz tistih z datumom do danes sestavi `site/blog/` (ni v gitu), `tools/objavi.py` ga zažene in naloži stran. Dve opravili v oblaku Claude: tedenska priprava (pull request) in dnevna objava z `main`.

**Tech Stack:** Python 3 (samo standardna knjižnica), pytest, Cloudflare Workers (`deploy2.py`).

**Spec:** docs/superpowers/specs/2026-12-29-dnevne-objave-design.md

## Global Constraints
- Vse poti spodaj so relativne na `amidas-xcbda/`; ukazi se poganjajo iz te mape.
- Članki v slovenščini, 500–800 besed; ključne besede: prevajanje, sodni prevodi, tolmačenje, lektoriranje, lokalizacija, strojno prevajanje.
- Brez izmišljenih strank, številk, cen, rokov ali certifikatov; o Amidasu samo to, kar že piše na strani. Pravne in številčne trditve imajo vir.
- LinkedIn: celotno sporočilo brez povezave na članek.
- »Danes« pomeni datum v `Europe/Ljubljana`.
- `noindex` in Cloudflare Access ostaneta.

## Review Focus
- Napačen ali manjkajoč podatek v glavi članka: gradnja se ustavi z imenom datoteke, nič se ne naloži.
- Znaki `<`, `&`, `"` v naslovu ali besedilu: prikažejo se kot besedilo, strani ne pokvarijo.
- Dva članka z enakim imenom (slug): napaka, ne tiho prepisovanje.
- Cloudflare zavrne nalaganje: `objavi.py` konča z napako, ne z »uspeh«.
- Rast strani čez omejitev velikosti Workerja: skupni CSS v eni datoteki in opozorilo pri 2,5 MB (gzip).

---

### Task 1: Gradnja bloga

**Files:** Create `tools/build_blog.py`, `tools/test_build_blog.py`; Modify `.gitignore` (dodaj `site/blog/`).

**Interfaces:**
- Format članka `blog/objave/LLLL-MM-DD-slug.md`: glava med `---` z vrsticami `datum`, `kljucna_beseda`, `naslov`, `opis`; nato besedilo (`## `, odstavki, `- ` seznami, `**krepko**`, `[besedilo](https://…)`); na koncu `## Viri`.
- Produces: `load_posts(src: Path) -> list[Post]` (`Post(datum: date, slug, kljucna_beseda, naslov, opis, telo)`, najnovejši prvi, `ValueError` z imenom datoteke); `render_md(text: str) -> str`; `build(root: Path, today: date) -> list[str]` (slugi objavljenih).
- Izpis: `site/blog/index.html`, `site/blog/<slug>/index.html`, `site/blog/blog.css`. Glava, noga, meni in pisave iz `site/index.html` po vzoru `tools/build_storitve.py`; SEO prek `seo_oznake.process`.

- [ ] **Step 1: Napiši teste** (pomožna `post(dir, ime, **glava)` in minimalen `site/index.html` z bloki, ki jih gradnja izreže)
  - `test_prihodnji_clanek_se_ne_objavi`: članka 2027-01-04 in 2027-01-05, `build(root, date(2027,1,4))` vrne samo prvega; mape drugega ni.
  - `test_seznam_brez_clankov`: `site/blog/index.html` obstaja in vsebuje `Kmalu`.
  - `test_napacna_glava`: manjkajoč `opis` ali `datum: 4.1.2027` → `ValueError`, sporočilo vsebuje ime datoteke.
  - `test_podvojen_slug`: → `ValueError`.
  - `test_html_se_ubezi`: `render_md('<script>x</script> & **a**')` vsebuje `&lt;script&gt;`, `&amp;`, `<strong>a</strong>`; naslov z `"` je v `<meta>` kot `&quot;`.
  - `test_povezave_samo_https`: `[x](javascript:alert(1))` ne ustvari `<a`.
  - `test_ponovna_gradnja_pocisti`: izbrisan članek po novi gradnji nima več mape.
- [ ] **Step 2:** `python3 -m pytest tools/test_build_blog.py -q` → FAIL (modula ni).
- [ ] **Step 3:** Implementiraj. CLI: `python3 tools/build_blog.py [--danes LLLL-MM-DD]`.
- [ ] **Step 4:** Isti ukaz → PASS. Nato z enim začasnim člankom sestavi in preveri videz na namizju in telefonu (Playwright posnetek); začasni članek izbriši.
- [ ] **Step 5:** Commit `amidas-xcbda: gradnja bloga`.

### Task 2: Povezava »Blog« v meniju

**Files:** Modify `site/**/index.html` (razen `site/espell/`); Test `tools/test_meni.py`.

- [ ] **Step 1:** `test_vse_strani_imajo_blog`: vsaka stran z `<nav class="nv"` vsebuje `href="/blog/"` natanko enkrat v tem meniju in enkrat v mobilnem meniju (`class="mm"`).
- [ ] **Step 2:** pytest → FAIL.
- [ ] **Step 3:** Dodaj povezavo pred »Kontakt« v obeh menijih, v slogu sosednjih povezav; brez ponovnega zagona drugih generatorjev (stran je ročno popravljena).
- [ ] **Step 4:** pytest → PASS; posnetek menija pri širini 1280 in 390.
- [ ] **Step 5:** Commit `amidas-xcbda: Blog v meniju`.

### Task 3: Objava

**Files:** Create `tools/objavi.py`, `tools/test_objavi.py`; Modify `deploy2.py`, `README.md`.

**Interfaces:**
- Consumes: `build(root, today)`.
- Produces: `python3 tools/objavi.py [--brez-nalaganja]`: gradnja z današnjim datumom (Ljubljana), preverjanje velikosti, `deploy2.py`; izhodna koda 0 samo ob uspehu.

- [ ] **Step 1:** Testi: `test_ljubljanski_datum` (2027-01-03T23:30Z → 2027-01-04); `test_napaka_nalaganja` (lažni deploy vrne neuspeh → koda ≠ 0); `test_napaka_gradnje_ne_nalaga`; `test_opozorilo_velikosti` (nad 2_500_000 B gzip izpiše `OPOZORILO`).
- [ ] **Step 2:** pytest → FAIL.
- [ ] **Step 3:** Implementiraj; `deploy2.py` naj konča z `sys.exit(1)`, kadar `success` ni `True`. V `README.md` opiši blog in opozori, da se nalaga vsebina `main`.
- [ ] **Step 4:** pytest → PASS; `--brez-nalaganja` se konča s kodo 0.
- [ ] **Step 5:** Commit `amidas-xcbda: objava strani z blogom`.

### Task 4: Ekipa agentov

**Files:** Create `/.claude/agents/{nacrtovalec,raziskovalec,pisec,pregledovalec}.md` (v korenu repozitorija), `blog/CLAUDE.md`, `blog/memory/MEMORY.md`, `blog/playbooks/tedenske-objave.md`, `blog/playbooks/dnevna-objava.md`.

**Interfaces:**
- Consumes: format članka (Task 1), `tools/objavi.py` (Task 3).
- Produces: `blog/linkedin/LLLL-Ttt.md` (teden ISO; sedem razdelkov z datumom in besedilom).

- [ ] **Step 1:** Napiši agente po tabeli iz zasnove (glava `name`, `description`, `tools`); pisec uporablja veščino `slovenian`. `blog/CLAUDE.md` vsebuje pravila iz Global Constraints in vrstico `@memory/MEMORY.md`.
- [ ] **Step 2:** Tedenski playbook: datumi naslednji pon–ned, načrtovalec → raziskovalec → pisec → pregledovalec (največ dva vračila, nato temo izpusti in to napiši v PR), `python3 tools/build_blog.py --danes <nedelja>` kot preverjanje, veja `claude/blog-LLLL-Ttt`, pull request z viri. Nikoli ne združi sam.
- [ ] **Step 3:** Dnevni playbook: svež `main`, `python3 tools/objavi.py`; ob napaki sporoči, kode ne spreminja.
- [ ] **Step 4:** Preveri: `python3 -c` prebere glave štirih agentov (imajo `name` in `description`).
- [ ] **Step 5:** Commit `amidas-xcbda: agenti in navodila za objave`.

### Task 5: Poskus in vklop (z uporabnikom)

- [ ] **Step 1:** Pripravi prvi teden (2027-01-04 do 2027-01-10) po tedenskem playbooku in odpri pull request. Uporabnik ga pregleda.
- [ ] **Step 2:** Po združitvi kode in člankov v `main` zaženi `python3 tools/objavi.py`; pričakovano `True`, nato `curl -s -o /dev/null -w "%{http_code}" https://xcbda.expertlegal.si/blog/` → `302`. Uporabnik potrdi, da po prijavi vidi blog.
- [ ] **Step 3:** Ustvari opravili (`create_trigger`, nova seja ob vsakem zagonu, okolje te seje): tedensko `CRON_TZ=Europe/Ljubljana 17 6 * * 4`, dnevno `CRON_TZ=Europe/Ljubljana 23 7 * * *`; vsako prebere svoj playbook.
- [ ] **Step 4:** Dnevno opravilo enkrat sproži ročno in preveri, da uspe (repozitorij in dostop do Cloudflare v novi seji).
