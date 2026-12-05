## Sealed pass — 01

Na početku kapije, 6. decembra u 00:01, do roka u 12:00 ostalo je približno 11 sati i 58 minuta. Verzija zahteva je `e9fb34d`, a commit koda `23822cb`.

**Odluke koje vidim**

- Šta znači da je runda završena na telefonu, a šta da je server prihvatio rezultat? Ugovor treba da kaže šta igrač vidi dok čeka potvrdu, posle ponovnog slanja i nakon odbijanja. Za potvrđenu rundu, zamrznutu rundu, kod za upis i podešavanje operatera treba posebno odrediti šta preživljava restart.
- Koliko dokazujemo o rezultatu i oživljavanju? Ponavljanje simulacije iz semena i poteza može da potvrdi ishod za određenu verziju pravila. Pravo da se isti igrač oživi i pitanje ko mu je pomogao zahtevaju zaseban kriterijum. Taj izbor utiče na zapis runde, deljeni kod i tvrdnju u demou.
- Odakle počinje obećanje o igri bez mreže i kada je za igru potrebna veza? Iz toga slede kriterijumi za izbor između povremenih zahteva i stalne veze, kao i zahtevi za lokalno čuvanje. Telefon koji je već otvorio igru i telefon koji prvi put otvara adresu imaju različite početne uslove.
- Koje granice između klijenta, servera, simulacije i paketa sadržaja moramo da utvrdimo pre taskova 04 i 08? Dve nezavisne implementacije moraju jednako da protumače verziju pravila i paketa, redosled poteza, ponovljeni zahtev i odgovor na grešku. Stack, trajno čuvanje, vlasništvo foldera i komanda za pokretanje ocenjuju se i po tome može li tim da izvede ugovor i ponovi proveru do roka.

**Najvažnija pretpostavka:** Telefon može isti završetak runde da pošalje ponovo, a server i posle restarta može da utvrdi da li je već prihvaćen. Bez toga se poštenom igraču na lošem Wi-Fi-ju može izgubiti ili udvostručiti rezultat.

**Najverovatniji način na koji ovo pukne:** Server upiše rezultat, odgovor ne stigne do telefona, a server se zatim restartuje. Telefon ponovi slanje. Na ekranu ostane „čeka potvrdu“, iako je rezultat već na tabeli, ili se rezultat upiše dvaput.

**Jedan test ili provera koji bi to razlikovao:** Za jednu poznatu rundu prekinuti isporuku odgovora posle trajnog upisa, ugasiti proces i ponovo ga pokrenuti. Isti završetak poslati dvaput istovremeno. Prolaz znači da oba odgovora označavaju isti prihvaćeni ishod, telefon prikazuje potvrdu, a tabela i trajno stanje beleže tačno jednu rundu. Sačuvati zahtev, oba odgovora i stanje posle restarta kao dokaz.

**Sigurnost (za prethodna dva reda):** med — redosled događaja je moguć, ali učestalost na mreži u sali još nije izmerena.

**Deep — okidači i razlog**

- Više razumnih izbora za proveru rezultata, skladište i vezu opravdava nezavisne preporuke. Predlog iz taska 00 i DR-7/8 su polazišta. Dokaz za „Technical Execution“ treba vezati za ponovljivu proveru svakog obećanja, uključujući niz uzastopnih igrača.
- Istovremeni zahtevi i pad tokom obrade traže proveru integriteta. Pravila poverenja za javni unos rezultata i oživljavanje utiču na to šta prihvatamo od telefona. To opravdava zasebno osporavanje bezbednosne pretpostavke i nezavisan pregled integriteta pre korišćenja ugovora.
- Ugovor koriste svi taskovi izrade. Pre nego što postane oslonac za njihov rad, drugi model treba samo iz ugovora da skicira obe strane, a Jana i kaludev da svako potvrdi da može da počne svoj deo.
- Mogućnosti Safarija zavise od verzije i načina otvaranja igre. Za service worker, Wake Lock i trajnost podataka potrebni su datum i uslovi iz zvanične dokumentacije. Za tvrdnju o ponašanju uređaja potreban je i prvi prolaz na pozajmljenom uređaju. Zabeležiti uređaj, verziju i ishod. Prolaz u Playwright WebKit-u ostaje zaseban dokaz.

**Pitanja za Luku**

1. Da li za offline bonus obećavamo da igrač koji je već otvorio igru može da završi još jednu rundu bez mreže i dobije potvrdu kad se veza vrati? Preporučujem taj obim jer ga možemo pokazati od početka do kraja.
2. Da li za oživljavanje zahtevamo dokaz da je pomogla druga osoba? Preporučujem da garantujemo da se isti kod može iskoristiti samo jednom i da otvoreno prihvatimo mogućnost da ista osoba koristi dva uređaja.

SEALED_READY 01

## Preporuka — 01

Na početku kapije (6. decembar, 00:49) do roka je ostalo 11 h 11 min, a do provere tempa u 02:00 još 71 min. Verzija zahteva pri preuzimanju je `4a2d38d`, a commit koda `23822cb`.

**Preporučujem TypeScript na telefonu i u Node.js serveru, jedan deljeni modul za ponavljanje runde i SQLite u trajnom Docker volumenu.** Sigurnost je srednja za izbor jezika i ponavljanje runde, a visoka za SQLite u dogovorenoj topologiji sa jednim procesom.

### Zašto TypeScript ima prednost u ovoj igri

Luka podjednako brzo čita oba jezika i daje prednost tehničkim bodovima (H, odgovor 1). Žiri za 25% gleda redom odigrane runde, loš Wi-Fi i oporavak posle pada, uz bonus za offline igru. Vezu sa JetBrains-om igrač već vidi kroz Kotlin na kapijama i Air u samoj igri (A, `postavka.md` i odobreni graf 00). Zato bih vreme do prve probe uložio u izgubljenu potvrdu i ponavljanje poteza.

| Izbor | Šta dobijamo i šta preuzimamo |
|---|---|
| TypeScript + Node.js | Isti prevedeni JavaScript modul mogu da učitaju Canvas klijent i server. Postoji jedna verzija pravila za isporuku. I dalje moramo da proverimo da Safari i Node daju iste međurezultate. |
| Kotlin/JS + Kotlin/JVM | Zajednički izvor pravila u Kotlinu i prirodna veza sa temom. Dobijamo dva prevedena oblika simulacije i proveravamo i JS i JVM cilj. Gradle povezuje oba sa pakovanjem za browser i server. |
| Kotlin/JS jezgro na obe strane | Najbolja Kotlin alternativa. Isti prevedeni JS modul radi u browseru i Node-u. Dodatni posao je povezivanje Gradle izlaza sa klijentom i Node paketom. Već uhodan primer u timu bitno bi smanjio taj trošak. |

Mogućnost deljenja Kotlin koda potvrđuje zvanična dokumentacija (2). Razlika u vremenu izrade za naš tim je procena (5). Ako tim već ima ponovljiv Kotlin build iz čistog klona koji istu malu rundu izvršava u browseru i na serveru, promenio bih izbor u Kotlin zbog Lukine preference (H). Količina RAM-a na serveru ostaje nepoznata. Za obe opcije slika se može izgraditi drugde. [Kotlin/JS i deljenje logike](https://kotlinlang.org/docs/js-overview.html) · [Gradle ciljevi za Kotlin](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)

### Ko odlučuje o rezultatu

Server ponavlja rundu iz sačuvanog početnog stanja, semena, verzija pravila i paketa i uređenih poteza po koraku. Računa visinu, a nastavak zamrznute runde dopušta prema sačuvanom odobrenju oživljavanja. Jednostavna provera granica je jeftinija po zahtevu, ali može prihvatiti visinu koju baš ti potezi ne daju. Za offline igru na prvom mrežnom otvaranju treba pripremiti i sledeću rundu. Stare verzije pravila i paketa moraju ostati dostupne za već izdate runde tokom ugovorenog perioda slanja.

Prvi dokaz u tasku 04 je kratak poznat zapis sa očekivanim stanjima neposredno pre i posle sudara. Pustiti ga u Safariju na Lukinom Mac mini-ju i u serverskom procesu, pa ponoviti uz drugačiji ritam iscrtavanja i jedan promenjen potez koji menja ishod. Ako se stanja razlikuju, zapis pokazuje prvi pogrešan korak. Ako ponavljanje najduže dozvoljene runde pod izmerenim opterećenjem usporava prijave igrača, prvo ograničiti rad po zahtevu. Ako ni tada rok i odziv ne dopuštaju ponavljanje, rezervni izbor je provera granica uz užu tvrdnju o rezultatu (procena 5 do merenja). Proba u Mac Safariju daje dokaz samo za taj uređaj.

### Šta preživljava restart i ponovljeno slanje

SQLite čuva prihvaćene runde, zamrznuto stanje, važenje i iskorišćenost kodova, upis na tabelu i podešavanja operatera. Svaka radnja dobija stabilan ID. Njene povezane izmene i ishod upisuju se u istoj transakciji, a server šalje potvrdu posle `COMMIT`. Ponovljen identičan zahtev vraća sačuvani ishod. Isti ID sa drugačijim sadržajem dobija konflikt. Na telefonu zapis ostaje u IndexedDB do potvrde. Gubitak HTTP odgovora zato može da odloži prikaz, a već prihvaćenu rundu igrač može ponovo da potvrdi. Upis na tabelu i dalje zavisi od koda sa štanda.

**Lokalna proba (1).** Na Windowsu, Node `22.23.4` i SQLite `3.53.4`, proces je u jednoj transakciji upisao rezultat i potrošio kod. Posle prinudnog gašenja neposredno pre `COMMIT`, nov proces je našao **0 rezultata i nepotrošen kod**. Posle gašenja neposredno posle `COMMIT`, našao je **1 rezultat i potrošen kod**. Ponovni upis sa istim ključem dodao je **0 redova**. Proba je koristila privremenu bazu. Dokaz za igru još traži gubitak HTTP odgovora, dva istovremena ponavljanja i restart kontejnera sa stvarnim volumenom. Lokalna verzija Node-a prijavljuje eksperimentalni status modula `node:sqlite`. Verziju runtime-a i drajver treba fiksirati u slici i ponoviti proveru. [SQLite o atomskim transakcijama](https://sqlite.org/transactional.html) · [Node.js SQLite API](https://nodejs.org/download/release/latest-v24.x/docs/api/sqlite.html)

**Alternativa je dnevnik upisa u datoteci.** Olakšava pregled redosleda događaja, ali tim tada preuzima oporavak delimičnog poslednjeg zapisa, obnovu indeksa i deduplikaciju pri svakom restartu. Za jedan proces i jedan trajni folder to nema prednost nad već proverenom transakcijom. Ako se pojavi zahtev da više servera na različitim mašinama zajednički upisuje podatke, ponovo bih otvorio izbor baze.

**Granica obećanja za oživljavanje.** Server može trajno da garantuje jednu upotrebu koda i jedno oživljavanje po sačuvanom identitetu igrača. Identitet iz browsera ima uži domet od fizičkog uređaja. Ako Luka zahteva garanciju i posle promene profila ili brisanja podataka, taj zahtev ostaje otvoren za sintezu. Takođe, telefon može da prikaže „sačuvano za slanje“ tek kada lokalni upis uspe. [WebKit o čuvanju i uklanjanju podataka, 10. avgust 2023.](https://webkit.org/blog/14403/updates-to-storage-policy/)

RECOMMEND_READY 01
