# Kontrolni seznam: prehod z DocuSigna na DocuSeal

## 1. Priprava (pred vsako odločitvijo)
- [ ] Zapišite **datum poteka** letne naročnine na DocuSign in rok za odpoved (običajno nekaj tednov prej). Preverite, ali se obnovi samodejno.
- [ ] Preverite, koliko ovojnic vam je ostalo. Neporabljenih po poteku običajno ne morete prenesti.
- [ ] Potrdite z vsaj enim naročnikom razpisa, da zadošča navaden podpis (zapišite, komu ste to potrdili in kdaj).

## 2. Izvoz iz DocuSigna (nujno pred potekom)
- [ ] Prenesite **vse podpisane dokumente** (PDF) in **certifikate o zaključku** (completion certificates).
- [ ] Prenesite seznam ovojnic (datum, podpisniki, status) kot CSV.
- [ ] Naložite vse v bucket R2 v svojo mapo (npr. `arhiv-docusign/`) in preverite, da so datoteke odprte in berljive.
- [ ] Preverite, da jih zajame tudi tedenska varnostna kopija.

## 3. DocuSeal: nastavitev
- [ ] Odprite račun na **docuseal.eu**, najprej samo sandbox.
- [ ] Naredite predloge za vaše pogodbe (vloge, polja za podpis, datum, ime).
- [ ] Preizkusite potek na sebi in kolegu: pošlji → podpiši → prejmi PDF.
- [ ] Preverite, da podpisan PDF vsebuje audit log (kdo, kdaj, IP).
- [ ] Pred nakupom Pro preverite: **DPA** (podpisljiv), ZDA podprocesorji (GDPR), da paket vključuje **API**, in trenutno ceno.
- [ ] Kupite Pro paket šele, ko je sandbox preizkus uspešen.

## 4. Integracija
- [ ] V aplikaciji nastavite API ključ (samo na strežniku, v okoljskih spremenljivkah).
- [ ] Nastavite webhook z lastno skrivnostjo in preizkusite, da prispe.
- [ ] Preverite idempotentnost (isti webhook dvakrat ne sme ustvariti dvojnih zapisov).
- [ ] Nastavite shranjevanje podpisanih PDF-jev v R2 (bucket z EU jurisdikcijo, ozek token).
- [ ] Zaženite varnostno kopijo (GitHub Actions) in preverite e-pošto ter Healthchecks.

## 5. Vzporedni preizkus
- [ ] Prvi 1–2 pravi pogodbi podpišite **v obeh sistemih** ali izvajalcu vnaprej povejte, da gre za nov način.
- [ ] Vprašajte izvajalce, ali jim je postopek jasen (e-pošta ni v vsiljeni, podpis deluje na telefonu).
- [ ] Preverite, da vse pravilno shranjeno pride v R2.

## 6. Preklop
- [ ] Nova podpisovanja gredo samo še prek DocuSeala.
- [ ] Obvestite sodelavce, ki so uporabljali DocuSign (kje so predloge, kako se pošlje).
- [ ] Odpovejte naročnino na DocuSign in zapišite potrdilo o odpovedi.

## 7. Po prehodu
- [ ] Po 1–2 mesecih preverite, da so vsi dokumenti v arhivu in da je kopija v zadnjem tednu uspela.
- [ ] Enkrat preizkusite **obnovo** iz kopije.
- [ ] Za leto dni si zapišite opomnik za pregled cenika in pogojev DocuSeal.

## Najpogostejše napake
- Dokumente izvozite prepozno (po poteku naročnine dostop običajno ni več zagotovljen).
- Zamudite rok za odpoved naročnine.
- DPA ni podpisan, preden začnete obdelovati osebne podatke izvajalcev.
