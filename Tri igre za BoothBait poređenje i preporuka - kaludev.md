# Tri igre za BoothBait: poređenje i preporuka

Dec 5, 2026 · @Janko Mirović

## Preporuka

Glavna igra je **Kodee Says sa tronom i klađenjem**. Spot the AI Suggestion ulazi u nju kao kategorija tvrdnji, a Shortcut Hero ostaje rezerva ako štand dobije veliki ekran.

- **Kodee Says** jedina radi bez velikog ekrana, bez kamere i bez mreže hale. Procena je oko 84 od 100, sa rasponom od 74 do 88.
- **Spot the AI Suggestion** koristi isti unos sa dva dugmeta (ispravno ili halucinacija), pa kao "AI runda" u Kodee Says košta samo sadržaj. Kao zasebna igra procenjena je na oko 79.
- **Shortcut Hero** ima najviši plafon, oko 87, ali traži veliki ekran i spoljnu tastaturu. Bez ekrana ne radi.

Sve tri igre dele isti server, telefone publike, tron, klađenje i admin panel. Razlikuje se samo ono što igrač radi u rundi. Tri zasebne igre ne staju u 24 sata, pa se gradi jedna.

Sve ocene u dokumentu su procena izvedena iz istraživanja i razgovora. Ništa nije mereno ni testirano na uređajima.

## Poređenje bodova

Kodee Says i Shortcut Hero su izjednačeni u okviru greške procene, a Spot the AI zaostaje za oko 5 poena. Ocene su od 1 do 10, a zbir je ponderisan na skalu do 100.

| Kriterijum | Ponder | Kodee Says | Shortcut Hero | Spot the AI |
| --- | --- | --- | --- | --- |
| Technical Execution | 25% | 8,5 | 9 | 8,5 |
| Gameplay & Replayability | 25% | 8 | 9 | 7,5 |
| Use of JetBrains Air | 15% | 8 | 8 | 8 |
| Operator Experience | 15% | 8,5 | 8 | 8 |
| Booth Fit & JetBrains Integration | 10% | 9 | 9 | 7 |
| Presentation & Live Demo | 10% | 8,5 | 9 | 8 |
| **Ukupno** | 100% | **83,5** | **87** | **79** |
| Realan raspon |  | 74 do 88 | 70 do 90 | 68 do 82 |

Ocene za Shortcut Hero važe samo ako štand ima veliki ekran i spoljnu tastaturu. Ocena za Spot the AI veća je od 71 iz prvog izveštaja, jer ovde dobija isti tron i klađenje kao druge dve.

Ocena za Air skoro ne zavisi od igre. Zavisi od toga kako tim radi: agenti u odvojenim worktree-ovima, poređenje dva agenta na istom zadatku i dnevnik odbačenih izmena.

### Šta svaka igra traži

|  | Kodee Says | Shortcut Hero | Spot the AI |
| --- | --- | --- | --- |
| Veliki ekran | Nije potreban | Obavezan | Poželjan, kod se inače ne vidi |
| Dodatna oprema | Putni ruter | Putni ruter, spoljna tastatura | Putni ruter |
| Najmanje igrača | 1, protiv Kodee-ja | 1 | 2 |
| Igrača po rundi | 2 do 30 | 1, ili 2 u duelu | 2 |
| Trajanje runde | Oko 90 s | 45 s | Oko 40 s |
| Igrača na sat | Više od 100 | Oko 40 | Oko 70 |
| Sadržaj koji se piše | 100 i više tvrdnji | Oko 12 proverenih prečica | 60 i više isečaka koda |
| Šta igrač nauči | Da feature postoji | Prečicu u prstima | Da proverava AI predloge |
| Najveći rizik | Liči na kviz | Browser presreće prečice | Kod se sporo čita |

## Kodee Says sa tronom i klađenjem

Kodee pokaže tvrdnju o JetBrains alatu, a igrači odgovaraju telom: ruke gore znači "pravi feature", čučanj znači "izmišljen". Ko pogreši ili zakasni ispada. Tron od početka drži Kodee, a igrači pokušavaju da ga svrgnu.

**Pravilo za natpis:** RUKE GORE AKO JE PRAVO. ČUČNI AKO JE IZMIŠLJENO. SVRGNI ŠAMPIONA.

### Kako se odgovara

Telefon prikazuje tvrdnju i dva velika dugmeta. Gornja polovina ekrana je "PRAVI", donja je "IZMIŠLJEN". Igrač diže ruke sa palcem gore ili čučne sa palcem dole.

Server računa dodir, a telo je predstava za publiku. Zato kamera nije potrebna i varanje pozom nema smisla.

### Tok runde

1. Igrač skenira QR i dobije nadimak od servera, na primer "Kotlin Koala #42".
2. Runda kreće po tajmeru na svaka 2 minuta, pa operater ne pokreće ništa.
3. Kodee pokaže tvrdnju. Igrači imaju 5 sekundi za pozu i dodir.
4. Server otkrije tačan odgovor. Ko je pogrešio ili zakasnio ispada.
5. Uz odgovor stoji jedan red kako se to radi u IDE-u.
6. Runda traje dok ne ostane samo jedan, igrač ili šampion. Igrač koji nadživi šampiona dobija nalepnicu i seda na tron.

### Tron i klađenje

Tron nikad nije prazan. Na početku šampion je Kodee, pa nema kvalifikacione runde i klađenje radi od prve runde.

1. Kodee igra kao i svi ostali. Server za njega odgovara na svaku tvrdnju, a koliko često pogađa zavisi od težine u podešavanjima.
2. Pre svake runde svi koji gledaju dobijaju jedno pitanje: "Hoće li šampion odbraniti tron?"
3. Ko ispadne tokom runde može da se kladi na isto pitanje, za manji dobitak.
4. Ako šampion ostane poslednji, niz odbrana mu raste. Ako ga neki igrač nadživi, taj igrač preuzima tron.
5. Ako svi preostali pogreše na istoj tvrdnji, tron ostaje šampionu.
6. Igrač koji je postao šampion brani tron u sledećoj rundi. Ako ode sa štanda, tron se vraća Kodee-ju.

Plišani Kodee stoji na stolu kao šampion dok ga neko ne svrgne. Isto pravilo pokriva i jednog igrača na štandu: on igra sam protiv Kodee-ja.

### Nagrade

- Nalepnica za svaku pobedu u rundi.
- Nalepnica za najboljeg prognozera u satu.
- Plišani Kodee za najduži niz odbrana u satu.

### Primeri tvrdnji

| Tvrdnja | Odgovor | Red posle otkrivanja |
| --- | --- | --- |
| Dupli Shift pretražuje sve: fajlove, klase, akcije i podešavanja. | Pravi | Search Everywhere |
| IntelliJ može da vrati fajl na stanje od pre sat vremena, i bez Git-a. | Pravi | Local History |
| Jedna prečica izdvaja označeni kod u novu metodu. | Pravi | Extract Method, Ctrl+Alt+M |
| Trostruki Ctrl sam popravlja sve greške u projektu. | Izmišljen | Ne postoji |

Svaka tvrdnja mora da se proveri u samom IDE-u pre nego što uđe u igru. Prečice za Search Everywhere i Extract Method potvrđene su u [zvaničnom keymap-u](https://www.jetbrains.com/help/idea/reference-keymap-win-default.html).

### Dva predložena pojačanja

Ova dva pravila još nisu potvrđena. Oba napadaju najveću slabost, utisak kviza.

- **Zamka "Kodee kaže".** Ako tvrdnja ne počinje sa "Kodee kaže", igrač ne sme ni da se pomeri ni da dodirne ekran. Ko reaguje, ispada.
- **Vreme se skraćuje.** Prva tvrdnja ima 5 sekundi, svaka sledeća manje, do 2 sekunde.

### Slabosti

- Pošto se računa dodir, ljudi mogu da prestanu da poziraju. Tada ostaje kviz na telefonu.
- Bez velikog ekrana prolaznik sa 10 metara vidi ljude koji čučnu, ali ne zna zašto.
- Pogađanje je 50 prema 50, pa ishod delom zavisi od sreće.
- Igrač sazna da feature postoji, ali ga ne isproba.
- Banka od 100 tvrdnji potroši se za desetak rundi.
- Kodee kao protivnik mora da bude dobro podešen. Ako pogađa previše, niko ga ne svrgne, a ako pogađa premalo, tron ne vredi.

## Shortcut Hero: Kodee's Throne

Ritmička igra od 45 sekundi u kojoj igrač na pravoj tastaturi pritiska IntelliJ prečice dok padaju niz veliki ekran. Najbolji skor u satu drži tron.

**Pravilo za natpis:** PRITISNI PREČICU PRE NEGO ŠTO PADNE. SVRGNI ŠAMPIONA. OSVOJI KODEE-JA.

### Tok runde

1. Kad niko ne igra, ekran vrti snimak najbolje runde, tabelu i QR.
2. Igrač priđe, dobije nadimak i odmah kreće. Prve tri note su spore i služe kao uputstvo.
3. Niz ekran padaju kartice sa nazivom akcije i tasterima. Pogodak u pravom trenutku gradi množilac.
4. Nivo "Junior" prikazuje tastere. Nivo "Senior" prikazuje samo naziv akcije i nosi dvostruke poene.
5. Na kraju ide skor, plasman i kartica "3 prečice koje si upravo naučio".

### Tron i klađenje

Izazivač igra protiv snimljenog "duha" šampiona, koji se prikazuje uporedo. Šampion zato ne mora da stoji na štandu i dovoljna je jedna tastatura.

Pre runde publika se telefonom kladi da li će izazivač svrgnuti šampiona. Kad dvoje dođu zajedno, igraju duel uživo na dve stanice.

### Nagrade

- Nalepnica za dostignut prag poena i za najboljeg prognozera u satu.
- Plišani Kodee za šampiona u trenutku kad istekne sat.

### Prečice u igri

U igru ulaze samo prečice potvrđene u [zvaničnom keymap-u](https://www.jetbrains.com/help/idea/reference-keymap-win-default.html): Search Everywhere, Show Context Actions, Extend Selection, Reformat Code, Rename, Extract Variable, Extract Method, Inline, Complete Current Statement, Find Action i Run Anything.

JetBrains je isti format već koristio. Na [GDC 2025](https://blog.jetbrains.com/blog/2025/03/14/jetbrains-meets-gdc-2025/) štand je imao kviz Rider prečica.

### Slabosti

- Traži veliki ekran. Padajuće kartice se sa laptopa ne čitaju dalje od 3 metra.
- Browser ili sistem presreću neke prečice. Ctrl+W zatvara tab, a pet pritisaka na Shift pali Sticky Keys na Windows-u.
- Windows i macOS imaju različite prečice, pa se bira jedan keymap.
- Browser ne razlikuje dve tastature na istom računaru, pa duel uživo traži drugi laptop.
- Igra jedan po jedan, oko 40 igrača na sat.

Presretanje prečica i problem dve tastature su inženjerska procena. Oba se proveravaju u prvom satu.

## Spot the AI Suggestion

Dva igrača gledaju kratak isečak koda sa AI predlogom i presuđuju da li je ispravan ili haluciniran. Ko prvi tačno presudi, dobija poen.

**Pravilo za natpis:** AI JE NAPISAO OVO. ISPRAVNO ILI HALUCINACIJA? BUDI BRŽI.

### Kao zasebna igra: duel

1. Dva igrača stoje za laptopom i dele jednu tastaturu. Levi koristi tastere A i S, desni K i L.
2. Na ekranu se pojavi isečak od 3 do 6 linija, sa označenim AI predlogom.
3. Ko prvi pritisne tačan taster dobija poen. Pogrešan odgovor daje poen protivniku.
4. Igra se do 4 poena, što traje oko 40 sekundi.
5. Pobednik ostaje na tronu i čeka sledećeg izazivača.
6. Čim postoji šampion, publika se telefonom kladi da li će odbraniti tron.

Odgovori idu sa tastature laptopa, a ne sa telefona. Tako kašnjenje mreže ne odlučuje ko je bio brži.

### Kao kategorija u Kodee Says: "AI runda"

Tvrdnja glasi "Kodee kaže: ovaj AI predlog je ispravan", a isečak stoji na telefonu. Ruke gore znači "ispravan", čučanj znači "halucinacija".

Isečak sme da ima najviše 3 linije, a vreme za odgovor raste na 8 sekundi. Ovaj oblik ne traži novi kod, samo novi sadržaj.

### Primeri isečaka

| AI predlog (Kotlin) | Odgovor | Red posle otkrivanja |
| --- | --- | --- |
| `val x: String? = null` pa `println(x?.length ?: 0)` | Ispravno | Ispisuje 0 |
| `listOf(3, 1, 2).sortedDescending().first()` | Ispravno | Vraća 3 |
| `val list = listOf(1, 2, 3)` pa `list.add(4)` | Halucinacija | `listOf` daje listu koja se ne menja |
| `"abc".reverse()` | Halucinacija | Funkcija se zove `reversed()` |

Svaki isečak mora da se prevede i pokrene pre nego što uđe u igru. Posle halucinacije ide isti red: IntelliJ bi ovo podvukao crveno pre pokretanja.

### Veza sa JetBrains-om

Tema je aktuelna: 85% developera redovno koristi AI alate za kodiranje, prema [JetBrains Developer Ecosystem 2025](https://blog.jetbrains.com/research/2025/10/state-of-developer-ecosystem-2025/). Poruka igre je da IDE hvata ono što AI pogreši.

Poziv na akciju ne sme da obećava AI funkcije. Besplatan studentski paket uključuje sve IDE-ove, ali ne i JetBrains AI Pro, prema [JetBrains Sales FAQ](https://sales.jetbrains.com/hc/en-gb/articles/207241195).

### Slabosti

- Čitanje koda je sporo i isključuje početnike.
- Kod se ne čita sa 10 metara, pa publika mora da ga gleda na svom telefonu.
- Sadržaj je najskuplji od sve tri igre, jer se svaki isečak proverava pokretanjem.
- Kao zasebna igra prima samo dva igrača odjednom.
- Poruka "AI greši" može da zvuči nezgodno na štandu firme koja prodaje AI alate. Zato je naglasak na tome da IDE grešku hvata.

## Zajednička osnova

Sve tri igre rade na istom serveru na laptopu štanda, preko sopstvene Wi-Fi mreže, bez interneta. Zato izbor igre ne menja 55% ocene koji nose tehnika, Air i operater.

### Mreža

- Putni ruter pravi mrežu štanda. Laptop je na njoj i na njemu radi server.
- Igrač skenira dva QR koda: prvi ga kači na mrežu, drugi otvara igru na adresi laptopa.
- Hotspot sa laptopa nije dovoljan. Windows prima najviše 8 uređaja.
- Bluetooth i direktna veza telefon na telefon ne rade iz browsera na iPhone-u.

### Otpornost

- Server svaku akciju prvo upiše u SQLite, pa je tek onda potvrdi. Posle pada ili restarta vraća istu rundu.
- Telefon čuva svoj identitet i neposlate odgovore, pa ih pošalje kad se veza vrati. Isti odgovor se računa jednom.
- Tekst tvrdnji za rundu stiže na telefon unapred, pa telefon koji izgubi signal igra dalje.
- Ako mreža potpuno otkaže, laptop prikazuje tvrdnje, a operater dodirom označi ko je ispao.

### Zaštita od varanja

- Server nikad ne šalje tačne odgovore unapred. Otkriva ih tek kad istekne vreme.
- Zakasneli odgovori se primaju samo 2 do 3 sekunde posle isteka.
- Nadimke dodeljuje server, pa igrač ne kuca ništa.
- Server prima jedan odgovor po igraču po tvrdnji i ograničava broj poruka po konekciji.
- Admin stranica radi samo sa samog laptopa.

### Operater

- Jedna ikonica pokreće server, otvara ekran igre i prikazuje QR.
- Admin panel ima start, pauzu i reset, a reset arhivira podatke umesto da ih briše.
- Podešava se naziv događaja, težina, trajanje runde, nagrade i izbor igre.
- Statistika uživo: igrači, runde, aktivne konekcije, broj restarta.
- Dugme "Dodaj 50 botova" služi kao test opterećenja i kao deo demoa.

### Stack

Kotlin, Ktor sa WebSockets i SQLite na serveru, uz male TypeScript stranice za telefon, ekran i admin. Rezerva je Bun sa TypeScript-om ako tim nije siguran u Kotlin.

## Rizici

Četiri rizika važe za sve tri igre, jer dolaze iz mreže i opreme. Ostali zavise od igre.

| Igra | Rizik | Ublažavanje |
| --- | --- | --- |
| Sve | Hala zabranjuje ili ometa sopstveni ruter | Pitati organizatore unapred. Rezerva je režim bez telefona |
| Sve | Telefon odbija mrežu bez interneta ili ostaje na njoj posle igre | Test na iPhone-u i Android-u u prvom satu. Završni ekran kaže igraču da zaboravi mrežu |
| Sve | Laptop je jedina tačka otkaza: baterija, uspavljivanje, firewall | Napajanje na štandu, isključeno uspavljivanje, proba pokretanja na čistom računaru |
| Sve | Žiri ne može da se prebaci na mrežu štanda tokom demoa | Botovi i rezervni video svakog dela demoa |
| Kodee Says | Ljudi prestanu da poziraju i ostane kviz | Zamka "Kodee kaže" i skraćivanje vremena. Operater vodi rundu glasom |
| Kodee Says | Ne razume se sa 10 metara bez ekrana | Štampan natpis sa pravilom. Ako ekran postoji, ista stranica ide na njega |
| Kodee Says | Tvrdnje se potroše ili su netačne | Banka od 100 i više, svaka proverena u IDE-u. Server ne ponavlja tvrdnju istom igraču |
| Shortcut Hero | Štand nema veliki ekran | Igra otpada. Prelazi se na Kodee Says |
| Shortcut Hero | Browser ili sistem presreću prečice | Test svake prečice u prvom satu i izbacivanje presretnutih |
| Spot the AI | Kod se čita sporo, početnici odustaju | Isečci do 3 linije i nivo težine u podešavanjima |
| Spot the AI | Isečak označen pogrešno pred žirijem | Svaki isečak se prevodi i pokreće pre ulaska u igru |

Rizici mreže i telefona su procena. Nijedan nije testiran na uređajima.

## Otvorena pitanja i provere

Tri odgovora organizatora odlučuju između Kodee Says i Shortcut Hero-a. Javne informacije o BoothBait izazovu nisu pronađene.

### Pitanja za organizatore

- [ ] Da li štand ima veliki ekran?
- [ ] Da li je dozvoljen sopstveni Wi-Fi ruter?
- [ ] Kako izgleda demo: uživo pred žirijem, na bini ili preko videa, i koliko traje?
- [ ] Koja varijanta Air-a se računa: samostalna aplikacija ili Air u IDE-u?
- [ ] Koliko plišanih Kodee-ja i nalepnica ima za nagrade?

### Provere u prvom satu

- [ ] iPhone i Android ostaju na mreži bez interneta i otvaraju igru sa adrese laptopa.
- [ ] Jedan zadatak u Air-u prolazi ceo put: worktree, pregled izmena, spajanje u main.
- [ ] Deset tvrdnji provereno u IDE-u, da se vidi koliko traje pisanje banke.
- [ ] Ako je izabran Shortcut Hero: svaka prečica prolazi kroz browser u kiosk režimu.

### Odluke koje čekaju

- [ ] Da li zamka "Kodee kaže" i skraćivanje vremena ulaze u pravila.
- [ ] Da li "AI runda" ulazi u prvu verziju ili tek ako ostane vremena.

Prvi izveštaj sa svih 26 ideja i planom rada po satima je u fajlu "Ideje za JetBrains booth igru.md" u fajlovima projekta.
