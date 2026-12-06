# Claude — 09-demo

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 09

**Model:** Claude Opus 5.5. Na kartici piše „Claude (Fable)", a po `config.md` zajedničke taskove rade Fable i Astra. Ako to nije namerno, lead upisuje zamenu na karticu (ili Luka ponavlja kapiju na Fable-u).

**Vreme (pravilo 5):** 2026-12-06 04:58. Do roka 12:00 ostaje 7 h 02 min. Do roka taska (11:00) ostaje 6 h, a do kraja nove izrade (09:00) 4 h.

**Šta sam pročitao:** `task.md` i `luka.md` ovog taska. `luka.md` je prazan. Iz `00-init/task.md` sam pročitao odeljke na koje upućuje intake, plus „Šta su rekli organizator i mentori", „Odgovori organizatora…", „Novi odgovori organizatora…" i „Odgovori na 22–24". Pročitao sam i `postavka.md`, `TASKS.md`, postojeće fajlove u `prezentacija/` i `docs/ugovor.md` na `origin/main` (samo grep). `gpt-pass.md` nisam otvarao.

**Stanje zavisnosti u 04:58 (iz `TASKS.md`; može da kasni za karticama):** 04 je u fazi 1, a rok mu je bio 04:00. 05 i 07 su u intake-u, a 06 je u ranom delu. Izrada kasni oko sat vremena ili više. Na tome stoji sve što sledi.

---

Odluke koje vidim:

1. **Koji nastup tok pokriva.** Postoje dva kruga. Prvi je obilazak stolova i on je kapija: bez njega finala nema. Drugi je nastup pred svima. „Demo od 5 do 10 minuta" nije vezan ni za jedan od njih. Za stolom žiri sam igra na telefonu, a pred salom telefon člana žirija niko ne vidi, i oprema za binu je `unknown`. **Preporuka:** jedan kostur u dve dužine. Kratka verzija za sto (žiri igra odmah, a Air pokazujemo kad ga traže) je podskup pune verzije.
2. **Air walkthrough je u toku uvek.** Postavka (A, `verified locally`) kaže da se projekat bez njega ne boduje. Organizatori su usmeno (`user assertion`) rekli da sesije gledaju posle i da to nije deo demoa. Ako ga uključimo, košta 60 do 90 s. Ako ga izostavimo, rizikujemo nula bodova. **Preporuka:** uvek je u toku, na fiksnom mestu. Otvara se stvarna sesija u Air-u na Lukinom laptopu: zahtev, izmena, greška koju smo uhvatili, provera. Slike u `prezentacija/air/` su samo rezerva.
3. **Gde se gasi server.** Ako ugasimo javni server, na kome žiri igra, to je jak dokaz. Ali ako se ne podigne, pada i ostatak demoa. Lokalna kopija je bezbedna, ali ne dokazuje ništa o serveru sa kog telefoni igraju. **Preporuka:** gasi se javni server. To je poslednji segment pred Air, jer Air ne zavisi od servera. Dokaz nije reč „restartovali smo", nego tri stvari iz `GET /api/op/state`: `restarts` poraste za jedan, `startedSecAgo` krene od nule, a tabela na iPad-u je ista pre i posle. Runda koja je bila u toku stigne na tabelu. U repou već postoji `deploy/kill-test.mjs`. Nisam proveravao da li odgovara ovoj nameni.
4. **Šta je dokaz za svako merilo** (ovo je potreban dokaz, a ne gotov tok):
   - *Technical Execution (25%):* restart bez gubitka, sa brojevima iz tačke 3. Ako task 06 isporuči `tools/load`, ide i jedan broj izmeren na verziji koja se pokazuje. Ako postoji red čekanja bez mreže, i režim aviona na telefonu usred runde (bonus za rad bez interneta). Taj segment nije u kriterijumu 2; to je predlog.
   - *Gameplay (25%):* član žirija skenira QR i povuče prvi potez bez objašnjenja. Merimo vreme do prvog poteza (cilj iz `00-init` je ispod 15 s). Kula na iPad-u pokazuje da se igra gleda.
   - *Air (15%):* walkthrough iz tačke 2 i pet poslatih sesija, među njima bar jedna sa više agenata i poređenjem rezultata.
   - *Operator (15%):* netehnička osoba radi start, promenu podešavanja i reset na iPad-u, a statistika se vidi. Najbolje je da to radi član žirija, a ne onaj ko je pravio.
   - *Booth fit (10%):* trajanje runde izmereno na probama, a ne pretpostavljeno. Kotlin kapije i ekran sa pitanjem za čoveka sa štanda.
   - *Presentation (10%):* sam demo koji radi, i rečenica „ovako ovo izgleda na štandu".
5. **Svaki segment nosi svoj commit i svoju rezervu.** U `demo-tok.md` uz svaki segment piše: na kom objavljenom commit-u je proveren, ko ga izvodi, šta je pripremljeno (pravilo 3) i šta radimo kad ne radi. Kad segment ne radi, imamo dve mogućnosti: snimak kao rezervu, ili sečenje Lukinom odlukom po R5, pa kriterijum 2 otpada za taj segment.
6. **„Operater menja paket" zavisi od nečega što se može iseći.** Paket „agenti i Air" je četvrti na listi za sečenje. U primeru `GET /api/op/state` u ugovoru postoji samo paket `kotlin`. Ako drugi paket ne stigne, ovaj segment nema šta da pokaže.
7. **Pravilo za izbor pet sesija:** (a) sesija je vođena u Air-u i može da se izveze sa laptopa na kome je; (b) agent je u njoj radio na igri ili doneo odluku koju igra koristi; (c) u njoj se vidi čovek koji ispravlja smer običnim rečima, a ne samo kapija; (d) završava se proverom koja prolazi; (e) zatvorena je dovoljno rano da stigne do slanja; (f) prošla je sken tajni. Pet sesija zajedno pokriva pregled, usmeravanje, više agenata i poređenje rezultata. `reveal` sesija u kojoj lead poredi dva nezavisna sealed pass-a je bukvalno „poređenje rezultata više agenata".
8. **Spisak „šta je rađeno u Air-u, a šta drugim alatom"** (pravilo 4) treba da postoji pre probe, jer je to pitanje 11 iz `pitanja-ziri.md`. Primeri koji verovatno nisu u Air-u: Gemini preko `agy`, deep research izveštaji. To nisam proverio.
9. **Šta sme da bude pripremljeno:** iPad je otvoren na ekranu za iPad, QR je odštampan, drugi telefon je već u igri radi skeniranja za oživljavanje, a rezervni telefon čeka za člana žirija čiji telefon ne otvori igru. Šta ne sme: tabela ili statistika koju izdajemo za stvarnu upotrebu. Ako je tabela napunjena noćnim probama, to kažemo.
10. **Postojeći fajlovi u `prezentacija/`** (od 2026-12-05 01:22) prave slajdove. Slajdovi su sada non-goal, pa `napravi.py` i `.pptx` ne koristimo. Iz `prica-i-demo.md` uzimamo samo redosled priče. `pitanja-ziri.md` vredi popuniti za pitanja 2, 3, 7 i 11, jer posle demoa idu pitanja. To nije u acceptance kriterijumima.

Najvažnija pretpostavka:
Da će do oko 09:00 na javnoj adresi raditi objavljena verzija sa svih pet obaveznih segmenata: igra sa kapijama na telefonu, pad i oživljavanje skeniranjem, restart bez gubitka, promena paketa i ekran za iPad. Samo tada tok pišemo i probamo na stvarnoj verziji, a ne po grafu. Kad nova izrada stane u 09:00, za proveru segmenata, probu naglas, snimke, slanje sesija i predaju ostaje oko dva sata (09:00–11:00). U 04:58 je 04 i dalje u fazi 1.

Najverovatniji način na koji ovo pukne:
`demo-tok.md` se piše po grafu, a prva proba na objavljenoj verziji dođe tek posle 10:00. Tada se vidi da jedan od segmenata koji zavise od 05, 06 ili 07 ne radi ili ne postoji. Najverovatnije je to oživljavanje skeniranjem (poslednje na listi za sečenje, ali najkompleksnije) ili promena paketa (drugi paket se može iseći). Za popravku i drugu probu tada nema vremena, pa demo uživo ide putem koji niko nije prošao do kraja.

Jedan test ili provera koji bi to razlikovao:
Suva proba na objavljenom commit-u u fiksno vreme. Predlažem 09:00, a delimično i ranije, čim 04 objavi igru. Pet segmenata ide jednom, redom, telefonom koji nije razvojni (pozajmljeni iPhone). Za svaki segment se u `demo-tok.md` upiše `radi`, `ne radi` ili `ne postoji`, uz commit iz `deploy/status` i vreme. Tok se zaključava samo od segmenata koji su prošli. Za ostale Luka bira između snimka i sečenja. Ako je u 09:00 ishod „5 od 5", pretpostavka je potvrđena. Ako je ishod „3 od 5" ili manje, pretpostavka je pala i tok se odmah sužava.

Sigurnost (za prethodna dva reda): med. Kašnjenje taska 04 je činjenica iz indeksa. Da li 05, 06 i 07 nadoknade kašnjenje do 09:00, ne znam.

Deep — okidač i razlog, ili "ne":
**Da, dva okidača.**
1. **Jaka zavisnost od korisnika, kasni signal i slab oracle.** Pravi signal je reakcija žirija, a stiže posle roka. Jedina zamena pre toga su proba i štoperica. Elementi: checkpoint-i sa pet polja (suva proba u tački „test" iznad je prvi), checkpoint sa Lukom posle prve suve probe, i generalna proba kao „prva stvarna upotreba".
2. **Nepovratno, tajne i lični podaci.** Slanje pet sesija i predaja rada su spoljni koraci koji se ne vraćaju. Logovi sesija ovog projekta su čitali `deploy/`, ugovor sa ključem operatera i HMAC tajnom servera, adresu i pristup serveru, a mogu da nose i imena i imejl adrese članova. Ako predaja traži javan repo, isto važi za istoriju repoa. Elementi: rollout kapija pre slanja (sken tajni nad svakim izvezenim logom, pa Luka odobrava) i security fokus u zasebnom pozivu. Predlažem da se falsifier ograniči na jedno pitanje, „da li išta što šaljemo curi tajnu", da ostane jeftin. Da li `deploy/scan-secrets.mjs` može da se pusti nad logovima, nisam proverio.

Nije okidač: „više razumnih alternativa" za izbor pet sesija. Pravilo iz tačke 7 je dovoljno objektivno, a `recommend` bi uzeo vreme koje nemamo.

Pitanja za Luku:
1. Da li `demo-tok.md` pokriva i obilazak stolova (prvi krug, kapija za finale) ili samo nastup pred svima? **Preporuka:** oba, iz istog kostura; verzija za sto je kraća i žiri u njoj odmah igra.
2. Ko govori, ko gasi server, a ko radi deo sa operaterom? **Preporuka:** govori Luka, sa svog laptopa. Server gasi kaludev, jer su server i alat njegovi. iPad za deo sa operaterom dajemo članu žirija, a ako neće, radi Jana. Na pitanje o nekom delu odgovara onaj ko ga je pravio.
3. Gasimo li javni server, na kome žiri igra, ili lokalnu kopiju? **Preporuka:** javni, kao poslednji segment pre Air-a, sa `restarts` +1 i istom tabelom pre i posle.
4. Ako paket „agenti i Air" bude isečen, šta pokazuje segment „operater menja paket"? **Preporuka:** operater menja težinu i ime događaja i radi reset, a kriterijum 2 se za taj deo sužava tvojom odlukom.
5. Da li odmah, jednom porukom, pitaš organizatora: kako se predaje rad, kako se šalju sesije, kako se potvrđuje prijem, i kada žiri kreće među stolove? **Preporuka:** da, sada. Od vremena dolaska žirija zavisi da li proba i snimci mogu da idu i posle 12:00, ili sve mora pre roka.
6. Da li pozajmljeni iPhone proba igru čim je 04 objavi, a ne tek na generalnoj probi? **Preporuka:** da. Greška koja se pojavi samo na iOS-u, a otkrije se posle 09:00, više ne može da se popravi.

---

**Ostali načini pucanja (kraće, za `reveal`):**

- **Usmeravanje se u logu ne vidi.** Naše sesije se pokreću kapijama (`continue 05`), a Lukini odgovori su često u `luka.md`, van loga. Žiri može da vidi agenta koji sve radi sam, a merilo traži suprotno („review and steer rather than accept everything"). *Provera:* za svaku sesiju-kandidata izbroj poruke člana koje menjaju smer i nisu kapija ni „da". Uzimaju se sesije sa bar dve takve poruke i jednim nalazom pregleda koji je ispravljen.
- **Izvoz ne radi kod dva člana.** Slanje je probano (tako piše u `00-init`), ali ne znam na kom laptopu, ni da li ga Jana i kaludev mogu da urade za svoje sesije. *Provera:* do 08:00 svako od troje izveze jednu svoju sesiju.
- **Telefon člana žirija ne otvori igru** (prijava na Wi-Fi, korporativni telefon, iOS). Prvi segment tada pada već u prvoj sekundi. *Rezerva:* pripremljen telefon, i na kartici piše da je pripremljen.
- **Previše dug demo.** Deset minuta je gornja granica, a posle idu pitanja. *Predlog:* ciljamo oko 6 minuta na štoperici, da kašnjenje segmenta ne probije 10.
- **Slike u `prezentacija/air/` se prave ponovnim izvođenjem.** To zabranjuje pravilo 4. *Pravilo:* slika se pravi iz sačuvane istorije sesije, ne ponovnim pokretanjem.

SEALED_READY 09

---

## Framing diff — 09

*Lead: Claude (Opus), 2026-12-06 05:30. Drugi pass je Gemini-jev (`gemini-pass.md`), kao zamena za GPT. Novi ulazi posle oba sealed pass-a: Lukina poruka iz 05:17 (doslovno u `task.md`, `Relayed human input`).*

Odluke koje smo videli obojica:
- Jedan kostur toka u dve dužine: za stolom (prvi krug, kapija za finale) i pred svima.
- Rezerva za svaku stavku kriterijuma 2 koja može da ne stigne (drugi paket, oživljavanje), i sečenje po R5 Lukinom odlukom.
- Gašenje servera uživo: na kom serveru, ko ga gasi, kako bezbedno.
- Pet sesija: izbor, šta je rađeno van Air-a, sken tajni pre slanja.
- Uloge, i ko odgovara na koja pitanja (odgovara autor dela).
- Šta sme da bude pripremljeno (pravilo 3).
- Pozajmljeni iPhone ide ranije, a ne tek na generalnoj probi.
- Pitanje organizatoru o predaji. Luka je delimično odgovorio u 05:17: Google forma, link na javan GitHub i najviše pet logova, rok 11:15.
- Deep, sa ista dva okidača: (1) slab oracle, kasni signal i zavisnost od žirija; (2) nepovratno i tajne.

Odluke koje sam video samo ja:
- Air walkthrough je u toku uvek. Postavka (A) se tu razlikuje od usmene reči organizatora (`user assertion`). Gemini ga podrazumeva u jezgru, ali razliku ne imenuje.
- Dokaz za restart: `restarts` poraste za jedan i `startedSecAgo` krene od nule (`GET /api/op/state`, ugovor), a tabela je ista pre i posle.
- Svaki segment u toku nosi commit na kom je proveren i svoju rezervu.
- **Usmeravanje se ne vidi u logu** sesije koja ide kapijama, jer su Lukini odgovori u `luka.md` i na karticama. Javan repo stanja to rešava (pitanje 2 na kartici): kartice, nalazi pregleda i Lukine odluke su tamo.
- Stari fajlovi za slajdove u `prezentacija/` se ne koriste.
- Ciljamo oko 6 minuta.

Odluke koje je video samo drugi model:
- **iPad-a nema; ekran štanda je MacBook.** Proverio sam: `decisions.md`, odluka taska 02. Moj pass je računao na iPad, i tu je Gemini u pravu. Menja se postavka uređaja.
- **Server deli Caddy sa produkcionim AutoServisX-om.** Proverio sam: `decisions.md`, odluka taska 03. Gasi se samo kontejner `hakaton-game`, i to proverenom komandom.
- Telefon žirija mora da ima učitanu igru pre gašenja. Oporavak kroz Cloudflare treba izmeriti.
- Mobilni hotspot kao rezerva za mrežu.
- Jezik. UI i paketi su na engleskom; proverio sam, `decisions.md`, odluka taska 08. Gemini predlaže da i govor bude na engleskom dok organizator ne potvrdi. U `00-init` piše da je organizator rekao „najverovatnije srpski". **Lead odlučuje: govor na srpskom, UI na engleskom.** Lako se vraća.
- Predaju vodi jedan čovek.
- Treći okidač: sveže spoljno znanje (izvoz sesija iz Air-a, način predaje). Važi; element je jeftin, izvoz jedne sesije po laptopu.
- **Ranije provere:** popis sesija do 06:00 i proba celog puta do 08:30. To je bolje od moje probe u 09:00, jer ostaje vreme za popravku pre zamrzavanja. Usvajam: izvoz do 06:30, proba puta najkasnije u 08:30, a suva proba na zamrznutom commit-u u 09:00.

Zajedničke pretpostavke koje nijedan nije dokazao:
1. **Ceo sistem radi na javnoj adresi oko 09:00.** *Račun:* 04 je trebalo da se zatvori u 04:00, a u 05:21 je u fazi 2 (pregled). Izrada 05 je planirana od 04:00 do 08:30, što je 4 h 30 min. Ako se 04 zatvori oko 06:00, a 05 zadrži kraj u 08:30, za izradu ostaje 2 h 30 min, 44% manje. Ako zadrži obim, kraj pada oko 10:30: posle zamrzavanja u 09:00, usred pripreme za predaju. Luka je rekao da se do 08:00 ništa ne seče, pa je **08:00 checkpoint sa Lukom**.
2. **Faza 3 staje u vreme do roka.** *Račun:* sa rokom u 11:15, faza 3 ima 75 minuta (10:00–11:15). Moja procena, nemerena: proba naglas sa postavkom oko 20 min · snimci za rezervu oko 10 · izvoz pet logova, sken tajni i odobrenje oko 30 · javni repoi, sken istorije i link u README-u oko 20 · forma i potvrda oko 5. Zbir je oko 85 minuta, više od 75. *Zaključak:* sken istorije oba repoa, izbor sesija i izvoz već zatvorenih sesija prelaze u fazu 2. U fazi 3 ostaju proba, snimci, poslednje sesije i forma.
3. **Demo staje u 5 do 10 minuta.** *Račun:* uvod 20 s · žiri igra, od QR-a do kraja runde, oko 90 s · pad i oživljavanje oko 30 s · gašenje i restart oko 60 s · operater oko 30 s · Air 60 do 90 s · kraj 30 s. Ukupno 5 min 20 s do 5 min 50 s, pa do 10 minuta ostaje oko 4 minuta. Oporavak iza Cloudflare-a nije meren; ako traje duže od oko 30 s, segment se produžava.
4. **Sesije za slanje postoje u Air-u na tri laptopa i mogu da se izvezu u obliku koji forma prima.** Delimično znamo: forma prima najviše pet logova, a u `00-init` piše „slanje je probano i radi", ali ne piše na kom laptopu.
5. **Član žirija ima telefon koji otvori igru**, preko Wi-Fi-ja sale ili mobilnih podataka. Nije provereno; rezerva je naš telefon.
6. **Kada žiri dolazi.** Nijedan pass to ne zna. Od toga zavisi da li proba i snimci smeju da idu i posle 11:15. Pitanje 3 na kartici.

---

## Continue — 09, obrada challenge-a i falsifier-a (2026-12-06 06:27)

*Gemini, `gemini-pass.md`, „Challenge — 09", `CHALLENGE_READY 09`. Svaku činjeničnu tvrdnju sam proverio u repou pre odluke: `docs/ugovor.md` na `origin/task/04-najtanji-put` (redovi 401–411 za regruta, 146 i 473 za `bankRequired`, 681 i 724 za `/healthz` sa `commit`), `deploy/README.md` i `deploy/kill-test.mjs` (red 22 za udvostručen razmak, red 65 za komandu) i `deploy/scan-secrets.mjs` (red 31: čita samo `.env.example`; red 89: preskače binarne fajlove). Sve tvrdnje stoje.*

| # | Nalaz (ozbiljnost) | Odluka | Gde je primenjeno |
|---|---|---|---|
| 1 | Regrut mora da bude nov identitet (`not_new`) i da preživi 900 koraka (high) | Primenjeno. Na stolu je regrut drugi član žirija, pa je identitet sam po sebi nov i to pokazuje i „dovedi prijatelja". Rezerva je telefon tima sa obrisanim identitetom pre svake probe. Na bini su regruti iz publike. Segment traje 45 s. Na K2 se proveravaju dva uzastopna oživljavanja na istom telefonu, sa brisanjem identiteta između njih. | plan, red 3; K2; `demo-tok.md` |
| 2 | Nema gotove komande za samopodizanje; `docker stop` i `docker kill` je ne podižu (high) | Primenjeno. U `demo-tok.md` je doslovna komanda iz `deploy/kill-test.mjs:65`, ili `tools/crash` iz taska 06 ako stigne i prođe K2. `docker stop` i `docker kill` su zabranjeni. Između dva gašenja mora da prođe bar 12 s. | plan, red 5; K2; `demo-tok.md` |
| 3 | Uz `bankRequired: true` rezultat ne ide na tabelu bez upisa (high) | Primenjeno, kao odluka lead-a: za demo je unapred podešeno `bankRequired: false`, i to piše među pripremljenim (pravilo 3). Ako upis postoji i prođe K2, član žirija ga za stolom pokaže jednom (10 s). | plan, redovi 2 i 5; `demo-tok.md` |
| 4 | Sken tajni ima slepe tačke i preskače slike (high) | Primenjeno. Uz skriptu ide dopunska pretraga za `HAKATON_SSH`, IP adresu servera, `X-Display-Key` i `#k=`. kaludev na svom računaru proverava da nijedna stvarna vrednost iz `/srv/hakaton/.env` nije u pet logova ni u repoima. Svaku sliku iz `prezentacija/air/` čovek pregleda rukom. Sken pokreće svaki član na svom laptopu, nad svojim sesijama. | Faza 1, korak 5; K4 |
| 5 | Bezbednosni pregled je pre poslednjih logova; `review 09` nije u rasporedu (medium) | Primenjeno. README prelazi u fazu 2 (čim se 04 zatvori), a bezbednosni pregled u fazu 3, posle poslednjih logova (10:15–10:35). `review 09` sa `Opseg: faza 2` ide posle K3, a `review 09` sa `Opseg: završni` posle K5. | Faze 2 i 3 |
| 6 | Verzija za sto izostavlja Air walkthrough (high) | Primenjeno. Ovo je bila moja greška: moja sopstvena odluka 2 iz sealed pass-a kaže „uvek je u toku". Za stolom je Air obavezan, 30 do 45 s, i ne čeka da žiri pita. | plan, verzija za sto; `demo-tok.md` |
| 7 | Sitne rupe: (a) kriterijum 4 nema proveru · (b) K2 navodi samo 04 i 06 · (c) `/healthz` · (d) saglasnost mora da pokrije putanje AutoServisX-a i imejl adrese u oba repoa; rok 12:00 u pravilu 5 (medium) | Primenjeno sve. K2 je podeljen na K2a (04 i 06 objavljeni) i K2b (ceo put, posle spajanja 05, 07 i 08, najkasnije 08:45). U pravilo 5 ovog intake-a dodata je napomena o roku. | K2, K3, K4; intake |

**Falsifier:** sva četiri načina pucanja pokrivaju se gornjim izmenama. Dodato je: (1) posle događaja kaludev menja `OPERATOR_KEY` i `EVENT_SECRET` (ili gasi sve po `deploy/teardown.md`), jer javan repo i logovi ostaju zauvek; (2) na K1 se otvara forma i beleži tip svakog polja, dozvoljeni oblik i veličina fajla, da li traži link na profil ili na repo, i da li šalje potvrdu i dozvoljava izmenu; (3) oba repoa se zakače (pin) na profilu; (4) na K5 se vežba prelaz na telefon tima za najviše 5 s.

**Lukin dodatak (06:20): u finalu igra i publika.** Primenjeno kao „verzija za binu". Publika skenira QR sa velikog ekrana i igra od početka, a kula i tabela se pune dok traju ostali segmenti. Oživljavanje ide preko komšije iz publike, pa su regruti sami po sebi novi. Server se gasi dok igra cela publika. To je najjači dokaz za „mnogo igrača" i „restart bez gubitka", ali i najskuplji pad, jer se vidi pred svima. Zato su uslovi:
- `tools/load` sa brojem igrača bar kolikom publikom očekujemo, izmeren na verziji koja se pokazuje;
- ekran na bini na koji ide MacBook (`unknown`, pitanje za organizatora);
- QR i kratka adresa dovoljno veliki da se čitaju iz sale.
Ako bilo šta od toga ne stoji, na bini igra samo član žirija, kao za stolom.
