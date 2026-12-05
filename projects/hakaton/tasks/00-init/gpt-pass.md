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
