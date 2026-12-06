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

## Falsifier — 01

**Predmet:** `docs/arhitektura.md` na grani `task/01-arhitektura`, commit `a88d27a`. Verzija zahteva je `bf35861`. Na početku kapije, u 01:10:48, do roka je ostalo oko 10 h 49 min.

**Zadržao bih TypeScript i SQLite.** Tri meseca kasnije najverovatniji ozbiljan incident bio bi da telefon prikaže „sačuvano“, a igrač posle povratka veze nema ni rezultat ni način da ga povrati. P2, P3 i P4 pojedinačno mogu da prođu dok verzija igre, događaj na štandu i broj otvorenih kartica ostaju isti.

1. **Visok — offline runda prelazi preko objave ili reseta.** Odeljak 2 odbija staru simulaciju, a odeljak 4 obećava naknadnu potvrdu i uklanja komandu posle trajnog odbijanja. Verzija koda može da se promeni u bilo kom trenutku. Potpisani opis navodi sat, seme i verzije, dok je reset poseban događaj (§2.1, §3). **Provera:** telefon ima dve runde iz iste verzije. Za prvu je server već izvršio upis, ali potvrda nije stigla. Druga čeka prvo slanje. Vratiti vezu posle objave nove verzije, a u odvojenoj probi posle reseta štanda unutar istog sata. Prva mora dobiti prvobitni ishod i ostati upisana jednom. Druga mora imati unapred definisan ishod i pripadati izvornom događaju. **Izmena:** za već obrađenu komandu vratiti sačuvan ishod pre provere aktuelnih pravila, nakon provere identiteta i sadržaja zahteva. Za neposlatu rundu čuvati mogućnost provere prethodne verzije tokom dogovorenog roka ili s Lukom suziti offline obećanje. Vezati izdati opis za konkretan događaj i razdvojiti potvrdu runde od mesta na satnoj tabeli.

2. **Visok — dve različite komande potroše istu dozvolu.** I2 obezbeđuje jedan događaj po ID-ju komande. I9 zahteva jedan nastavak po dozvoli. Prethodna proba sa SQLite-om i P2 pokrivaju ponavljanje istog ključa. **Provera:** dva regruta uredno završe svoju rundu za isti poziv za oživljavanje. Očekivanje je jedna dodela dozvole i jedan dozvoljeni nastavak. U P3 dodati kontrolisani prekid posle trajnog upisa, a pre izmene memorije. Posle restarta igrač, operater i nezavisno čitanje dnevnika moraju pokazati istog regruta i isti status dozvole. **Izmena:** dokumentovati koji prelaz troši pravo i kojim redosledom se proverava i beleži. SQLite tabela događaja odgovara tom izboru ako jedan trajni događaj obuhvata ceo prelaz. Za prelazak na rezervni dnevnik u fajlu tražiti iste rezultate P2/P3 i očuvanje već potvrđenih događaja.

3. **Visok — zahtev za isti fizički uređaj prevazilazi identitet kojim server raspolaže.** Luka je prihvatio dva uređaja i traži jedno oživljavanje sa istog uređaja. Odeljak 8 sam beleži da browser može izdati nov identitet. **Provera:** odvojeno iskazati šta server može da potvrdi iz svoje evidencije. Za dva legitimna zahteva jednog sačuvanog identiteta evidencija sme sadržati samo jedno oživljavanje, uključujući i posle restarta. Prolaz dokazuje pravilo za taj identitet. **Odluka za Luku:** da li je „jednom po sačuvanom profilu browsera“ prihvatljiva zamena za „jednom po uređaju“? Preporučujem užu tvrdnju. Njeno prihvatanje još nije zabeleženo.

4. **Visok — red na telefonu izgubi završenu rundu pre potvrde.** U §4 je ceo red poveren `localStorage`, a P4 koristi jednu karticu. Ako se red čuva kao jedna lista, dve kartice mogu pročitati istu prethodnu vrednost i pregaziti međusobne izmene. Drugi slučaj je HTTP 408. Tabela ishoda ga svrstava i među trajne 4xx i među isteke vremena, iako je ponavljanje moguće. **Provera:** dve kartice istog profila bez mreže sačuvaju dve različite radnje. Posle osvežavanja obe moraju ostati dostupne. Za jednu vratiti 408 pre obrade, zatim omogućiti potvrdu. Na kraju obe radnje treba da imaju po jedan događaj. **Izmena:** zaseban ključ za svaku komandu ili transakcioni red, brisanje samo potvrđene ili konačno odbijene komande i izričito pravilo za 408. [WHATWG o deljenju lokalnog skladišta](https://html.spec.whatwg.org/multipage/webstorage.html#introduction-15) · [RFC 9110, odeljak 15.5.9](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.9)

5. **Srednji — duga runda može biti prevelika za slanje.** Odeljak 2 dopušta 36.000 koraka i do 20.000 poteza, a zahtev je ograničen na 64 KB. **Izmereno:** kompaktan JSON niz od 6.000 trojki, po jedna na svakih šest koraka, sa jednocifrenom vrstom i vrednošću koja se smenjuje između 0 i 1, zauzima **70.148 bajtova**. Poslednji potez je na koraku 35.994. Sam niz već prelazi i 65.536 bajtova. Ovo meri format, a učestalost koju proizvode stvarne kontrole ostaje za task 05. **Izmena i provera:** usaglasiti kodiranje i granice na telefonu i serveru. Kroz stvarni snimač poteza provući najdužu podržanu rundu s najgušćim podržanim unosom i potvrditi da ceo serijalizovan zahtev staje i dobija ishod. Igrač treba da zna da li runda može biti poslata pre poruke „sačuvano“.

6. **Visok za tabelu sa nagradama — rezervni režim menja značenje rezultata.** §2.5 dopušta prijavljenu visinu pod `VERIFY_MODE=lenient`; I3 i P6 polaze od serverom izračunate visine. Ako se režim promeni usred događaja, dva rezultata različitog porekla mogu zajedno odlučivati o nagradi. **Provera:** po jedna regularna runda pre promene, tokom rezervnog režima i posle povratka na punu proveru. Posle restarta svaki upis mora zadržati način provere, a poredak mora slediti jedno zapisano pravilo. **Preporuka:** sačuvati način provere uz ishod i rezervne rezultate voditi u statistici izvan nagradne tabele dok ih server ponovo ne proveri.

Broj bajtova je izvršeno merenje formata. Ostali nalazi proizlaze iz pravila nacrta ili iz standarda. Predložene provere nad igrom tek treba izvršiti u taskovima izrade.

FALSIFY_READY 01

## Review 01 — krug 1, poziv A

**Opseg:** završni. **Fokus:** ugovor i invarijante. Verzija zahteva `ae3fe7f`, pregledan commit koda `387b262`. Na početku poziva (01:29) do roka je ostalo 10 h 31 min.

**Ishod:** kriterijum 2 nije ispunjen. Ne zaključavati ugovor za taskove izrade dok se ne razreše donji nalazi. Najranije pitanje pri pisanju lažnog servera bilo je: **da li jedinstveni ključ radnje sadrži i vrstu komande?** Odgovor menja ishod regularnog oživljavanja.

### Proba samo iz ugovora

Pre otvaranja arhitekture nacrta 2 napravio sam u memoriji lažni klijent i server od JSON primera iz ugovora. Klijent učita opis preko `GET /api/round`, prenese `round` u zahtev za rundu, čuva komandu pod `runId`, šalje je ponovo i posle potvrde traži upis na štandu i tabelu. Server ima mapu prihvaćenih komandi, poredi JSON sadržaj nezavisno od redosleda ključeva i vraća primere odgovora za svaku od tih putanja. Ponovljeni `run` dao je dva ista odgovora 200 i jedan zapis. Primer za `bank` dao je `banked`, a čitanje tabele 200. Potpis, simulacija i tabela u ovoj probi bili su zadati primerima. Proba meri da li dve strane mogu da se dogovore iz teksta.

| Nalaz i težina | Dokaz iz ugovora | Predložena akcija i uslov prolaza |
|---|---|---|
| **A1 · blocker. Običan tok oživljavanja završava konfliktom.** | Redovi 33–41 daju i otvaranju i koraku `ready` isti `reviveId`, a 498–509 traže jedinstven `key`. Ispitao sam `open → claim → ready` s primerima iz §6. Sa doslovnim ID-jem statusi su **200, 200, 409**. Kada ključ uključuje vrstu komande, isti zahtevi daju **200, 200, 200**. I ključ reda na telefonu zavisi od iste odluke (red 490). | Zadati jedan način sastavljanja ključa za klijent, server i dnevnik. Primerom pokazati da svaki od tri prelaza može posebno da se ponovi i vrati prvobitni ishod. |
| **A2 · high. Promena nadimka nema identitet radnje.** | `POST /api/player` je komanda, izričito bez ID-ja (23–41, 79–87), a svaka komanda čeka pod ključem svog ID-ja (483–490). Posle dve uzastopne promene imena ponovljeni prvi zahtev može vratiti staro ime. Lokalni `game.player` se po tabeli upisuje samo pri stvaranju. | Uvesti ID izmene i definisati redosled promena istog profila ili izričito definisati drugi režim čuvanja i slanja nadimka. Posle izgubljene prve potvrde, novog imena i ponovnog slanja obe strane zadržavaju poslednju namernu izmenu. |
| **A3 · high. Interfejs simulacije ne kaže kako se zamrznuta igra nastavlja.** | Telefon obnavlja stanje ponavljanjem (300, 472). Jedina izvezena funkcija `replay` vraća `Result`, a za sledeći `step` treba `Run` (459–476). Klijent takođe ne zna polja rezultata `view` ni tačan oblik ulaza `PackShape`. | Ili dokumentovati obnovu pomoću `createRun` i petlje `step`, ili izložiti obnovu koja vraća `Run`. Objaviti zajedničke tipove koje čitaju pozivaoci. Prolaz je da iz ugovora klijent može da obnovi pad, nacrta stanje i izvrši prvi sledeći korak. |
| **A4 · high. Nezavisni klijent za izvoz ne može da protumači odgovor jednoznačno.** | `GET /api/op/export` služi za P3. Red 413 propisuje po jedan JSON objekat po redu, dok red 17 propisuje JSON za celo telo. Za izvoz nedostaje primer odgovora. Tabela kolona (498–509) kaže da `outcome` sadrži status i telo, ali ne daje njihov oblik u izvozu. | Zadati tip sadržaja, jedan primer odgovora sa dva događaja i oblik praznog izvoza. Nezavisan čitač treba da izdvoji potvrđenu rundu, njen ishod i redosled iz tih primera. |
| **A5 · medium. Dva servera mogu proglasiti različitog dobitnika.** | U §4 piše da se uzima najbolja runda svakog igrača. Za dva igrača iste visine ne piše šta odlučuje redosled ili dele li rang. `record` nema vremenski obuhvat ni pravilo podobnosti, a vide ga telefon i iPad (198, 215–227, 344–366). | Zadati sekundarni redosled ili deljeni rang, granicu desetog mesta i obuhvat rekorda. Dva servera iz istih rundi, uključujući izjednačenje na granici, moraju dati isti poredak i rekord. |
| **A6 · medium. Primer za autora paketa i deo vlasništva ne prolaze doslovnu proveru.** | Jedini ceo JSON paketa sadrži **1** par, a minimum je **6** (419–446). Tabela na vrhu ugovora daje vlasnike za deo foldera. Za `contract/` i tačnu putanju `client/public/sw.js` morao sam da pređem u arhitekturu (§6). | Dati validan primer ili uputiti na kompletnu verzionisanu probnu datoteku koja prolazi pravila. U ugovoru navesti vlasnike zajedničkih foldera i punu putanju koju koristi izrada. |

### Poređenje sa arhitekturom

- **I1–I2.** Redosled trajnog upisa i potvrde je saglasan u oba dokumenta. A1 i A2 prekidaju garanciju ponovljene isporuke.
- **I3, I9 i I10 · high.** I3 bezuslovno kaže da visinu računa server (arhitektura 37), a ugovor izričito vraća prijavljenu visinu u `bounds` (180–187). Ujedno, za potrošenu dozvolu obećava rezultat na mestu pada (183, 276). U tom režimu nema ponavljanja, a običan zapis završene runde nema visinu prvog pada. Ako je staro pravilo igre dopuštalo veću visinu za isti broj koraka, ugovor ne kaže čija se gornja granica koristi. Redovi 187–202 istovremeno dopuštaju `422 impossible` i obećavaju potvrdu ispravne stare runde. U režimu `lenient` arhitektura 67 i 150 isključuje stare verzije sa tabele, dok ugovor 187–198 dopušta njihov ulazak ako su ostali uslovi ispunjeni. **Akcija:** za aktuelnu i staru verziju, oba režima i ishod dozvole zapisati jednu tabelu očekivanih odgovora. U svakoj ćeliji treba da budu izvodljivi `height`, `permitUsed`, `onTable` i `why`; novom formulacijom I3 obuhvatiti poreklo obe vrste rezultata.
- **I4 · medium.** Arhitektura 38 izvodi celo stanje iz događaja, ali odeljak 3 izuzima tekuće položaje i brojače učestalosti. Ugovor 28 kaže da odbijena radnja ne ostavlja trag, dok panel prikazuje `rejected` (384). **Akcija:** navesti koja polja se obnavljaju iz dnevnika, koja od nule i kada. Nezavisni P3 može porediti samo polja sa definisanim pravilom oporavka.
- **I5–I8.** Za I5 postoje samostalni odgovori za iPad i panel, a kod prvog neuspelog čitanja ugovor 367 obećava poslednju sliku i kada je još nema. Dodati početno stanje bez veze. Za I6 postoje verzionisan opis, uređeni potezi i P5, uz otvoreni A3. Za I7 je predviđen rad u otvorenoj stranici, dok P4 koristi osvežavanje. Pokriti i osnovnu putanju u otvorenoj stranici kad trajni upis ili service worker nisu dostupni. Za I8 ugovor propisuje proveru nadimka i prikaz kao tekst.

### Preostali kriterijumi poziva A

| Kriterijum | Ishod pregleda |
|---|---|
| **1 · delimično** | Devet pitanja ima svoje odeljke. Za ugovor (§6), dokazivanje (§7) i pokretanje (§9) nedostaje deo traženog obrazloženja. Na primer, §7 daje provere, ali ne i odbačene alternative i nivo dokaza za njihov izbor. **Medium:** dopuniti tamo gde je izbor napravljen, a nasleđene odluke vezati za izvor. |
| **3 · mehanizmi i provere su navedeni** | P1 pokriva uzastopne igrače, P2 lošu vezu, P3 restart, a P4 offline igru. A4 sprečava nezavisnu primenu P3 samo iz ugovora. Za izradu P1 ostaju `N`, `K` i granica prihvatljivog odziva. Vezati ih za očekivani promet pre prvog merenja. |
| **4 · delimično, medium** | WebKit potvrđuje Wake Lock u Safari-ju 16.4 i u aplikacijama na početnom ekranu od 18.4. Tvrdnja u arhitekturi 248 da je u `WKWebView` service worker moguć samo podrazumevanim browserima je preuska. WebKit je 25. februara 2022. potvrdio i mogućnost za aplikacije koje koriste *app-bound domains*. Gornja kvota u redu 253 takođe ne garantuje da će konkretan lokalni upis uspeti. Ispraviti te dve formulacije i dodati primarne izvore za bezbedan kontekst i gubitak Wake Lock-a. Odluka da igra ima put bez tih dodataka ostaje opravdana. [WebKit o WKWebView](https://bugs.webkit.org/show_bug.cgi?id=232076#c24) · [Safari 16.4](https://webkit.org/blog/13966/webkit-features-in-safari-16-4/) · [Safari 18.4](https://webkit.org/blog/16574/webkit-features-in-safari-18-4/) · [WebKit o kvotama](https://webkit.org/blog/14403/updates-to-storage-policy/) · [W3C Service Workers](https://www.w3.org/TR/service-workers/) · [W3C Screen Wake Lock](https://www.w3.org/TR/screen-wake-lock/) |
| **5 · zapisi postoje** | U `decisions.md` na redovima 44, 50, 56 i 62 postoje zapisi za stack, rezultat, čuvanje i isporuku, a na redu 68 dopuna posle falsifier-a. Po razrešenju pravila za stare verzije u režimu `lenient` treba dopisati konačnu odluku i u taj registar. |

**Pitanja za Luku:** nema novih iz poziva A. Pitanje 10 i potvrde Jane i kaludev-a ostaju na kartici.

REVIEW_READY 01 krug 1

## Review 01 — krug 1, poziv B

**Opseg** završni. **Fokus** bezbednost i ispravnost podataka. Verzija zahteva `ae3fe7f`, commit isporuke `387b262`. U 01:30 po beogradskom vremenu ostalo je 10 h 30 min do roka. Pregled obuhvata `docs/ugovor.md` i `docs/arhitektura.md` na tom commitu i odgovor na šesti nalaz falsifier-a.

**Preporuka je da se ugovor ispravi pre zaključavanja.** Prvo pitanje pri prolasku kroz njega glasi „Koji trajni ključ ima prelaz u `ready` kada je otvaranje poziva već zauzelo isti `reviveId`?“ Nalazi ispod potiču iz ugovora. Lokalno sam izračunao broj različitih ključeva, ishod na granici od 600 s i četiri kombinacije verzije i režima. To su provere pravila iz dokumenata. Provere servera predložene za P2, P3, P6 i P7 pripadaju izradi.

1. **B1 · blocker · Otvaranje oživljavanja i prelaz u `ready` imaju isti ključ.** Ugovor, redovi 31–41 i 498–509, propisuje globalno jedinstven ključ i 409 za promenjeno telo. Za tri regularna prelaza `open → claimed → ready` spisak daje samo dva različita ključa. Telo za `ready` razlikuje se od tela koje već stoji uz otvaranje. To prekida redovan tok čak i sa jednim igračem, jednim regrutom i ispravnom mrežom. **Predlog.** Uključiti vrstu komande u ključ i koristiti istu definiciju u redu na telefonu i u dnevniku. Par za proveru identičnosti čine vrsta komande sa ciljem i njeno telo. P2/P3 treba da daju tri različita događaja, a ponavljanja posle restarta njihove prvobitne odgovore.

2. **B2 · high · Dozvola za pristup mora da važi i za ponovljenu komandu.** Ugovor, red 31, nalaže vraćanje sačuvanog odgovora pre svake dalje provere, a red 375 traži operaterski ključ za svaku putanju panela. Arhitektura, redovi 101–108, takođe stavlja proveru dozvole posle traženja sačuvanog ishoda. **Predlog.** Proveriti ovlašćenje pozivaoca za zaštićenu putanju pre vraćanja bilo kog ishoda. Posle te provere zadržati prvenstvo sačuvanog odgovora nad trenutnim pravilima igre. Isto tako, za novi prelaz u `ready` eksplicitno zahtevati stanje `claimed` i podudaranje identiteta sa upisanim regrutom (ugovor, redovi 310–340). P2 treba da potvrdi i ponašanje pri ponavljanju za obe vrste pozivalaca.

3. **B3 · high · Igrač može da izgubi već odobren nastavak dok rezultat čeka mrežu.** Po ugovoru, redovi 276, 284 i 340, `ready` ističe 600 s od otvaranja, a server pravo troši tek kad primi završenu rundu. Poziv je odobren u sekundi 100, igrač nastavi u 110, telefon sačuva završenu rundu u 120, a veza se vrati u 601. Pri prvom slanju dozvola je već `expired` i igrač gubi visinu posle pada. **Predlog.** Rok od 600 s primeniti na sticanje dozvole. Jednom odobren nastavak vezati za konkretnu rundu i korak pada do njenog prvog prihvatanja. P3 treba da sačuva to pravo i posle restarta, sa tačno jednom potrošnjom.

4. **B4 · high · Jedna upisana runda može ponovo da donese život.** Ugovor, redovi 243–259, razlikuje pokušaje po `bankId` i proverava da li igrač trenutno ima neiskorišćen život. Uslovi za dodelu izostavljaju proveru da li je nagrada za taj `runId` već dodeljena. Ako dva telefonska pokušaja imaju različite ID-jeve, a drugi stigne posle potrošnje prvog života, ista runda može ponovo doneti nagradu. **Predlog.** Odvojiti ponavljanje zahteva od prava na nagradu. Prvi uspešan upis runde trajno određuje nagradu, a svi kasniji upisi te runde imaju definisan ishod bez novog života. Proveriti i kada prvi odgovor izostane, drugi upis stigne posle potrošnje života, a između se desi restart.

5. **B5 · high · Provera `bounds` ne daje visinu na mestu pada.** Ugovor, redovi 180–187 i 276, traži visinu pri padu kad nastavak nema važeću dozvolu. Isti ugovor, redovi 469–475, za `bounds` daje samo gornju granicu za ukupni broj koraka. Iz tog broja ne može se izračunati visina ranijeg pada. Ovo menja i nagradni poredak dok traje `lenient`. **Predlog.** Za podržanu verziju ponoviti takvu rundu do pada kada je to izvodljivo. Kad ta visina ne može da se utvrdi, sačuvati rundu uz izričit razlog i izostaviti je iz rangiranja. P6 treba da obuhvati već potrošenu dozvolu i različite visine pre i posle pada.

6. **B6 · high · Privremena tabela može da radi, ali stara verzija i nagrada traže posebno pravilo.** Za na vreme pristiglu, upisanu rundu tekućeg događaja, iz redova 187–198 ugovora sledi da stara verzija dobija `why=unverified` u režimu `replay`, a `why=null` i mesto na tabeli u režimu `lenient`. Arhitektura, redovi 67, 150 i 202, staru verziju izričito isključuje. Stranica za iPad i panel dobijaju režim, dok odgovor za tabelu telefona (ugovor, redovi 215–227) nema to polje. Promena režima posle kraja sata može promeniti pobednika pošto je nagrada već uručena. **Predlog.** Zadržati vidljivu privremenu tabelu sa jasno označenim poreklom na sva tri prikaza. Kao redosled primeniti uslove za događaj, sat i podržanu verziju, pa tek onda režim provere. Za nagradu sačuvati provereni poredak ili odložiti dodelu do provere. U P6/P7 ukrstiti obe verzije sa oba režima i proveriti zatvaranje sata i povratak na `replay`.

7. **B7 · high · Otvaranje oživljavanja nema podatak kome događaju pripada.** Po ugovoru (redovi 63–71, 286–300 i 397–403), komanda za rundu u toku može prvi put stići posle reseta u istom satu. Otvaranje nosi `runId`, ali završena runda još nije poslata i u komandi nema potpisanog `epoch`. Server ne može da zaključi da li se poziv odnosi na prethodni ili novi događaj. Tako prijava regruta ili njegova statistika mogu pripasti pogrešnom događaju. **Predlog.** Vezati otvaranje za potpisani opis runde i upisati epohu u događaj. Definisati sudbinu već otvorenih poziva i izdatih prava pri resetu. U P7 proveriti reset između otvaranja, prijave i prijema runde, uz odvojene brojače za obe epohe.

8. **B8 · high · Nova verzija može konačno odbiti ispravnu sačuvanu rundu.** Prema arhitekturi (redovi 65–69), server čuva stare pakete i podešavanja. Granicu visine ipak računa funkcija iz koda simulacije (ugovor, redovi 187, 200 i 469–475). Ako nova verzija za isti broj koraka dozvoli manju visinu od prethodne, ispravna stara runda može dobiti 422 `impossible`. Telefon tada briše svoju kopiju po §1, što krši obećanje naknadne potvrde. **Predlog.** Za pravilno oblikovanu, potpisanu rundu iz nepodržane verzije odvojiti arhivsku potvrdu od rangiranja, ili zadržati granicu koja pripada toj verziji. P7 treba da promeni i pravilo visine prilikom promene verzije.

9. **B9 · medium · Operater ne može pouzdano da sakrije jednog igrača.** Ugovor dozvoljava isti nadimak više igrača i promenu nadimka (redovi 73–87), a panel prima samo `nick` za skrivanje (405–411). Kad dva igrača imaju isti nadimak, operater nema podatak kojim bi odabrao jednog. Posle promene nadimka nije određeno da li zabrana i dalje važi. **Predlog.** Samo ovlašćenom panelu dati stabilan identifikator igrača za izbor i skrivanje. Proveriti da dva istoimena igrača i dalje imaju nezavisnu vidljivost posle preimenovanja i restarta. Postojeće pravilo o dužini, dopuštenim znacima i prikazu nadimka kao teksta ostaje odgovarajuće.

10. **B10 · medium · Ponovno slanje promene nadimka može da vrati staro ime.** Ugovor, redovi 23–41, 79–87 i 483–491, uključuje promenu imena u komande, ali za nju nema ID-ja. Ako je „Mika“ sačuvano na serveru, odgovor izgubljen, a „Jana“ potvrđeno u drugoj kartici, naknadna isporuka prve komande vraća „Mika“. **Predlog.** Dodeliti promeni nadimka sopstveni ID, ili je izuzeti iz trajnog reda i izričito definisati postupak usklađivanja. U P2 spojiti dve izmene i gubitak prvog odgovora.

**Šta je dosledno.** Jedan trajni događaj za prihvatanje runde i potrošnju dozvole, uz redosled `COMMIT → izmena memorije → odgovor`, omogućava oporavak posle pada procesa. Ugovor ispravno odvaja ključ prikaza od operaterskog ključa. Odgovor na pitanje 10 ostaje kod Luke. Server po sadašnjem ugovoru može dokazati najviše jedan prihvaćen `claim` po evidentiranom `playerId`. Pri prvom otvaranju u dve kartice koraci „pročitaj ako postoji, inače napravi“ iz §11 nemaju propisanu sinhronizaciju. Ako se pitanje 10 zatvara tvrdnjom o jednom profilu, treba proveriti i taj slučaj.

**Pitanja za Luku.** Nema novih pitanja u pozivu B.

REVIEW_READY 01 krug 1
