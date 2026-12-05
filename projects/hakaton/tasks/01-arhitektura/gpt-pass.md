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
