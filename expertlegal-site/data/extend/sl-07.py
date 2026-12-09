T, F = 'Na kratko', 'Pogosta vprašanja'
ARTICLES = [
 dict(path='/znanje/lokalizacija-mobilnih-aplikacij', tldr_h=T, faq_h=F,
  tldr=['Lokalizacija mobilne aplikacije ni le prevod nizov, ampak prilagoditev celotne izkušnje: vmesnik, opisi v trgovinah, zaslonske slike, obvestila in pomoč.',
        'Nizi morajo biti ločeni od kode (.strings, .xml, .json); spajanju nizov v kodi se izogibajte, ker se v slovenščini sklanjatve ne ujemajo.',
        'Opis v trgovini App Store in Google Play vpliva na prenose in iskanje, zato ga je treba lokalizirati kot SEO vsebino, ne le prevesti.',
        'Po lokalizaciji je priporočljivo jezikovno testiranje v dejanski aplikaciji: prelomi, kontekst in dolžina besedil.'],
  body=[
   ('Zakaj lokalizirati mobilno aplikacijo', [
     'Uporabniki prenašajo aplikacije v svojem jeziku. Lokalizacija mobilne aplikacije ni le prevod nizov, ampak prilagoditev celotne izkušnje ciljnemu trgu. Aplikacija, ki je razumljiva takoj po namestitvi, ima več aktivacij in dlje ohrani uporabnike. Aplikacija, ki ostane v tujem jeziku, izgubi uporabnike že ob prvem zaslonu.',
     'Pri mobilnih aplikacijah je prostor omejen, uporabnikova pozornost pa kratka. Vsak niz mora biti zato jedrnat, razumljiv in primeren za mali zaslon. To je zahtevno tudi za prevajalca: besedilo mora biti natančno in kratko hkrati.']),
   ('Kaj lokaliziramo', [
     ('ul', ['nize uporabniškega vmesnika: gumbe, menuje, obvestila in sporočila o napakah;',
             'opise v trgovinah App Store in Google Play, ključne besede in zaslonske slike;',
             'zaslonke, ikone in grafike z besedilom;',
             'e-pošto, potisna obvestila in obvestila v aplikaciji;',
             'vsebino pomoči, pogosta vprašanja in navodila za uvajanje (onboarding);',
             'pravna besedila: pogoje uporabe, politiko zasebnosti in obvestila o dovoljenjih;',
             'plačilne zaslone, naročnine in opise nakupov v aplikaciji.'])]),
   ('Priprava kode', [
     'Nizi morajo biti ločeni od kode, v datotekah, kot so .strings in .stringsdict (iOS), .xml (Android), .json ali .arb (Flutter). Izogibajte se spajanju nizov v kodi: stavek, ki ga sestavite iz delov (»Imate« + število + »sporočil«), v slovenščini ne deluje, ker se sklon in dvojina spreminjata glede na število. Uporabite nize z zamenljivimi vrednostmi in pravili za množino (plural rules), ki jih sistem podpira.',
     'Slovenščina ima dvojino in več oblik množine, zato niz »1 sporočilo«, »2 sporočili«, »3 sporočila«, »5 sporočil« zahteva štiri različice. Če aplikacija predvideva samo ednino in množino, je to treba popraviti pred prevodom. Podobno velja za spol: v slovenščini se glagoli in pridevniki ujemajo s spolom uporabnika, kar zahteva premišljeno oblikovanje besedil (npr. nevtralne formulacije).',
     'Prav tako je treba vnaprej predvideti daljša besedila: gumb, ki je v angleščini dolg pet znakov, je lahko v slovenščini ali nemščini dvakrat daljši. Vmesnik naj se prilagaja dolžini besedila, ne obratno.']),
   ('Opisi v trgovinah in iskanje', [
     'Opis aplikacije v trgovini je tudi iskalna vsebina. Naslov, podnaslov, ključne besede in opis vplivajo na to, kdaj se aplikacija prikaže pri iskanju. Zato opisa ne prevajamo dobesedno, ampak ga prilagodimo besedam, ki jih uporabniki v ciljnem jeziku dejansko iščejo. To je ločena naloga, ki je pogosto pomembnejša od prevoda notranjih nizov.',
     'Posebna omejitev je dolžina: naslov v App Store ima 30 znakov, podnaslov prav tako omejen prostor, polje s ključnimi besedami 100 znakov. Prevajalec mora v tem prostoru povedati bistvo in uporabiti pravi izraz.',
     'Zaslonske slike so pogosto prvi stik z uporabnikom. Besedilo na njih je treba lokalizirati, pri čemer se lahko spremeni tudi izbira prizorov ali primerov, da bolje ustrezajo ciljni kulturi.']),
   ('Obvestila in komunikacija', [
     'Potisna obvestila imajo še več omejitev: kratko besedilo, pogosto brez konteksta, ki ga mora uporabnik razumeti v hipu. Ton je pomemben: preveč vsiljivo besedilo uporabnika odvrne, prehladno ga ne pritegne. Priporočamo, da se ton in pogostost obvestil določita za vsak trg posebej, saj se navade razlikujejo.',
     'Pravna besedila (politika zasebnosti, pogoji, obvestila o dovoljenjih) morajo ustrezati zahtevam trgovin in zakonodaje. Prevajalec poskrbi za jezik, pravnik za vsebino.']),
   ('Testiranje', [
     'Po lokalizaciji priporočamo jezikovno testiranje v dejanski aplikaciji. Preverimo, ali so nizi pravilno prikazani, ali se ujemajo kontekstno in ali je dolžina besedila primerna za zaslone. Testiranje odkrije napake, ki jih pri prevodu iz tabele ni mogoče opaziti: odrezane gumbe, nepravilne oblike množine, pomešane jezike in manjkajoče nize.',
     'Testiranje je smiselno ponoviti pred vsako večjo izdajo. Če imate več naprav (telefon, tablični računalnik), preverimo tudi te.']),
   ('Pogoste napake', [
     'Prva napaka je prevod brez konteksta: niz »Open« je lahko »Odpri« ali »Odprto« in prevajalec ne more vedeti, kateri pomen velja. Druga napaka je trdo kodirano besedilo, ki ni v datotekah z nizi in zato ostane neprevedeno. Tretja napaka je pozabljen del izkušnje: obvestila v sistemu, sporočila o napakah iz strežnika, e-pošta po nakupu. Četrta je pomanjkanje procesa, zaradi česar novi nizi po izdaji ostanejo neprevedeni.']),
   ('Kako začeti', [
     'Pošljite izvozne datoteke z nizi, posnetke zaslona ali dostop do testne različice, seznam jezikov in opis ciljne publike. Pripravimo glosar, prevedemo nize in opise v trgovini ter po potrebi opravimo testiranje. Pri aplikacijah, ki se pogosto posodabljajo, vzpostavimo neprekinjen tok, v katerem se prevajajo samo novi nizi.'])],
  faq=[('Katere formate datotek podpirate?', 'iOS (.strings, .stringsdict, .xcstrings), Android (.xml), Flutter (.arb), JSON, XLIFF, PO in druge standardne formate.'),
       ('Ali prevajate tudi opise za App Store in Google Play?', 'Da. Opise prilagodimo ciljnemu jeziku in iskanju ter upoštevamo omejitve dolžine.'),
       ('Kako rešite množinske oblike v slovenščini?', 'Slovenščina ima dvojino, zato pripravimo štiri oblike množine, kjer je to potrebno. Priporočamo uporabo pravil za množino (plural rules) v kodi.'),
       ('Ali opravljate testiranje v aplikaciji?', 'Da. Jezikovno testiranje opravi govorec ciljnega jezika, ki preveri prelome, pomen in ujemanje s sliko.')]),

 dict(path='/znanje/lokalizacija-spletnih-aplikacij-in-saas', tldr_h=T, faq_h=F,
  tldr=['SaaS podjetja rastejo z vstopom na nove trge; lokalizacija ni enkratna naloga, ampak neprekinjen proces.',
        'Neprekinjeni tok: povezava z repozitorijem ali lokalizacijsko platformo, samodejno zaznavanje novih nizov, prevajalski spomin in dogovorjeni roki.',
        'Prevajalec mora niz videti v kontekstu: posnetki zaslona in opisi nizov bistveno izboljšajo kakovost.',
        'Po lokalizaciji aplikacije potrebujete tudi lokalizirano podporo: pogosta vprašanja, članke pomoči in predloge odgovorov.'],
  body=[
   ('Zakaj je lokalizacija SaaS proces, ne projekt', [
     'SaaS podjetja živijo od mednarodne rasti. A lokalizacija spletne aplikacije je proces, ne enkratna naloga: izdelek se posodablja stalno, prevodi pa morajo slediti. Če se prevajanje izvaja kot projekt, ki ga zaženemo ob vsaki večji izdaji, se hitro zgodi, da je del aplikacije prevedenih, del pa ne, uporabnik pa dobi mešanico jezikov.',
     'Zato je smiselno lokalizacijo vgraditi v razvojni potek, tako da se nov niz prevede takoj po objavi v kodi, ne več tednov pozneje.']),
   ('Neprekinjena lokalizacija', [
     ('ul', ['povezava z repozitorijem (Git) ali lokalizacijsko platformo, tako da prevajalci dobijo nove nize brez ročnega posredovanja;',
             'samodejno zaznavanje novih in spremenjenih nizov;',
             'prevajalski spomin in terminološka baza za doslednost med nizi, dokumentacijo in podporo;',
             'dogovorjen časovni okvir za prevod novih nizov (npr. 24 do 48 ur);',
             'samodejna preverjanja: manjkajoče spremenljivke, razlike v oznakah, preseganje dolžine;',
             'prikaz prevoda v testnem okolju, še pred objavo.']),
     'Najpogostejši pristop je, da razvijalec nize potisne v repozitorij, lokalizacijska platforma jih prevzame in obvesti prevajalce, ti pa jih prevedejo, nato pa se prevodi vrnejo kot predlog za združitev. Za razvijalca to pomeni nič ročnega dela, za prevajalca pa jasno nalogo z ustreznim kontekstom.']),
   ('Kakovost v kontekstu', [
     'Prevajalec mora videti niz v kontekstu: kje se pojavi, kaj ga obdaja in kaj uporabnik pravkar naredi. Zaslonski posnetki in opisi nizov bistveno izboljšajo kakovost. Niz »Save« je lahko gumb za shranjevanje, naslov razdelka ali del stavka; vsak primer zahteva drugačen prevod.',
     'Zato priporočamo, da razvijalci v kodi dodajo kratke komentarje za prevajalce ali da lokalizacijska platforma samodejno zajame zaslonske slike. Vlaganje v kontekst je ceneje kot popravljanje napak po objavi.',
     'Za SaaS izdelke so pomembna tudi pravila za množine, spol in zapis datumov. Če se zapis datuma generira v kodi, mora upoštevati lokalne nastavitve uporabnika, sicer so prevodi neustrezni, čeprav so besedila pravilna.']),
   ('Terminologija izdelka', [
     'Vsak SaaS izdelek ima svoj besednjak: imena funkcij, vlog, paketov in nastavitev. Ti izrazi se pojavljajo v vmesniku, dokumentaciji, e-pošti, marketingu in podpori. Če se v vmesniku funkcija imenuje »Nadzorna plošča«, v dokumentaciji pa »Dashboard« ali »Pregledna plošča«, uporabniki ne vedo, ali gre za isto stvar.',
     'Zato pred začetkom pripravimo glosar in ga uporabljamo v vseh vsebinah. Pri imenih funkcij je treba sprejeti odločitev: ali ostanejo v angleščini (kot blagovna znamka) ali se prevedejo. Ko je odločitev sprejeta, velja povsod.']),
   ('Večjezična podpora', [
     'Po lokalizaciji aplikacije potrebujete tudi lokalizirano podporo uporabnikom: pogosta vprašanja, članke v centru za pomoč, predloge odgovorov in e-poštna obvestila. Uporabnik, ki aplikacijo uporablja v svojem jeziku, pričakuje, da bo tudi podpora na voljo v njem. Če se mora pogovoriti v tujem jeziku, ima občutek, da ga podjetje ne jemlje resno.',
     'Prevajalski spomin lahko uporabljate tudi za podporo: odgovori, ki se pogosto ponavljajo, se prevedejo enkrat in se uporabijo v vseh kanalih.']),
   ('Skladnost in varnost', [
     'Pri SaaS izdelkih je pomembna tudi skladnost: politika zasebnosti, pogoji uporabe, obdelovalske pogodbe in obvestila o varnosti morajo biti v jezikih, v katerih izdelek tržite. Uporabnik v EU ima pravico razumeti, kako se njegovi podatki obdelujejo. Prevod mora biti dosleden z izvirnikom, vsebino pa mora potrditi pravnik.',
     'Zaupnost je pomembna tudi pri prevajanju: prevajalci ne smejo imeti dostopa do podatkov strank. Delamo samo z nizi in vsebinami izdelka, ne s podatki uporabnikov.']),
   ('Kako začeti', [
     'Povejte, v katerem repozitoriju ali platformi so nizi, v katere jezike želite in kolikšna je pričakovana količina novih nizov. Pripravimo glosar, pilotni prevod in predlog poteka dela. Po uskladitvi lahko začnemo z neprekinjenim tokom, v katerem prevajalci dobivajo samo nove ali spremenjene nize.'])],
  faq=[('S katerimi lokalizacijskimi platformami delate?', 'S priljubljenimi platformami (npr. Crowdin, Lokalise, Phrase, Smartling) ali neposredno prek repozitorija Git in izvoznih formatov.'),
       ('Kako hitro prevedete nove nize?', 'Običajno v 24 do 48 urah, pri nujnih nizih hitreje. Rok dogovorimo vnaprej.'),
       ('Ali prevajate tudi dokumentacijo in pomoč uporabnikom?', 'Da. Dokumentacija, članki pomoči in e-pošta uporabljajo isti glosar in spomin kot vmesnik.'),
       ('Kako zagotovite, da prevajalec razume kontekst?', 'S posnetki zaslona, opisi nizov in dostopom do testnega okolja. Prosimo tudi za komentarje v kodi pri dvoumnih nizih.')]),

 dict(path='/znanje/lokalizacija-video-vsebin', tldr_h=T, faq_h=F,
  tldr=['Video je danes glavni format vsebine; za tuje občinstvo imate dve možnosti: podnapise ali sinhronizacijo (dubbing).',
        'Podnapisi so najhitrejša in najcenejša možnost, a imajo omejitve števila znakov in hitrosti branja.',
        'Sinhronizacija se izplača za oglase in vsebine, kjer je slika pomembnejša, prevod pa se prilagodi dolžini in ritmu govora.',
        'Postopek: prepis, prevod z označevanjem časa, jezikovni pregled, izvoz (SRT/VTT) ali priprava scenarija za snemanje.'],
  body=[
   ('Podnapisi ali sinhronizacija: kaj izbrati', [
     'Video je danes glavni format vsebine. Za tuje občinstvo imate dve možnosti: podnapise ali sinhronizacijo (dubbing). Obe zahtevata strokoven prevod, vendar se bistveno razlikujeta po ceni, roku in učinku. Izbira je odvisna od vrste vsebine, občinstva in proračuna.',
     'Podnapisi so primerni za večino poslovnih in učnih vsebin: predstavitve, izobraževanja, intervjuje, spletne seminarje. Sinhronizacija se izplača za oglase, animirane vsebine in izdelke, ki ciljajo na občinstvo, ki ne bere podnapisov (otroci, nekatere starejše skupine, nekateri trgi).']),
   ('Podnapisi', [
     ('ul', ['najhitrejša in najcenejša možnost;',
             'omejitev števila znakov v vrstici (običajno okoli 42) in hitrosti branja (do približno 17 znakov na sekundo);',
             'prevod mora biti krajši od izvirnika, a popoln po pomenu;',
             'časovno označevanje (in/out) mora slediti govoru in rezom v sliki;',
             'razlikovanje med podnapisi za gledalce in podnapisi za gluhe in naglušne, ki vključujejo tudi opise zvokov.']),
     'Podnapis ni dobeseden zapis govora. Gledalec ga bere hkrati s sliko, zato mora biti povzet, jasen in razdeljen na smiselne enote. Prevajalec se mora odločiti, kaj izpustiti (ponavljanja, polnila, nepomembne podrobnosti), da ostane čas za bistveno.',
     'Za dostopnost so podnapisi pogosto obvezni: nekatere zakonodaje (npr. za javne ustanove) zahtevajo podnapise za gluhe in naglušne. Podnapisi koristijo tudi gledalcem, ki video gledajo brez zvoka, in so uporabni za iskalnike.']),
   ('Sinhronizacija', [
     'Podnapisi so primerni za večino poslovnih in učnih vsebin. Sinhronizacija se izplača za oglase in vsebine, kjer je slika pomembnejša: prevod se prilagodi dolžini in ritmu govora, da se ujema z gibanjem ustnic (lip-sync) ali vsaj z dolžino replik. Pri sinhronizaciji prevajalec piše besedilo, ki ga bo igralec izgovoril, zato mora biti jezik naraven, ritem pa ustrezen.',
     'Sinhronizacija zahteva več korakov: prevod in prilagoditev scenarija, izbira glasov, snemanje v studiu, montaža in nadzor kakovosti. Zato je dražja in daljša od podnapisov. Cenejša alternativa je pripoved (voice-over), pri kateri se izvirni govor delno sliši pod prevedenim glasom, kar je običajno pri dokumentarnih in izobraževalnih vsebinah.']),
   ('Postopek', [
     'Postopek je običajno naslednji: prepis izvirnika (če ni scenarija), prevod z označevanjem časa, jezikovni pregled, izvoz v formatu SRT ali VTT ali priprava scenarija za snemanje. Za objavo na spletu so običajni formati SRT, VTT in SBV, za televizijo in kino pa strožji formati.',
     'Če imate scenarij, je delo hitrejše in natančnejše. Če ga nimate, najprej pripravimo prepis, ki ga lahko potrdite. Prepis je tudi koristen izdelek sam po sebi: iz njega lahko pripravite besedilo za spletno stran ali članek.',
     'Zaključni pregled opravi nekdo, ki video vidi s podnapisi, saj le tako ugotovi, ali bralna hitrost ustreza ali podnapis zakriva pomemben del slike.']),
   ('Grafike in besedilo v sliki', [
     'Video pogosto vsebuje besedilo v sliki: naslove, imena govorcev, grafikone, zaslonske posnetke. Ta besedila je treba prevesti ali zamenjati. Če so na voljo izvorne datoteke (After Effects, Premiere), se besedilo zamenja v njih; če ne, se doda prosojna plast ali se podnapis prilagodi. Pri načrtovanju videa za več jezikov je koristno že vnaprej pustiti besedilo na ločeni plasti.']),
   ('Pogoste napake', [
     'Najpogostejša napaka so predolgi podnapisi, ki jih gledalec ne uspe prebrati. Druga je neusklajeno časovno označevanje, zaradi katerega podnapis prehiteva ali zamuja. Tretja je napačna segmentacija: stavek je razdeljen na dva podnapisa na neprimernem mestu. Četrta je neenotna terminologija med videi v isti seriji.']),
   ('Kako začeti', [
     'Pošljite video ali povezavo, scenarij (če obstaja), ciljne jezike in namen uporabe. Predlagamo rešitev (podnapisi, sinhronizacija ali pripoved) in pripravimo ponudbo z rokom in ceno. Pri serijah videov vzpostavimo glosar in slogovni vodnik, da so podnapisi dosledni.'])],
  faq=[('Kaj je cenejše: podnapisi ali sinhronizacija?', 'Podnapisi so bistveno cenejši in hitrejši. Sinhronizacija se izplača pri oglasih in vsebinah za občinstvo, ki ne bere podnapisov.'),
       ('V katerih formatih dostavite podnapise?', 'SRT, VTT, SBV in drugih standardnih formatih; po potrebi tudi vgrajeno v video.'),
       ('Ali pripravljate podnapise za gluhe in naglušne?', 'Da. Vključujejo tudi opise zvokov in govorcev.'),
       ('Ali potrebujete scenarij?', 'Ni nujen. Če ga nimate, pripravimo prepis, ki ga lahko potrdite.')]),

 dict(path='/znanje/medicinska-terminologija-slovenscina', tldr_h=T, faq_h=F,
  tldr=['Slovenska medicinska terminologija je mešanica latinskih izrazov, uveljavljenih slovenskih nazivov in novih izrazov, ki se še oblikujejo.',
        'Besedilo za zdravnike uporablja strokovno terminologijo; besedilo za bolnike mora biti razumljivo, zato isti vsebini ustreza povsem drug prevod.',
        'V daljših dokumentih in serijah uporabljamo terminološke baze, da se pojmi ne spreminjajo med razdelki.',
        'Zdravstvena besedila prevajajo prevajalci z medicinskim znanjem in po potrebi strokovni pregled.'],
  body=[
   ('Zakaj je slovenska medicinska terminologija poseben izziv', [
     'Slovenska medicinska terminologija je posebna mešanica: latinski izrazi, uveljavljeni slovenski nazivi in novi izrazi, ki se še oblikujejo. Prevajalec se mora v tem znajti: ve, kdaj uporabiti latinski izraz, kdaj slovenski ekvivalent, kdaj angleški izraz, ki ga je stroka že sprejela, in kdaj besedilo prilagoditi laiku.',
     'Poleg tega se medicina hitro spreminja. Nova zdravila, tehnike, bolezni in diagnostični postopki vsako leto prinesejo nove izraze, ki jih slovenščina še ni dokončno prevzela. Prevajalec mora zato spremljati terminološke vire in strokovne razprave, ne zgolj slovarje.']),
   ('Trije viri terminologije', [
     ('ul', ['latinski izrazi, ki se v strokovni rabi ohranijo (npr. appendix, femur, musculus);',
             'uveljavljeni slovenski nazivi (slepič, stegnenica, mišica), ki jih uporabljajo tudi v vsakdanjem govoru;',
             'terminološki viri: medicinski terminološki slovarji, terminološke baze (npr. Evroterm in baze ZRC SAZU), pa tudi uradna besedila, kot so povzetki glavnih značilnosti zdravil.']),
     'Pri izbiri izraza upoštevamo tri vprašanja: kdo bo besedilo bral, kako je izraz uveljavljen v stroki in ali ga zahteva predpis ali standard. Prevajalec ne ustvarja novih izrazov, kjer ustrezni že obstajajo, vendar tudi ne sme slepo uporabljati zastarelih.']),
   ('Za koga je besedilo namenjeno', [
     'Besedilo za zdravnike uporablja strokovno terminologijo; besedilo za bolnike mora biti razumljivo. Ista vsebina zahteva povsem drugačen prevod. Navodila za bolnike pišemo s preprostim jezikom, brez nepotrebnih strokovnih izrazov, in ob prvi omembi razložimo tiste, ki jih ni mogoče izpustiti. Pri strokovnih člankih in kliničnih poročilih pa pojasnil ni, saj bi bile odveč.',
     'Pomembno je tudi, da prevod ne spremeni obsega izjave. Če izvirnik pravi »verjetno povzroča«, prevod ne sme reči »povzroča«. V medicini so stopnje gotovosti del vsebine, ne sloga.',
     'Posebna pozornost velja imenom zdravil in učinkovin: uporabljamo mednarodna nelastniška imena (INN) in registrirana imena v skladu z uradnimi viri, ne pa lastnih rešitev.']),
   ('Doslednost', [
     'V daljših dokumentih in serijah dokumentov uporabljamo terminološke baze, da se pojmi ne spreminjajo med razdelki in dokumenti. Če se v enem delu izraz prevede »srčno popuščanje«, v drugem »odpoved srca«, bralec utegne misliti, da gre za različna stanja. Pri kliničnih poskusih, navodilih za zdravila in medicinski dokumentaciji so tovrstna neskladja še posebej škodljiva.',
     'Z naročniki gradimo glosarje, ki jih potrdi strokovnjak naročnika. Ob novih projektih se glosar razširi, odobreni izrazi pa se uporabljajo v vseh dokumentih.']),
   ('Razlike med slovenščino in drugimi jeziki', [
     'Medicinski izrazi v drugih jezikih se pogosto močno opirajo na latinščino ali grščino (npr. angleščina), medtem ko slovenščina uporablja več domačih tvorjenk. Nekateri izrazi imajo v slovenščini več ustreznic, odvisno od področja ali ustanove. V takih primerih izberemo izraz, ki ga uporablja ciljna stroka ali naročnik, in ga uporabljamo dosledno.',
     'Posebnost so kratice: mnoge angleške kratice (npr. MRI, ECG) se uporabljajo tudi v slovenščini, nekatere pa imajo slovenske različice (MR, EKG). Prevajalec mora vedeti, katera oblika je uveljavljena v dani stroki.']),
   ('Kdo prevaja medicinska besedila', [
     'Medicinska besedila prevajajo prevajalci z medicinskim znanjem ali izkušnjami s področja, po potrebi pa jih pregleda strokovnjak (zdravnik, farmacevt). Vsak projekt prestane neodvisen pregled in preverjanje terminologije. Kakovost zagotavljamo po standardih ISO 9001 in ISO 17100.',
     'Zaupnost je pri zdravstvenih besedilih izjemno pomembna, saj vsebujejo osebne podatke o zdravju. Z vsemi prevajalci imamo sklenjene dogovore o zaupnosti in obdelujemo datoteke v nadzorovanem okolju.']),
   ('Kako začeti', [
     'Pošljite besedilo, navedite občinstvo (strokovnjaki, bolniki, regulatorji) in ciljni jezik. Če imate glosar ali prejšnje prevode, jih priložite. Po prejemu informacij v enem delovnem dnevu pripravimo ponudbo z rokom in ceno.'])],
  faq=[('Ali prevajate tudi za bolnike?', 'Da. Besedila za bolnike prevajamo v preprostem, razumljivem jeziku, strokovne izraze pa razložimo ob prvi omembi.'),
       ('Ali uporabljate latinske izraze ali slovenske?', 'Odvisno od občinstva in uveljavljene rabe. V strokovnih besedilih ohranimo latinske izraze, kjer so običajni, v besedilih za bolnike uporabimo slovenske nazive.'),
       ('Kako zagotovite enotnost terminologije?', 'S terminološko bazo, ki jo potrdi naročnik, in prevajalskim spominom.'),
       ('Ali medicinske prevode pregleda strokovnjak?', 'Po potrebi da. Pri zahtevnejših besedilih vključimo strokovni pregled zdravnika ali farmacevta.')]),
]

A = {a['path'].split('/')[-1]: a for a in ARTICLES}
A['lokalizacija-mobilnih-aplikacij']['body'].append(('Nenehne posodobitve', [
  'Mobilne aplikacije se posodabljajo pogosto, zato je lokalizacija proces, ne enkratno opravilo. Nove funkcije prinašajo nove nize, nova obvestila in nove opise v trgovini. Z uporabo prevajalskega spomina in povezave z repozitorijem se prevajajo samo nove besede, rok pa je dovolj kratek, da ne zadržuje izdaje.']))
A['lokalizacija-spletnih-aplikacij-in-saas']['body'].insert(5, ('Pogoste napake pri lokalizaciji SaaS', [
  'Prva napaka je lokalizacija ob koncu razvoja: ko je izdelek že zasnovan, se izkaže, da zasloni ne prenesejo daljšega besedila, da so nizi sestavljeni iz delov in da datumi niso lokalizirani. Popravljanje je dražje kot pravilna zasnova na začetku. Druga napaka je preveč dobesedno prevajanje: izrazi iz razvojnega žargona (»workspace«, »seat«, »tenant«) so lahko v slovenščini nerazumljivi uporabnikom, ki niso razvijalci.',
  'Tretja napaka je neenotnost med izdelkom in marketingom: spletna stran govori o »paketih«, izdelek o »načrtih«, račun o »naročninah«. Uporabnik ne ve, ali gre za isto stvar. Četrta napaka je zanemarjanje e-pošte in obvestil, ki jih sistem pošilja samodejno, a so pogosto prvi stik z izdelkom po registraciji.',
  'Peta napaka je odsotnost testiranja. Ko se prevedeni niz prvič prikaže v izdelku, se pokaže marsikaj: odrezani gumbi, napačne oblike množine, pomešani jeziki. Zato priporočamo, da prevode najprej objavite v testnem okolju in jih pregledate, še preden gredo v produkcijo.']))
A['lokalizacija-spletnih-aplikacij-in-saas']['body'].append(('Poslovni učinek lokalizacije', [
  'Lokalizacija se ne meri v besedah, ampak v rezultatih: več registracij, višji delež aktivacije, manj zahtevkov podpori in boljša zadržanost uporabnikov. Priporočamo, da po lokalizaciji spremljate te kazalnike po jezikih in ugotavljate, katera področja še potrebujejo izboljšavo. Podatki pomagajo odločiti, ali se splača dodati nov jezik ali nadgraditi obstoječega.']))
A['lokalizacija-video-vsebin']['body'].insert(5, ('Kdaj kaj izbrati: primeri', [
  'Podjetje pripravi serijo usposabljanj za zaposlene v tujih podružnicah. Videi so dolgi, vsebina je informativna in se pogosto posodablja. Podnapisi so tu očitna izbira: hitri so, cenejši in omogočajo posodobitve brez ponovnega snemanja. Podjetje pripravi kratek oglas za televizijo ali družbena omrežja, ki ciljajo na splošno občinstvo. Tu se splača razmisliti o sinhronizaciji ali o ponovnem snemanju v ciljnem jeziku, ker oglas ne sme zahtevati branja.',
  'Pri izdelčnih predstavitvah, kjer govorec razlaga pred kamero, so podnapisi običajno dovolj. Pri animiranih razlagalnih videih je sinhronizacija pogosto enostavnejša, ker ni obrazov, ki bi jih bilo treba uskladiti. Pri dokumentarnih in izobraževalnih vsebinah se uporablja pripoved (voice-over).',
  'V vsakem primeru je dobro pripraviti video tako, da ga je mogoče lokalizirati: čisto zvočno sled, ločeno od glasbe, besedilo na plasteh in prostor za podnapise.']))
A['lokalizacija-video-vsebin']['body'].append(('Dostopnost in iskalniki', [
  'Podnapisi in prepisi niso samo prevod, ampak tudi dostopnost in vidnost. Gluhi in naglušni gledalci jih potrebujejo, iskalniki pa jih preberejo in uporabijo za razvrščanje. Če video objavite z besedilom v več jezikih, ga lahko najdejo tudi uporabniki, ki iščejo v različnih jezikih. To je koristen stranski učinek lokalizacije videa.']))
A['medicinska-terminologija-slovenscina']['body'].insert(5, ('Pogoste napake pri prevajanju medicinskih besedil', [
  'Najpogostejša napaka so lažni prijatelji: angleško »medication« ni »medikacija« v vsakem pomenu, »evidence« ni »evidenca«, »sensitive« ni vedno »senzibilen«. Druga napaka je uporaba izrazov, ki jih zdravniki sicer uporabljajo v pogovoru, v pisnih besedilih pa niso ustrezni. Tretja je neskladje med izrazi v naslovu, besedilu in povzetku. Četrta je zamenjava vrste ali stopnje bolezni zaradi preslabega poznavanja klasifikacij (npr. MKB).',
  'Posebej previdni smo pri odmerkih, enotah in poti dajanja zdravil: napaka v tem delu ima lahko resne posledice. Zato vse številke in enote preverimo še enkrat pri neodvisnem pregledu.',
  'Pri prevajanju v slovenščino je pomembno tudi razlikovanje med spoloma in členi, ki jih angleščina ne pozna, zato je treba pri opisu bolnikov in zdravnikov izbrati nevtralne ali ustrezne oblike.']))
A['medicinska-terminologija-slovenscina']['body'].append(('Viri in posodabljanje znanja', [
  'Prevajalci medicinskih besedil spremljajo terminološke baze, strokovne revije in uradne dokumente (npr. povzetke glavnih značilnosti zdravil, ki jih potrjujejo regulatorji). Ob novih izrazih jih zabeležimo v glosar skupaj z virom in datumom, da je mogoče kasneje preveriti, zakaj je bil izbran določen izraz.']))
