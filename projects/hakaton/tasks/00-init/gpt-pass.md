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
