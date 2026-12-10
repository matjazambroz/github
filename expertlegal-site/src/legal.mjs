// Pravni dokumenti. Izvirnik so obstoječi dokumenti Amidas (velja od 1. oktobra 2026),
// prilagojeni tej strani (gostovanje Cloudflare, e-pošta prek Resend, anonimna analitika Cloudflare brez piškotkov).
// Blok: string = odstavek; array = seznam; {table:[[a,b],...], head:[a,b]}; {h3:'...'}; {note:'...'}
// Žetoni v besedilu: {{privacy}} {{cookies}} {{terms}} {{email}}

const T = (s) => s; // označba "besedilo"

export const legal = {
  sl: {
    slugs: { privacy: 'varstvo-podatkov', cookies: 'piskotki', terms: 'splosni-pogoji' },
    names: { privacy: 'Varstvo podatkov', cookies: 'Piškotki', terms: 'Splošni pogoji' },
    metaLabels: { valid: 'Velja od', controller: 'Upravljavec', contact: 'Kontakt', toc: 'Vsebina', back: 'Nazaj na domačo stran', end: 'Ta dokument velja od 1. oktobra 2026. Pridržujemo si pravico do sprememb; veljavna različica je vedno objavljena na tej strani.' },
    validFrom: '1. oktobra 2026',
    controller: 'AMIDAS d.o.o., prevajalsko podjetje, Ukmarjeva ulica 2, 1000 Ljubljana',
    docs: {
      privacy: {
        kicker: 'Pravni dokumenti · GDPR in ZVOP-2',
        title: 'Varstvo osebnih podatkov',
        lead: 'Kako Amidas zbira, uporablja in varuje osebne podatke strank, obiskovalcev spletnega mesta in oseb, katerih podatki so v dokumentih za prevod.',
        sections: [
          ['Upravljavec in kontakt', [
            'Upravljavec osebnih podatkov je AMIDAS d.o.o., prevajalsko podjetje, Ukmarjeva ulica 2, 1000 Ljubljana, Slovenija (ID za DDV: SI50375431, matična številka: 5504643000) — v nadaljevanju »Amidas«, »mi« ali »nas«.',
            'Za vsa vprašanja v zvezi z obdelavo osebnih podatkov in za uveljavljanje pravic nam pišite na {{email}} s pripisom »Varstvo podatkov«, pokličite na +386 1 300 96 80 ali pošljite dopis na zgornji naslov.',
            'Pooblaščena oseba za varstvo podatkov (DPO): Matjaž Ambrož',
          ]],
          ['Namen tega dokumenta', [
            'S tem dokumentom vas skladno s Splošno uredbo o varstvu podatkov (GDPR, Uredba (EU) 2016/679) in Zakonom o varstvu osebnih podatkov (ZVOP-2) obveščamo, katere osebne podatke obdelujemo, za katere namene, na kateri pravni podlagi, koliko časa jih hranimo, komu jih lahko posredujemo in kakšne pravice imate.',
            'Dokument velja za to spletno mesto, obrazec za povpraševanje, portal za stranke, e-poštno in telefonsko komunikacijo ter za izvajanje prevajalskih, lektorskih in tolmaških storitev.',
          ]],
          ['Katere podatke obdelujemo', [
            { h3: 'Podatki, ki nam jih posredujete sami' },
            ['Kontaktni podatki: ime in priimek, e-poštni naslov, telefonska številka, podjetje ali ustanova, delovno mesto.',
             'Podatki o povpraševanju in naročilu: izbrana storitev, področje, jezikovna kombinacija, rok, sporočilo in priložene datoteke.',
             'Podatki za obračun: naziv in naslov plačnika, davčna številka, podatki za izdajo računa, številka naročilnice.',
             'Podatki uporabniškega računa v portalu za stranke: e-poštni naslov, geslo (shranjeno samo v šifrirani obliki), zgodovina naročil in računov.'],
            { h3: 'Osebni podatki v dokumentih za prevod' },
            'Dokumenti, ki jih pošljete v prevod (npr. pogodbe, spričevala, izvidi, sodni spisi), lahko vsebujejo osebne podatke vas ali tretjih oseb, tudi posebne vrste podatkov (npr. zdravstvene podatke). Te podatke obdelujemo izključno kot obdelovalec v vašem imenu in samo za namen izvedbe prevoda; več v poglavju 7.',
            { h3: 'Podatki, ki se zbirajo samodejno' },
            ['Tehnični podatki: IP-naslov, čas dostopa, zahtevana stran in vrsta brskalnika v dnevnikih omrežja za dostavo spletnega mesta (Cloudflare), za zagotavljanje delovanja in varnosti.',
             'Obisk spletnega mesta merimo anonimno s storitvijo Cloudflare Web Analytics, ki ne uporablja piškotkov, ne shranjuje podatkov v vaši napravi in ne ustvarja profilov posameznikov (glej {{cookies}}).'],
          ]],
          ['Nameni in pravne podlage', [
            { table: [
              ['Priprava ponudbe na podlagi povpraševanja', 'Ukrepi pred sklenitvijo pogodbe na vašo zahtevo — člen 6(1)(b)'],
              ['Izvedba naročila (prevod, lektoriranje, sodni prevod, tolmačenje, lokalizacija)', 'Izvajanje pogodbe — člen 6(1)(b)'],
              ['Izdaja računov, računovodstvo, hramba knjigovodskih listin', 'Zakonska obveznost — člen 6(1)(c) (ZDDV-1, ZGD-1, ZDavP-2)'],
              ['Vodenje uporabniškega računa v portalu za stranke', 'Izvajanje pogodbe — člen 6(1)(b)'],
              ['Vodenje evidence sodnih prevodov', 'Zakonska obveznost — člen 6(1)(c) (Zakon o sodiščih, Pravilnik o sodnih tolmačih)'],
              ['Varnost spletnega mesta in preprečevanje zlorab', 'Zakoniti interes — člen 6(1)(f)'],
              ['Uveljavljanje in obramba pravnih zahtevkov', 'Zakoniti interes — člen 6(1)(f)'],
            ], head: ['Namen', 'Pravna podlaga (GDPR)'] },
          ]],
          ['Rok hrambe', [[
            'Povpraševanja, ki niso vodila v naročilo: 12 mesecev od zadnjega stika, nato jih izbrišemo.',
            'Dokumenti za prevod in prevodi: 12 mesecev po zaključku naročila, razen če se z vami dogovorimo drugače (npr. za nadaljnje posodobitve) ali nam naročite predčasen izbris.',
            'Pomnilniki prevodov in glosarji za vaše podjetje: ves čas poslovnega sodelovanja in 12 mesecev po njegovem zaključku; na zahtevo vam jih predamo ali izbrišemo.',
            'Računi in knjigovodske listine: 10 let po koncu leta, na katero se nanašajo (ZDDV-1).',
            'Evidenca sodnih prevodov: v roku, ki ga določajo predpisi o sodnih tolmačih.',
            'Uporabniški račun v portalu: do izbrisa računa; neaktivne račune po 3 letih neaktivnosti izbrišemo po predhodnem obvestilu.',
            'Dnevniki omrežja za dostavo spletnega mesta: v roku, ki ga določa ponudnik, praviloma ne dlje kot 30 dni.',
          ]]],
          ['Komu podatke posredujemo', [
            'Osebnih podatkov ne prodajamo in jih ne posredujemo tretjim osebam za njihove namene. Podatke lahko obdelujejo le skrbno izbrani pogodbeni obdelovalci, s katerimi imamo sklenjene pogodbe o obdelavi osebnih podatkov (člen 28 GDPR):',
            ['prevajalci, lektorji, revizorji in tolmači iz naše mreže — samo v obsegu, ki je nujen za izvedbo vašega naročila, vsi zavezani k zaupnosti;',
             'sodni tolmači za izdelavo sodnih prevodov;',
             'ponudnik gostovanja in dostave spletnega mesta: Cloudflare, Inc.;',
             'ponudnik pošiljanja e-pošte iz obrazca za povpraševanje: Resend;',
             'ponudnik e-pošte in pisarniških orodij: SIEL, informacijske rešitve, d.o.o.;',
             'računovodski servis in ponudnik orodij za prevajanje (CAT): ROHA, finančno in računovodsko svetovanje, d.o.o., memoQ Translation Technologies Ltd.'],
            'Podatke lahko razkrijemo državnim organom, kadar to zahteva zakon (npr. sodišče ali finančna uprava).',
          ]],
          ['Dokumenti za prevod in zaupnost', [
            'Pri prevajanju vaših dokumentov nastopamo kot obdelovalec, vi (oziroma vaše podjetje) pa kot upravljavec podatkov v teh dokumentih. Zato:',
            ['vsebino obdelujemo izključno za izvedbo naročila in po vaših navodilih;',
             'vsi sodelavci so pisno zavezani k varovanju poslovne skrivnosti in osebnih podatkov; na zahtevo podpišemo ločeno pogodbo o zaupnosti (NDA) in pogodbo o obdelavi osebnih podatkov;',
             'dokumentov ne vnašamo v javno dostopna orodja za strojno prevajanje ali umetno inteligenco, ki bi vsebino uporabila za učenje; strojno prevajanje uporabljamo samo v zaprtih, pogodbeno zavarovanih okoljih in samo, če se s tem strinjate;',
             'po poteku roka hrambe datoteke varno izbrišemo.'],
            { note: 'Priporočilo: iz dokumentov, ki jih pošiljate samo za pripravo ponudbe, po možnosti odstranite ali prekrijte osebne podatke, ki za izračun cene niso potrebni.' },
          ]],
          ['Prenos v tretje države', [
            'Podatke obdelujemo v Evropski uniji oziroma Evropskem gospodarskem prostoru. Kadar zaradi narave naročila (npr. prevod v jezik, za katerega je prevajalec zunaj EU) ali zaradi uporabe orodij ponudnika zunaj EU (npr. Cloudflare, Resend) pride do prenosa v tretjo državo, ga izvedemo le ob ustreznih zaščitnih ukrepih: sklepu Evropske komisije o ustreznosti ali standardnih pogodbenih klavzulah (člen 46 GDPR).',
          ]],
          ['Varnost podatkov', [
            'Izvajamo ustrezne tehnične in organizacijske ukrepe, med drugim:',
            ['šifriran prenos podatkov (HTTPS/TLS) za spletno mesto, obrazce in portal;',
             'nadzor dostopa po načelu najmanjših pooblastil in dvostopenjsko preverjanje za zaposlene;',
             'redne varnostne kopije in obnovitvene preizkuse;',
             'dokumentirane postopke skladno s standardom ISO 9001 in ISO 17100;',
             'izobraževanje sodelavcev o varstvu podatkov in zaupnosti.'],
            'Ob kršitvi varstva osebnih podatkov, ki bi lahko ogrozila vaše pravice, bomo o tem obvestili Informacijskega pooblaščenca v 72 urah in po potrebi tudi vas.',
          ]],
          ['Vaše pravice', [
            'Kadar koli lahko zahtevate:',
            ['dostop do svojih osebnih podatkov in kopijo teh podatkov (člen 15);',
             'popravek netočnih ali dopolnitev nepopolnih podatkov (člen 16);',
             'izbris (»pravica do pozabe«), kadar podatkov ne potrebujemo več ali ni pravne podlage (člen 17);',
             'omejitev obdelave (člen 18);',
             'prenosljivost podatkov v strukturirani, strojno berljivi obliki (člen 20);',
             'ugovor obdelavi na podlagi zakonitega interesa (člen 21);',
             'preklic privolitve, ne da bi to vplivalo na zakonitost obdelave pred preklicem.'],
            'Zahtevo pošljite na {{email}}. Odgovorimo brez nepotrebnega odlašanja, najpozneje v enem mesecu. Za preverjanje istovetnosti vas lahko prosimo za dodatne podatke. Uveljavljanje pravic je brezplačno.',
          ]],
          ['Pritožba pri nadzornem organu', [
            'Če menite, da vaše osebne podatke obdelujemo v nasprotju s predpisi, se lahko pritožite pri Informacijskem pooblaščencu Republike Slovenije, Dunajska cesta 22, 1000 Ljubljana, www.ip-rs.si, gp.ip@ip-rs.si. Priporočamo, da nam najprej pišete, da težavo skupaj rešimo.',
          ]],
          ['Avtomatizirano odločanje', ['Ne izvajamo avtomatiziranega odločanja ali profiliranja, ki bi imelo za vas pravne ali podobno pomembne učinke.']],
          ['Spremembe dokumenta', ['Dokument občasno posodobimo, npr. ob spremembi storitev ali predpisov. Veljavna različica z datumom je vedno objavljena na tej strani. O bistvenih spremembah stranke s portalom obvestimo po e-pošti.']],
        ],
      },

      cookies: {
        kicker: 'Pravni dokumenti · ZEKom-2',
        title: 'Politika piškotkov',
        lead: 'Katere piškotke in podobne tehnologije uporablja to spletno mesto, zakaj in kako jih lahko izbrišete.',
        sections: [
          ['Kaj so piškotki in podobne tehnologije', [
            'Piškotki so majhne besedilne datoteke, ki jih spletno mesto shrani v vaš brskalnik. Podobne tehnologije so lokalna shramba brskalnika (localStorage, sessionStorage) in predpomnilnik service workerja. V tem dokumentu jih skupaj imenujemo »piškotki«.',
            'Uporabo ureja 157. člen Zakona o elektronskih komunikacijah (ZEKom-2): za piškotke, ki niso nujno potrebni za delovanje, potrebujemo vašo privolitev.',
          ]],
          ['Naše načelo: čim manj', [
            { note: 'To spletno mesto v vašem brskalniku ne shranjuje piškotkov in ne vsebuje oglaševalskih ali sledilnih orodij. Obisk merimo samo anonimno brez piškotkov (glej spodaj). Izjemi sta izbira svetle ali temne teme, ki jo shranimo samo, če jo sami izberete, in stran »Ni povezave« v predpomnilniku brskalnika (glej spodaj). Zato ob obisku ne prikazujemo pasice za soglasje.' },
          ]],
          ['Kaj shranjujemo v vašem brskalniku', [
            'Če s stikalom v meniju ali nogi izberete svetlo ali temno temo, si brskalnik to izbiro zapomni v lokalni shrambi (ključ »amidas-theme«, vrednost »light« ali »dark«). To je nastavitev, ki ste jo zahtevali sami, ne vsebuje osebnih podatkov, ne zapusti vaše naprave in je ne uporabljamo za sledenje, zato zanjo ne potrebujemo privolitve. Izbris: izbrišite podatke spletnega mesta v brskalniku. Če sami izberete jezik strani, si to izbiro zapomni piškotek »amidas-lang« (vrednost »sl« ali »en«, velja eno leto), da vas samodejna izbira jezika ne preusmeri nazaj. Je nujen za delovanje izbire in ne vsebuje osebnih podatkov. Ob prvem obisku jezik izberemo glede na jezik vaše naprave (glava Accept-Language), če ta ni podprt, pa glede na državo, ki jo določi omrežje Cloudflare iz IP-naslova; podatka ne shranjujemo. Poleg tega brskalnik registrira majhen service worker (datoteka sw.js), ki v predpomnilnik shrani samo stran »Ni povezave«, stran za napako strežnika, pisavo in logotip. Tako lahko ob izgubi interneta ali napaki strežnika prikažemo razumljivo sporočilo. Ne vsebuje osebnih podatkov, ne sledi in ne shranjuje obiskanih strani. Izbris: izbrišite podatke spletnega mesta ali odstranite service worker v nastavitvah brskalnika. Sicer ne shranjujemo nič: spletno mesto je statično, pisave nalagamo z lastne domene, obrazec za povpraševanje pa podatke pošlje strežniku šele, ko ga oddate.',
            'Omrežje za dostavo spletnega mesta (Cloudflare) lahko ob zahtevi stran zabeleži tehnične podatke (IP-naslov, čas, zahtevana stran, vrsta brskalnika) za varnost in delovanje; več v {{privacy}}.',
          ]],
          ['Statistika obiska', [
            'Obisk merimo s storitvijo Cloudflare Web Analytics (Cloudflare, Inc.). Orodje ne uporablja piškotkov, ne uporablja lokalne shrambe, ne ustvarja prstnih odtisov naprave in ne spremlja posameznikov med spletnimi mesti. Prikazuje le zbirne podatke, npr. število ogledov strani, država obiskovalca, vrsta brskalnika in hitrost nalaganja. Zato zanj ne potrebujemo privolitve. Ne uporabljamo Google Analytics ali orodij za oglaševanje.',
          ]],
          ['Vsebine tretjih oseb', [
            'Nekatere povezave vodijo na zunanja spletna mesta (npr. za preverjanje certifikata ISO). Ko jih odprete, veljajo pravila zasebnosti in piškotkov teh ponudnikov.',
          ]],
          ['Kako piškotke upravljate ali izbrišete', [
            'Piškotke in lokalno shrambo lahko kadar koli izbrišete ali blokirate v nastavitvah brskalnika:',
            ['Chrome: Nastavitve → Zasebnost in varnost → Piškotki in drugi podatki spletnih mest',
             'Firefox: Nastavitve → Zasebnost in varnost → Piškotki in podatki strani',
             'Safari: Nastavitve → Zasebnost → Upravljanje podatkov spletnih mest',
             'Edge: Nastavitve → Piškotki in dovoljenja spletnih mest'],
          ]],
          ['Spremembe', [
            'Če bomo v prihodnje uvedli piškotke, ki potrebujejo privolitev, bomo pred tem posodobili ta dokument in prikazali pasico, v kateri se boste lahko prosto odločili. Brez vaše privolitve teh piškotkov ne bomo shranili.',
            'Za vprašanja pišite na {{email}}. Več o obdelavi osebnih podatkov v {{privacy}}.',
          ]],
        ],
      },

      terms: {
        kicker: 'Pravni dokumenti · za vse storitve',
        title: 'Splošni pogoji poslovanja',
        lead: 'Pogoji, ki veljajo za naročila prevajanja, lektoriranja, sodnih prevodov, tolmačenja in drugih jezikovnih storitev družbe AMIDAS d.o.o.',
        sections: [
          ['Splošne določbe', [
            'Ti splošni pogoji poslovanja (v nadaljevanju »pogoji«) urejajo razmerja med družbo AMIDAS d.o.o., prevajalsko podjetje, Ukmarjeva ulica 2, 1000 Ljubljana, ID za DDV SI50375431 (v nadaljevanju »izvajalec«), in naročniki jezikovnih storitev (v nadaljevanju »naročnik«).',
            'Pogoji veljajo za vse storitve izvajalca: prevajanje, strojno prevajanje z urejanjem, lektoriranje, sodne prevode, tolmačenje, lokalizacijo, kreativne prevode (transkreacijo), prevajanje za spletne iskalnike (SEO) in upravljanje terminologije. Z oddajo naročila naročnik potrjuje, da je s pogoji seznanjen in se z njimi strinja.',
            'Če je med izvajalcem in naročnikom sklenjena pisna pogodba ali okvirni sporazum, imajo določila pogodbe prednost pred temi pogoji.',
          ]],
          ['Pojmi', [[
            'Izvirnik — besedilo, ki ga naročnik preda v prevod ali pregled.',
            'Prevajalska kartica — obračunska enota 1.500 znakov brez presledkov v izvirniku, razen če je v ponudbi drugače dogovorjeno.',
            'Sodni prevod — prevod, ki ga sodni tolmač poveže z izvirnikom ali overjeno kopijo, podpiše in žigosa.',
            'Revizija — dvojezični pregled prevoda, ki ga opravi drug usposobljeni prevajalec (ISO 17100).',
            'Pomnilnik prevodov — baza že prevedenih segmentov, ki omogoča doslednost in popuste za ponovitve.',
          ]]],
          ['Povpraševanje, ponudba in naročilo', [[
            'Naročnik pošlje povpraševanje prek obrazca, e-pošte ali portala za stranke in priloži izvirnik ali njegov reprezentativni vzorec.',
            'Izvajalec v enem delovnem dnevu pripravi brezplačno in neobvezujočo ponudbo z ceno, rokom in obsegom storitve. Ponudba velja [30 dni], razen če je v njej navedeno drugače.',
            'Naročilo je sklenjeno, ko naročnik ponudbo pisno potrdi (e-pošta, portal ali naročilnica). Ustna naročila veljajo, ko jih izvajalec pisno potrdi.',
            'Pri sodnih prevodih mora naročnik pred izdajo prevoda predložiti izvirnik ali overjeno kopijo, razen če organ, ki mu je prevod namenjen, dopušča vezavo s kopijo.',
          ]]],
          ['Cene in obračun', [[
            'Cene so določene v ponudbi ali veljavnem ceniku in ne vključujejo DDV, razen če je izrecno navedeno.',
            'Pisni prevodi in lektoriranje se obračunajo po prevajalskih karticah izvirnika ali po dogovorjeni pavšalni ceni. Pri izvirnikih, ki jih ni mogoče samodejno prešteti (npr. slike, skenirani dokumenti), se obseg določi po ciljnem besedilu.',
            'Tolmačenje se obračuna po začeti uri ali poldnevu oziroma dnevu, skupaj s potnimi stroški, časom potovanja in morebitno tehnično opremo.',
            'Dodatki se lahko zaračunajo za nujna naročila ([npr. +50 %] za rok, krajši od standardnega), za zahtevno oblikovanje, redke jezikovne kombinacije in delo ob vikendih ali praznikih — vedno vnaprej navedeno v ponudbi.',
            'Za redne naročnike lahko velja letni cenik s popusti za ponovitve iz pomnilnika prevodov.',
          ]]],
          ['Plačilni pogoji', [[
            'Izvajalec izda račun po opravljeni storitvi, pri obsežnih projektih pa lahko mesečno ali po fazah.',
            'Rok plačila je [15 dni] od izdaje računa, razen če je dogovorjeno drugače. Za fizične osebe in nove naročnike lahko izvajalec zahteva predplačilo.',
            'Za javne naročnike se račun izda v obliki e-računa skladno z Zakonom o opravljanju plačilnih storitev za proračunske uporabnike.',
            'Ob zamudi s plačilom izvajalec lahko zaračuna zakonske zamudne obresti in zadrži izvedbo nadaljnjih naročil do poravnave.',
          ]]],
          ['Roki in izvedba', [[
            'Rok izvedbe je določen v ponudbi in začne teči s potrditvijo naročila in prejemom celotnega izvirnika.',
            'Če naročnik po potrditvi spremeni ali dopolni izvirnik, se rok in cena ustrezno prilagodita.',
            'Izvajalec izvaja storitve skladno s standardoma ISO 9001 in ISO 17100: vsak pisni prevod prevede strokovno usposobljen prevajalec in ga pregleda drug jezikoslovec (revizija), razen če se naročnik izrecno odloči za storitev brez revizije.',
            'Izvajalec lahko za izvedbo pritegne zunanje sodelavce iz svoje mreže, za katere odgovarja kot za lastne zaposlene.',
            'Prevod se preda po e-pošti, prek portala za stranke ali, pri sodnih prevodih, osebno oziroma po pošti.',
          ]]],
          ['Obveznosti naročnika', [[
            'Predati popoln, berljiv in dokončen izvirnik ter navesti namen prevoda, ciljno skupino in morebitne posebne zahteve (slog, format, ciljna država).',
            'Posredovati obstoječe glosarje, referenčne prevode in slogovne vodnike, če jih ima.',
            'V razumnem roku odgovarjati na vprašanja prevajalca o nejasnostih v izvirniku.',
            'Zagotoviti, da ima pravico do uporabe in predaje izvirnika v prevod ter da izvirnik ne krši pravic tretjih oseb.',
            'Za tolmačenje pravočasno predati gradivo za pripravo (program, predstavitve, govore, seznam udeležencev).',
          ]]],
          ['Reklamacije', [[
            'Naročnik mora morebitne napake v prevodu pisno sporočiti v [8 dneh] od prejema, z navedbo konkretnih mest in obrazložitvijo.',
            'Izvajalec upravičeno reklamacijo odpravi brezplačno v dogovorjenem roku. Če napake ni mogoče odpraviti, se cena ustrezno zniža.',
            'Za napako ne štejejo slogovne preference, spremembe izvirnika po naročilu ali terminologija, ki je bila uporabljena po naročnikovih navodilih ali referenčnem gradivu.',
            'Reklamacija ne odloži plačila nespornega dela računa.',
          ]]],
          ['Odgovornost', [[
            'Izvajalec odgovarja za strokovno in pravočasno izvedbo storitve skladno s temi pogoji in pravili stroke.',
            'Odgovornost izvajalca za škodo je omejena na višino vrednosti posameznega naročila, razen pri škodi, povzročeni namenoma ali iz hude malomarnosti.',
            'Izvajalec ne odgovarja za škodo zaradi nepopolnega ali nejasnega izvirnika, naročnikovih sprememb brez posveta z izvajalcem, uporabe prevoda za drug namen od navedenega ali objave prevoda brez naročenega lektoriranja.',
            'Za besedila, namenjena objavi, tisku ali uporabi v pravnih postopkih, izvajalec priporoča revizijo in končni pregled pred objavo.',
            'Izvajalec ne odgovarja za zamude zaradi višje sile (npr. naravne nesreče, izpadi infrastrukture, ukrepi oblasti).',
          ]]],
          ['Zaupnost in varstvo podatkov', [
            'Izvajalec in vsi njegovi sodelavci so zavezani k varovanju poslovne skrivnosti in vseh podatkov, s katerimi se seznanijo pri izvajanju naročila. Na zahtevo naročnika izvajalec podpiše ločeno pogodbo o zaupnosti (NDA) in pogodbo o obdelavi osebnih podatkov. Obdelava osebnih podatkov je podrobno opisana v {{privacy}}.',
          ]],
          ['Avtorske pravice', [[
            'Z plačilom celotne cene preidejo na naročnika materialne avtorske pravice na prevodu v obsegu, potrebnem za namen, naveden ob naročilu.',
            'Do plačila ostane prevod last izvajalca.',
            'Pomnilniki prevodov in terminološke baze, ustvarjeni pri delu za naročnika, se na zahtevo predajo naročniku v standardni obliki (TMX, TBX); izvajalec jih sme uporabljati samo za naročnikove projekte.',
            'Izvajalec sme naročnika navesti kot referenco le z njegovim predhodnim soglasjem.',
          ]]],
          ['Odstop od naročila', [[
            'Naročnik lahko od potrjenega naročila odstopi pisno. V tem primeru plača že opravljeno delo in dejanske stroške.',
            'Pri odpovedi tolmačenja manj kot [48 ur] pred začetkom se zaračuna [50 %], manj kot [24 ur] pa [100 %] dogovorjene cene, skupaj z nepovratnimi stroški (npr. potovanje, najem opreme).',
            'Fizične osebe, ki naročijo storitev na daljavo, imajo pravico do odstopa v 14 dneh skladno z Zakonom o varstvu potrošnikov (ZVPot-1), razen če se je izvedba storitve z njihovim izrecnim soglasjem začela pred iztekom tega roka.',
          ]]],
          ['Uporaba portala za stranke', [[
            'Dostop do portala je oseben; uporabnik mora varovati svoje geslo in izvajalca takoj obvestiti o morebitni zlorabi.',
            'Naročila, oddana prek portala, veljajo kot pisna naročila.',
            'Izvajalec si prizadeva za neprekinjeno delovanje portala, vendar ne jamči za začasne izpade zaradi vzdrževanja ali okoliščin zunaj njegovega nadzora.',
          ]]],
          ['Reševanje sporov in veljavno pravo', [
            'Za razmerja med izvajalcem in naročnikom velja pravo Republike Slovenije. Morebitne spore stranki rešujeta sporazumno; če to ni mogoče, je pristojno stvarno pristojno sodišče v Ljubljani. Potrošniki lahko spor rešujejo tudi prek izvensodnega reševanja potrošniških sporov (IRPS) ali platforme za spletno reševanje sporov EU.',
          ]],
          ['Končne določbe', [
            'Izvajalec si pridržuje pravico do spremembe teh pogojev. Za posamezno naročilo veljajo pogoji, objavljeni na dan potrditve naročila. Če bi se katera od določb izkazala za neveljavno, to ne vpliva na veljavnost ostalih določb.',
            'Za vprašanja v zvezi s pogoji nam pišite na {{email}} ali pokličite +386 1 300 96 80.',
          ]],
        ],
      },
    },
  },

  en: {
    slugs: { privacy: 'privacy', cookies: 'cookies', terms: 'terms' },
    names: { privacy: 'Privacy', cookies: 'Cookies', terms: 'Terms' },
    metaLabels: { valid: 'Effective from', controller: 'Controller', contact: 'Contact', toc: 'Contents', back: 'Back to the home page', end: 'This document applies from 1 October 2026. We reserve the right to make changes; the current version is always published on this page. This English text is a courtesy translation; in case of discrepancy, the Slovenian version prevails.' },
    validFrom: '1 October 2026',
    controller: 'AMIDAS d.o.o., translation company, Ukmarjeva ulica 2, 1000 Ljubljana, Slovenia',
    docs: {
      privacy: {
        kicker: 'Legal documents · GDPR and ZVOP-2',
        title: 'Privacy Policy',
        lead: 'How Amidas collects, uses and protects the personal data of clients, website visitors and people whose data appears in documents submitted for translation.',
        sections: [
          ['Controller and contact', [
            'The controller of personal data is AMIDAS d.o.o., translation company, Ukmarjeva ulica 2, 1000 Ljubljana, Slovenia (VAT ID: SI50375431, company registration number: 5504643000), hereinafter "Amidas", "we" or "us".',
            'For any questions about the processing of personal data and to exercise your rights, write to us at {{email}} marked "Data protection", call +386 1 300 96 80, or send a letter to the address above.',
            'Data Protection Officer (DPO): Matjaž Ambrož',
          ]],
          ['Purpose of this document', [
            'In line with the General Data Protection Regulation (GDPR, Regulation (EU) 2016/679) and the Slovenian Personal Data Protection Act (ZVOP-2), this document tells you which personal data we process, for what purposes, on what legal basis, how long we keep it, to whom we may disclose it and what rights you have.',
            'It applies to this website, the enquiry form, the client portal, email and telephone communication, and the provision of translation, proofreading and interpreting services.',
          ]],
          ['Which data we process', [
            { h3: 'Data you give us yourself' },
            ['Contact details: name, email address, telephone number, company or institution, job title.',
             'Enquiry and order details: selected service, field, language pair, deadline, message and attached files.',
             'Billing details: payer name and address, tax number, invoicing data, purchase order number.',
             'Client portal account data: email address, password (stored only in encrypted form), order and invoice history.'],
            { h3: 'Personal data in documents for translation' },
            'Documents you send for translation (e.g. contracts, certificates, medical reports, court files) may contain personal data of you or third parties, including special categories of data (e.g. health data). We process this data solely as a processor on your behalf and only to carry out the translation; see section 7.',
            { h3: 'Data collected automatically' },
            ['Technical data: IP address, time of access, requested page and browser type in the logs of the network that delivers the website (Cloudflare), to ensure operation and security.',
             'We measure website visits anonymously with Cloudflare Web Analytics, which uses no cookies, stores nothing on your device and builds no profiles of individuals (see {{cookies}}).'],
          ]],
          ['Purposes and legal bases', [
            { table: [
              ['Preparing a quote on the basis of an enquiry', 'Steps prior to entering into a contract at your request — Article 6(1)(b)'],
              ['Carrying out the order (translation, proofreading, certified translation, interpreting, localisation)', 'Performance of a contract — Article 6(1)(b)'],
              ['Invoicing, accounting, retention of accounting records', 'Legal obligation — Article 6(1)(c) (ZDDV-1, ZGD-1, ZDavP-2)'],
              ['Maintaining a client portal account', 'Performance of a contract — Article 6(1)(b)'],
              ['Keeping the register of certified translations', 'Legal obligation — Article 6(1)(c) (Courts Act, Rules on court interpreters)'],
              ['Website security and prevention of abuse', 'Legitimate interest — Article 6(1)(f)'],
              ['Establishing, exercising and defending legal claims', 'Legitimate interest — Article 6(1)(f)'],
            ], head: ['Purpose', 'Legal basis (GDPR)'] },
          ]],
          ['Retention periods', [[
            'Enquiries that did not lead to an order: 12 months from the last contact, then deleted.',
            'Documents for translation and translations: 12 months after the order is completed, unless we agree otherwise (e.g. for later updates) or you ask for earlier deletion.',
            'Translation memories and glossaries for your company: for the duration of the business relationship and 12 months after it ends; on request we hand them over or delete them.',
            'Invoices and accounting records: 10 years after the end of the year to which they relate (ZDDV-1).',
            'Register of certified translations: for the period set by the rules on court interpreters.',
            'Portal account: until the account is deleted; inactive accounts are deleted after 3 years of inactivity following prior notice.',
            'Logs of the website delivery network: for the period set by the provider, normally no longer than 30 days.',
          ]]],
          ['Who we share data with', [
            'We do not sell personal data and do not pass it to third parties for their own purposes. Data may be processed only by carefully selected contractual processors with whom we have data processing agreements (Article 28 GDPR):',
            ['translators, proofreaders, revisers and interpreters from our network — only to the extent necessary to carry out your order, all bound by confidentiality;',
             'court interpreters, to produce certified translations;',
             'website hosting and delivery provider: Cloudflare, Inc.;',
             'provider of email sending for the enquiry form: Resend;',
             'email and office tools provider: SIEL, informacijske rešitve, d.o.o.;',
             'accounting service and translation (CAT) tool provider: ROHA, finančno in računovodsko svetovanje, d.o.o., memoQ Translation Technologies Ltd.'],
            'We may disclose data to public authorities where required by law (e.g. a court or the tax authority).',
          ]],
          ['Documents for translation and confidentiality', [
            'When translating your documents we act as a processor and you (or your company) act as the controller of the data in those documents. Therefore:',
            ['we process the content solely to carry out the order and on your instructions;',
             'all collaborators are bound in writing to protect trade secrets and personal data; on request we sign a separate non-disclosure agreement (NDA) and data processing agreement;',
             'we do not enter documents into publicly available machine translation or artificial intelligence tools that could use the content for training; we use machine translation only in closed, contractually protected environments and only if you agree;',
             'after the retention period we securely delete the files.'],
            { note: 'Recommendation: where you send documents only for a quote, remove or cover personal data that is not needed to calculate the price.' },
          ]],
          ['Transfers to third countries', [
            'We process data in the European Union / European Economic Area. Where, because of the nature of the order (e.g. translation into a language for which the translator is outside the EU) or the use of tools of a provider outside the EU (e.g. Cloudflare, Resend), a transfer to a third country occurs, we carry it out only with appropriate safeguards: a European Commission adequacy decision or standard contractual clauses (Article 46 GDPR).',
          ]],
          ['Data security', [
            'We apply appropriate technical and organisational measures, including:',
            ['encrypted data transfer (HTTPS/TLS) for the website, forms and portal;',
             'access control on the principle of least privilege and two-step verification for employees;',
             'regular backups and restore tests;',
             'documented procedures in line with ISO 9001 and ISO 17100;',
             'training of collaborators on data protection and confidentiality.'],
            'In the event of a personal data breach that could endanger your rights, we will notify the Information Commissioner within 72 hours and, where necessary, you as well.',
          ]],
          ['Your rights', [
            'At any time you may request:',
            ['access to your personal data and a copy of it (Article 15);',
             'rectification of inaccurate data or completion of incomplete data (Article 16);',
             'erasure ("right to be forgotten") where we no longer need the data or there is no legal basis (Article 17);',
             'restriction of processing (Article 18);',
             'data portability in a structured, machine-readable format (Article 20);',
             'objection to processing based on legitimate interest (Article 21);',
             'withdrawal of consent, without affecting the lawfulness of processing before withdrawal.'],
            'Send your request to {{email}}. We reply without undue delay, at the latest within one month. To verify your identity we may ask for additional information. Exercising your rights is free of charge.',
          ]],
          ['Complaint to the supervisory authority', [
            'If you believe we process your personal data in breach of regulations, you can lodge a complaint with the Information Commissioner of the Republic of Slovenia, Dunajska cesta 22, 1000 Ljubljana, www.ip-rs.si, gp.ip@ip-rs.si. We recommend writing to us first so that we can solve the problem together.',
          ]],
          ['Automated decision-making', ['We do not carry out automated decision-making or profiling that would have legal or similarly significant effects on you.']],
          ['Changes to this document', ['We update this document from time to time, e.g. when services or regulations change. The current version with its date is always published on this page. We inform portal clients of material changes by email.']],
        ],
      },

      cookies: {
        kicker: 'Legal documents · ZEKom-2',
        title: 'Cookie Policy',
        lead: 'Which cookies and similar technologies this website uses, why, and how you can delete them.',
        sections: [
          ['What cookies and similar technologies are', [
            'Cookies are small text files that a website stores in your browser. Similar technologies are the browser\'s local storage (localStorage, sessionStorage) and the service worker cache. In this document we call them all "cookies".',
            'Their use is governed by Article 157 of the Slovenian Electronic Communications Act (ZEKom-2): for cookies that are not strictly necessary for operation, we need your consent.',
          ]],
          ['Our principle: as little as possible', [
            { note: 'This website does not store cookies in your browser and contains no advertising or tracking tools. We only measure visits anonymously, without cookies (see below). The exceptions are your choice of light or dark theme, which we store only if you pick one yourself, and an offline page kept in the browser cache (see below). That is why we do not show a consent banner when you visit.' },
          ]],
          ['What we store in your browser', [
            'If you choose a light or dark theme with the switch in the menu or footer, your browser remembers it in local storage (key "amidas-theme", value "light" or "dark"). It is a setting you requested yourself, contains no personal data, never leaves your device and is not used for tracking, so it needs no consent. To remove it, clear the site data in your browser. If you choose the page language yourself, the cookie "amidas-lang" (value "sl" or "en", valid for one year) remembers it so that automatic language selection does not redirect you back. It is strictly necessary for this choice to work and contains no personal data. On a first visit we choose the language from your device language (Accept-Language header) or, if that is not supported, from the country that the Cloudflare network derives from your IP address; we do not store this data. In addition, your browser registers a small service worker (file sw.js) that caches only the "No connection" page, the server error page, a font and the logo. This lets us show an understandable message if you lose your internet connection or the server fails. It contains no personal data, does not track you and does not store the pages you visit. To remove it, clear the site data or unregister the service worker in your browser settings. Otherwise we store nothing: the website is static, fonts are loaded from our own domain, and the enquiry form sends data to the server only when you submit it.',
            'The network that delivers the website (Cloudflare) may log technical data (IP address, time, requested page, browser type) for security and operation when a page is requested; more in the {{privacy}}.',
          ]],
          ['Visit statistics', ['We measure visits with Cloudflare Web Analytics (Cloudflare, Inc.). The tool uses no cookies, no local storage, creates no device fingerprints and does not track individuals across websites. It shows only aggregate data, such as page views, visitor country, browser type and loading speed. That is why we do not need consent for it. We do not use Google Analytics or advertising tools.']],
          ['Third-party content', ['Some links lead to external websites (e.g. for verifying an ISO certificate). When you open them, the privacy and cookie rules of those providers apply.']],
          ['How to manage or delete cookies', [
            'You can delete or block cookies and local storage at any time in your browser settings:',
            ['Chrome: Settings → Privacy and security → Cookies and other site data',
             'Firefox: Settings → Privacy & Security → Cookies and Site Data',
             'Safari: Settings → Privacy → Manage Website Data',
             'Edge: Settings → Cookies and site permissions'],
          ]],
          ['Changes', [
            'If we introduce cookies that require consent in the future, we will first update this document and show a banner where you can choose freely. We will not store those cookies without your consent.',
            'For questions write to {{email}}. More about the processing of personal data in the {{privacy}}.',
          ]],
        ],
      },

      terms: {
        kicker: 'Legal documents · all services',
        title: 'General Terms and Conditions',
        lead: 'The terms that apply to orders for translation, proofreading, certified translation, interpreting and other language services of AMIDAS d.o.o.',
        sections: [
          ['General provisions', [
            'These general terms and conditions ("terms") govern the relationship between AMIDAS d.o.o., translation company, Ukmarjeva ulica 2, 1000 Ljubljana, VAT ID SI50375431 ("provider"), and the customers of language services ("customer").',
            'The terms apply to all the provider\'s services: translation, machine translation with post-editing, proofreading, certified translation, interpreting, localisation, creative translation (transcreation), translation for search engines (SEO) and terminology management. By placing an order the customer confirms that they are familiar with the terms and agree to them.',
            'If a written contract or framework agreement has been concluded between the provider and the customer, its provisions take precedence over these terms.',
          ]],
          ['Definitions', [[
            'Source text — the text the customer submits for translation or review.',
            'Translation page — a billing unit of 1,500 characters without spaces in the source text, unless the quote states otherwise.',
            'Certified translation — a translation that a court interpreter binds to the original or a certified copy, signs and stamps.',
            'Revision — a bilingual review of the translation by a second qualified translator (ISO 17100).',
            'Translation memory — a database of already translated segments that ensures consistency and allows repetition discounts.',
          ]]],
          ['Enquiry, quote and order', [[
            'The customer sends an enquiry via the form, email or client portal and attaches the source text or a representative sample.',
            'Within one working day the provider prepares a free, non-binding quote with price, deadline and scope. The quote is valid for [30 days] unless stated otherwise.',
            'The order is concluded when the customer confirms the quote in writing (email, portal or purchase order). Oral orders apply once the provider confirms them in writing.',
            'For certified translations, before the translation is issued the customer must provide the original or a certified copy, unless the authority for which the translation is intended allows binding with a copy.',
          ]]],
          ['Prices and invoicing', [[
            'Prices are set in the quote or the current price list and exclude VAT unless expressly stated.',
            'Written translations and proofreading are charged per translation page of the source text or at an agreed flat price. For source texts that cannot be counted automatically (e.g. images, scanned documents), the volume is determined by the target text.',
            'Interpreting is charged per started hour, half-day or day, plus travel costs, travel time and any technical equipment.',
            'Surcharges may apply for urgent orders ([e.g. +50%] for a deadline shorter than standard), demanding formatting, rare language pairs and work at weekends or on public holidays — always stated in advance in the quote.',
            'Regular customers may be offered an annual price list with repetition discounts from the translation memory.',
          ]]],
          ['Payment terms', [[
            'The provider issues an invoice after the service is completed and, for large projects, monthly or in phases.',
            'The payment term is [15 days] from the invoice date unless agreed otherwise. The provider may require advance payment from individuals and new customers.',
            'For public-sector customers the invoice is issued as an e-invoice in accordance with the applicable Slovenian act on payment services for budget users.',
            'In case of late payment the provider may charge statutory default interest and withhold further orders until payment is settled.',
          ]]],
          ['Deadlines and performance', [[
            'The delivery deadline is set in the quote and starts running when the order is confirmed and the complete source text is received.',
            'If the customer changes or supplements the source text after confirmation, the deadline and price are adjusted accordingly.',
            'The provider performs services in line with ISO 9001 and ISO 17100: every written translation is translated by a professionally qualified translator and reviewed by a second linguist (revision), unless the customer expressly opts for a service without revision.',
            'The provider may engage external collaborators from its network, for whom it is responsible as for its own employees.',
            'The translation is delivered by email, via the client portal or, for certified translations, in person or by post.',
          ]]],
          ['Customer obligations', [[
            'To provide a complete, legible and final source text and to state the purpose of the translation, target audience and any special requirements (style, format, target country).',
            'To provide existing glossaries, reference translations and style guides, if any.',
            'To answer the translator\'s questions about ambiguities in the source text within a reasonable time.',
            'To ensure that they have the right to use and submit the source text for translation and that it does not infringe third-party rights.',
            'For interpreting, to provide preparation material in good time (programme, presentations, speeches, list of participants).',
          ]]],
          ['Complaints', [[
            'The customer must report any errors in the translation in writing within [8 days] of receipt, stating the specific places and giving reasons.',
            'The provider corrects a justified complaint free of charge within the agreed time. If the error cannot be corrected, the price is reduced accordingly.',
            'Stylistic preferences, changes to the source text after the order, or terminology used according to the customer\'s instructions or reference material are not errors.',
            'A complaint does not defer payment of the undisputed part of the invoice.',
          ]]],
          ['Liability', [[
            'The provider is responsible for professional and timely performance of the service in line with these terms and the rules of the profession.',
            'The provider\'s liability for damage is limited to the value of the individual order, except for damage caused intentionally or through gross negligence.',
            'The provider is not liable for damage resulting from an incomplete or unclear source text, the customer\'s changes without consulting the provider, use of the translation for a purpose other than the one stated, or publication of the translation without the proofreading that was ordered.',
            'For texts intended for publication, print or use in legal proceedings, the provider recommends revision and a final check before publication.',
            'The provider is not liable for delays caused by force majeure (e.g. natural disasters, infrastructure outages, government measures).',
          ]]],
          ['Confidentiality and data protection', [
            'The provider and all its collaborators are bound to protect trade secrets and all data they learn about while carrying out the order. At the customer\'s request the provider signs a separate non-disclosure agreement (NDA) and data processing agreement. The processing of personal data is described in detail in the {{privacy}}.',
          ]],
          ['Copyright', [[
            'On payment of the full price, the economic copyright in the translation passes to the customer to the extent necessary for the purpose stated at the time of ordering.',
            'Until payment, the translation remains the property of the provider.',
            'Translation memories and terminology databases created while working for the customer are handed over to the customer on request in a standard format (TMX, TBX); the provider may use them only for the customer\'s projects.',
            'The provider may name the customer as a reference only with the customer\'s prior consent.',
          ]]],
          ['Withdrawal from an order', [[
            'The customer may withdraw from a confirmed order in writing. In that case the customer pays for work already done and actual costs.',
            'If interpreting is cancelled less than [48 hours] before it starts, [50%] is charged, and less than [24 hours] before, [100%] of the agreed price, together with non-refundable costs (e.g. travel, equipment rental).',
            'Individuals who order a service at a distance have the right to withdraw within 14 days in accordance with the Slovenian Consumer Protection Act (ZVPot-1), unless performance of the service began with their express consent before this period expired.',
          ]]],
          ['Use of the client portal', [[
            'Access to the portal is personal; the user must protect their password and immediately notify the provider of any misuse.',
            'Orders placed through the portal count as written orders.',
            'The provider strives for uninterrupted operation of the portal but does not guarantee against temporary outages due to maintenance or circumstances beyond its control.',
          ]]],
          ['Dispute resolution and governing law', [
            'The relationship between the provider and the customer is governed by the law of the Republic of Slovenia. The parties resolve any disputes amicably; if that is not possible, the competent court in Ljubljana has jurisdiction. Consumers may also resolve a dispute through out-of-court consumer dispute resolution or the EU online dispute resolution platform.',
          ]],
          ['Final provisions', [
            'The provider reserves the right to amend these terms. The terms published on the date the order is confirmed apply to each order. If any provision proves invalid, this does not affect the validity of the remaining provisions.',
            'For questions about the terms write to {{email}} or call +386 1 300 96 80.',
          ]],
        ],
      },
    },
  },
};
