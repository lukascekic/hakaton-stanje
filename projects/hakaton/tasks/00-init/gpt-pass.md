## Sealed pass — 00

Na početku kapije (5. decembar, oko 12.04, Beograd) do predaje je ostalo oko 23 h 56 min. Verzija zahteva je `b926879`, commit koda `23822cb`. Kanonski workflow i bootstrap su na verziji 0.4.0.

**Predloženi cilj.** Dogovoriti šta će student videti, uraditi i naučiti na štandu, pa taj izbor pretvoriti u graf po kome Luka, Jana i kaludev mogu odmah da rade.

**Kriterijum uspeha za 00.** Luka može da odobri graf iz kog svaki član vidi šta prvo radi, od koje odluke ili tuđeg rezultata zavisi i čime završenu isporuku proverava. Prvi zadatak izrade vodi od prilaska do završetka igre i predaje mesta sledećem igraču. Zadatak za demo od početka ima odgovornog člana, pristup stvarnom Air tragu i folder `prezentacija/` u stanju.

**Ograničenja i ulazi.** U prenetoj postavci (A) walkthrough stvarnog rada u Air-u uslovljava bodovanje celog projekta. Tehničko izvođenje i igrivost zajedno nose 50%. Igra prirodno uključuje bar jedan JetBrains proizvod. Prema timu (`user assertion`), demonstracija ide uživo sa Lukinog laptopa, rešenje se vidi u prvih 90 s, a tri minuta su radna pretpostavka. Rok je 6. decembar u 12.00. Tri predloga iz postavke ne ograničavaju izbor. Van opsega ove kapije su izbor pobedničke ideje, podela implementacije i ocenjivanje predloga članova.

**Odluke koje vidim.** Koja radnja igrača istovremeno daje gledaocu razlog da priđe i pokazuje konkretnu mogućnost JetBrains proizvoda? Koliko ljudi dobija potez dok prethodna grupa još igra? Šta operater posle prekida mora da zatekne da bi nastavio rad? Koju tvrdnju o zabavi ili pouzdanosti možemo da pokažemo pred žirijem? Ciljani protok i prihvatljiv gubitak nedovršene runde su `unknown`. Ako je svaki igrač sam pet minuta, jedno mesto prima najviše 12 novih igrača na sat, čak i uz trenutnu smenu. Broj 500 označava veličinu događaja, ne obećani broj igrača.

**Najvažnija pretpostavka.** Prolaznik može da vidi potez i njegovu posledicu, razume zašto bi probao i posle poteza svojim rečima kaže šta je alat uradio.

**Najverovatniji način na koji ovo pukne.** Autor tokom probe najavljuje potez i objašnjava rezultat. Kad zaćuti, posmatrač sa druge strane prostorije vidi promenu na ekranu, ali ne zna šta je izazvalo promenu ni kad može da se uključi.

**Jedan test ili provera koji bi to razlikovao.** Pre paralelne izrade, pokažite grubu verziju troje studenata koji je prvi put vide. Sa oko deset metara pustite ih da pet sekundi gledaju tuđ potez bez najave. Pitajte šta bi sledeće uradili, ponudite im red pa posle igre pitajte šta im je alat omogućio. Zabeležite doslovne odgovore, vreme do prvog samostalnog poteza i da li je neko sam tražio još jedan krug. Predlog za povratak na izbor ideje: ako bar dvoje od troje ne ume da opiše potez ili korist alata. Uzorak služi da rano otkrijemo promašaj; želja za drugom rundom na stvarnom štandu traži novu proveru.

**Sigurnost:** med.

**Deep — okidači i razlog.** Nekoliko razumnih pravaca različito opterećuje igrača, opremu i operatera, pa posle odobrenja okvira imaju smisla nezavisne preporuke. Prolaznici i žiri daju kasni signal, bez zadate metrike za igrivost. Zato su potrebni rana proba i checkpoint pri prvom stvarnom korišćenju. Izvodljivost samog grafa može da proveri član tima tako što iz svoje kartice pokuša da započne prvi korak.

### Pravci i šta presuđuje

- U duelu pred zajedničkim ekranom publika prati dva različita poteza nad istim problemom; prednost ima ako posmatrač sa udaljenosti razume ko je stekao prednost i kako mu je alat pomogao.
- U zajedničkoj igri publika bira sledeći potez, pa odmah vidi posledicu; presuđuje koliko novih ljudi može da se uključi usred partije i koliko vremena gube na povezivanje.
- U štafeti na jednom uređaju rezultat jednog igrača postaje izazov sledećem; presuđuje da li smena i poziv sledećem rade bez objašnjenja operatera.

### Pitanja za organizatora ili mentore

- Da li pet minuta važi za učešće svakog igrača ili za iskustvo na štandu koje prima i kraće poteze? Prvi odgovor favorizuje istovremenu igru više ljudi, drugi dopušta brzu pojedinačnu smenu.
- Možemo li za demonstraciju računati na veliki ekran i vezu između privatnih telefona i laptopa? Ako veza ostaje neizvesna, predlažem da odlučujući potez može da se odigra na laptopu.
- Da li walkthrough mora uživo da otvori izvornu Air sesiju ili prihvatate pregled sačuvanog diffa i provere u IDE-u? Dok ne odgovore, predlažem da na prezentacionom laptopu bude dostupna stvarna sesija sa zahtevom, pregledom izmene i proverom.

### Teme za deep research

- **Neblokirajuća.** Koje su promene u pravilima ili prikazu autori javnih igara povezali sa više stvarnih prelazaka iz publike u igru i kako su to merili?
- **Neblokirajuća.** U kojim zabeleženim uslovima telefonski kontroleri na događajima uspore smenu dovoljno da zajednički uređaj postigne veći protok?

### Pitanja za Luku

- Koje uređaje i koga van tima možemo da imamo na prvoj probi? Predlažem da odlučujemo na osnovu onoga što možemo probati danas.
- Ko vodi demo, a ko će prvi odgledati tri minuta kao član žirija? Predlažem da to budu dve osobe i da prezenter već pri prvom stvarnom zadatku sačuva trag rada u Air-u.

Za karticu ostaju logistička pitanja o trajanju i jeziku prezentacije, kanalu predaje i potvrdi prijema. Mogu se rešavati dok tim radi.

SEALED_READY 00

## Preporuka — 00

Na početku kapije, 5. decembra u 14.20, do predaje je ostalo oko 21 h 40 min. Verzija zahteva ove kapije je `226385e`, odobrenje okvira je u `0e12d8a`, commit koda je `23822cb`.

**Prvi izbor je arkada „Don't Ship That!”** To je varijanta Lukine ideje da dobri predmeti prolaze, a loše zaustavljamo, i Janinog predloga Patchfall. Zadržao bih Janin pritisak vremena, Lukin jedan potez i problem sa samog štanda: Kodee pakuje nagrade, a upravo šalje pogrešnu. Na ekranu piše **“Wrong prize? Hit SPACE!”** Na etiketi je jedan plišanac, u otvorenoj kutiji su tri. Kutija ide ka izlazu. Jedan pritisak zaustavlja traku pred publikom.

**Šta se igra i zašto bi neko tražio još jednu rundu.** Prva ispravna kutija prođe sama. Sledeća nesumnjivo pogrešna daje igraču priliku da otkrije kočnicu. Potom se smenjuju skoro jednake pošiljke: ispravne vrede kad prođu, pogrešne kad ih zaustaviš; kočenje svake kutije prekida niz. Drugi student može odmah da se uključi tako što čita narudžbinu naglas dok prvi prati sadržaj i koči. Na kraju se zamene i pokušaju da obore rezultat na istom rasporedu pošiljki. Prvo lice za stolom može da vidi oba podatka i igra samo. Ciljao bih na 45–60 s po pokušaju. To ostavlja prostor za revanš u odobrenih 90–120 s.

**Šta student nosi sa štanda.** Posle propuštene kutije igrač dobije priliku da istu grešku uhvati na ponovljenom prolazu. Upari oznake „packed” i „ordered” pravilom „≠”, a traka stane tačno na pošiljci koja ga ispunjava. To je trenutak da pokažemo ime *conditional breakpoint*. U demou otvorimo isti niz sa, recimo, dva ispravna paketa pre pogrešnog, u malom lokalnom primeru u IntelliJ IDEA. Žiri može da promeni količinu u jednom paketu i predvidi gde će izvršavanje sledeći put stati. Time se vidi šta je simulacija u igri, a šta radi stvarni IDE. Ponašanje uslovne tačke prekida je dokumentovano (A). Primer na Lukinom laptopu tek treba izvršiti. [IntelliJ IDEA Help, Breakpoints](https://www.jetbrains.com/help/idea/using-breakpoints.html#breakpoint-condition)

### Alternative koje bih zadržao za odluku

| Redosled | Šta se vidi za stolom | Prednost i cena |
|---|---|---|
| 1. Don't Ship That! | Kutija ide ka izlazu, gledalac primeti grešku, igrač je zaustavi. | Potez i IDE funkcija rešavaju isti problem. Rizik je da razlikovanje ikona na laptopu zahteva više vremena nego sama igra. Izvorne tri kolone Patchfalla imaju više prostora za veštinu, ali primer poput `save()` nema jednoznačan tip povratne vrednosti bez deklaracije. |
| 2. Junie/Kodee Says | Dvoje čas podignu ruke, čas ostanu mirni. Pogrešan pokret vidi i neko okrenut od ekrana. | Najjači fizički poziv prolaznicima. Slabost kaludevove verzije je što registruje dodir: možeš da pobediš sedeći sa palcem na telefonu. Kameri tek treba dokaz na mestu igre. Ovaj pravac dobija prednost ako je fizička reakcija pouzdan deo ishoda, a iz odigranog poteza učesnici umeju da navedu stvarnu mogućnost alata. |
| 3. Shortcut Hero | Izazivač na tastaturi hvata prečice u ritmu i pokušava da sustigne prethodni rezultat. | Najdirektnije vežba rad u IDE-u. Na jednom laptopu nova osoba mora istovremeno da pročita akciju, pronađe tastere i uhvati ritam. Pomera se na prvo mesto ako tim dobije čitljiv ekran, proveri kombinacije na tastaturi za demo i početnik samostalno odsvira prvi niz. |

„Spot the AI Suggestion” bih izostavio kao zaseban koncept. Poreklo isečka se teško dokazuje iz teksta, a čitanje dva isečka usporava prvi potez. Dvosmislen predlog bi mogao da potroši celu posetu žirija na raspravu o odgovoru. Rust je izbor implementacije za kasnije; trenutno ne razlikuje ova tri iskustva.

### Na čemu počiva izbor

- **A i H.** Tehničko izvođenje i igrivost zajedno nose 50%. Air walkthrough je uslov za bodovanje. Poseta za stolom prethodi finalu (odgovor organizatora koji je Luka preneo). Luka je odobrio ravnopravan tretman igara bez telefona, engleski UI i probu sa ljudima van tima kao poželjnu. Jedan laptop pokriva osnovnu rundu i kad je WAN ugašen; to je zahtev za izradu.
- **Nivo 3.** DR-1 daje razlog za jednu lako prepoznatljivu radnju sa javno vidljivim ishodom. Nema direktno poređenje privlačnosti ovih igara. DR-2 preporučuje poseban ruter za telefonski format, a tim ga nema na spisku opreme. Zato telefon i glasanje publike ne stavljam između žirija i prvog poteza.
- **Nivo 3.** DR-3 predlaže da gledalac vidi stanje pre i posle konkretne IDE akcije; za ovu igru bitna je pošiljka koja zaista zaustavi izvršavanje. DR-4 izdvaja čitljivost, prethodno znanje i ulazak publike u kratku rundu kao slabosti Shortcut Hero-a. Njegova računica za četiri sata rada i pretpostavka da su telefoni prioritet ne određuju rezultat našeg izbora. Ocene iz predloga članova su autorske procene.
- **Nivo 5, sigurnost srednja.** Moj sud je da će neko za stolom radije zaustaviti očigledno pogrešan paket nego prvo čitati tvrdnju ili kombinaciju tastera. Privlačnost sa deset metara, smeh i revanš su neizmereni. Poze mogu više privući ljude sa druge strane sale; to je najjači razlog protiv mog prvog izbora.

**Najtanji dokaz po izboru tima.** Jedna partija na stvarnom laptopu treba da poveže prilazak, prvi samostalni potez, rezultat i predaju mesta. Ako je dostupna osoba van tima, zabeležiti šta vidi posle pet sekundi, šta prvo pritisne i da li želi revanš; u suprotnom otvoreno navesti ko je probu odigrao. Ako posmatrač vidi samo kutije u pokretu i posle prve greške, ili je nastavak sa uslovom zanimljiv samo onome ko ga objašnjava, povukao bih prednost koju dajem ovoj varijanti. To se proverava na prvoj verziji koja radi.

**Dokaz za žiri.** Za tehnički deo bih ugasio mrežu i proces između dve pošiljke, ponovo pokrenuo istim dugmetom i pokazao poslednji zaključeni potez i rezultat bez dvostrukog boda. Predlog granice gubitka je samo pošiljka u letu; odluka pripada timu. Za operatera, neko ko igru nije pravio pokreće događaj, menja težinu, čita broj završenih partija i pokreće novu rundu. U oba kruga treba pri ruci imati stvaran Air trag sa zahtevom, pregledanom izmenom i proverom, uključujući jednu sesiju dostupnu na Lukinom laptopu. U finalu bi isti promašeni paket povezao igru, IDE i priču o tome šta je tim proverio.

RECOMMEND_READY 00

## Preporuka 2 — 00

Na početku kapije (5. decembar u 18.23) ostalo je oko 17 h 37 min do predaje. Verzija zahteva ove kapije je `78f0c57`, odgovori organizatora koje je Luka preneo su u `9b36faf`, commit koda je `23822cb`.

**Preporučujem B1, Don't Ship That! (89/100).** Student skenira QR i odmah dobija svoju traku. Na kutiji je ikona jednog plišanca, a na otpremnici tri. Prvi dodir koči pogrešnu pošiljku. Potom igrač zada uslov „zaustavi kad se količine razlikuju“ i vidi kada će kočnica sama reagovati. iPad uz stalno dostupan QR kratko prikaže konkretan promašaj ili spasavanje iz upravo završene partije. Zaposleni tada ima prirodno pitanje: „Na čemu bi ti ovako zaustavio svoj program?“ Svako može odmah da započne svoju partiju, pa priča na štandu može da traje dok drugi igraju.

**Ako tim bira po ambiciji, moj izbor je N-GPT-1 (88/100).** Razlika od jednog boda zavisi od procene koliko će ljudi samostalno razumeti prvi pokret. U prvom krugu preporučio sam tastaturu i laptop. Novi odgovor organizatora daje prednost odvojenim partijama na telefonima i zajedničkom trenutku na iPad-u. Ni prvi dodir ni naredna partija ne zavise od slobodnog mesta za stolom.

### Nove ideje i prvih deset sekundi

**N-GPT-1 · Bring Back the Bridge.** Dok kolona Kodeeja juri ka rupi, palcem listaš istoriju izabranog dela mosta i vraćaš verziju koja ih spasava. **0–10 s:** Na iPad-u kolona pada, zatim kratko vidimo kako ju je prethodni igrač spasao; pri prvom otvaranju to je označen primer. Posle QR-a na telefonu su slomljen raspon i tri njegove sličice. Prvi dodir zdrave verzije odmah zakrpi rupu pred prvom figuricom. Sledeći most ima kasnije izgrađenu rampu koju vredi sačuvati. U toj sceni igrač otkrije zašto je korisno vratiti samo deo promene.

**N-GPT-2 · Keep Both!** Dve paralelne izmene popravljaju različite delove iste staze, a igrač dodirom spaja njihove korisne delove da bi Kodee prošao. **0–10 s:** iPad prikazuje dva neuspešna prolaza jedan pored drugog i QR. Na telefonu leva verzija ima most, desna izlaznu rampu. Prvi dodir nedostajuće rampe umeće je uz već sačuvan most i odmah pušta Kodeeja niz stazu. Ostali počinju istog časa na svojim telefonima. Primeri i automatska provera prolaza su unapred pripremljeni.

### Tabela bodova

Ocene su moja procena (nivo 5). Težine M1–M8 su redom 20, 15, 15, 15, 10, 10, 10 i 5. Zbir je ponderisana ocena na 100. Ocena petice za kapacitet ili operatera znači da je format pogodan za tu proveru; test opterećenja i rad na uređajima tek predstoje.

| ID | Ideja | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | Zbir | Obrazloženje |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A1 | Bug Dash | 3 | 5 | 4 | 4 | 3 | 4 | 4 | 5 | 78 | Trka daje razlog za revanš i raspravu o grešci. Čitanje prvog isečka odlaže start. |
| A2 | Kodee Says / IDE Myth Beat | 4 | 5 | 3 | 3 | 2 | 3 | 4 | 5 | 72 | Ritam privlači pažnju. Posle ispadanja sledi odmah novi lični pokušaj. Tvrdnja pokazuje manje od stvarne akcije. |
| A3 | Dva isečka, jedan izbor | 2 | 5 | 3 | 5 | 3 | 3 | 4 | 4 | 71 | Objašnjenje razlike otvara razgovor. Dva isečka na uskom telefonu traže čitanje pre prvog izbora. |
| A4 | Nađi liniju | 3 | 5 | 4 | 5 | 4 | 3 | 4 | 5 | 81 | Dodir otkriva zašto je vrednost pogrešna. Veličina fonta ograničava dužinu primera. |
| A5 | Pogodi reč iz Kotlina | 2 | 5 | 3 | 3 | 2 | 3 | 4 | 5 | 64 | Lako prima nove igrače. Poznavanje rečnika i tastatura na ekranu stvaraju prepreku početniku. |
| B1 | Don't Ship That! | 4 | 5 | 4 | 5 | 5 | 4 | 4 | 5 | 89 | Kočenje se odmah razume. Uslovni prekid daje povod za razgovor. Razlikovanje izmena bez sitnog koda ostaje rizično. |
| B2 | Padajući objekti | 4 | 5 | 4 | 2 | 2 | 3 | 5 | 5 | 74 | Jedan dodir pokreće igru. Ako je dovoljno uočiti boju, razgovor o alatima kratko traje. |
| B3 | Patchfall / Typefall | 4 | 5 | 4 | 4 | 4 | 4 | 4 | 5 | 84 | Slaganje i brzina podstiču revanš. Tri zone na telefonu rade dok kartice ostaju čitljive. |
| B4 | Refactor Raid / Refactor Crew | 4 | 4 | 4 | 5 | 5 | 5 | 3 | 4 | 85 | Zajednički udar vraća pogled na iPad. Akcija menja kod. Balans talasa za jednog i trideset traži probu. |
| B5 | Kodee Runner | 4 | 5 | 4 | 2 | 1 | 3 | 5 | 5 | 72 | Brz ulazak i jasan lični rekord. Samo prisustvo maskote daje zaposlenom malo povoda za priču o alatu. |
| B6 | KodeeClicker | 5 | 5 | 2 | 2 | 2 | 3 | 5 | 5 | 72 | Gotovo trenutni prvi potez. Početna radoznalost može splasnuti čim pojačanje postane samo veći broj. |
| C1 | Loptice sa moćima | 4 | 5 | 4 | 3 | 4 | 5 | 3 | 4 | 80 | Loptice i tempiranje moći su vidljivi. Treba pokazati čija odluka menja ishod u gužvi. |
| C2 | Choose your fighter | 4 | 4 | 3 | 2 | 2 | 4 | 3 | 4 | 65 | Borba privlači pogled. Rangiranje agenata nema dokaz u simulaciji. Solo protivnik i ravnoteža traže dodatni rad. |
| C3 | Borba u realnom vremenu | 3 | 4 | 4 | 3 | 2 | 5 | 2 | 3 | 66 | Taktički revanš ima dubinu. Kasni ulazak, zamena odsutnog rivala i različito mrežno kašnjenje ugrožavaju pravičnost. |
| C4 | Business Card Battle | 3 | 4 | 4 | 3 | 2 | 4 | 3 | 4 | 67 | Karta se lako pokazuje drugome. Početni kviz odlaže borbu. Snimljeni protivnik omogućava trenutni duel. |
| D1 | Dan u JetBrains-u | 2 | 5 | 3 | 4 | 2 | 3 | 3 | 4 | 64 | Izbori otvaraju razgovor o radu. Duži tekst i provera autentičnosti svake situacije otežavaju demonstraciju. |
| D2 | Planete | 3 | 5 | 4 | 3 | 3 | 3 | 4 | 4 | 72 | Mapa poziva na istraživanje. Pronalazak naziva proizvoda daje slabiju priču od sopstvenog poteza u alatu. |
| D3 | Klađenje i berza 2031 | 3 | 5 | 3 | 3 | 1 | 3 | 4 | 4 | 65 | Prognoza podstiče raspravu. Kratak automatski obračun je potreban i kad igra samo jedna osoba. |
| D4 | QR lov „Lost Kodees” | 2 | 5 | 3 | 2 | 2 | 3 | 3 | 4 | 58 | Lov prima mnoštvo igrača. Dodatno skeniranje stvara trenje i odvodi igrače od razgovora na štandu. |
| N-GPT-1 | Bring Back the Bridge | 4 | 5 | 4 | 5 | 5 | 5 | 3 | 4 | 88 | Jednim potezom spasavaš kolonu. Lični snimak na iPad-u okuplja ljude. Čitljivost vremenske trake i ponavljanje simulacije nose rizik. |
| N-GPT-2 | Keep Both! | 3 | 5 | 3 | 5 | 5 | 4 | 3 | 4 | 79 | Spajanje izmena stvara konkretno pitanje. Dve razlike i zajednički cilj moraju biti razumljivi na malom ekranu. |

**Uslovi za bodovane varijante.** A1 ima individualnu trku na vreme. A2 odmah ponovo prima igrača posle greške. Za B4/C1 novi igrač ulazi u talas koji već traje, a talas može da završi i jedna osoba. C2/C3 odmah daju automatskog protivnika, C4 može da koristi sačuvanu kartu protivnika. Za C2 žiri bi video ishod igre prema zadatim pravilima; iz njega se ne može izvesti kvalitet stvarnog modela. Za D3 koriste se isključivo poeni igre i automatski poznat ishod runde. D4 na listi podrazumeva dozvolu za raspored QR nalepnica i koristi isto skeniranje telefonom kao ulazak; bez te dozvole izvedivost dodatno pada.

### Pet najboljih i najjeftinija provera koja menja redosled

| Mesto | Najveći rizik | Provera koja bi oborila ideju | Slojevi koje bih dodao |
|---|---|---|---|
| 1 · B1 | Traka je zabavna, ali uslovni prekid deluje kao objašnjenje zalepljeno na kraj. | Na dve ispravne i jednoj pogrešnoj pošiljci igrač postavi pravilo pa predvidi sledeće zaustavljanje. Ako razume samo ručnu kočnicu, padaju M4 i M5. | X1, rezultat posle pokušaja uz mogućnost da na iPad-u pokaže baš svoj promašaj. |
| 2 · N-GPT-1 | Igrač misli da vraća vreme celom svetu i ne primećuje zašto treba čuvati druge izmene. | Napraviti jednu scenu sa rupom i naknadno dodatom rampom. Ako samostalno ne spase prvu figuru ili ne ume da pokaže šta je ostalo sačuvano, birao bih B1. | X1, uz kratko poređenje dva prolaza na istoj stazi. |
| 3 · B4 | Pojedinac u grupi dobije utisak da bi boss pao i bez njegovog poteza. | Odigrati isti talas sa jednim i tri telefona, a treći priključiti usred igre. Ako novajlija ne može da pokaže koju je promenu izazvao, snižavam M2 i M4. | X7, Air okuplja agentski tim, a igračeva odluka o popravci daje zajednički udar. |
| 4 · B3 | Boja već otkriva odgovor ili opis pločice traži čitanje dok pada. | Na običnom telefonu odigrati šest pločica, među njima dve iste boje sa različitim ispravnim odredištima. Ako pravilo ne može da se nauči iz prve greške, snižavam M1 i M4. | X1, lični rekord uz isti raspored pločica za revanš. |
| 5 · A4 | Kratak program otvara dobar razgovor samo osobi koja već razume primer. | Prikazati tri vrednosti kroz četiri linije i dati igraču da dodirne gde je nastala greška. Ako mora da uveća ekran ili da sluša autora pre poteza, C1 ide ispred A4. | X1, najbrže ispravno nalaženje u istom izazovu. |

Za bilo kog finalistu merio bih dve odvojene stvari na prvoj igrivoj verziji: vreme od skeniranja do prvog poteza (cilj ispod 15 s) i šta igrač sam kaže osobi sa štanda posle runde. Broj skeniranja ili pogled na tabelu ne dokazuju razgovor. Po Lukinoj odluci osoba van tima je poželjna kad je dostupna.

### Najveći overkill koji igrač može da razume

U **Bring Back the Bridge** jedan palac spasava kolonu odmah. Ambicija je na strani sistema. Svi igraju isti raspored kvarova nezavisno. iPad iz redosleda dodira rekonstruiše njihove prolaze i pušta desetine Kodeeja preko istog mosta, svakog po popravkama vlasnika. Na zahtev igrača izdvoji presudni trenutak: njen most drži, prethodni rekorder na istom mestu pada. Niko ne čeka učitavanje protivnika ili sledeću rundu. Na pauzi između dve kolone zaposleni može da pokaže šta je igrač obnovio i pita šta bi njemu značilo da vrati samo jednu izmenu.

**Prvi rez ako vreme ponestane** je istovremena animacija desetina prolaza. Ostaju lični prolaz i jedan snimljeni rival. Sledeći rez je automatski izbor dramatičnog trenutka. Najmanja verzija i dalje ima most, obnovu jednog dela, vidljivu posledicu i rezultat. Najjeftinija tehnička provera ambiciozne verzije je dvaput pustiti isti zabeleženi niz dodira i uporediti koji je Kodee stigao do cilja, pa reprodukciju prekinuti i ponoviti na drugom uređaju.

### Sporno, dokazi i granica preporuke

- **Sito.** Vratio bih *Live Merge Conflict* u promenjenom obliku N-GPT-2. Učesnici mogu istovremeno rešavati pripremljene parove izmena dodirom; prolazak kroz stazu daje rezultat bez voditelja.
- **Težine.** Za zvaničnu tabelu zadržao sam zadate težine. Za drugi pogled na izbor prebacio bih 5 sa M6 na M4: cilj koji je naručilac posebno pomenuo je razgovor. Pri tom pomeranju B1 dobija 90, N-GPT-1 ostaje na 88, A4 dobija 83, a C1 pada na 78. Poredak prvih pet ostaje isti.
- **A i H.** Oprema, telefoni, ulazak bez reda i cilj štanda potiču iz razgovora sa organizatorima koji je preneo Luka. Tim bira ideju; ograničenja trajanja proba i dostupnost uređaja uzimam sa kartice. Prikaz na iPad-u i prvi potez u telefonu moraju stati u demo uživo od 5–10 minuta. Air trag stvarnog rada treba da bude spreman i za pitanja žirija.
- **A za funkciju proizvoda.** IntelliJ IDEA može da vrati odabrani deo prethodne verzije fajla kroz Local History. To opravdava analogiju sa delom mosta. Zajednička reprodukcija partija je funkcija koju bi tim izradio. [IntelliJ IDEA Help, Local History](https://www.jetbrains.com/help/idea/local-history.html)
- **Nivo 3.** DR-1 i DR-6 favorizuju vidljivu reakciju drugih ljudi i jedan potez čija se posledica vidi. DR-6 posebno odvaja privlačenje pažnje od skeniranja QR koda. DR-7 daje razlog za isti izazov i revanš bez čekanja na protivnika. DR-3 pomaže kod izbora IDE radnji sa vidljivim ishodom; DR-4 i dalje upozorava na prethodno znanje. Nijedan izveštaj nije izmerio ovih 21 igru na našem štandu.
- **Mreža i pretpostavke.** DR-2 razmatra lokalni server sa dodatnom opremom. Za novi okvir relevantniji je DR-8 (nivo 3). Radna pretpostavka je javna HTTPS adresa, QR na iPad-u i samostalna partija na telefonu. Offline dokaz bi bio prekid interneta posle učitavanja, završetak partije i tačno jedan upisan rezultat po povratku veze, čak i pri ponovljenom slanju. Prvi ulazak sa potpuno novog telefona bez interneta i kapacitet od 30 istovremenih igrača zahtevaju zasebnu proveru. Dostupnost pravog iPad-a i iPhone-a je i dalje otvorena.
- **Sigurnost je srednja za uži izbor, niska za precizan redosled.** B1 ima prednost dok je grešku moguće prepoznati na telefonu bez objašnjenja. Ako N-GPT-1 prođe probu sa mostom, a posmatrač spontano priđe da pita kako je vraćen samo jedan deo, njemu bih dao prvo mesto. Ako se ljudi sa telefonima okreću jedni ka drugima samo u zajedničkom talasu i mogu da objasne svoj pojedinačni doprinos, izabrao bih B4.

RECOMMEND_READY 00

## Review 00 — krug 1

**Opseg:** završni, graf verzija 2. **Fokus:** izvršivost za sva tri člana, zavisnosti i vlasništvo, provere i rokovi, šest merila žirija i pet Air sesija. Na početku kapije (5. decembar u 23.46) do predaje je ostalo oko 12 h 13 min. Verzija zahteva je `64f0356`, kartice grafa su iz `33b3ba8`, commit koda je `23822cb`.

**Ishod:** preporučujem ispravku pre odobrenja grafa. Prošao sam pisane korake Luke, Jane i kaludeva od prvih kapija do predaje. Prvo pitanje na putu zavisnosti bilo je kaludevovo: „Ako 01 odabere stack tek u 02:00, kada mogu da završim drugu fazu 03, koju graf takođe očekuje do 02:00?“ Ovo je provera uputstava. Nijedan child task još nije dobio odobrenje za početak.

| Nalaz | Težina | Dokaz ili reprodukcija | Predložena akcija |
|---|---|---|---|
| R1. Rokovi za 03 i 07 prethode ili se poklapaju sa dozvoljenim rokom njihovog ulaza. | high | `03-server/task.md:71–72` odvaja nezavisni HTTPS od okruženja koje traži izbor stacka iz 01. Po tabeli obe isporuke dospevaju u 02:00. Jana u `07-ipad-i-operater/task.md:69–72` prelazi sa primera na pravi server. Za zatvaranje do 08:00 treba da prikaže stvarni upis za ≤3 s i izvede promenu paketa i reset, dok 06 može da isporuči te putanje do 08:30. | U graf upisati dve međuisporuke: odluku o okruženju iz 01 za 03, pa verziju API-ja iz 06 za 07. Navesti ko javlja da je ulaz spreman i do kada, ili pomeriti završnu integracionu proveru i označiti šta je do tada prošlo samo sa primerima. |
| R2. Kartice 04 i 08 daju dvema izradama pravo na isti folder. | high | `04-najtanji-put/task.md:25` uključuje `content/`. Na `08-sadrzaj/task.md:25–26` Jana dobija isti folder i kao zavisnosti samo 01 i 02. To dopušta pisanje dok 04 još radi. `00-init/task.md:980` nalaže da izrada čeka zatvaranje 04. Član koji prati samo svoju karticu dobija drugi redosled. | Ili dodeliti `content/` isključivo 08 i dati 04 primer za proveru na drugoj putanji, ili u karticu 08 i indeks izričito upisati da pisanje počinje posle 04. U oba slučaja uskladiti `Sledeća kapija`, `Next step` i tabelu za 08; navesti kada 05 dobija provereni Kotlin paket. |
| R3. Provere sa ljudima ponovo su postale obavezne i mogu zaustaviti kritični put. | high | `00-init/task.md:372,411,418` beleži da je prethodna proba na hodniku povučena, a spoljne probe igrive verzije su poželjne. Ipak `02-dizajn/task.md:66` traži tri osobe pre izrade, `04-najtanji-put/task.md:57` dvoje iz drugih timova, a `05-igra/task.md:61` traži C2. Ako su u 04:00 dostupna samo tri člana, funkcionalan 04 ne može da ispuni kriterijum i blokira 05–07. | Ostaviti spoljne probe kad su ljudi dostupni. Za isti termin navesti timsku probu i zapis ko je igrao, šta je opaženo i šta tek treba potvrditi sa novim igračem. Tako slaba igrivost ostaje razlog za popravku, a broj dostupnih prolaznika ne određuje zatvaranje taska. |
| R4. C2 može da naredi pojednostavljenje kapija i kad ih svi čitaju tačno. | medium | Prvi susret ima pomoć iznad tačne kapije (`00-init/task.md:892`). C2 traži rast udela tačnih od prvog do trećeg susreta i propisuje promenu prikaza kad rasta nema (`00-init/task.md:1105–1110`). Sa rezultatom 100%, 100%, 100% svi zadovoljavaju cilj trećeg susreta, a doslovni uslov ipak traži izmenu. | Za odluku koristiti tačnost na susretu bez pomoći i unapred navesti uslov prolaza. Prvi susret sa pomoći prikazati odvojeno. |
| R5. Predviđeno sečenje ostavlja obavezne kriterijume koje tim tada više ne može da ispuni. | high | C3 u 09:00 isključuje nepouzdano oživljavanje i izostavlja tu tvrdnju. `09-demo/task.md:55,58` i dalje zahteva oživljavanje uživo i u rezervnom snimku. Ako se iseče drugi paket po `00-init/task.md:1002–1004`, njegovo postojanje ostaje kriterijum 08.6, a promena paketa je obavezna na probama 07 i 09. C3 takođe pripisuje pravilu 5 bezuslovnu zabranu izrade posle 09:00; pravilo 5 Luki ostavlja odluku. | Uz red sečenja upisati koje kriterijume 05–09 zamenjuje koja Lukina odluka. Primer za 09: telefonom odigrati Kotlin rundu, pokazati upisan rezultat i restart; operater izvede podržanu promenu ili reset. Uskladiti i rezervni snimak. Odluku o kasnoj izradi voditi prema pravilu 5. |
| R6. Ciljevi štanda imaju opis, ali završna proba zaobilazi deo koji se meri. | medium | `00-init/task.md:496–497` traži <15 s od skeniranja do prvog poteza i pitanje ili temu koju igrač ima posle igre. C1 meri tek od otvaranja stranice, 05.1 od učitavanja, 05.5 proverava da igra ispiše pitanje, a C3 broji upise i regrute. Sve četiri provere prolaze i ako QR otvara igru presporo ili igrač ne ume da kaže o čemu bi razgovarao. I vreme runde i dugme za ponavljanje mogu proći bez ijednog dobrovoljnog revanša. | U istu probu za stolom dodati štopericu od skeniranja, kratku belešku o dobrovoljnom revanšu i doslovnu temu koju igrač posle runde pomene. Odrediti ko beleži na 09. Razlikovati probu tima od opažanja posetioca. |
| R7. Nema imenovane primopredaje objedinjene verzije na javni QR. | high | Task 03 proverava slanje i vraćanje verzije, a 04 objavljuje golog skakača. Taskovi 05–08 zatim menjaju četiri različita dela. `09-demo/task.md:25–26,71–75` zadužuje Luku za demo, uz zavisnosti 05–07; niko izričito ne preuzima objavu njihove objedinjene verzije sa sadržajem iz 08. Moguće je spojiti sve grane u `main`, a da QR u sali i dalje otvara 04. | Imenovati vlasnika objave, npr. kaludev komandom iz 03, i vezati 09 za konkretan commit igre sa proverenim Kotlin paketom iz 08. Na javnom QR-u te verzije odigrati rundu telefonom i videti rezultat na ekranu za iPad pre generalne probe. |
| R8. Jedan kriterijum 06 unapred zatvara odluku poverenu tasku 01. | medium | `01-arhitektura/task.md:53,59` ostavlja izbor između ponavljanja runde i provere mogućeg rezultata. `06-server-i-sala/task.md:53` zahteva odbijanje i izmenjenih poteza kao takvih. Dva različita dozvoljena niza mogu dati istu visinu. Čak i ponavljanje oba niza tada potvrđuje istu visinu; samo po tome se ne zna koji je odigran na telefonu. | Neka 01 definiše svojstvo koje proverava i šta svesno prihvata. U 06 zadati primer koji tom svojstvu protivreči i primer koji mu odgovara, sa očekivanim ishodima za izabranu strategiju. |

**Pokrivenost.** Technical Execution ima vlasnike i izvršne provere za opterećenje, prekid mreže i restart u 04/06. Gameplay & Replayability je u 05, Booth Fit & JetBrains Integration u 05/08, uz nedostajući dokaz iz R6. Operator Experience je u 07, a Presentation & Live Demo u 09 uz zavisnosti iz R1, R5 i R7. Za Use of JetBrains Air postoji šest imenovanih kandidata u grafu, a 09 bira tačno pet pojedinačnih logova i proverava prijem. Sesija 03 je izuzeta. Fajl sa pet izabranih sesija nastaje u 09. Svih devet kartica ima `Sealed: da`, `Graf`, `Radi`, `Vodi` i isti tekst pravila dana kao 00 i zapis odluke.

**Za Deferred.** C0 u 02:00 koristi redove u `TASKS.md`, iako konfiguracija projekta kaže da indeks može kasniti za karticom. To ne menja podelu rada; pri prvom različitom statusu proveriti kartice 01–03 pre odluke o tempu. Za članove ostaju evidentirana pitanja 29 i 30, kao i dostupnost pozajmljenog iPhone-a za 09. Prolaz kroz dokumente ne potvrđuje opremu ili pristup sa njihovih laptopova.

**Pitanja za Luku:** nema novih za ovaj pregled.

REVIEW_READY 00 krug 1
