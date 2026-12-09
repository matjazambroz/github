T, F = 'Na kratko', 'Pogosta vprašanja'
ARTICLES = [
 dict(path='/znanje/api-dokumentacija-prevod', tldr_h=T, faq_h=F,
  tldr=['Prevajajo se opisi, vodniki in pojasnila; imena metod, parametrov, končnih točk in primeri kode ostanejo nespremenjeni.',
        'Prevod poteka neposredno v datotekah repozitorija (Markdown, MDX, OpenAPI), zato se sintaksa in povezave ne pokvarijo.',
        'Brez slogovnega vodnika in glosarja se terminologija med dokumenti razhaja; dogovorite ju pred začetkom dela.',
        'Lokalizirana dokumentacija zmanjša obremenitev podpore in razvijalcem olajša prvi korak z vašim izdelkom.'],
  body=[
   ('Zakaj lokalizirati razvijalsko dokumentacijo', [
     'Dokumentacija API-jev in SDK-jev je pogosto prva stvar, ki jo razvijalec vidi, še preden preizkusi izdelek. Če je napisana samo v angleščini, to na večini trgov ni ovira za izkušene inženirje, je pa ovira za manjše ekipe, javne naročnike, študente in podjetja, kjer je razvijalska skupina razdeljena po jezikih. Lokalizirana dokumentacija zato ne zamenja angleške različice, ampak razširi krog ljudi, ki izdelek sploh začnejo uporabljati.',
     'Drug razlog je podpora. Ko so navodila za uvedbo, avtentikacijo ali obravnavo napak razumljiva v maternem jeziku, je manj vprašanj, ki jih mora reševati vaša tehnična podpora. Pri izdelkih za javni sektor ali regulirane panoge je lokalizirana dokumentacija včasih tudi pogoj razpisa.',
     'Dokumentacija ni marketinško besedilo. Bralec jo uporablja kot referenco: išče točno določen parameter, kopira primer in preverja, kaj se zgodi ob napaki. Prevod mora zato biti natančen, dosleden in preverljiv, ne pa »lep«.']),
   ('Kaj se prevaja in kaj ostane nespremenjeno', [
     'Osnovno pravilo je preprosto: kar je za računalnik, ostane; kar je za človeka, se prevede. V praksi pa se pojavi veliko mejnih primerov, zato je smiselno pravila zapisati, še preden prevajalec odpre prvo datoteko.',
     ('ul', ['opisi, vodniki, pojasnila in sporočila o napakah (kadar so namenjena bralcu) se prevajajo;',
             'imena metod, razredov, parametrov, končnih točk, ključev v JSON in vrednosti v zahtevkih se ohranijo;',
             'primeri kode ostanejo nespremenjeni, komentarji v njih pa se prevajajo previdno in samo, če je tako dogovorjeno;',
             'ukazi v terminalu, poti do datotek in imena paketov se ne prevajajo, razlaga ob njih pa se;',
             'zaslonske slike se po potrebi zamenjajo z lokaliziranimi, sicer pa se dodata podnapis in opis v ciljnem jeziku.']),
     'Sporočila o napakah so posebna težava. Če je isto sporočilo del izdelka in dokumentacije, mora biti prevod v obeh enak, sicer bo razvijalec iskal besedilo, ki se v izdelku nikoli ne prikaže. Zato se prevod sporočil o napakah uskladi z lokalizacijo uporabniškega vmesnika, kjer ta obstaja.']),
   ('Tehnični potek dela', [
     'Dokumentacija običajno živi v repozitoriju, v obliki Markdown ali MDX datotek, opisov OpenAPI/Swagger ali v generatorjih statičnih strani. Prevod poteka neposredno v teh datotekah ali prek izvoza v standardnih formatih, pri čemer se ohranijo sintaksa, zamiki, povezave in sidra. Prevajalsko orodje označi kodne bloke in oznake kot zaščiteno vsebino, tako da jih ni mogoče nehote spremeniti.',
     'Pri dokumentaciji, ki se pogosto posodablja, je ključen prevajalski spomin. Ko se spremeni en odstavek v angleščini, je treba prevesti samo ta odstavek, ne celotne strani. To skrajša rok in zmanjša stroške, hkrati pa zagotavlja, da je stavek, ki se pojavi na desetih mestih, na vseh desetih prevedeni enako.',
     'Najbolj praktičen model je neprekinjena lokalizacija: razvojna ekipa objavi spremembo, prevajalska ekipa dobi samo spremenjene nize, prevod pa se vrne kot predlog za združitev (pull request). Tako prevod ne postane ozko grlo ob izdaji nove različice. Ob tem je koristno določiti, katere strani so »obvezne« za prevod ob izdaji in katere lahko zamudijo za nekaj dni.']),
   ('Terminologija in slogovni vodnik', [
     'Del IT terminologije se v slovenščini ne prevaja (deploy, commit, endpoint, token), del pa ima uveljavljene ustreznice (vmesnik, zahtevek, odgovor, preverjanje pristnosti). Meja ni vedno jasna in je med podjetji, skupnostmi in celo med razvijalci različna. Zato je najpomembnejši korak pred prevodom dogovor o glosarju.',
     'Dober slogovni vodnik za razvijalsko dokumentacijo vsebuje: seznam izrazov, ki ostanejo v angleščini; seznam dogovorjenih slovenskih ustreznic; način naslavljanja bralca (ti ali vi); pravila za zapis kod, števil in datumov; ter navodilo, kako se obravnavajo okrajšave. Vodnik se začne z desetimi do dvajsetimi izrazi in raste skupaj z dokumentacijo.',
     'Naslavljanje bralca je odločitev, ki jo marsikatero podjetje preskoči, nato pa jo na polovici dokumentacije obžaluje. V razvijalskih skupnostih je običajno naravnejše »ti« ali brezosebna oblika, v dokumentaciji za javni sektor ali banke pa »vi«. Pomembno je, da je izbira ena in dosledna.']),
   ('Kakovost in preverjanje', [
     'Pri tehnični dokumentaciji je jezikovna lektura premalo. Prevod mora prebrati nekdo, ki razume, kaj koda počne, in preveri, ali opis ustreza dejanskemu obnašanju. V postopku zato združimo prevajalca s tehničnim predznanjem in pregled po prevodu, v katerem preverimo povezave, sidra, oblikovanje in skladnost z glosarjem.',
     'Izogibati se je treba tudi »dobesednim« prevodom, ki so v tehničnem besedilu pogosto zavajajoči. Stavek, ki je v angleščini jasen, lahko v slovenščini postane nerazumljiv, če se ohrani vrstni red besed. Cilj je, da razvijalec brez ugibanja razume, kaj mora storiti.']),
   ('Kako pripraviti projekt', [
     'Pred prvim prevodom pripravite: dostop do repozitorija ali izvoz dokumentacije, seznam strani po prednosti, obstoječi glosar (če obstaja) in kontakt razvijalca, ki lahko odgovori na tehnična vprašanja. Dobro je tudi določiti, kdo odobri končni prevod in v kolikšnem času.',
     'Na podlagi teh podatkov pripravimo ponudbo z rokom in ceno. Pri obsežnih dokumentacijah priporočamo pilotni prevod nekaj strani, na katerem uskladimo slog in terminologijo, preden prevedemo celoto.'])],
  faq=[('Ali se prevajajo tudi primeri kode?', 'Sama koda se ne prevaja. Prevedejo se razlaga ob primeru in, po dogovoru, komentarji v kodi. Imena spremenljivk, funkcij in ključev ostanejo enaka, da primer še vedno deluje.'),
       ('V katerih formatih lahko prevedete dokumentacijo?', 'Delamo neposredno v Markdown, MDX, YAML/JSON, OpenAPI in HTML datotekah ter v izvozih (XLIFF, PO). Zaščitimo kodne bloke in oznake, da jih prevod ne spremeni.'),
       ('Kako rešiti vprašanje angleških izrazov, ki jih razvijalci uporabljajo tudi v slovenščini?', 'Sestavimo glosar, v katerem za vsak izraz določimo, ali ostane v angleščini ali dobi slovensko ustreznico. Ob prvi omembi ga lahko dodatno pojasnimo v oklepaju.'),
       ('Kako pogosto lahko dokumentacijo posodabljamo?', 'Pri dokumentaciji, ki se redno spreminja, uporabljamo prevajalski spomin: prevede se samo spremenjeno besedilo, rok in cena pa sta sorazmerna s spremembo.')]),

 dict(path='/znanje/avtomobilska-industrija-prevod', tldr_h=T, faq_h=F,
  tldr=['Avtomobilski dobavitelji delajo po standardu IATF 16949 in orodjih, kot so APQP, FMEA, PPAP, MSA in SPC; prevod mora to terminologijo poznati.',
        'Kratice se praviloma ohranijo, ob prvi omembi pa se razložijo, tako da dokumentacijo razumejo tudi v proizvodnji.',
        'Delovna navodila in revizijska poročila imajo kratke roke; prevajalski spomin skrajša čas in zagotovi doslednost med serijami.',
        'Napačna terminologija v kontrolnem načrtu ali navodilu lahko pomeni zavrnjeno serijo ali neskladje pri presoji.'],
  body=[
   ('Zakaj je avtomobilska dokumentacija poseben primer', [
     'Avtomobilska industrija je ena najbolj standardiziranih panog. Dobavitelji, ki poslujejo z nemškimi, francoskimi, italijanskimi ali ameriškimi proizvajalci vozil, morajo dokazovati, da njihovi procesi izpolnjujejo zahteve kupca in standarda kakovosti IATF 16949. Dokazi so v obliki dokumentov: načrtov kakovosti, analiz tveganj, kontrolnih načrtov, delovnih navodil in poročil o presojah. Vsi ti dokumenti morajo biti pogosto na voljo v več jezikih: v jeziku kupca, v jeziku proizvodnje in v jeziku nadzornika.',
     'Zato prevod v tej panogi ni administrativno opravilo. Napaka v delovnem navodilu lahko povzroči napačno montažo, neskladje v kontrolnem načrtu pa neskladje pri presoji. Prevajalec mora razumeti proces, ne samo besede.']),
   ('Katere dokumente prevajamo', [
     ('ul', ['dokumentacija kakovosti: načrti kakovosti, analize FMEA (načina in posledic napak), dokumentacija PPAP, kontrolni načrti in analize merilnih sistemov (MSA);',
             'tehnične risbe, specifikacije materialov in specifikacije za dobavitelje;',
             'delovna navodila za proizvodnjo, montažo in končno kontrolo;',
             'revizijska poročila, poročila o neskladjih in korektivni ukrepi (8D);',
             'varnostna in okoljska dokumentacija ter navodila za rokovanje s sestavnimi deli;',
             'pogodbe z dobavitelji, kakovostni sporazumi in splošni nabavni pogoji.']),
     'Posebej občutljiva so poročila o neskladjih in korektivnih ukrepih. Ta besedila imajo pravni in komercialni pomen: kupec iz njih bere, ali je dobavitelj vzrok napake razumel in odpravil. Dvoumen prevod lahko poslabša oceno dobavitelja.']),
   ('Kratice, standardi in terminologija', [
     'Panoga je polna kratic (APQP, PPAP, FMEA, MSA, SPC, PPM, OEE), ki se v slovenščini praviloma ne prevajajo. Ohranijo se, ob prvi omembi v dokumentu pa jih razložimo, da jih razume tudi kdor jih ne pozna. Pri nekaterih kraticah obstajajo tudi uveljavljene slovenske ustreznice (npr. analiza načina in posledic napak), ki jih uporabimo, kadar jih kupec ali panožna praksa pričakuje.',
     'Pomembno je tudi razlikovanje med nemško, angleško in francosko terminologijo. Nemški proizvajalci pogosto uporabljajo lastna poimenovanja, ki jih angleški dokumenti prevzamejo, slovenski pa prilagodijo. Da bi bil prevod dosleden, pred začetkom sestavimo glosar skupaj s kupcem ali naročnikovim oddelkom kakovosti.',
     'Enote, tolerance in zapisi števil se v tehničnih dokumentih ne smejo spremeniti. Decimalna vejica, razmik pri tisočicah in zapis tolerance (±) morajo ustrezati ciljnemu trgu, vrednosti pa ostanejo nedotaknjene.']),
   ('Hitrost in doslednost', [
     'Proizvodni roki so kratki. Kupec zahteva dokumentacijo PPAP ob določenem terminu, delovno navodilo mora biti na voljo, ko se začne serija, popravek po presoji pa ima rok, ki ga ni mogoče podaljšati. Vzpostavljen postopek in prevajalski spomin omogočata prevod delovnega navodila ali revizijskega poročila v nekaj dneh, nujne dele pa tudi hitreje.',
     'Prevajalski spomin je še pomembnejši pri ponavljajočih se dokumentih. Delovna navodila za različne izdelke vsebujejo veliko enakih stavkov, zato se prevedejo enkrat in so potem uporabljena na vseh podobnih dokumentih. Poleg hitrosti to prinese tudi doslednost: isti postopek je v vseh navodilih opisan enako.']),
   ('Kakovost in zaupnost', [
     'Prevodi v avtomobilski panogi običajno vsebujejo podatke, ki so za naročnika poslovna skrivnost: tehnične risbe, procesni parametri in cene. Z naročnikom sklenemo dogovor o zaupnosti, dostop do datotek pa omejimo na prevajalce, ki delajo na projektu. Naš sistem kakovosti temelji na standardih ISO 9001 in ISO 17100.',
     'Kakovost prevoda zagotavljamo s postopkom, ki vključuje prevajalca z izkušnjami v panogi, neodvisen pregled in končno preverjanje terminologije glede na glosar. Pri večjih projektih se povratne informacije kupca vrnejo v glosar in spomin, tako da je vsak naslednji prevod boljši od prejšnjega.']),
   ('Kako se lotiti prevoda dokumentacije za kupca iz tujine', [
     'Pred pošiljanjem dokumentacije preverite, v katerem jeziku kupec zahteva uradno različico, ali zahteva tudi prevod delovnih navodil za proizvodnjo ter kateri dokumenti morajo biti na voljo ob presoji. Zberite kupčeve smernice za dobavitelje in obstoječe glosarje. Nato pošljite dokumente z navedbo roka in ciljnega jezika, mi pa v enem delovnem dnevu pripravimo ponudbo.'])],
  faq=[('Ali prevajate tudi dokumente PPAP in kontrolne načrte?', 'Da. Prevajamo vse standardne dokumente kakovosti, vključno z FMEA, PPAP, kontrolnimi načrti, poročili 8D in revizijskimi poročili. Oblikovanje (tabele, obrazce) ohranimo.'),
       ('Kaj storite s kraticami, kot so APQP ali SPC?', 'Kratice ohranimo, ob prvi omembi pa jih razložimo. Tako jih razume tudi bralec, ki jih ne pozna, kupec pa najde izraze, ki jih pričakuje.'),
       ('Kako hitro lahko prevedete delovna navodila?', 'Običajno v nekaj delovnih dneh, nujna navodila pa po dogovoru tudi hitreje. Rok je odvisen od obsega in od tega, koliko besedila se ponavlja.'),
       ('Je dokumentacija zaupna?', 'Da. Z vsemi prevajalci imamo sklenjene dogovore o zaupnosti, po potrebi pa podpišemo tudi dogovor z vašim podjetjem.')]),

 dict(path='/znanje/bancna-in-zavarovalniska-dokumentacija', tldr_h=T, faq_h=F,
  tldr=['Kreditne pogodbe, police in prospekti so regulirana besedila: izraz, kot je »efektivna obrestna mera«, ima natančno določen pomen.',
        'Dokumenti za vlagatelje in zavarovance morajo upoštevati zahteve nadzornikov in evropske regulative (npr. KID, obvezna opozorila o tveganju).',
        'Prevod ne sme spremeniti obsega kritja, pogojev ali odgovornosti; pri dvomu se preverja ujemanje z izvirnikom.',
        'Za pravno veljavnost je v nekaterih primerih potreben sodni prevod; to je treba preveriti pred naročilom.'],
  body=[
   ('Zakaj sta bančništvo in zavarovalništvo zahtevna prevajalska področja', [
     'Bančništvo in zavarovalništvo sta med najbolj reguliranima panogama. Besedilo kreditne pogodbe, zavarovalne police ali prospekta za vlagatelje ni zgolj sporočilo, ampak določa pravice in obveznosti: kolikšna je obrestna mera, kdaj zapade obrok, kaj zavarovanje krije in česa ne. Prevod zato zahteva poznavanje finančnih instrumentov, regulative in terminologije, poleg tega pa občutek za to, kako se pravo besedilo piše v ciljnem jeziku.',
     'Težava je, da se pravni sistemi razlikujejo. Isti izraz ima lahko v dveh državah drugačen obseg, zato prevod ni vedno enostavna zamenjava. Prevajalec mora vedeti, kdaj je ustrezna ustaljena slovenska ustreznica, kdaj je treba izraz pustiti v izvirniku in kdaj je treba dodati pojasnilo.']),
   ('Kaj prevajamo', [
     ('ul', ['kreditne, hipotekarne in jamstvene pogodbe ter pripadajoče priloge;',
             'zavarovalne police, splošne pogoje zavarovanja in zavarovalne pogoje po posameznih vrstah;',
             'prospekte, ključne informacijske dokumente (KID) in informacije za vlagatelje;',
             'letna poročila bank in zavarovalnic, poročila o solventnosti in tveganjih;',
             'poročila o skladnosti, notranje predpise, politike tveganj in navodila za preprečevanje pranja denarja;',
             'dopise nadzornikom in korespondenco v reklamacijskih postopkih.'])]),
   ('Terminološka natančnost', [
     'Izrazi, kot so efektivna obrestna mera (EOM), kritje, odbitna franšiza, zavarovalna vsota, zavarovalna premija, regres ali bonus-malus, imajo natančno določene ustreznice. Zamenjava ali napačen prevod lahko spremeni pomen pogodbenih določil. Podobno velja za razliko med »garancijo« in »poroštvom«, »zavarovalcem« in »zavarovancem« ali med »odpovedjo« in »odstopom od pogodbe«. Te razlike niso stilske, ampak pravne.',
     'Zato pri vsakem naročniku pripravimo glosar in ga uporabljamo pri vseh dokumentih. Če ima banka ali zavarovalnica svoj slovar izrazov, ga upoštevamo. Če ga nima, ga na podlagi prvega prevoda sestavimo skupaj z naročnikom. Tako so izrazi v politikah, pogodbah in obrazcih vedno enaki.']),
   ('Skladnost z regulativo', [
     'Dokumenti za vlagatelje morajo ustrezati zahtevam evropskih nadzornih organov (ESMA, EIOPA, EBA) in domačih nadzornikov. Prospekti in ključni informacijski dokumenti imajo predpisano strukturo, obvezna opozorila o tveganju in pogosto določeno besedilo, ki ga ni dovoljeno spreminjati. Prevod mora te zahteve upoštevati: predpisani naslovi ostanejo, opozorila so dobesedna, številke in odstotki se ne zaokrožujejo.',
     'Podobno velja za dokumente, ki jih stranka prejme ob sklenitvi pogodbe. Standardizirani obrazci (npr. predpogodbene informacije o potrošniških kreditih) imajo uveljavljena slovenska poimenovanja, ki jih mora prevajalec poznati in uporabiti.',
     'Naš prevod ne nadomešča pravnega mnenja. Kadar je v izvirniku nejasno ali dvoumno besedilo, ga ne »popravljamo«, temveč prevajalca opozorimo, naj naročnika vpraša. Tako ostaja prevod zvest izvirniku.']),
   ('Sodni prevod in overitev', [
     'Za nekatere postopke (npr. predložitev dokumentov sodišču, nadzornemu organu ali tuji banki) je potreben sodno overjen prevod, ki ga opravi sodni tolmač. Overitev pomeni, da prevajalec s podpisom in žigom jamči za ujemanje prevoda z izvirnikom. Pred naročilom preverite, ali ga ustanova dejansko zahteva in v katerem jeziku. Če ste negotovi, nam pošljite dokument, pa vam svetujemo.']),
   ('Zaupnost in hitrost', [
     'Finančni dokumenti vsebujejo osebne in poslovne podatke. Z vsemi prevajalci imamo sklenjene dogovore o zaupnosti, datoteke pa obdelujemo v nadzorovanem okolju. Kadar je potrebno, podpišemo tudi dogovor z vašo ustanovo.',
     'Roki v finančni panogi so pogosto kratki, zlasti ob emisijah, razpisih ali nadzornih postopkih. Pri velikih dokumentih delimo delo med več prevajalcev, ki uporabljajo skupen glosar in spomin, vsa besedila pa nato pregleda en urednik, da je slog enoten.'])],
  faq=[('Ali lahko prevedete kreditno pogodbo v nekaj dneh?', 'Običajno da. Rok je odvisen od dolžine in zahtevnosti. Po prejemu dokumenta v enem delovnem dnevu pošljemo ponudbo z rokom in ceno.'),
       ('Ali je za bančno dokumentacijo potreben sodni prevod?', 'Včasih. Zahteva je odvisna od ustanove, ki dokument sprejema. Če ste negotovi, vprašajte prejemnika ali nam pošljite dokument, pa svetujemo.'),
       ('Kako zagotovite, da so izrazi dosledni med dokumenti?', 'S skupnim glosarjem in prevajalskim spominom, ki ga uporabljamo pri vseh dokumentih istega naročnika.'),
       ('Ali prevajate tudi ključne informacijske dokumente (KID)?', 'Da. Pri tem upoštevamo predpisano strukturo in obvezna opozorila, ki jih ne spreminjamo.')]),

 dict(path='/znanje/blagovna-znamka-na-tujem-trgu', tldr_h=T, faq_h=F,
  tldr=['Ime, slogan in ton znamke morajo delovati v ciljnem jeziku; dobeseden prevod ni zadosten.',
        'Jezikovno kontrolo opravite pred registracijo znamke in tiskom embalaže, saj je kasnejša sprememba precej dražja.',
        'Preverite pomen, izgovorjavo, asociacije, razpoložljivost domen in skladnost s kulturnimi navadami.',
        'Slogovni vodnik za ton znamke prevajalcem omogoča, da ohranijo glas znamke v vseh jezikih.'],
  body=[
   ('Zakaj ime znamke potrebuje jezikovno kontrolo', [
     'Vstop na nov trg je priložnost in tveganje hkrati. Ime blagovne znamke, ki v enem jeziku deluje odlično, lahko v drugem pomeni nekaj povsem neprimernega ali pa se zasliši smešno. Znani primeri izdelkov, ki so morali zamenjati ime ali slogan ob vstopu na tuj trg, niso redkost, razlogi pa so običajno preprosti: nihče ni vprašal domačina.',
     'Jezikovna kontrola je poceni v primerjavi s posledicami. Opravi jo prevajalec ali jezikoslovec, ki ciljni jezik in kulturo pozna iz prve roke, in traja nekaj dni. Rezultat je poročilo, v katerem so za vsak predlog ime, slogan in ključna sporočila ocenjeni po pomenu, izgovorjavi in asociacijah.']),
   ('Kaj vse preverjamo', [
     ('ul', ['ali ime znamke v ciljnem jeziku kaj pomeni ali spominja na kaj neprimernega, tudi v narečjih in sleng izrazih;',
             'ali je izgovorljivo, črkovanje pa prepoznavno (npr. posebni znaki ali črke, ki jih ciljna abeceda nima);',
             'ali slogan in sporočila delujejo v ciljni kulturi, ne le jezikovno, ampak tudi vsebinsko;',
             'ali so barve, simboli in podobe primerni (v nekaterih kulturah imajo barve ali števila posebne pomene);',
             'ali so na voljo ustrezne domene in profili na družbenih omrežjih;',
             'ali ime ne trči z obstoječimi znamkami (to je pravna presoja, ki jo opravi patentni zastopnik, jezikovna kontrola pa jo dopolni).']),
     'Kontrola ni cenzura. Namen ni najti vzrok, da imena ne bi uporabili, ampak ga prepoznati dovolj zgodaj, da je mogoče odločitev sprejeti zavestno. Včasih je dovolj, da se ime ohrani, spremeni pa se slogan ali poimenovanje izdelkov v ciljnem trgu.']),
   ('Ime, slogan in transkreacija', [
     'Imena in slogani se redko prevajajo dobesedno. Namesto tega se uporablja transkreacija: besedilo se ustvari znova, da sproži enak občutek v ciljnem jeziku. To zahteva sodelovanje prevajalca in marketinške ekipe: prevajalec predlaga rešitve, marketing izbere, pravnik preveri zaščito.',
     'Kadar se odločite za enotno ime po svetu, je smiselno ohraniti ime in ga v vsakem trgu dopolniti s krajšim opisom (npr. kategorija izdelka v ciljnem jeziku). Tako je znamka prepoznavna, kupec pa razume, kaj prodajate.']),
   ('Ton znamke in slogovni vodnik', [
     'Vsaka znamka ima svoj ton: formalen, mladosten, strokoven, igriv. Prevod mora ta ton ohraniti, ne ga izgubiti v splošnem jeziku. To se najbolje doseže z slogovnim vodnikom, v katerem so zapisani: način naslavljanja kupca (ti ali vi), dolžina stavkov, uporaba humorja, besede, ki jih znamka uporablja, in besede, ki se jim izogiba.',
     'Slogovni vodnik za posamezen jezik pripravimo skupaj z vami. Vsebuje primere dobrih in slabih prevodov, glosar ključnih izrazov in navodila za obravnavo naslovov, gumbov in oglasov. Prevajalci in lektorji ga uporabljajo pri vsakem projektu, tako se ton ne spremeni, če se prevajalec zamenja.']),
   ('Kdaj in kako opraviti jezikovno kontrolo', [
     'Jezikovno kontrolo opravite pred registracijo znamke in tiskanjem embalaže. Sprememba po tiskanju ali po registraciji je bistveno dražja: nova embalaža, nov žig, popravki na spletni strani in v vseh promocijskih gradivih. Priporočamo, da kontrolo vključite že v fazi oblikovanja imena, ko je še več možnosti.',
     'Postopek je običajno naslednji: pošljete seznam imen, sloganov in ključnih besed za ciljne trge; prevajalec za vsak trg pripravi oceno z razlago; skupaj izberete rešitev, nato pa se pripravi slogovni vodnik in prevod preostalih gradiv.']),
   ('Kakšne vsebine še sodijo zraven', [
     'Poleg imena in sloga je treba pregledati tudi tisto, kar je »zraven«: navodila za uporabo, embalažo, spletno stran, ponudbe in pogoje poslovanja. Pogosto se zgodi, da je ime preverjeno, napis na embalaži pa vsebuje napako. Zato svetujemo, da se pregled opravi na celotnem komunikacijskem paketu, ne samo na imenu.'])],
  faq=[('Ali moram ime znamke prevesti?', 'Običajno ne. Imena se redko prevajajo, jih je pa treba preveriti, ali v ciljnem jeziku kaj pomenijo in kako se izgovarjajo. Včasih je dovolj, da se doda opis ali spremeni slogan.'),
       ('Koliko časa traja jezikovna kontrola?', 'Za nekaj imen in sloganov običajno nekaj delovnih dni. Za več trgov hkrati rok ustrezno podaljšamo.'),
       ('Ali jezikovna kontrola nadomešča preverjanje pri patentnem zastopniku?', 'Ne. Jezikovna kontrola ocenjuje pomen in učinek, pravno zaščito imena in trčenje z obstoječimi znamkami pa preveri patentni zastopnik.'),
       ('Kaj je slogovni vodnik?', 'Dokument, ki določa ton, izraze in pravila pisanja za posamezen jezik. Prevajalcem omogoča, da pišejo v glasu vaše znamke.')]),
]

A = {a['path'].split('/')[-1]: a for a in ARTICLES}
A['avtomobilska-industrija-prevod']['body'].insert(4, ('Prevod in sledljivost dokumentov', [
  'V avtomobilski panogi je pomembno, da je mogoče vsak dokument povezati z določeno različico, serijo in izdelkom. Prevod zato ne sme spremeniti številk dokumentov, oznak revizij, kod delov in drugih identifikatorjev. Ob oddaji vedno vrnemo prevod v enaki obliki kot izvirnik, z enako strukturo tabel, številčenjem in zaporedjem poglavij, da je primerjava z izvirnikom enostavna.',
  'Pri revizijah in presojah kupec pogosto zahteva dokaz, da so delovna navodila na voljo v jeziku delavcev. Prevedena navodila zato dobijo isto številko različice kot izvirnik, pri vsaki spremembi izvirnika pa se prevod posodobi. Za to potrebujete postopek, ki prepozna spremembe in prevede samo njih; z našim prevajalskim spominom je to mogoče storiti brez ponovnega prevajanja celotnega dokumenta.',
  'Če dobavitelj razvija nove izdelke, je smiselno pripraviti skupni glosar izrazov za celotno dokumentacijo izdelka: od specifikacije prek načrta kakovosti do delovnih navodil. Tako se izrazi, ki jih uporablja razvoj, ujemajo s tistimi v proizvodnji in kakovosti.']))
A['bancna-in-zavarovalniska-dokumentacija']['body'].insert(4, ('Primeri iz prakse: kje se najpogosteje zatakne', [
  'Najpogostejše napake pri prevodu finančnih dokumentov niso jezikovne, ampak pomenske. Prvi primer so pogodbeni roki: »v 30 dneh od prejema« in »v 30 dneh od vročitve« nista isto. Drugi primer so zneski in valute: zapis »1.000,50« v slovenščini je v angleški pisavi »1,000.50«, in če prevajalec zapis nehote preslika, se znesek spremeni za faktor tisoč. Tretji primer so kratice: kratica, ki je v enem jeziku splošno znana, je v drugem lahko neznana ali pa pomeni nekaj drugega.',
  'Četrta past so razlike v pravnem sistemu. Zavarovalni pogoji v enem pravnem redu so oblikovani drugače kot v drugem; pojem »odgovornost« ni povsod enak. V takih primerih prevajalec pri prvem prevodu doda pojasnilo v opombi ali predlaga rešitev, ki jo potrdi naročnikov pravnik. Tako se izognemo prevodu, ki je slovnično pravilen, vsebinsko pa zavajajoč.',
  'Zato priporočamo, da naročnik pred prevodom označi dele dokumenta, ki so pravno najpomembnejši (opredelitve, izključitve, roki), ti deli pa se po prevodu pregledajo še enkrat, neodvisno od prvega prevajalca.',
  'Pri večjih naročilih, na primer ob prevodu celotnega paketa zavarovalnih pogojev ali kreditne dokumentacije za sindicirano posojilo, to pomeni tudi dogovor o enem kontaktu na strani naročnika, ki odgovarja na vprašanja prevajalcev. Odgovori se zapišejo v glosar, zato se isto vprašanje ne pojavi dvakrat.']))
A['blagovna-znamka-na-tujem-trgu']['body'].insert(4, ('Kaj lahko gre narobe: tipični primeri', [
  'Najpogostejši problem je preprost: ime ali slogan ima v ciljnem jeziku drug pomen. Včasih je pomen smešen, včasih žaljiv, včasih pa preprosto nesmiseln. Drugi tipični problem je izgovorjava: ime, ki ga tuj bralec ne zna prebrati, se težko zapomni in težko poišče. Tretji problem je kulturna neprimernost: podoba, barva ali metafora, ki v domači kulturi deluje pozitivno, v tuji pa ne.',
  'Četrti problem so spletna pričakovanja. Če kupec v ciljnem jeziku išče vašo kategorijo izdelkov z drugim izrazom, kot je tisti, ki ga uporablja vaša znamka, vas na iskalniku ne bo našel. Zato jezikovno kontrolo dopolnimo z analizo ključnih besed v ciljnem jeziku, ki pokaže, kako ljudje iščejo izdelke, kot je vaš.',
  'Pomembno je tudi, da imen izdelkov in storitev ne prevajamo posamično, brez celotne slike. Če se ime znamke ne spremeni, imena izdelkov pa se, nastane zmeda; če se spremeni oboje, se izgubi prepoznavnost. Zato odločitev o poimenovanju sprejmemo na ravni celotne družine izdelkov.']))
