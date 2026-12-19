# Lastna besedila podstrani panog za /espell/ (AMIDAS d.o.o.).
# Trditve (točke »Kaj vam ponujamo«, ISO, 35 let, 2 uri, NDA, GDPR) so z naslovnice site/index.html.
# Splošna pojasnila o panogi so brez številk in brez trditev o posameznih naročnikih.
# Bloki: ('h2', besedilo) | ('p', besedilo) | ('ul', [točke])

SKUPNO = [
 ('h2', 'Kako poteka naročilo'),
 ('ul', ['Povpraševanje: naložite dokument ali opišite, kaj potrebujete. Datotek je lahko več.',
         'Ponudba: ceno in rok dobite v 2 delovnih urah, brezplačno in brez obveznosti.',
         'Izvedba: delo opravi preverjen in izkušen strokovnjak za vaše področje.',
         'Prevzem: gradivo prejmete po e-pošti, prek varne povezave ali po dogovoru.']),
 ('h2', 'Zakaj AMIDAS'),
 ('ul', ['Prvo zasebno prevajalsko podjetje v Sloveniji, ustanovljeno leta 1991.',
         'Postopki so urejeni po ISO 9001 in ISO 17100, njihovo izvajanje pa preverja Bureau Veritas.',
         'Ena kontaktna oseba vas vodi od povpraševanja do zaključka naročila, ne glede na jezik in število storitev.',
         'Pogodba o zaupnosti (NDA) za vsa naročila, osebne podatke pa obdelujemo skladno z GDPR.']),
]

def _page(h1, lead, intro, ponudba_h, ponudba, razlaga=None):
    body = [('p', t) for t in intro]
    body += [('h2', ponudba_h), ('ul', ponudba)]
    if razlaga:
        body += razlaga
    return {'src': None, 'h1': h1, 'lead': lead, 'body': body + SKUPNO}

PAGES = {
 'javni-sektor': _page(
  'Prevajanje za javni sektor in državne organe',
  'Zanesljiv dobavitelj za ministrstva, urade, sodišča in javne zavode. Pripravimo vse, kar potrebujete za presojo, razpise in redna naročila.',
  ['Javni naročniki potrebujejo prevode, ki so pravočasni, dosledni in dokumentirani. Naročila so pogosto redna in v več jezikih, zato je pomembno, da se pogoji, cene in kontaktna oseba ne spreminjajo od naročila do naročila.',
   'Za razpise in presoje ponudnika pripravimo dokazila, ki jih naročniki zahtevajo, za uradne dokumente pa opravimo sodne prevode z uradno veljavo.'],
  'Kaj vam ponujamo',
  ['Okvirne pogodbe in popusti za večja ali stalna naročila', 'Dokazila za razpise: ISO 9001, ISO 17100, reference',
   'Pogodba o zaupnosti (NDA) in obdelava podatkov po GDPR', 'Sodni prevodi z uradno veljavo za sodišča, tožilstva in okrajna sodišča',
   'Ena kontaktna oseba za vsa naročila', 'Mesečna poročila o porabi']),

 'industrija': _page(
  'Tehnično prevajanje za industrijo in energetiko',
  'Tehnična besedila, prevedena s poznavanjem stroke. Prevaja prevajalec, ki pozna stroko in ga izberemo glede na vaše besedilo.',
  ['Navodila za uporabo, specifikacije, varnostna dokumentacija in tehnična poročila morajo biti natančni in v vseh jezikih enotni. Napačen izraz v navodilih ni le jezikovna napaka, lahko pomeni težavo pri uporabi izdelka.',
   'Zato tehnična besedila ne prevajamo z naključnim prevajalcem. Za vsako besedilo izberemo prevajalca, ki pozna področje, vsak prevod pa pregleda še drugi jezikoslovec.'],
  'Kaj vam ponujamo',
  ['Tehnična dokumentacija, navodila, specifikacije', 'Enotna terminologija v vseh dokumentih in jezikih',
   'Obsežnejša besedila razdelimo med več prevajalcev', 'Običajno 8 strani na delovni dan', 'Vsak prevod pregleda še drugi jezikoslovec']),

 'turizem': _page(
  'Prevajanje za turizem, kulturo in dogodke',
  'Besedila in tolmačenje za goste, obiskovalce in nastopajoče. Muzeji, festivali in turistične ustanove nam zaupajo prevode in lektoriranje.',
  ['Besedila za goste in obiskovalce so podoba ustanove. Razstavni teksti, brošure, spletne strani in programi prireditev morajo v tujem jeziku zveneti naravno in imeti enak ton kot izvirnik.',
   'Pri dogodkih so roki pogosto kratki, zato delamo hitro, več jezikov naenkrat pa vodi ena kontaktna oseba.'],
  'Kaj vam ponujamo',
  ['Prevodi razstavnih besedil, brošur in spletnih strani', 'Lektoriranje v ohranjenem avtorskem tonu ustanove',
   'Tolmačenje na prireditvah, konferencah in strokovnih razpravah', 'Hitri roki ob odprtjih in sezonskih kampanjah',
   'Več jezikov naenkrat, ena kontaktna oseba']),

 'finance': _page(
  'Prevajanje za finance in zavarovalništvo',
  'Zaupni dokumenti, prevedeni dosledno in varno. Prevodi pogodb, poročil in dokumentacije z enotno terminologijo.',
  ['Finančna besedila so natančna in pogosto zaupna: pogodbe, poročila, pogoji poslovanja, zavarovalniški dokumenti. Napačno prevedena številka ali izraz lahko spremeni pomen dokumenta, zato je pomembna dosledna terminologija.',
   'Vsa naročila potekajo v okviru pogodbe o zaupnosti, za uradne dokumente pa opravimo sodne prevode z žigom sodnega tolmača.'],
  'Kaj vam ponujamo',
  ['Pogodba o zaupnosti (NDA) za vsa naročila', 'Dokumenti ostanejo zaupni in jih hranimo eno leto',
   'Dosledna terminologija v poročilih in pogojih poslovanja', 'Sodni prevodi z žigom sodnega tolmača', 'Okvirne pogodbe za redna naročila']),

 'znanost': _page(
  'Prevajanje za izobraževanje in znanost',
  'Znanstvena in izobraževalna besedila na ravni stroke. Prevajamo in lektoriramo za fakultete, inštitute in raziskovalne projekte.',
  ['Znanstveni članki, prijave projektov in študijska gradiva imajo svojo terminologijo in svoj slog. Prevajalec mora poznati področje, besedilo pa mora biti pred objavo jezikovno brezhibno.',
   'Pri večjih projektih poskrbimo, da je terminologija enotna v vseh delih besedila, tudi če jih prevaja več prevajalcev.'],
  'Kaj vam ponujamo',
  ['Članki, prijave projektov in študijska gradiva', 'Prevajalec s poznavanjem stroke glede na vaše besedilo',
   'Lektoriranje pred objavo', 'Enotna terminologija v večjih projektih', 'Popusti za večja ali stalna naročila']),

 'marketing': _page(
  'Prevajanje za marketing in komunikacije',
  'Besedila, ki v vsakem jeziku zvenijo kot vaša blagovna znamka. Naravni govorci ciljnega jezika sporočilo prilagodijo trgu, ne le prevedejo besed.',
  ['Slogan, oglas ali kampanja, prevedena dobesedno, pogosto ne deluje. Sporočilo je treba prilagoditi trgu, tonu blagovne znamke in navadam ciljnega občinstva.',
   'Zato delamo s glosarjem in slogovnim vodnikom vaše blagovne znamke, spletne strani pa prevajamo tako, da jih iskalniki lahko najdejo.'],
  'Kaj vam ponujamo',
  ['Glosar in slogovni vodnik vaše blagovne znamke', 'Transkreacija sloganov, oglasov in kampanj',
   'Prevodi spletnih strani, optimizirani za iskalnike (SEO)', 'Lektoriranje pred objavo', 'Hitri roki za kampanje in sporočila za javnost']),

 'pravo': _page(
  'Prevajanje za pravne službe in odvetništvo',
  'Zanesljivi prevodi za pravne službe in odvetništvo. Za odvetniške pisarne in pravne službe prevajajo prevajalci, ki poznajo pravno terminologijo, sodne prevode z uradno veljavo pa opravijo sodni tolmači.',
  ['Pogodbe, pooblastila in sodne listine zahtevajo natančno pravno terminologijo in dosledno rabo izrazov v vseh dokumentih. Pri pravnih besedilih je vsak izraz pomemben.',
   'Za listine, ki jih zahtevajo sodišča in uradi, pripravimo sodno overjene prevode. Cena sodnih prevodov je enotna za vse jezike, za začetek zadošča sken dokumenta.'],
  'Kaj vam ponujamo',
  ['Pogodbe, pooblastila in sodne listine', 'Sodno overjeni prevodi z žigom sodnega tolmača',
   'Enotna cena sodnih prevodov za vse jezike', 'Zadošča sken dokumenta', 'Dosledna terminologija v vseh dokumentih']),

 'tehnologija': _page(
  'Prevajanje za tehnologijo in komunikacije',
  'Digitalne platforme, komunikacijske storitve in pametne naprave potrebujejo večjezično vsebino, ki deluje naravno v vsakem jeziku.',
  ['Spletne strani, aplikacije, programska oprema, pomoč uporabnikom in obvestila morajo v vsakem jeziku delovati enako dobro kot v izvirniku. Besedilo mora biti kratko, razumljivo in terminološko dosledno, ker ga uporabnik vidi na zaslonu ali v pogovornem oknu.',
   'Pri vsebini, ki jo najprej prevede stroj ali umetna inteligenca, naši prevajalci prevod pregledajo in popravijo, da je pred objavo brez napak in zveni naravno.'],
  'Kaj vam ponujamo',
  ['Lokalizacija spletnih strani, aplikacij in programske opreme', 'Prevodi uporabniške dokumentacije, pomoči in obvestil',
   'Urejanje strojnih prevodov in prevodov, ki jih izdela umetna inteligenca', 'Lektoriranje pred objavo', 'Enotna terminologija v vseh jezikih in izdelkih']),
}
