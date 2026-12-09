T, F = 'Na kratko', 'Pogosta vprašanja'
ARTICLES = [
 dict(path='/znanje/prevod-znanstvenih-clankov-za-mednarodne-revije', tldr_h=T, faq_h=F,
  tldr=['Mednarodne revije rokopise zavračajo že zaradi jezika, še preden se ocenjevanja loti recenzent; kakovosten prevod ali jezikovni pregled je zato naložba, ne strošek.',
        'Uredništva pričakujejo akademski angleški standard, dosledno terminologijo in slog po smernicah založnika (APA, Vancouver, IEEE ipd.).',
        'Povzetek, naslov in ključne besede morajo biti brezhibni, saj po njih članek najdejo baze in iskalniki.',
        'Prevajalec naj prejme končni rokopis s slikami, tabelami in smernicami revije; po prevodu sledi avtorski pregled.'],
  body=[
   ('Zakaj jezik odloča o usodi rokopisa', [
     'Uredniki mednarodnih revij prejmejo več rokopisov, kot jih lahko objavijo, zato iščejo razloge za zavrnitev že na prvi pogled. Slab jezik je eden najpogostejših: besedilo, ki ga je težko brati, daje vtis površnega dela, tudi če je raziskava odlična. Recenzent, ki mora ugibati, kaj je avtor mislil, je manj naklonjen sprejetju.',
     'Zato je kakovosten prevod ali jezikovni pregled naložba. Strošek prevoda je majhen v primerjavi s časom, ki ga raziskovalec porabi za pripravo članka, in z zamudo, ki jo povzroči zavrnitev ali dolg krog popravkov.']),
   ('Kaj uredništva pričakujejo', [
     'Večina revij zahteva akademski angleški standard, dosledno terminologijo in slog po smernicah založnika. Natančna pravila navajanja virov (APA, Vancouver, Harvard, IEEE) in oblike tabel ter slik so zapisana v navodilih avtorjem in jih je treba upoštevati dobesedno.',
     'Povzetek in ključne besede morajo biti prav tako brezhibni, saj po njih članek iščejo bibliografske baze, kot sta Scopus in Web of Science. Povzetek mora samostojno povedati, kaj je bilo raziskano, kako, kaj so glavni izsledki in kaj pomenijo. Pri izbiri ključnih besed je koristno uporabiti izraze, ki jih že uporabljajo objavljeni članki na istem področju.',
     'Revije pričakujejo tudi jasno strukturo (uvod, metode, rezultati, razprava) in nevtralen ton. Pretirane trditve, nepotrebni pridevniki in dolgi stavki, ki jih slovenščina dopušča, v angleščini zvenijo okorno.']),
   ('Tipične pasti', [
     ('ul', ['dobesedni prevodi slovenskih povednih struktur, ki so v angleščini nenaravni;',
             'nedosledna terminologija med razdelki, tabelami in povzetkom;',
             'napake v navajanju virov po zahtevanem standardu;',
             'napačna raba členov, časov in predlogov, značilna za slovenske govorce;',
             'preveč pasivnih stavkov in predolgi odstavki;',
             'neusklajena imena metod, instrumentov in programske opreme.']),
     'Pogosta past je tudi lažna ujemanja besed: slovenski izrazi, ki so videti kot angleški, pa pomenijo nekaj drugega. Prevajalec s področja jih prepozna in nadomesti z ustreznim izrazom stroke.']),
   ('Prevod ali jezikovni pregled', [
     'Če avtor že piše v angleščini, zadostuje jezikovni pregled (angl. language editing), ki odpravi napake in izboljša tekočnost. Če rokopis nastaja v slovenščini, je potreben prevod, po katerem priporočamo še pregled s strani drugega jezikoslovca ali strokovnjaka. Pri zahtevnih rokopisih je to najzanesljivejša pot do sprejetja.',
     'Strojno prevajanje je lahko koristno za prvi osnutek, vendar ga je treba skrbno pregledati. Orodja pogosto napačno prevedejo specializirane izraze in izgubijo logiko argumenta. Pri objavljanju je odgovornost vedno na avtorju.']),
   ('Terminologija in slog stroke', [
     'Vsako znanstveno področje ima svoje izraze in konvencije. Medicinski članki uporabljajo drugačen slog kot članki iz inženirstva ali družboslovja. Prevajalca zato izberemo po področju: pozna ustrezne izraze in način, kako se v stroki opisujejo metode in rezultati.',
     'Pri dolgih ali večdelnih rokopisih pripravimo glosar izrazov, ki ga potrdi avtor. Tako so izrazi dosledni v besedilu, tabelah in slikah ter pri morebitnih popravkih po recenziji.']),
   ('Potek sodelovanja', [
     'Najbolje je, da prevajalec prejme končni rokopis s slikami in tabelami, uredniške smernice revije in morebitne pripombe soavtorjev. Če rokopis še nastaja, je bolje počakati, da je vsebina potrjena, saj popravki med prevodom podražijo delo in povečajo možnost napak.',
     'Po prevodu priporočamo avtorski pregled, da se ohrani namenjeni pomen. Avtor je tisti, ki najbolje ve, kaj je hotel povedati; prevajalec pa poskrbi, da je to povedano naravno. Popravke vnesemo v dogovorjenem roku.']),
   ('Po recenziji', [
     'Skoraj noben članek ni sprejet brez popravkov. Odgovori recenzentom morajo biti vljudni, natančni in utemeljeni, zato jih je smiselno prav tako jezikovno pregledati. Prevajalec, ki je že delal z rokopisom, hitro vnese popravke in uskladi besedilo z novimi razdelki.',
     'Če revija zahteva potrdilo o jezikovnem pregledu ali certifikat, ga lahko izdamo po opravljenem delu.']),
   ('Etika in avtorstvo', [
     'Prevajalec ali jezikovni urednik ne postane soavtor članka, vendar ga revije običajno prosijo, da je pomoč pri jeziku omenjena v zahvali. Vsebina, podatki in zaključki ostanejo izključno avtorjevi. Pri uporabi orodij umetne inteligence morajo avtorji upoštevati pravila revije o razkritju: številne revije zahtevajo, da se uporaba orodij navede.',
     'Zaupnost rokopisa je samoumevna. Nepublicirani izsledki ostanejo med avtorjem in prevajalcem, datotek ne nalagamo v javna spletna orodja.',
     'Priporočamo tudi, da se pred oddajo rokopis še enkrat prebere v celoti: dobra jezikovna obdelava ne nadomesti končnega pregleda argumenta, številk in sklicev.']),
   ('Kako začeti', [
     'Pošljite rokopis, ime revije in navodila avtorjem. Povejte tudi rok oddaje. Pripravimo ponudbo, v kateri je jasno navedeno, ali gre za prevod ali jezikovni pregled, in predlog prevajalca z ustreznega področja.'])],
  faq=[('Ali je jezikovni pregled dovolj ali potrebujem prevod?', 'Če je rokopis že v angleščini, zadostuje jezikovni pregled. Če je v slovenščini, je potreben prevod, po možnosti s pregledom drugega strokovnjaka.'),
       ('Ali upoštevate smernice posamezne revije?', 'Da. Prosimo vas za navodila avtorjem in prilagodimo slog, navajanje virov in obliko tabel.'),
       ('Ali prevajate tudi povzetek in ključne besede?', 'Da, in jim namenimo posebno pozornost, ker po njih članek najdejo baze in iskalniki.'),
       ('Ali pomagate pri odgovorih recenzentom?', 'Da. Odgovore in popravljene dele rokopisa jezikovno pregledamo ali prevedemo.')]),

 dict(path='/znanje/raziskovalna-vprasalniki-in-lokalizacija-anket', tldr_h=T, faq_h=F,
  tldr=['Vprašalnik, preveden dobesedno, lahko izkrivlja odgovore; meritev je lahko samo toliko veljavna, kolikor je razumljivo vprašanje.',
        'Pri občutljivih instrumentih (kakovost življenja, klinične ocene, psihometrija) se uporablja povratni prevod, pri katerem drug prevajalec besedilo prevede nazaj v izvirni jezik.',
        'Kulturna prilagoditev zajema izraze za izobrazbo, dohodek, zdravstveno stanje in lestvice ocen.',
        'Pilotno testiranje razkrije nejasnosti pred zbiranjem podatkov; prevod naročite skupaj z navodili za anketarje in informirano privolitvijo.'],
  body=[
   ('Zakaj dobeseden prevod ne zadošča', [
     'Vprašalnik je merski instrument. Če je vprašanje v drugem jeziku razumljeno drugače, se spremeni, kaj merimo, in rezultatov ni mogoče primerjati z drugimi državami. Majhne razlike v besedah, kot sta »pogosto« in »večkrat«, lahko premaknejo odgovore za cel razred lestvice.',
     'Zato se prevod vprašalnikov obravnava kot del raziskovalnega postopka, ne kot običajna jezikovna storitev. Cilj je enakovrednost različic: vprašanje v vsakem jeziku mora pri respondentih sprožiti enak pomen in enako razumevanje.']),
   ('Povratni prevod', [
     'Pri občutljivih instrumentih (kakovost življenja, klinične ocene, psihometrija) se uporablja postopek povratnega prevoda: prvi prevajalec besedilo prevede v ciljni jezik, drugi, ki izvirnika ne pozna, ga prevede nazaj v izvirni jezik, razlike pa se uskladijo. Tako se zagotovi enakovrednost različic.',
     'Mednarodne smernice, na primer za izide, ki jih ocenjujejo pacienti, priporočajo dva neodvisna prevoda naprej, uskladitev, povratni prevod, pregled strokovnjaka in kognitivno razgovorno testiranje. Obseg postopka je odvisen od pomena instrumenta in zahtev naročnika ali založnika lestvice.']),
   ('Kulturna prilagoditev', [
     ('ul', ['izrazi za izobrazbo, dohodek ali zdravstveno stanje morajo ustrezati slovenski ureditvi;',
             'lestvice ocen se preveri glede razumevanja (npr. »zelo strinjam« in »popolnoma strinjam«);',
             'primeri, imena in kraji se prilagodijo, če v izvirniku niso prepoznavni;',
             'formati datumov, enot in valut se uskladijo s ciljnim okoljem;',
             'občutljiva vprašanja (denar, zdravje, spolnost) se oblikujejo spoštljivo, a nedvoumno.']),
     'Če izraza v ciljni kulturi ni (npr. določena vrsta šolanja), je treba poiskati najbližji ustrezni izraz in njegovo razliko zapisati v dokumentaciji projekta.']),
   ('Pilotno testiranje', [
     'Pilotno testiranje razkrije nejasnosti pred zbiranjem podatkov. Manjša skupina respondentov izpolni vprašalnik in pove, kaj je bilo nejasno ali neprijetno. Pogosto se pokažejo vprašanja, ki jih razumejo vsi, a vsak drugače.',
     'Pri kognitivnem razgovoru anketar vpraša, kako je respondent razumel posamezno vprašanje, in zapiše razlike. Na podlagi tega se besedilo dopolni, nato se vprašalnik zamrzne. Sprememb po začetku zbiranja podatkov ni priporočljivo delati, ker ogrozijo primerljivost.']),
   ('Spletni vprašalniki in orodja', [
     'Pri spletnih anketah (npr. v orodjih za ankete) je treba prevajati tudi sporočila o napakah, gumbe, navodila in besedila v pogojnih vejitvah. Priporočamo izvoz besedila v preglednico, prevod in ponoven uvoz, nato pa testno izpolnjevanje v celotnem poteku.',
     'Pomembno je tudi, da se besedilo prilega: slovenske različice so lahko daljše, zato je treba preveriti prikaz na telefonu.']),
   ('Spremljajoča dokumentacija', [
     'Poleg vprašalnika je treba prevesti navodila za anketarje, informirano privolitev, sporočila za povabilo in zahvalo ter obrazec za soglasje. Vsi dokumenti morajo biti usklajeni: če se izraz za predmet raziskave razlikuje, respondent ne ve, ali gre za isto stvar.',
     'Pri raziskavah, ki zahtevajo odobritev etične komisije, je prevedena dokumentacija pogosto del vloge, zato mora biti natančna in pravočasna.']),
   ('Praktičen nasvet', [
     'Prevod vprašalnika naročite hkrati s prevodom navodil za anketarje in informirano privolitvijo, saj morajo biti dokumenti usklajeni. Če boste vprašalnik pozneje spreminjali, vodite različice in o vsaki spremembi obvestite prevajalca, da se ne pojavi razhajanje med jeziki.']),
   ('Roki in stroški', [
     'Postopek z dvema prevodoma, usklajevanjem in povratnim prevodom traja dlje kot navaden prevod, zato ga načrtujte vnaprej, običajno vsaj dva do tri tedne pred začetkom zbiranja podatkov. Cena je odvisna od obsega, števila jezikov in zahtevane stopnje validacije. Za večje projekte pripravimo ponudbo po fazah, tako da lahko pred zaključkom odobrite posamezen korak.']),
   ('Kdo sodeluje v postopku', [
     'V postopku običajno sodelujejo prevajalec za prvi prevod, drugi prevajalec za povratni prevod, strokovnjak s področja, ki oceni vsebinsko ustreznost, in vodja projekta, ki usklajuje različice. Pri zahtevnejših raziskavah se vključi tudi metodolog ali avtor lestvice, ki potrdi končno različico.',
     'Pomembno je, da prevajalec zna razložiti svoje odločitve. Pri vsakem spornem izrazu zapiše možne ustreznice in utemeljitev izbire, kar olajša usklajevanje in kasnejšo objavo metodologije v članku ali poročilu.',
     'Če je mogoče, naj ima prevajalec dostop do navodil za uporabo lestvice, saj iz njih izvemo, kaj je avtor želel meriti.']),
   ('Pogoste napake', [
     'Najpogostejša napaka je, da se vprašalnik prevede prehitro, brez pregleda drugega strokovnjaka in brez poskusnega izpolnjevanja. Druga napaka je preprosta uporaba strojnega prevoda, ki ne opazi niansiranih razlik v lestvicah. Tretja je spreminjanje vprašalnika po začetku zbiranja podatkov, ki ogrozi primerljivost rezultatov.',
     'Pri večjezičnih raziskavah vodimo dokumentacijo prevajalskega postopka: kdo je prevajal, kakšne so bile odločitve in zakaj. Ta zapis je pogosto zahteva založnika lestvice ali etične komisije in koristi pri objavi metodologije.']),
   ('Kako začeti', [
     'Pošljite vprašalnik, povejte namen raziskave, ciljno skupino in zahtevano raven validacije (npr. povratni prevod). Predlagamo postopek, rok in ceno ter po potrebi povežemo z recenzentom stroke.'])],
  faq=[('Kdaj potrebujem povratni prevod?', 'Pri instrumentih, ki merijo občutljive ali standardizirane lastnosti (kakovost življenja, klinične ocene, psihometrične lestvice) in kadar ga zahteva založnik lestvice ali etična komisija.'),
       ('Ali prevajate tudi spletne ankete?', 'Da, vključno z gumbi, sporočili o napakah in pogojnimi vprašanji. Po prevodu opravimo testno izpolnjevanje.'),
       ('Kaj je pilotno testiranje?', 'Preizkus vprašalnika na manjši skupini respondentov, da se odkrijejo nejasna ali nerazumljiva vprašanja še pred zbiranjem podatkov.'),
       ('Ali prevajate tudi informirano privolitev?', 'Da. Vse dokumente usklajeno prevedemo, da je terminologija enaka.')]),

 dict(path='/znanje/revizijska-porocila-in-predlogi-revizorjev', tldr_h=T, faq_h=F,
  tldr=['Revizijsko poročilo in mnenje sta pravno zavezujoča dokumenta; prevod mora ohraniti pravno težo vsake formulacije, tudi pridržkov in pogojev.',
        'Mnenja uporabljajo standardizirane formulacije po mednarodnih revizijskih standardih (ISA); njihovo poznavanje je pogoj za pravilen prevod.',
        'Prevajalec z izkušnjami iz revizije in računovodstva, neodvisni pregled drugega strokovnjaka in uskladitev spornih mest z naročnikom.',
        'Roki so ob koncu revizijske sezone kratki; rezervacija kapacitet vnaprej prepreči zamude.'],
  body=[
   ('Zakaj je natančnost ključna', [
     'Revizijsko poročilo in mnenje sta pravno zavezujoča dokumenta. Prevod mora ohraniti natančno pravno težo vsake formulacije, tudi tistih, ki so namerno zadržane ali pogojne. Razlika med »v vseh pomembnih pogledih« in »v pomembnih pogledih« ali med »pridržkom« in »poudarkom zadeve« lahko spremeni, kako bralec razume stanje podjetja.',
     'Revizijska poročila berejo banke, vlagatelji, nadzorniki in poslovni partnerji. Napaka v prevodu lahko vpliva na odobritev kredita, naložbeno odločitev ali skladnost z zahtevami regulatorja.']),
   ('Standardne formulacije', [
     'Revizijska mnenja uporabljajo standardizirane formulacije po mednarodnih revizijskih standardih (ISA), zlasti ISA 700, 705 in 706. Poznavanje teh standardov je pogoj za pravilen prevod pridržkov, poudarkov in negativnih mnenj. Prevajalec ne sme izumljati lastnih izrazov: uporabiti mora ustaljene slovenske ustreznice, kot jih uporabljajo slovenski revizorji in strokovna zbornica.',
     'Struktura poročila je prav tako določena: mnenje, podlaga za mnenje, ključne revizijske zadeve, odgovornosti poslovodstva in odgovornosti revizorja. Prevod ohrani vrstni red in naslove razdelkov, da jih bralec brez težav prepozna.']),
   ('Terminologija računovodstva in financ', [
     'Revizijska poročila vsebujejo tudi računovodsko terminologijo: bilanca stanja, izkaz poslovnega izida, denarni tokovi, rezervacije, odloženi davki, amortizacija, slabitev. Izrazi se razlikujejo glede na standarde (SRS, MSRP, US GAAP), zato je treba vedeti, po katerem standardu je sestavljen izvirnik.',
     'Za stalne naročnike pripravimo glosar, ki ga uskladimo z računovodstvom in revizorjem. Tako so izrazi dosledni v poročilu, letnem poročilu in drugih dokumentih.']),
   ('Kaj zahtevamo od sodelovanja', [
     ('ul', ['prevajalec z izkušnjami iz revizije in računovodstva;',
             'neodvisni pregled drugega strokovnjaka (načelo štirih oči);',
             'usklajevanje spornih formulacij z naročnikom pred oddajo;',
             'ohranitev številk, tabel in sklicev na opombe v računovodskih izkazih;',
             'dosledno rabo imen družb, pravnih oblik in funkcij.']),
     'Ko je dvom, prevajalec ne ugiba, temveč postavi vprašanje. Odgovor naročnika se zapiše in uporabi pri vseh podobnih mestih.']),
   ('Tabele in številke', [
     'Poročila vsebujejo veliko tabel in številk. Prevajalec mora poskrbeti, da se formati zapisa števil (decimalna vejica ali pika, ločila tisočic), datumov in valut ustrezno prilagodijo ali ohranijo, kot zahteva naročnik. Vsaka številka se po prevodu primerja z izvirnikom, kar opravi drugi pregledovalec.',
     'Pri prelomu je treba paziti na prelom tabel in glave strani, saj se v prevodu besedilo podaljša ali skrajša.']),
   ('Roki', [
     'Revizijska poročila se pogosto prevajajo ob koncu revizijske sezone, ko so roki kratki. Dogovor o rezervaciji kapacitet vnaprej prepreči zamude. Če poznate okvirne datume (npr. po zaključku revizije ali pred skupščino), nas obvestite, da ekipo rezerviramo.',
     'Pri nujnih naročilih lahko prevod razdelimo med več prevajalcev, vendar le ob skupnem glosarju in končnem enotnem pregledu, da je slog usklajen.']),
   ('Zaupnost', [
     'Revizijska poročila vsebujejo podatke, ki še niso javni. Delo poteka v skladu s podpisanim dogovorom o zaupnosti, datoteke se prenašajo po varnih poteh, dostop je omejen na člane ekipe, po zaključku pa se datoteke izbrišejo ali arhivirajo po dogovoru.']),
   ('Pregled pred oddajo', [
     'Pred oddajo opravimo končno kontrolo: primerjava številk med besedilom in tabelami, preverjanje imen družb, funkcij in datumov ter enotnost izrazov skozi celoten dokument. Naročnik prejme prevod v dogovorjeni obliki (Word ali PDF) in po potrebi različico s primerjavo z izvirnikom, kar revizorju olajša potrditev.',
     'Če je prevod namenjen za podpis ali predložitev organu, dodamo izjavo o ustreznosti prevoda ali sodno overitev, kot zahteva naslovnik.']),
   ('Standardi poročanja in kontekst', [
     'Revizijska poročila se razlikujejo glede na vrsto subjekta in standard. Poročilo za mednarodno skupino bo uporabljalo drugačen okvir kot poročilo za lokalno podjetje. Prevajalec mora vedeti, kdo je naslovnik, kateri pravni okvir velja in ali bo poročilo predloženo kakšnemu organu.',
     'Če naročnik poseduje uradni prevod prejšnjega leta, ga uporabimo kot referenco. Tako so formulacije skozi leta enake in bralec lažje primerja dokumente. Pri spremembah standardov pa opozorimo na novosti v izrazih in o njih odloča naročnik.']),
   ('Pogoste napake', [
     'Najpogostejše napake so zamenjava izrazov, ki so videti podobni (npr. »prezentirati« in »predstaviti«, »pridržek« in »omejitev obsega«), neusklajeni zneski v besedilu in tabelah ter spregledane opombe. Druga težava so formulacije, ki jih prevajalec pozitivno popravi, da zvenijo bolje, a s tem spremenijo pravni pomen.',
     'Zato velja pravilo: prevod mora biti zvest izvirniku, tudi če je stavek okoren. Če se zdi stavek v izvirniku sporen, ga označimo in vprašamo, ne popravimo sami. Končni pregled vedno opravi oseba, ki ni prevajala besedila, ter preveri vsako številko, datum in ime.']),
   ('Kako začeti', [
     'Pošljite poročilo, povejte, za kakšen namen ga potrebujete (banka, vlagatelj, regulator) in do kdaj. Navedite standard poročanja in morebitne prejšnje prevode, da uporabimo isto terminologijo. Pripravimo ponudbo z rokom in navedbo pregleda.'])],
  faq=[('Ali poznate revizijske standarde ISA?', 'Da. Prevajalce izbiramo med strokovnjaki z izkušnjami iz revizije in računovodstva, ki poznajo standardne formulacije mnenj.'),
       ('Ali je prevod neodvisno pregledan?', 'Da. Vsako poročilo pregleda drugi strokovnjak in preveri številke ter formulacije.'),
       ('Ali lahko prevod opravite v kratkem roku?', 'Da, če kapacitete rezerviramo vnaprej. Pri nujnih naročilih delo razdelimo, a ohranimo enoten glosar in končni pregled.'),
       ('Ali je prevod poročila sodno overjen?', 'Če ga zahteva naslovnik, ga lahko pripravi sodni prevajalec z overitvijo.')]),

 dict(path='/znanje/seo-lokalizacija-kljucne-besede', tldr_h=T, faq_h=F,
  tldr=['Prevod ključnih besed ne deluje: ljudje v različnih državah isto stvar iščejo z različnimi izrazi.',
        'SEO lokalizacija se začne z raziskavo ključnih besed v ciljnem jeziku in na ciljnem trgu, ne s prevodom slovenskega seznama.',
        'Sledi preslikava besed na strani, prevod z vgrajenimi besedami in lokalizirani meta naslovi ter opisi.',
        'Tehnična izvedba: hreflang oznake, jezikovni URL-ji in lokalizirani meta podatki, da iskalniki vsakemu uporabniku ponudijo pravi jezik.'],
  body=[
   ('Zakaj prevod ključnih besed ne deluje', [
     'Ko spletno stran prevedete, iskalniki v ciljni državi vaše vsebine ne bodo našli, če ne uporabljate besed, ki jih tamkajšnji uporabniki dejansko vtipkajo. Ljudje v različnih državah isto stvar iščejo z različnimi izrazi. Nemec išče drugače kot Slovenec, celo za isti izdelek, Avstrijec pa drugače kot Nemec.',
     'Dobeseden prevod slovenskih ključnih besed zato zgreši iskalni promet. Včasih ustreznega izraza sploh ni, včasih ima izraz drug namen iskanja ali pa ga uporabljajo samo strokovnjaki, medtem ko navadni uporabniki iščejo drugače.']),
   ('Raziskava ključnih besed v ciljnem jeziku', [
     'Začnemo z raziskavo: kaj uporabniki v ciljni državi iščejo, kolikšen je obseg iskanj in kakšen je namen (informacija, primerjava, nakup). Uporabljamo orodja za raziskavo ključnih besed, analizo konkurence in lokalne iskalne predloge.',
     'Rezultat je seznam ključnih besed z obsegom iskanja, težavnostjo in namenom, razvrščen po temah. Iz njega se izbere, katere besede bodo glavne na kateri strani.']),
   ('Postopek SEO lokalizacije', [
     ('ul', ['raziskava ključnih besed v ciljnem jeziku in na ciljnem trgu;',
             'preslikava besed na posamezne strani (ena glavna beseda na stran);',
             'prevod vsebine z vgrajenimi ključnimi besedami, v naravnem slogu;',
             'prilagoditev meta naslovov in opisov, naslovov H1 in alternativnih besedil slik;',
             'lokalizacija notranjih povezav in sidrnih besedil;',
             'preverjanje po objavi in spremljanje pozicij.']),
     'Besedilo ne sme biti natrpano s ključnimi besedami. Iskalniki in bralci nagrajujejo naravno, koristno vsebino, ki odgovori na vprašanje. Zato ključne besede vključimo smiselno, ne mehanično.']),
   ('Namen iskanja in vsebinske vrzeli', [
     'Dobra lokalizacija presega prevod obstoječih strani. Raziskava lahko pokaže, da ciljni trg išče teme, ki jih izvirna stran ne pokriva. Takrat je smiselno dodati nove strani ali odstavke, ki odgovorijo na ta vprašanja. Pogosto so to pogosta vprašanja, primerjave in vodiči.',
     'Prav tako se razlikuje namen iskanja: v eni državi uporabniki iščejo cene in ponudnike, v drugi najprej informacije. Stran se prilagodi namenu, kar izboljša obisk in konverzijo.']),
   ('Tehnična izvedba', [
     'Poleg vsebine poskrbimo za hreflang oznake, jezikovne URL-je in lokalizirane meta podatke. Brez tega iskalniki ne vedo, kateri jezik ponuditi kateremu uporabniku. Oznake hreflang povezujejo jezikovne različice iste strani in preprečijo, da bi iskalnik različice obravnaval kot podvojeno vsebino.',
     'Pomembni so tudi ločeni URL-ji za vsak jezik (podmapa ali domena), pravilno nastavljena kanonična povezava, lokaliziran zemljevid strani (sitemap) in nastavitev jezika v kodi strani. Uporabnika ne preusmerjamo samodejno, ampak mu ponudimo izbiro jezika.']),
   ('Strukturirani podatki in iskalniki z umetno inteligenco', [
     'Strukturirani podatki (npr. FAQ, članek, organizacija) pomagajo iskalnikom in sistemom umetne inteligence razumeti vsebino. Prevedemo jih in prilagodimo vsakemu jeziku. Jasna struktura, kratki povzetki na začetku strani in dobro oblikovana vprašanja ter odgovori povečajo možnost, da bo vsebino navedel tudi pomočnik z umetno inteligenco.',
     'Pomembno je, da so imena, naslovi in podatki o podjetju v vseh jezikih dosledni, saj to krepi zaupanje v vir.']),
   ('Merjenje rezultatov', [
     'Po objavi spremljamo pozicije, klike in prikaze po državah in jezikih (Google Search Console), promet in konverzije. Rezultati se uporabijo za izboljšave: popravijo se naslovi z nizko klikljivostjo, dopolnijo vsebine in odpravijo tehnične napake.',
     'SEO v tujini je počasen proces. Prvi rezultati se običajno pokažejo po nekaj mesecih, zato priporočamo dolgoročen načrt in redne preglede.']),
   ('Kdaj SEO lokalizacija ni smiselna', [
     'Vsaka stran ni primerna za SEO lokalizacijo. Strani, ki so namenjene le obstoječim strankam (npr. uporabniški računi), pogodbeni pogoji ali notranja dokumentacija ne potrebujejo raziskave ključnih besed. Prav tako ni smiselno vlagati v trg, kjer za vašo storitev ni iskalnega povpraševanja ali kjer ste že močni z drugimi kanali.',
     'Zato najprej izberemo prednostne strani: začetna stran, glavne storitve ali izdelki, ključni članki in kontakt. Za ostale poskrbimo s kakovostnim prevodom brez poglobljene optimizacije. Tako vložek sorazmerno porabimo tam, kjer prinaša največ obiska.']),
   ('Pogoste napake', [
     'Najpogostejše napake so prevod brez raziskave ključnih besed, več strani z isto glavno besedo (kanibalizacija), prezrti hreflang in samodejna preusmeritev po jeziku brskalnika, ki zmede iskalnike. Pogosto se pozabi tudi na prevod meta naslovov in alternativnih besedil slik, ki so pomemben signal.',
     'Druga težava je neusklajenost med SEO strokovnjakom in prevajalcem: prvi izbere besedo, ki jo drugi v besedilu ne uporabi. Zato priporočamo skupen seznam, ki ga uporabljata oba, in pregled po objavi.']),
   ('Kako začeti', [
     'Povejte, katere trge in jezike ciljate, pošljite spletno stran ali seznam strani in obstoječe podatke o obisku. Pripravimo predlog raziskave ključnih besed, postopka in cene ter ga po potrebi uskladimo z vašo SEO agencijo ali razvijalcem.'])],
  faq=[('Ali ključne besede samo prevedete?', 'Ne. Naredimo raziskavo v ciljnem jeziku in uporabimo besede, ki jih uporabniki dejansko iščejo.'),
       ('Kaj so hreflang oznake?', 'Oznake v kodi strani, ki iskalniku povedo, katera jezikovna različica je namenjena kateri skupini uporabnikov, in preprečijo težave s podvojeno vsebino.'),
       ('Ali delate tudi z mojo SEO agencijo?', 'Da. Sodelujemo z agencijami in razvijalci ter uporabimo njihove podatke o ključnih besedah.'),
       ('Kdaj se pokažejo rezultati?', 'Običajno po nekaj mesecih, odvisno od konkurence in tehničnega stanja strani.')]),
]
