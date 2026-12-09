T, F = 'Na kratko', 'Pogosta vprašanja'
ARTICLES = [
 dict(path='/znanje/cat-orodja-in-prevajalski-spomin', tldr_h=T, faq_h=F,
  tldr=['CAT-orodja niso strojno prevajanje: prevaja človek, orodje pa si zapomni prevedene stavke in jih ponudi ob ponovitvi.',
        'Prevajalski spomin zniža ceno pri ponovitvah in posodobitvah, skrajša roke in zagotovi enotno terminologijo.',
        'Spomin nastane iz vaših dokumentov, je vaša last in ga ob menjavi izvajalca lahko vzamete s seboj.',
        'Največ koristi prinese pri tehnični dokumentaciji, navodilih, katalogih in vsebinah, ki se redno posodabljajo.'],
  body=[
   ('Kaj so CAT-orodja in česa niso', [
     'CAT-orodja (angl. computer-assisted translation) so standard v strokovnem prevajanju že več kot dve desetletji. Pogosto jih zamenjujejo s strojnim prevajanjem, vendar gre za povsem drugo stvar. Pri strojnem prevajanju besedilo prevede računalnik. Pri CAT-orodju prevaja človek, orodje pa mu pomaga: razdeli besedilo na segmente, shranjuje prevedene segmente, ponuja prejšnje rešitve, preverja terminologijo in ohranja obliko datoteke.',
     'Zato je prevod s CAT-orodjem enako »ročni« prevod kot nekoč. Razlika je v tem, da ima prevajalec ob sebi pomnilnik vsega, kar je za vas že prevedeno, in da to znanje ostane v podjetju, tudi če se zamenja prevajalec.']),
   ('Kako deluje prevajalski spomin', [
     'Vsak preveden stavek (ali odstavek, naslov, vnos v tabeli) se shrani v prevajalski spomin skupaj z izvirnikom. Ko se isti ali podoben stavek pojavi znova, v istem ali v kasnejšem dokumentu, orodje prevajalcu ponudi prejšnjo rešitev. Prevajalec jo potrdi ali prilagodi.',
     'Orodje loči več vrst ujemanja. Pri popolnem (100 %) ujemanju je stavek enak prejšnjemu. Pri nepopolnem (»fuzzy«) ujemanju je podoben, na primer se razlikuje v eni številki ali besedi. Kjer ujemanja ni, prevajalec stavek prevede na novo. Ob koncu se vsak nov ali popravljen stavek shrani, zato je spomin ob naslednjem projektu bogatejši.',
     'Poleg prevajalskega spomina uporabljamo terminološko bazo (glosar), ki hrani odobrene izraze. Orodje opozori, če prevajalec uporabi drug izraz, kot je dogovorjen. Skupaj z lektorjevimi preverjanji kakovosti (npr. enake številke, enaka ločila, nezamenjane oznake) to tvori osnovo kakovostnega procesa.']),
   ('Kaj to pomeni za naročnika', [
     ('ul', ['nižja cena pri ponovitvah in posodobitvah dokumentov, saj se ponovitve ne zaračunavajo v celoti;',
             'krajši roki pri obsežnih projektih, ker prevajalec ne prevaja že prevedenega;',
             'enotna terminologija skozi vso dokumentacijo, tudi če na projektu dela več prevajalcev;',
             'ohranitev oblikovanja izvirne datoteke (Word, InDesign, XML, HTML, programske datoteke);',
             'sledljivost: vsak prevod je mogoče primerjati z izvirnikom po segmentih;',
             'obvladovanje posodobitev: ko se v angleščini spremeni en stavek, se prevede samo ta stavek.']),
     'Prihranek je največji pri dokumentih, ki se ponavljajo: navodila za podobne izdelke, katalogi, tehnični listi, pogodbe in splošni pogoji. Pri enkratnih, izvirnih besedilih (npr. govor ali literarno besedilo) je korist manjša, še vedno pa ostane doslednost terminologije.']),
   ('Vaš spomin je vaš', [
     'Prevajalski spomin nastane iz vaših dokumentov in je vezan na vaše podjetje. Z leti postaja vse bolj dragocen: vsak nov projekt je hitrejši in cenejši, terminologija pa je vedno bolj usklajena. Spomin je vaša last. Na zahtevo vam ga izročimo v standardnem formatu (TMX za spomin, TBX ali Excel za glosar), da ga lahko uporabite pri drugem izvajalcu ali v lastnem sistemu.',
     'Za zaupnost spomina poskrbimo z ločenimi spomini po naročnikih. Spomin ene stranke se ne uporablja za drugo, razen če ste se za to izrecno dogovorili. Dostop imajo samo prevajalci in urednik, ki delajo na vašem projektu.']),
   ('Kdaj CAT-orodje ni dovolj', [
     'CAT-orodje ni čarobna palica. Če je izvirnik slab, bo slab tudi prevod; ponovitve slabih stavkov se ponovijo. Zato je včasih smiselno pred prevodom izvirnik očistiti: poenotiti izraze, odstraniti odvečna besedila in popraviti napake. To zniža končni strošek, ker se manj stavkov prevaja.',
     'Spomin tudi ne zna presoditi konteksta. Stavek, ki je bil v enem dokumentu pravilno prevedena rešitev, je lahko v drugem neustrezen. Zato prevajalec vsakega predlaganega prevoda ne sprejme slepo, ampak ga preveri. Pri 100-odstotnem ujemanju v drugačnem kontekstu je pozornost še posebej pomembna.',
     'Pomembno je tudi razlikovati med spominom in strojnim prevajanjem. Sodobna orodja omogočajo, da se v isti vmesnik vključi tudi strojni predlog, vendar je to dodatna možnost, ki se uporablja po dogovoru in ob človeškem pregledu. O tem se z vami vedno dogovorimo vnaprej.']),
   ('Kako začeti', [
     'Če že imate prevedene dokumente (izvirnik in prevod), jih lahko uporabimo za izgradnjo spomina: orodje stavke poravna, prevajalec pa jih pregleda. Tako je spomin na voljo že od prvega novega projekta. Če dokumentov nimate, ga zgradimo od začetka. Pošljite vzorec dokumentov in v enem delovnem dnevu prejmete ponudbo z oceno prihranka zaradi ponovitev.'])],
  faq=[('Ali je prevajalski spomin isto kot strojno prevajanje?', 'Ne. Pri prevajalskem spominu prevaja človek, orodje pa shranjuje prevedene stavke in jih ponuja ob ponovitvi. Strojno prevajanje je ločen postopek, ki ga uporabimo samo po dogovoru.'),
       ('Kdo je lastnik prevajalskega spomina?', 'Vi. Spomin nastane iz vaših dokumentov, na zahtevo pa vam ga izročimo v standardnem formatu (TMX).'),
       ('Ali je prevod s spominom cenejši?', 'Pri ponovitvah in podobnih stavkih da, saj se ti ne zaračunavajo v polni višini. Prihranek je odvisen od količine ponovitev v dokumentu.'),
       ('V katerih formatih lahko delate?', 'Word, Excel, PowerPoint, InDesign, XML, HTML, JSON, programske datoteke in PDF (po pretvorbi). Oblikovanje izvirnika ohranimo.')]),

 dict(path='/znanje/chatgpt-ali-prevajalec-kako-izbrati-raven-prevoda', tldr_h=T, faq_h=F,
  tldr=['Pravo vprašanje ni, ali je stroj boljši od človeka, ampak koliko pregleda potrebuje vaše besedilo glede na tveganje.',
        'Interna besedila zadoščajo s strojnim prevodom z lažjo redakcijo; javne objave z redakcijo; pravna in varnostna besedila s človeškim prevodom in revizijo.',
        'Stroj ne prevzame odgovornosti, ne uskladi terminologije med dokumenti in ne preveri številk, zato je pregled človeka ključen.',
        'Pri vnosu v javna spletna orodja izgubite nadzor nad podatki; za zaupna besedila izberite varno rešitev.'],
  body=[
   ('Stroj danes prevaja dobro, a ne vedno pravilno', [
     'Orodja, kot je ChatGPT, in specializirani strojni prevajalniki večino besedil danes prevedejo hitro in pogosto dobro. Tekoč, slovnično pravilen stavek je lahko hkrati vsebinsko napačen, in prav to je težava: napake niso očitne. Pri bralcu, ki izvirnika ne pozna, ni nobenega opozorila, da je v prevodu nekaj narobe.',
     'Zato vprašanje ni, ali je stroj boljši od človeka. Vprašanje je, koliko pregleda potrebuje vaše besedilo glede na to, kaj se zgodi, če je v njem napaka. Besedilo, ki ga bo prebral en sodelavec, in besedilo, ki bo objavljeno na spletni strani ali priloženo razpisu, imata zelo različno tveganje.']),
   ('Tri vprašanja pred odločitvijo', [
     ('ul', ['Komu je besedilo namenjeno: internim bralcem ali javnosti, stranki ali nadzornemu organu?',
             'Kaj se zgodi, če je v besedilu napaka: nevšečnost, finančna škoda ali pravna posledica?',
             'Ali mora biti slog usklajen z blagovno znamko in terminologijo podjetja?']),
     'Če so odgovori »internim bralcem«, »nevšečnost« in »ne«, je strojni prevod pogosto povsem dovolj. Če je vsaj en odgovor drugačen, ga je treba dopolniti z delom človeka. Z vsakim »da« pri drugem ali tretjem vprašanju se potreba po človeški presoji povečuje.']),
   ('Kaj to pomeni v praksi', [
     ('ul', ['Interni dokumenti, ki jih bralci berejo za razumevanje (npr. e-pošta, interna poročila): zadošča strojni prevod z lažjo redakcijo.',
             'Objavljene vsebine, kot so spletne strani, priročniki in oglasi: strojni prevod s polno redakcijo, pri blagovni znamki pa tudi lektura slogovnega vodnika.',
             'Pravni dokumenti, slogani, varnostna navodila, zdravstvena navodila in razpisna dokumentacija: človeški prevod z revizijo.',
             'Dokumenti, ki jih zahtevajo sodišča ali uradi: sodno overjen prevod, ki ga opravi sodni tolmač.']),
     'Meje med ravnmi niso trde. Dokument se lahko začne kot interni, nato pa ga naročnik pošlje stranki. Zato je dobro, da pri naročilu povemo, za kaj ga bomo uporabili, ne samo, kaj je v njem.']),
   ('Česa stroj sam ne zagotavlja', [
     'Stroj ne prevzame odgovornosti za izid. Če prevod povzroči škodo, ni nikogar, ki bi jo moral odpraviti. Stroj ne uskladi izrazov v vseh vaših dokumentih: enak pojem se lahko v različnih dokumentih prevede različno. Ne preveri številk in oblike, kar je pogosta težava pri tabelah, enotah in datumih. In ne razume namena besedila: ne ve, ali je stavek obljuba, opozorilo ali pogodbeno določilo.',
     'Besedilo je lahko tekoče in vseno vsebinsko napačno. Tipični primeri so izpuščeni stavki, zamenjani pomeni večpomenskih besed, izmišljeni izrazi in napačno ohranjeni pravni pojmi. Pri sodobnih modelih se pojavlja tudi tako imenovano »halucinacije«: dodane ali spremenjene podrobnosti, ki jih v izvirniku ni.',
     'Če besedila vnesete v javno spletno orodje, izgubite tudi nadzor nad podatki. Zaupna besedila, osebni podatki in poslovne skrivnosti ne sodijo v storitve, ki podatkov ne varujejo po dogovoru. Za take primere uporabljamo okolje z nadzorovanim dostopom ali pa strojni prevod izpustimo.']),
   ('Tri ravni storitve', [
     'Na naši strani opisujemo tri ravni: strojni prevod z lažjo redakcijo, strojni prevod s polno redakcijo in človeški prevod z revizijo. Razlika je v tem, koliko dela opravi človek in kdo odgovarja za rezultat. Podrobnosti so na strani <a href="/storitve/strojno-prevajanje/#ravni">Strojno prevajanje</a>.',
     'Ker je izbira ravni odločitev o tveganju, jo je smiselno sprejeti zavestno. Če niste prepričani, katera raven ustreza vašemu besedilu, jo ocenimo pred začetkom dela. Pošljite vzorec besedila in namen uporabe, mi pa predlagamo raven in rok.']),
   ('Kako se odločiti: preprost postopek', [
     'Najprej opredelite namen: za koga je besedilo in kje bo objavljeno. Nato ocenite posledice napake: kaj je najslabše, kar se lahko zgodi. Če je odgovor »nič resnega«, izberite strojno raven. Če je odgovor »škoda ali pravna težava«, izberite človeško raven. Vmes je široko območje, kjer je primerna polna redakcija. Na koncu preverite še zaupnost podatkov in slogovne zahteve.',
     'Odločitev lahko tudi delimo: del besedila (npr. povzetek) prevedemo človeško, preostanek pa strojno z redakcijo. Tak pristop je pogost pri velikih projektih, kjer je obseg večji od proračuna za polno človeško obravnavo.'])],
  faq=[('Ali je ChatGPT dovolj za prevod poslovnega besedila?', 'Za interno rabo pogosto da, za objavo ali pravno uporabo ne. Odvisno je od tega, kaj se zgodi ob napaki in kdo bo besedilo bral.'),
       ('Zakaj prevod ChatGPT ni dovolj za pravne dokumente?', 'Ker orodje ne prevzame odgovornosti, lahko spremeni ali izpusti podrobnosti in ne upošteva pravne terminologije ciljnega sistema. Za pravna besedila priporočamo človeški prevod z revizijo ali sodni prevod.'),
       ('Ali je varno vnašati zaupna besedila v spletna orodja?', 'Pri javnih orodjih podatki zapustijo vaše okolje. Za zaupna besedila izberite storitev s pogodbenimi jamstvi o varstvu podatkov ali človeški prevod.'),
       ('Kako izberem raven prevoda?', 'Odgovorite na tri vprašanja: za koga je besedilo, kaj se zgodi ob napaki in ali mora biti slog usklajen z znamko. Če ste negotovi, vam raven predlagamo mi.')]),

 dict(path='/znanje/davcna-dokumentacija-prevod', tldr_h=T, faq_h=F,
  tldr=['Dokumentacija transfernih cen (Master file, Local file), poročila po državah (CbCR) in davčne napovedi morajo biti pogosto na voljo v jeziku države.',
        'Davčni organi preverjajo besedilo za besedilom; neskladje med jezikovnimi različicami lahko sproži dodatna vprašanja.',
        'Pomembne so uradne slovenske davčne izrazje, smernice OECD in dosledna terminologija med letnimi dokumentacijami.',
        'Prevodi so zaupni, rok pa je pogosto določen z zakonom, zato je priporočljivo načrtovati čas vnaprej.'],
  body=[
   ('Zakaj mednarodne skupine potrebujejo prevod davčne dokumentacije', [
     'Mednarodne skupine morajo davčnim organom predložiti dokumentacijo o transfernih cenah in davčna poročila, pogosto v jeziku posamezne države. Ko skupina posluje v več državah, se kopičijo dokumenti: vsaka družba pripravi svojo lokalno dokumentacijo, matična družba pa skupno. Številne države zahtevajo, da je dokumentacija v uradnem jeziku ali da je ob njej priložen prevod.',
     'Dokumentacija je hkrati zahtevna vsebinsko, saj opisuje poslovanje, funkcijsko analizo, izbor metod in primerljivih podjetij, ter pravno, saj lahko postane dokaz v davčnem nadzoru. Prevod zato ni »tehnično opravilo«. Napaka ali dvoumnost v prevodu lahko spremeni pomen poslovnega opisa, ta pa je osnova za presojo cene med povezanimi osebami.']),
   ('Kaj prevajamo', [
     ('ul', ['dokumentacijo transfernih cen: Master file (skupna dokumentacija skupine) in Local file (lokalna dokumentacija družbe);',
             'poročila po državah (CbCR) in pripadajoče obvestilne dokumente;',
             'funkcijske analize, opise poslovnih modelov in primerjalne analize;',
             'davčne napovedi, obračune in obrazložitve;',
             'dopise davčnim organom, odgovore v nadzorih in vloge za predhodne dogovore o cenah;',
             'notranje dogovore o transfernih cenah in pogodbe med povezanimi družbami.'])]),
   ('Zakaj je natančnost ključna', [
     'Davčni organi dokumentacijo preverjajo besedilo za besedilom. Nejasnost ali neskladje med jezikovnimi različicami lahko sproži dodatna vprašanja, zahtevo po razlagi ali celo popravek davčne osnove. Če izvirnik trdi, da družba »prevzema omejeno tveganje«, prevod, ki trdi »nima tveganja«, spremeni presojo.',
     'Zato prevajamo zvesto, brez posploševanja. Kjer je izvirnik dvoumen, ga ne razlagamo po svoje, ampak prevajalca opozorimo, da vprašanje naslovi naročniku. Odločitve o vsebini sprejema davčni svetovalec ali pravnik naročnika, ne prevajalec.',
     'Posebej pozorni smo na številke, formule in sklice. Prevod mora ohraniti pomen vsake številke, enote, valute in odstotka, sklici na poglavja in priloge pa morajo ostati veljavni. Pri tabelah ohranimo obliko, da lahko davčni organ primerja različici.']),
   ('Terminologija in smernice OECD', [
     'Uporabljamo uradne slovenske davčne izraze in terminologijo smernic OECD o transfernih cenah. Izrazi, kot so primerljiva nekontrolirana cena, metoda čistega dobička transakcije, medkompanijska transakcija ali funkcijska analiza, imajo ustaljene slovenske ustreznice, ki jih davčni organ pričakuje.',
     'Terminološka baza zagotavlja, da se izrazi ne spreminjajo med letnimi dokumentacijami. To je pomembno, ker davčni organ dokumentacijo za več let pogosto primerja. Če se izraz iz leta v leto spreminja, to ustvarja vtis, da se je spremenil tudi pomen.',
     'Kjer državni predpis uporablja določen izraz, ga uporabimo dobesedno. Če je v izvirniku izraz iz tujega prava, ki nima ustrezne slovenske različice, ga ohranimo in ob prvi omembi razložimo.']),
   ('Roki in zaupnost', [
     'Roki za oddajo dokumentacije so običajno določeni z zakonom, zato je priporočljivo načrtovati čas za prevod vnaprej. Če se pričakuje več dokumentov hkrati (npr. ob koncu poslovnega leta), je smiselno rezervirati kapaciteto vnaprej in prevajalce seznaniti z glosarjem.',
     'Davčna dokumentacija vsebuje zaupne podatke o cenah, maržah in poslovni strategiji. Z vsemi prevajalci imamo sklenjene dogovore o zaupnosti, datoteke pa obdelujemo v nadzorovanem okolju. Dostop imajo samo ljudje, ki delajo na projektu.']),
   ('Kako se lotiti projekta', [
     'Pošljite izvirnik, rok, ciljni jezik in, če ga imate, glosar ali prejšnje prevode. Pri obsežnih paketih lahko dokumente razdelimo med več prevajalcev, vendar jih uskladimo z istim glosarjem in jih pregleda en urednik. Če je dokumentacija zahtevana za sodni ali upravni postopek, predhodno preverite, ali je potreben sodno overjen prevod.'])],
  faq=[('Ali je za dokumentacijo transfernih cen potreben sodni prevod?', 'Odvisno od države in zahteve davčnega organa. Pogosto zadošča običajen prevod, v nekaterih primerih pa organ zahteva overjen prevod. Preverite pri organu ali nam pošljite zahtevo.'),
       ('Ali prevajate tudi Master file in Local file?', 'Da. Prevajamo oba dokumenta, vključno s prilogami, tabelami in sklici, ob upoštevanju terminologije OECD.'),
       ('Kako zagotovite doslednost med letnimi dokumentacijami?', 'S terminološko bazo in prevajalskim spominom, ki ju vzdržujemo za vsakega naročnika. Ob novi dokumentaciji se prevzamejo odobreni izrazi in prevedeni stavki.'),
       ('Kdo odgovarja za vsebino prevoda?', 'Za zvestobo prevoda odgovarjamo mi, za vsebino davčne dokumentacije pa ostaja odgovoren naročnik oziroma njegov davčni svetovalec.')]),

 dict(path='/znanje/dtp-obdelava-prevodov', tldr_h=T, faq_h=F,
  tldr=['DTP (namizno založništvo) poskrbi, da prevedeni dokument izgleda enako profesionalno kot izvirnik: postavitev, tipografija in slike.',
        'Besedila se ob prevodu podaljšajo ali skrajšajo (nemščina je daljša od angleščine), zato brez obdelave razpadejo tabele in prelomi.',
        'Delamo v InDesign, Illustrator, FrameMaker, Word in PDF; z izvornimi datotekami je rezultat boljši in cenejši.',
        'Za tisk je potrebna tudi kontrola pred tiskom (PDF, barve, pisave, odpadek).'],
  body=[
   ('Zakaj prevod v Wordu ni isto kot prevod za tisk', [
     'Prevod v Wordovi datoteki je ena stvar, prevod v pripravljenem katalogu, ki gre v tisk, je druga. Katalogi, priročniki, brošure, letna poročila in embalaža imajo zahtevno postavitev: več stolpcev, slike z napisi, tabele, glave in noge, okvirje, ki sledijo besedilu. Če prevedeno besedilo preprosto prilepimo v izvirnik, se postavitev poruši.',
     'DTP (angl. desktop publishing, namizno založništvo) je zadnji korak prevajalskega postopka. Poskrbi, da prevedeni dokument izgleda enako profesionalno kot izvirnik in je pripravljen za tisk ali objavo.']),
   ('Zakaj je potreben', [
     'Besedila se ob prevodu podaljšajo ali skrajšajo. Nemščina je običajno daljša od angleščine, francoščina in španščina tudi, slovenščina ima daljše besede in pogosto daljše stavke. Besedilo, ki se je v angleščini lepo prilegalo gumbu, naslovu ali celici v tabeli, se v prevodu preliva ali pa se lomi na neprimernih mestih.',
     'Brez grafične obdelave se besedilo preliva iz okvirjev, tabele razpadejo, naslovi pristanejo na dnu strani, deljenje besed pa je neustrezno. Posebej težavni so jeziki z drugačno pisavo ali smerjo branja (arabščina, hebrejščina), kjer je treba preoblikovati celo stran.',
     'DTP je zato včasih nujen del prevoda, ne dodatek. Ko se odločate o proračunu, je pametno ceno obdelave upoštevati že na začetku, ne šele po prevodu.']),
   ('Kaj obsega DTP', [
     ('ul', ['prilagoditev postavitve in prelomov strani, odstavkov in tabel;',
             'obdelava slik z besedilom: grafikoni, diagrami, sheme, zaslonske slike;',
             'prilagoditev tipografije: izbira pisave, ki podpira vse znake ciljnega jezika, in pravilno deljenje besed;',
             'posodobitev kazal, sklicev, glav in nog ter številčenja;',
             'prilagoditev barv, enot, zapisov datumov in števil, če je to dogovorjeno;',
             'preverjanje pred tiskom (preflight): ločljivost slik, vgrajene pisave, barvni profili, odpadek in rezalni znaki;',
             'priprava končnih datotek: tiskarski PDF, spletni PDF, izvorne datoteke.'])]),
   ('Formati in izvorne datoteke', [
     'Delamo z InDesign, Illustrator, FrameMaker, QuarkXPress, Corel, Word, PowerPoint in PDF. Najbolje je, če posredujete izvorne datoteke, vključno s pisavami in povezanimi slikami: rezultat je kakovostnejši, ker se postavitev ohrani, in cenejši, ker ni treba postavitve rekonstruirati.',
     'Če imate samo PDF, je to mogoče, vendar je postopek zahtevnejši: besedilo je treba izluščiti, postavitev pa ponoviti. Pri slikah, ki vsebujejo besedilo, potrebujemo odprte plasti ali izvorno datoteko slike, sicer je treba besedilo v sliki ponovno narisati.',
     'Za spletne vsebine in programsko opremo to storimo drugače: besedilo prevajamo neposredno v izvornih formatih (HTML, XML, JSON, XLIFF), kjer ni potrebe po klasičnem DTP, je pa potreben preizkus videza po prevodu.']),
   ('Prevod in DTP: v kakšnem vrstnem redu', [
     'Priporočen potek je naslednji. Najprej prevod in lektura v prevajalskem orodju, ki ohrani oznake in strukturo. Nato priprava v DTP: vstavitev prevedenega besedila v dokument, prilagoditev postavitve, obdelava slik. Nato jezikovni pregled prelomljenega dokumenta (korektura), ker se napake pogosto skrijejo prav v postavitvi: manjkajoči presledki, sirote in vdove, zamaknjeni sklici. Na koncu sledi kontrola pred tiskom in oddaja datotek.',
     'Korektura prelomljenega dokumenta je najpogosteje preskočen korak, hkrati pa najcenejši način, da se izognete napakam v tiskanih izdelkih. Tiskana napaka je trajna, stroški ponatiska pa neprimerno višji od ur korekture.']),
   ('Kako zmanjšati stroške', [
     'Že pri izvirniku pustite prostor za razširitev besedila (praviloma 20 do 30 odstotkov), ne uporabljajte besedila kot slike, pisave izberite z dobro podporo znakom in strukturo dokumenta zasnujte na slogih, ne na ročnem oblikovanju. Tako je prilagoditev za nov jezik hitra, kar pomeni nižji strošek pri vsakem naslednjem jeziku.'])],
  faq=[('Kaj je DTP?', 'DTP ali namizno založništvo je priprava dokumenta za tisk ali objavo: postavitev, tipografija, slike in kontrola datotek. Pri prevodih zagotovi, da je prevedeni dokument videti enako profesionalno kot izvirnik.'),
       ('Katere datoteke potrebujete?', 'Najbolje izvorne datoteke (InDesign, Illustrator, FrameMaker, Word) skupaj s pisavami in povezanimi slikami. Če imate samo PDF, je obdelava mogoča, vendar zahtevnejša.'),
       ('Ali DTP vključuje korekturo?', 'Priporočamo jo kot ločen korak po postavitvi, ker se napake pogosto pojavijo šele v prelomljenem dokumentu. Ponudimo jo kot del paketa.'),
       ('Ali obdelujete tudi pisave z drugačno smerjo branja?', 'Da. Obdelujemo tudi desno-levo pisave (arabščina, hebrejščina) in azijske pisave, kjer je potrebna prilagoditev postavitve.')]),
]

A = {a['path'].split('/')[-1]: a for a in ARTICLES}
A['cat-orodja-in-prevajalski-spomin']['body'].insert(5, ('Primer: kako spomin deluje pri tehnični dokumentaciji', [
  'Podjetje izdaja navodila za uporabo za družino sorodnih strojev. Dokumenti so si podobni več kot 60 odstotkov: enaka varnostna opozorila, podobni postopki vzdrževanja, enake tabele s tehničnimi podatki. Prvi dokument se prevede v celoti. Pri drugem orodje samodejno prepozna enake in podobne segmente, prevajalec pa se osredotoči na nove. Pri tretjem je delež novih besedil še manjši.',
  'Rezultat so krajši roki in nižji stroški, hkrati pa se varnostna opozorila ne spreminjajo od dokumenta do dokumenta, kar je za nadzornike in uporabnike pomembno. Ko proizvajalec posodobi izdelek, se prevede samo razlika. To je tudi razlog, da je spomin pri tehnični dokumentaciji skoraj nujen.',
  'Pri marketinških besedilih je korist manjša, vendar spomin tam pomaga pri ponavljajočih se elementih: pozivih k dejanju, pravnih opozorilih, nogah e-pošte in opisih podjetja. Tudi tam ostane slog usklajen, kar bralec sicer ne opazi, bi pa opazil, če bi bil neusklajen.']))
A['davcna-dokumentacija-prevod']['body'].insert(5, ('Tipične težave pri prevodu davčne dokumentacije', [
  'Najpogostejša težava je neenotnost: več družb v skupini pripravi lokalno dokumentacijo z lastnimi prevajalci, rezultat pa je več različnih izrazov za isti pojem. Davčni organ, ki dokumentacijo primerja med družbami, to opazi. Rešitev je skupni glosar za celotno skupino, ki ga vsi prevajalci uporabljajo.',
  'Druga težava je kopiranje besedila iz prejšnjih let brez preverjanja. Ko se posel spremeni, mora dokumentacija to odražati. Če prevod samo prenaša stare formulacije, nastane neskladje med dokumentacijo in dejanskim stanjem. Zato naročnik pred prevodom označi dele, ki so se spremenili, mi pa prevedemo samo te.',
  'Tretja težava so formulacije, ki so v izvirniku namerno previdne. Pogoste so zveze, kot so »v okviru običajnega poslovanja«, »razumna ocena« ali »po najboljših močeh«. Prevod mora ohraniti stopnjo previdnosti in ne sme izjave okrepiti ali omiliti.',
  'Četrta težava je roki. Davčni nadzori pogosto prinesejo kratke roke za odgovor. Če imate pripravljen glosar in spomin, je prevod odgovora mogoče izdelati v nekaj dneh, tudi za obsežne dokumente.']))
A['dtp-obdelava-prevodov']['body'].insert(5, ('Primeri iz prakse: kje DTP najbolj pomaga', [
  'Pri katalogih izdelkov se v prevodu spremenijo imena, opisi in tehnične specifikacije, število strani pa običajno ostane. Če prevod postane daljši, je treba skrčiti pisavo ali spremeniti okvirje; DTP strokovnjak to naredi tako, da ostane videz enoten. Pri priročnikih, ki vsebujejo diagrame z oznakami, je treba oznake zamenjati v slikah, kar zahteva dostop do izvornih datotek slik.',
  'Pri brošurah in letakih je pomembna estetika naslovov: dolg slovenski naslov ne sme pristati na robu strani ali v neprimerni vrstici. Pri letnih poročilih je treba posebej paziti na tabele s številkami in njihove naslove, ki se ne smejo ločiti od vsebine.',
  'Posebna kategorija je embalaža: besedilo mora ustrezati prostoru, ki je že določen z rezalnim načrtom, poleg tega pa prevod vključuje obvezne označbe, ki jih zahteva zakonodaja. Tu se DTP in jezikovni pregled prepletata, zato priporočamo, da ju opravi ista ekipa, saj se tako izognemo ponavljajočemu se usklajevanju.']))
A['chatgpt-ali-prevajalec-kako-izbrati-raven-prevoda']['body'].append(('Pogoste zmote o strojnem prevajanju', [
  'Prva zmota je, da je daljše besedilo prevedeno bolje, ker ima orodje več konteksta. V resnici orodje pri dolgih besedilih pogosteje izpusti stavek ali spremeni pomen odstavka, zato je pregled še pomembnejši. Druga zmota je, da je strojni prevod »samo osnutek«, ki ga lahko vsakdo popravi. Popravljanje je zahtevno delo, ker mora popravljavec razumeti izvirnik, ciljni jezik in področje, napake pa so subtilne.',
  'Tretja zmota je, da je človeški prevod vedno počasen in drag. Pri nujnih besedilih ga lahko razdelimo med več prevajalcev, pri ponavljajočih se vsebinah pa z uporabo prevajalskega spomina ceno in rok občutno znižamo. Zato razlika v ceni med ravnmi pogosto ni tolikšna, kot se zdi.']))
A['davcna-dokumentacija-prevod']['body'].append(('Posebnosti po državah', [
  'Zahteve glede jezika dokumentacije se med državami razlikujejo: nekatere sprejemajo dokumentacijo v angleščini, druge zahtevajo prevod v uradni jezik, tretje pa dovolijo prevod samo ključnih delov. Pred pripravo prevoda je zato koristno preveriti zahteve posamezne države ali jih potrditi pri svetovalcu. Mi prevajamo v vse večje evropske jezike in v številne druge.']))
A['dtp-obdelava-prevodov']['body'].append(('Zakaj je DTP smiseln tudi pri dokumentih, ki niso za tisk', [
  'DTP ni namenjen samo tisku. Tudi dokumenti, ki jih stranke berejo na zaslonu (PDF katalogi, ponudbe, poročila, predstavitve), morajo izgledati urejeno. Neurejena postavitev v prevodu vzbuja vtis neprofesionalnosti, še posebej pri dokumentih, ki jih pošiljate partnerjem, nadzornikom ali javnim naročnikom. Majhna dodatna obdelava na koncu prevodnega postopka zato pogosto pomeni razliko med dokumentom, ki ga je mogoče takoj poslati, in dokumentom, ki ga je treba še popravljati.']))
