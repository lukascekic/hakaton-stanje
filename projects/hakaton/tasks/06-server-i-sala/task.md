## Za Luku — 2026-12-06 04:10 (task vodi kaludev)

**Do roka: 7 h 50 min.** Plan je napisan. Izrada servera kreće kad grana taska 04 prođe provere 2 i 3, po njegovom planu oko 06:05. Do 09:00 tada ostaje 2 h 55 min: staju faza 1 i oživljavanje bez rezerve, upis ne staje.

**Upisano tvoje „sve po preporuki" (oko 04:00):** okvir prihvaćen · bezbednost suženo, upisano u `decisions.md` · red i sečenje prihvaćeni.

**Odlučio lead (lako se vraća; razlozi u `claude-pass.md`, „Continue — 06"):** obrada komande je jedna sinhrona funkcija, bez čekanja između provere i upisa · sat server dobija spolja, bez novog probnog prekidača · dobitnika sata čitanja računaju, a upisuje ga prva komanda posle granice · service worker pri instalaciji sam preuzima fajlove igre · pravila sale su čiste funkcije sa testovima iz ugovora · vreme na serveru se čita iz dnevnika servera · server staje pri pokretanju ako u tabeli nađe vrstu događaja koju ne poznaje.

Stanje: `plan` — plan i checkpoint-i su napisani i čekaju `challenge 06`.
Od poslednjeg puta: Napisan je plan: šta se zatiče iz taska 04 i šta se dodaje, deset odluka, predlog interfejsa za pitanje 8, četiri faze, provere po kriterijumu, puštanje i vraćanje, rizici, vremena. · Proverena je dokumentacija za SQLite, `node:sqlite` i service worker. · I ovu kapiju je radio Fable 5.2, jer je stigla u ovu sesiju; upisan je kao lead. Ako hoćeš Opus, reci, i nastavlja iz fajlova.

**Šta ti radiš sada, ovim redom:**

1. Pošalji Codex-u (Sol): `challenge 06`.
2. Proba Cloudflare-a iz sale: komanda je u odeljku „Checkpoints", K-0. Prvo mali prolaz (`R=10 S=20`), pa pun (`R=62 S=60`). Nalepi oba izlaza.
3. Prenesi Luki pitanja 2, 8, 11 i 12.
4. Kartica taska 04, pitanje 14, čeka tvoju reč: sme li task 04 da piše `deploy/Dockerfile` za pravu igru.

Pitanja (doslovno):

2. [Claude] Da li se „nov igrač" za regruta računa unutar tekućeg događaja ili zauvek? Ugovor to ne kaže, pa je ovo pitanje za Luku kao vlasnika ugovora. Preporuka: unutar tekućeg događaja. Tada reset pred demo vraća svim telefonima pravo da ožive. Za probu na dva telefona drugi telefon svaki put otvara privatni prozor. *Lead: još čeka Luku. Plan radi po preporuci.*
8. [Gemini] **Interni ugovor između `client/src/net|hall` (06) i `client/src/game|ui` (05):** Da li taj TypeScript interfejs (zamrzavanje/nastavak runde, regrutska misija, statusi slanja) postavlja task 04 u kosturu, ili ga definišemo na početku plana 06 sa Lukom? *Preporuka:* **Postaviti minimalni interfejs već u tasku 04** (koji 06 ionako čeka za izradu), da 05 i 06 ne bi razišli interfejse dok rade uporedo. *Lead: još čeka Luku. Predlog je u planu, „Predlog interfejsa u klijentu".*
11. [Claude] Za Luku: sme li task 06 da napravi granu već od kostura taska 04, samo za nove fajlove u `tools/` i `server/`, i da je posle provera 2 i 3 prebaci na vrh njegove grane? Preporuka: da. Tako pravila sale i provere nastaju pre 06:05.
12. [Claude] Za Luku: da li nalog `04-2` kaže da su tri operacije čuvanja sinhrone, bez `Promise`? Preporuka: da. Od toga zavisi da se dve radnje ne preteknu između provere i upisa.
13. [Claude] Da li ti izvršavaš nalog `04-2` (server) kad stigne, oko 04:35? Tvoj folder je tada zauzet do oko 05:35, pa rani deo iz pitanja 11 otpada. Preporuka: da, ako te Luka pita, jer task 04 čekaju svi.

Odluke: nema novih.

Posle tvog odgovora: nalaze iz `challenge 06` primenjujem na plan ili osporavam, pre ijednog reda koda. Ishod K-0 upisujem u checkpoint.
Sledeća kapija: `challenge 06` → GPT (Sol), odmah. Kad Sol završi: `continue 06` → Claude (Fable, ova sesija), uz izlaz K-0 i Lukine odgovore ako su stigli.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 06-server-i-sala

**Tip:** software
**Status:** plan — čeka `challenge 06`
**Oznaka:** Deep — okidači: istovremeni zahtevi i stanje koje preživljava restart: I1, I2 i I9, kriterijumi 1, 3, 5 i 7 (oba pass-a) · ugovor u upotrebi, veliki domet: `server/` troše taskovi 05 i 07, a ovaj task prvi izvršava četiri nepotvrđene ispravke iz `Deferred` taska 01 (oba) · slab oracle i kasni signal: kriterijumi 6 i 7 su ručna proba, iPhone-a nema (oba) · tajne i bezbednost: ključ operatera, ključ prikaza, `EVENT_SECRET` (Gemini u punoj meri; Claude ga zove slabim i pita, odluka B) · sveže spoljno znanje: `node:sqlite` u Node-u 24, service worker u Safari-ju (Claude). `decisions.md` nema odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable 5.2) · **Reviewer:** GPT (Sol) — u grafu i po Lukinoj reči od 03:00 lead je bio Claude (Opus); kaludev je `reveal 06` i `continue 06` poslao u Fable sesiju na svom računaru, pošto mu je oba puta napisano da kartica imenuje Opus (`Relayed human input`). Da je to izbor modela je čitanje lead-a, a ne kaludev-ova reč.
**Autor okvira:** Claude (Fable 5.2) — sealed pass na Lukinom računaru, `reveal 06` na kaludev-ovom, 2026-12-06 03:40. **Autor plana:** Claude (Fable 5.2), 2026-12-06 04:10; `challenge 06` zato radi GPT (Sol). **Autor isporuke:** upisuje se kad izrada počne; `tools/verify` i testove P2 piše Sol, pa `review 06` za njih ne radi Sol sam nad svojim kodom.
**Zamena:** Gemini za GPT — sealed, pass je pokrenut u Antigravity-ju umesto kod kaludev-a (Lukina reč, `Relayed human input`), 2026-12-06. Važi samo za sealed; nastavak rade Opus i Sol.
**Autor sealed pass-a u `claude-pass.md`:** Claude Fable 5.2, na Lukinom računaru; lead od `reveal 06` je Claude (Opus) kod kaludev-a.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** kaludev
**Otvoren:** 2026-12-05 23:38
**Dira:** `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js`. Dopunjeno u `continue 06`, uz kaludev-ovo odobrenje okvira: `tools/load` i `tools/verify`, i proširenje `tools/kill`. `tools/match` i prva verzija `tools/kill` pripadaju tasku 04.
**Zavisi od:** 01 (ugovor) za sealed pass; 04 (najtanji put) za izradu
**Sesija za slanje:** kandidat — proba gašenja servera usred slanja rundi
**Next step:** plan je napisan (2026-12-06 04:10), u odeljku „Plan"; checkpoint-i su u odeljku „Checkpoints". Sledi `challenge 06` → GPT (Sol), sa falsifier-om u istom pozivu. Zatim `continue 06` → Claude (Fable 5.2, sesija na kaludev-ovom računaru): nalazi se primenjuju na plan, pa faza 1 kad grana taska 04 prođe provere 2 i 3 (po planu taska 04 oko 06:05). K-0 može odmah i pokreće ga kaludev. Luka još nije odgovorio na pitanja 2, 8, 11 i 12. Ugovor po kom se radi: nacrt 5, `0b82a61`, i verzija 2 kad je task 04 objavi.

### Aktivirani elementi

*Upisao `reveal 06`, 2026-12-06 03:40, iz okidača koje imenuju sealed pass-ovi (Claude i Gemini). Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-06, oba pass-a |
| Onaj ko vodi task odobrava okvir | Deep, uvek | da — kaludev, 2026-12-06 oko 04:00, „sve po preporuki" |
| Plan sa fazama (granice, invarijante, testovi, puštanje i vraćanje, checkpoint-i, rizici), pa `challenge 06` → GPT (Sol) | događaj: isporuka je softver i ima faze | plan: da, 04:10 · `challenge`: čeka se |
| Falsifier, u istom pozivu sa `challenge 06` | okidač: istovremeni zahtevi (oba). Zaseban poziv zbog bezbednosti je odbio kaludev (odluka B, `decisions.md`) | čeka se, uz `challenge 06` |
| Review, fokus ugovor i invarijante: I1, I2, I3, I4, I9 i I10, četiri ispravke iz `Deferred` taska 01, i tabela „urađeno · isečeno · još nije urađeno" po putanji ugovora | okidač: ugovor u upotrebi, veliki domet (oba) | |
| Review, fokus ispravnost podataka, u zasebnom pozivu. U njega ulaze i četiri provere bezbednosti iz odluke B: ključ na svakoj putanji panela, ključ pre sačuvanog ishoda, potpis opisa runde, ključevi van adrese i dnevnika | okidači: istovremeni zahtevi (oba); tajne i bezbednost, suženo (odluka B) | |
| Kapija puštanja: kaludev odobrava prvu objavu servera ovog taska na javnu adresu. Uslovi: isti volumen i ista `EVENT_SECRET`, šta biva sa probnim događajima, na koju verziju se vraća | okidači: istovremeni zahtevi, ugovor u upotrebi, bezbednost | |
| Checkpoint-i u pet polja na granicama rizika: saobraćaj sale kroz Cloudflare · kraj faze 1, sa P1, P2 i P3 u kontejneru · oživljavanje na dva telefona · upis | okidač: slab oracle, kasni signal (oba) | napisani: K-0 do K-3 u odeljku „Checkpoints"; nijedan još nije izvršen |
| Rani prototip: oživljavanje na dva telefona sa golim skakačem, čim proradi | okidač: kasni signal (Claude) | u K-2 |
| Checkpoint „prva stvarna upotreba": dva telefona preko javne adrese (C3 iz `00-init/task.md`, 08:00 do 09:00) | okidači: slab oracle, zavisnost od korisnika (oba) | u K-2 |
| Ciljana provera zvanične dokumentacije: trajnost upisa u SQLite-u i `node:sqlite` u Node-u 24 · service worker pri prvoj poseti | okidač: sveže spoljno znanje (Claude). Deep research nije predložen | da — 04:05, `claude-pass.md`, „Continue — 06". Za Safari posebno nije nađeno ništa |
| `tools/verify` i testove P2 piše model koji nije pisao server (Sol) | događaj: izrada sa čvrstom proverom (oba; arhitektura, odeljak 7) | |

*Falsifier: `isti poziv`, sa `challenge 06`. Zaseban poziv je odbijen odlukom B (kaludev, `decisions.md`).*

*Nije aktivirano:* `recommend` (nijedan pass ne imenuje više razumnih alternativa) · unakrsno ispitivanje (u poređenju pass-ova nema materijalnog neslaganja) · deep research · teach-back · provera migracije i zastarevanja.

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Server koji izdrži salu i gašenje, i sloj za salu od kraja do kraja: oživljavanje regrutom i upis rezultata na štandu. Ugovor se u ovom tasku ne menja; ako mora, to se vraća tasku 01.

### Acceptance kriterijumi

1. Skripta pošalje 200 rundi, usred slanja proces dobije `kill -9`, pa se podigne. Nijedna potvrđena runda nije izgubljena ni udvojena.
2. Runda sa izmenjenim rezultatom ili izmenjenim potezima biva odbijena, onako kako je odlučio task 01 (test).
3. Skripta sa 30 klijenata uporedo: 95% odgovora stiže za manje od 300 ms, mereno na serveru. Broj je na kartici.
4. Tabela sata: seme i tabela se menjaju na pun sat. U tabelu ulaze samo upisani rezultati.
5. Loša mreža: telefon rundu sačuva kod sebe i pošalje je kad se mreža vrati. Ista runda poslata dvaput upisuje se jednom. Test sa isključenom mrežom.
6. Bez mreže: već otvorena igra se pokreće i igra. Oživljavanje i upis tada čekaju mrežu, i to piše na ekranu.
7. Oživljavanje, na dva telefona: pad → QR → drugi telefon odigra bar 15 s → prvi nastavlja sa iste visine. Kod važi 10 minuta. Jedno oživljavanje po rundi. Isti uređaj ne može da oživi dvaput. Zamrznuta runda preživljava restart servera.
8. Upis: kod od tri sličice se menja na 60 s; važe tekući i prethodni. Pogrešan kod je odbijen. Pravi kod upisuje rezultat, koji se pojavi u podacima za iPad, i daje jedan život za sledeću rundu.
9. Putanje operatera, uz ključ: izbor paketa, prekidači za oživljavanje i obavezan upis, reset sata, statistika (igrači, runde, regruti, upisi po satu). Bez restarta servera.

### Non-goals

Izazov i „duh" (seče se prvi) · nalozi i lozinke igrača · podešavanje servera (task 03) · potpuna zaštita od igrača koji sam sebe oživi iz drugog browsera.

### Provera (oracle)

Automatski testovi za 1, 2, 4, 5, 8 i 9 · skripta opterećenja za 3 · ručna proba na dva telefona za 6 i 7.

### Faze

1. Server: tabela sata, odbijanje lažnih rundi, restart, loša mreža, putanje operatera. Checkpoint: kriterijumi 1 do 5 i 9.
2. Sala: oživljavanje, pa upis; ekrani u `client/src/hall/`. Checkpoint: kriterijumi 7 i 8 na dva telefona.

### Ograničenja

**Pravila dana** — doslovno iz `00-init/task.md`:

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

### Noseći ulazi

| Ulaz | Status |
|---|---|
| `docs/arhitektura.md` i `docs/ugovor.md` | referenced but unavailable — nastaju u tasku 01 |
| Server sa HTTPS-om i slanjem verzije | referenced but unavailable — nastaje u tasku 03 |
| Razrada sloja za salu | `00-init/task.md`, odeljak „Sloj „igra se u sali""; predlog lead-a taska 00, nivo 5 |
| Kašnjenje od sale do servera | unknown — meri task 03, pa kriterijum 3 |
| Igra radi u Safari-ju na iPhone-u i iPad-u | unknown — nemamo uređaj; Playwright WebKit, pa pozajmljen iPhone |

---

## Plan

*Autor plana: Claude (Fable 5.2), 2026-12-06 04:10. Radi se po ugovoru iz `main`, nacrt 5, `0b82a61`, i po verziji 2 čim je task 04 objavi. `challenge 06` radi GPT (Sol), sa falsifier-om u istom pozivu. Kod polazi od grane taska 04. Review ide po fazi; završni review pokriva ugovore između faza i acceptance, i samo on zatvara task.*

### Šta je odlučeno pre plana

- **kaludev (chat, oko 04:00; doslovno u „Relayed human input"):** sve po preporuci. To znači: okvir prihvaćen (A) · bezbednost suženo (B), upisano u `decisions.md` · red i sečenje prihvaćeni (C) · prag opterećenja po pitanju 7 · rani početak da.
- **Luka (kartica taska 04, 03:34):** taskovi 05, 06 i 07 smeju da krenu sa grane taska 04 čim provere 2 i 3 prođu na javnoj adresi. Plan taska 04 to procenjuje na oko 06:05.
- **Čeka Lukinu reč:** pitanje 2 („nov igrač" po događaju) i pitanje 8 (interfejs u klijentu). Plan radi po preporuci, a ta mesta nose oznaku ⟨Luka⟩. Nijedno ne zadržava fazu 1.

### Šta task 06 zatiče i šta dodaje

Levo je ono što plan taska 04 isporučuje („Rez po odeljku ugovora" u `04-najtanji-put/task.md`). Ako kostur stigne drugačiji, prvo se ispravlja ova tabela.

| Odeljak ugovora | Zatiče iz taska 04 | Dodaje task 06 | Faza |
|---|---|---|---|
| 1. Opšta pravila | tri zaglavlja, oblik greške, redosled obrade za `run`, učestalost runde | greške okvira u obliku ugovora (neispravan JSON, 404, 413) · učestalost za upis, položaj i oživljavanje · `FAULT_DROP_AFTER_COMMIT` | 1 |
| 2. Igrač | nadimak iz prve runde | `POST /api/player` | 1 |
| 4. Runda | `POST /api/run`, pravila tabele 1 do 4 i 6, `late` | `GET /api/table` · `hour_final` · sakrivanje · potez CONTINUE sa dozvolom | 1; CONTINUE u 2a |
| 5. Položaj za kulu | nema | `POST /api/pos`, `tower` | 1, poslednje |
| 6. Sloj za salu | isečeno prekidačima | četiri putanje oživljavanja i dozvole · `POST /api/bank`, kod, `life` | 2a · 2b |
| 7. Stranica za iPad | `GET /api/tablet` sa tabelom i rekordom | `tower`, `recruiters`, `bank.code` | uz 5 i 6 |
| 8. Panel operatera | `GET /api/op/state` | `PUT /api/op/settings`, `POST /api/op/reset`, `POST /api/op/hide`, `GET /api/op/players`, statistika | 1 |
| 11. Čuvanje na telefonu | `game.player` pod bravom, `game.round`, `game.pack.*`, `game.cmd.run:*` | `game.frozen.*`, `game.life.*`, komande sale | 2a · 2b |
| 12. Server iznutra | tabela događaja, `FAULT_EXIT_AFTER_COMMIT`, `/healthz` | `GET /api/op/export` · novi događaji | 1 |
| Rad bez mreže | čuvanje i ponovno slanje runde u `client/src/net/` | `client/public/sw.js` | 1 |

Invarijante koje ovaj task prvi sprovodi: I7 (service worker je dodatak) i I9 (nastavak samo uz dozvolu). I1, I2, I4 i I10 nasleđuje i proširuje na nove komande.

### Odluke plana

Sve se lako vraćaju. Razlozi i izvori su u `claude-pass.md`, „Continue — 06".

1. **Obrada komande je jedna sinhrona funkcija.** Od provere „da li je već prihvaćeno" do izmene memorije nema nijednog `await`. Tri operacije čuvanja ostaju bez `Promise`; `node:sqlite` je sinhron. Ako kostur taska 04 stigne sa asinhronim čuvanjem, to se ispravlja pre bilo čega drugog. Ovo je odgovor na najverovatniji lom iz oba pass-a.
2. **Čitanje koje upisuje ide istim putem.** Prvi `GET /api/round` upisuje `config_issued` i `pack_seen` u istom sinhronom koraku.
3. **Dobitnik sata.** Jedna funkcija na početku svake obrade komande i pri pokretanju upisuje `hour_final` za svaki sat kome je granica prošla. Čitanja (`table`, `tablet`, `op/state`) dobitnika računaju iz događaja pre granice i ništa ne upisuju. Oba puta daju isto, jer posle granice nijedna radnja ne ulazi u taj sat.
4. **Sat dolazi spolja.** Server pri pravljenju dobija funkciju sata. Testovi granice sata i koda za upis rade u procesu, sa pravim SQLite fajlom. Trećeg probnog prekidača nema.
5. **Trajnost upisa bira merenje.** Polazi se od podešavanja iz kostura. Ako upis obori prag, prelazi se na WAL sa `synchronous=NORMAL`: po dokumentaciji SQLite-a potvrđeno i tada preživljava pad procesa, a ne nestanak struje, što i ne tvrdimo.
6. **Greške okvira nose naš oblik.** Neispravan JSON, nepoznata putanja pod `/api` i preveliko telo dobijaju zaglavlja i telo iz ugovora, da telefon ne šalje istu rundu bez kraja.
7. **Service worker.** Pri instalaciji sam preuzima spisak fajlova koji nastaje pri gradnji, pa igra radi bez mreže i posle jedne jedine posete. Stranicu traži prvo sa mreže. Ne dira `/api`, `/content/`, `/tablet/`, `/operator/` ni `/healthz`. Registruje ga `client/src/net/`, i samo ako browser ima service worker.
8. **Pravila sale su čiste funkcije.** Prelazi oživljavanja, važenje dozvole i kod iz tajne i minuta su funkcije bez HTTP-a i bez čuvanja, sa testovima prepisanim iz tabela ugovora. Putanje su tanak sloj oko njih.
9. **Vreme na serveru se čita iz dnevnika servera** (trajanje ponavljanja, upisa i cele obrade). Ugovor se ne menja.
10. **„Nov igrač" se računa po događaju** ⟨Luka, pitanje 2⟩. Ako Luka kaže „zauvek", menja se jedan uslov i jedan test.

### Predlog interfejsa u klijentu ⟨Luka, pitanje 8⟩

Tri dodirne tačke između igre (task 05) i mreže i sale (task 06): početak runde, pad, kraj. Tipovi poruka dolaze iz `contract/`. Imena su predlog; važan je oblik.

```ts
// client/src/net — owner: task 06. Called by game/ui.
export function getPlayer(): Promise<{ playerId: string; nick: string; canRecruit: boolean }>;
export function getRound(): Promise<{ round: RoundRef; pack: Pack; config: Config; lives: Life[]; fromCache: boolean }>;
export function submitRun(run: RunRecord, onStatus: (s: SubmitStatus) => void): void; // stores first, then sends
export type SubmitStatus =
  | { kind: "stored" } | { kind: "not_stored" }          // "saved on phone" / "do not close the page"
  | { kind: "accepted"; result: RunResult } | { kind: "rejected"; code: string };
export function registerServiceWorker(): void;

// client/src/hall — owner: task 06. Called by game/ui.
export function onFall(fall: { round: RoundRef; runId: string; inputs: Input[]; fellAtStep: number; height: number },
                       host: HTMLElement): Promise<{ kind: "end" } | { kind: "continue"; permit: Permit }>;
export function frozenRun(): { round: RoundRef; runId: string; inputs: Input[]; fellAtStep: number } | null; // on page load
export function recruitMission(): { forNick: string; report(inputs: Input[], steps: number): Promise<"ready" | "not_alive"> } | null;
export function onRunAccepted(result: RunResult, host: HTMLElement): void; // offers the booth code entry
```

Šta radi igra: pri padu zove `onFall` i čeka. Na `continue` dodaje potez `[fellAtStep, 3, 0]` i nastavlja; na `end` završava. Na kraju runde zove `submitRun`, sa dozvolom ako je korišćena. Pri otvaranju stranice pita `frozenRun()` i, ako postoji, vraća rundu kroz `sim.restore`. Ekrane sale crta `hall/` u elementu koji dobije od igre. Dok ovaj interfejs ne uđe u kostur, `hall/` se razvija uz golog skakača iza iste tri funkcije.

### Faze

Unutar faze stavke idu ovim redom i seku se odozdo. Posle svake faze je checkpoint.

**Faza 0 — bez koda, odmah.** K-0, proba Cloudflare-a iz sale. `challenge 06`, pa primena nalaza na plan.

**Faza 1 — server.** Počinje kad grana taska 04 prođe provere 2 i 3. Grana `task/06-server-i-sala` nastaje od te grane.

1. `GET /api/table`, granica sata i `hour_final` (kriterijum 4).
2. `PUT /api/op/settings`, `POST /api/op/reset`, statistika u `GET /api/op/state` (kriterijum 9). Ovo čeka i panel taska 07.
3. `GET /api/op/export`, `FAULT_DROP_AFTER_COMMIT`, greške okvira (kriterijumi 1 i 5; izvoz treba i za `tools/verify`).
4. `tools/load` sa dva modela dolazaka, i `tools/kill` proširen na pet gašenja pod opterećenjem (kriterijumi 1 i 3).
5. `client/public/sw.js` i proba bez mreže (kriterijum 6).
6. `POST /api/player`, `POST /api/op/hide`, `GET /api/op/players`.
7. `POST /api/pos` i `tower`.

Uporedo, Sol piše `tools/verify` i testove P2. Checkpoint K-1. Zatim `review 06`, `Opseg: faza 1`, koji teče dok traje faza 2a.

**Faza 2a — oživljavanje.** Server: četiri putanje, isticanje posle 600 s, potez CONTINUE i potrošnja dozvole u `run_accepted`, ponašanje pri resetu. Klijent, u `client/src/hall/`: ekran pada sa QR kodom, čitanje na 2 s, `game.frozen.*`, povratak posle osvežavanja, regrutova runda, Wake Lock. Proba na dva telefona ide čim put proradi sa golim skakačem. Checkpoint K-2.

**Faza 2b — upis na štandu.** `POST /api/bank`, kod od tri sličice, `life`, ekran za unos. Počinje samo ako K-2 prođe pre 09:00 i kaludev kaže da se ide dalje (pravilo 5). Checkpoint K-3.

**Rani deo, uslovno.** Pravila sale iz odluke 8 i kostur `tools/load` ne zavise od servera taska 04. Mogu da nastanu pre 06:05, na grani od kostura taska 04, ako su ispunjena oba uslova: kaludev-ov folder je slobodan (task 03 zatvoren, a nalog `04-2` ne izvršava kaludev), i Luka to dozvoli (pitanje 11 na kartici).

### Provere i ko ih piše

| Kriterijum | Provera | Piše |
|---|---|---|
| 1. Restart bez gubitka | `tools/kill`: 200 rundi, pet puta `kill -9` usred slanja, jednom `FAULT_EXIT_AFTER_COMMIT`; zatim `tools/verify` | lead proširuje `tools/kill`; `tools/verify` piše Sol |
| 2. Lažna runda | test servera: izmenjen opis je 422; izmenjena visina ili potezi daju serverovu visinu i `mismatch: true` | lead |
| 3. Opterećenje | `tools/load`, lokalni kontejner sa ograničenjima iz `deploy/compose.yml`. Model A: 30 klijenata, runda na 5 s, 95% ispod 300 ms. Model B (P1): 100 igrača, po 10 rundi i položaj na 2 s, 95% ispod 500 ms. Nalet od 30 rundi se meri i upisuje, nije uslov. Uz svaki broj: vreme u skripti, vreme na serveru, verzija simulacije | lead |
| 4. Tabela sata | testovi sa satom spolja: runda i upis neposredno pre granice, na njoj i posle nje · jedan `hour_final` po satu, isti posle restarta · sakrivanje posle granice ne menja dobitnika · izjednačenje | lead |
| 5. Loša mreža | P2: `FAULT_DROP_AFTER_COMMIT`, restart, pa dva ista zahteva u istom trenutku: jedan događaj i isti ishod. Playwright: mreža isključena, runda sačuvana, mreža uključena, „Upisano" | P2 piše Sol; Playwright lead |
| 6. Bez mreže | Playwright, Chromium i WebKit: jedna poseta, čekanje da se service worker aktivira, mreža isključena, osvežavanje, runda odigrana. Isto bez service worker-a, dok je stranica otvorena (I7). Ekrani sale tada pišu da čekaju mrežu | lead |
| 7. Oživljavanje | testovi pravila iz tabela ugovora · P2 za dozvolu: dve runde sa istom dozvolom i dva regruta za isti poziv, po 200 puta · reset u svakom stanju · ručno na dva telefona (K-2) | lead; P2 Sol |
| 8. Upis | testovi: tekući i prethodni minut važe, pogrešan kod je odbijen sa `attemptsLeft`, jedna runda jedan život, `hour_closed` | lead |
| 9. Panel | testovi: svaka putanja bez ključa je 401, i za ranije prihvaćenu radnju · izmena podešavanja važi bez restarta i preživljava ga · reset pravi nov `epoch` | lead |

- **Test istovremenosti važi tek kad padne.** Sol ga jednom pokreće nad serverom u kom je čuvanje umotano tako da čeka pre upisa. Omotač postoji samo u testu, ne u serveru.
- **`tools/verify` broji posledice, a ne redove:** svaka dozvola potrošena najviše jednom · svaki poziv ima najviše jednog regruta · svaka runda donosi najviše jedan život · tabela koju server prikazuje jednaka je tabeli izračunatoj iz izvoza · dobitnik jednak onom u `hour_final`.
- **Šta svi testovi drže stalnim, i najmanji test koji to menja:** sat (jedan test na granici sata) · jedan proces (zato `kill -9` i restart) · disk (testovi u privremenom folderu, K-1 na volumenu u kontejneru) · verzija simulacije (jedna runda druge verzije, `verify: "none"`) · događaj (testovi reseta) · engine (WebKit uz Chromium) · broj kartica (dve kartice bez mreže) · simulacija golog skakača: brojevi opterećenja važe samo za nju, i mere se ponovo kad stigne simulacija taska 05.

### Puštanje i vraćanje

- **Kapija puštanja:** prvu objavu servera ovog taska odobrava kaludev. Objava je `node deploy/deploy.mjs` sa grane taska, isti volumen, ista `EVENT_SECRET`.
- **Pre objave:** K-1 je prošao u lokalnom kontejneru, i izvoz događaja sa servera je sačuvan kod kaludev-a.
- **Vraćanje:** `node deploy/rollback.mjs`. Pažnja: čim nova verzija upiše događaje koje stara ne poznaje (`event_reset`, `settings_changed`, `hour_final`, događaji sale), vraćanje na verziju taska 04 nije bezbedno, jer bi ona iz iste tabele izračunala drugo stanje. Zato se posle prve prave objave vraća samo na prethodnu verziju ovog taska. Server ovog taska pri pokretanju staje sa jasnom porukom ako u tabeli nađe vrstu događaja koju ne poznaje; verzija taska 04 to ne radi, osim ako je task 04 doda.
- **Probni događaji pre demoa:** operater radi reset događaja. Ništa se ne briše; tabele i statistika kreću od nule.
- **Prekidači:** `reviveEnabled` i `bankRequired` gase sloj za salu bez nove objave.

### Otvoreni rizici

- **R1. Vreme.** Tabela niže nema rezervu. Izlaz: sečenje po odluci C.
- **R2. Jedan folder na kaludev-ovom računaru.** Redom ga drže task 03, možda nalog `04-2`, pa ovaj task. Izlaz: rani deo je uslovan, a plan ne računa na njega.
- **R3. Brzina simulacije taska 05 nije poznata.** Brojevi opterećenja važe za golog skakača. Izlaz: `tools/load` se pokreće ponovo kad stigne nova simulacija; odluka 5 je spremna.
- **R4. Cloudflare seče saobraćaj sale.** Hvata K-0. Izlaz: pravilo samo za naše ime.
- **R5. Lukini odgovori na pitanja 2 i 8 ne stignu.** Izlaz: radi se po preporuci, a mesta su označena.
- **R6. Vraćanje posle novih događaja.** Opisano gore.
- **R7. iPhone-a nema.** Tvrdnja ostaje u granicama tabele iz arhitekture; proba ide u WebKit-u kroz Playwright i na telefonima koje imamo.
- **R8. Sol-u ponestane poziva.** Izlaz: Gemini po odeljku o zameni u `.workflow/config.md`.

### Vremena

Procene, nisu merene. Polaze od plana taska 04: provere 2 i 3 prošle oko 06:05.

| Korak | Trajanje | Kraj |
|---|---|---|
| Faza 1, stavke 1 do 3 | 50 min | 06:55 |
| Faza 1, stavke 4 i 5, i K-1 | 40 min | 07:35 |
| Faza 2a, server i `hall/` | 75 min | 08:50 |
| K-2 na dva telefona | 10 min | 09:00 |

Stavke 6 i 7 faze 1 i faza 2b u ovu tabelu ne staju. U 08:00 lead javlja gde je faza 2a; ako pravila oživljavanja tada ne prolaze testove, predlaže da se oživljavanje ugasi i da se vreme potroši na stavke 6 i 7.

---

## Checkpoints

*Aktivirano: slab oracle i kasni signal. Četiri checkpoint-a. Ishod upisuje lead, sa izlazom komande.*

```
K-0 — saobraćaj sale kroz Cloudflare (odmah, ne čeka ničiji kod)
Granica rizika: svi telefoni izlaze sa jedne adrese sale; najjači sat je oko 62 zahteva u sekundi.
Šta mora da važi: 60 s na 62 zahteva u sekundi iz sale preko javne adrese prolazi bez ijednog odgovora koji nije 200 i bez zaglavlja cf-mitigated.
Oracle / provera: komanda ispod, pokreće kaludev sa laptopa na Wi-Fi-ju sale. Prvo R=10 S=20, pa R=62 S=60. Izlaz je jedan red: sent, ok, bad, p50ms, p95ms.
Uslov za stop ili rollback: ako prvi prolaz (R=10) ima ijedan red u „bad", drugi se ne pokreće. kaludev gleda Security → Events u Cloudflare-u i dodaje pravilo samo za hakaton.autoservisx.rs; zatim ponovo.
Ishod:
```

```sh
U=https://hakaton.autoservisx.rs/health R=10 S=20 node -e 'const u=process.env.U,R=+process.env.R||62,S=+process.env.S||60,N=R*S;let n=0,d=0,ok=0;const bad={},lat=[];const end=()=>{lat.sort((a,b)=>a-b);console.log(JSON.stringify({url:u,sent:n,ok,bad,p50ms:Math.round(lat[lat.length>>1]),p95ms:Math.round(lat[Math.floor(lat.length*.95)]),maxms:Math.round(lat[lat.length-1])}))};const t=setInterval(()=>{if(n>=N)return clearInterval(t);n++;const a=performance.now();fetch(u,{cache:"no-store"}).then(async r=>{await r.arrayBuffer();const m=r.headers.get("cf-mitigated");if(r.status===200&&!m)ok++;else{const k=r.status+(m?" cf-mitigated="+m:"");bad[k]=(bad[k]||0)+1}}).catch(e=>{const k=(e.cause&&e.cause.code)||e.message;bad[k]=(bad[k]||0)+1}).finally(()=>{lat.push(performance.now()-a);if(++d===N)end()})},1000/R)'
```

*Uz K-0:* komanda je isprobana lokalno, nad probnim serverom (248 zahteva za 4 s, greške pobrojane po vrsti). Putanja je `/health` dok je na adresi probna verzija; posle prve objave igre je `/healthz`. Dve granice ove probe: skripta nije browser, pa zaštita od botova može da zaustavi nju, a telefone ne; i zona je zajednička sa AutoServisX-om, pa blokada adrese sale može da važi i za taj sajt. Zato prvo mali prolaz.

```
K-1 — kraj faze 1
Granica rizika: istovremeni zahtevi i restart; prag odziva.
Šta mora da važi: kriterijumi 1 do 6 i 9 po tabeli „Provere i ko ih piše"; tools/verify posle pet gašenja ne nalazi ni gubitak ni udvajanje; test istovremenosti pada nad namerno pokvarenim čuvanjem.
Oracle / provera: npm test, tools/load (modeli A i B), tools/kill, tools/verify, sve u lokalnom kontejneru sa ograničenjima iz deploy/compose.yml. Izlazi idu na karticu, uz verziju simulacije.
Uslov za stop ili rollback: ako model B ne prolazi zbog trajanja upisa, primenjuje se odluka 5 i meri se ponovo. Ako ne prolazi zbog ponavljanja runde, kaludev odlučuje o pragu; server se ne ubrzava razbijanjem sinhronog koraka.
Ishod:
```

```
K-2 — oživljavanje na dva telefona (rani prototip, pa „prva stvarna upotreba" preko javne adrese; C3 iz 00-init)
Granica rizika: ponašanje se vidi tek na pravim telefonima; iPhone-a nema.
Šta mora da važi: pad → QR → drugi telefon odigra 15 s → prvi nastavlja sa iste visine. Drugi pokušaj istim regrutom je odbijen. Zamrznuta runda preživi restart servera i osvežavanje stranice.
Oracle / provera: ručno, dva telefona, preko javne adrese; drugi telefon u privatnom prozoru Chrome-a. Posle probe tools/verify nad izvozom.
Uslov za stop ili rollback: ako ne prođe do 09:00, reviveEnabled ide na false i oživljavanje se u demou ne tvrdi; kriterijum 7 tada otpada kaludev-ovom odlukom.
Ishod:
```

```
K-3 — upis na štandu
Granica rizika: kod se menja na 60 s; jedna runda sme da donese jedan život.
Šta mora da važi: kriterijum 8, i rezultat se posle upisa vidi u GET /api/tablet.
Oracle / provera: testovi sa satom spolja; ručno jedan upis sa telefona, kod pročitan sa stranice za iPad.
Uslov za stop ili rollback: faza 2b se ne počinje ako K-2 nije prošao pre 09:00; bankRequired tada ostaje false i kriterijum 8 otpada kaludev-ovom odlukom.
Ishod:
```

---

## Review

Opseg: završni | faza N *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 1
Fokus:
Prepravka materijalna: da | ne

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

**Luka, 2026-12-06 03:00, chat u Claude Code sesiji na Lukinom laptopu, posle `sealed 06`:**

> Ja sam greskom pokrenuo task ovde, a Jana u antigravity drugi sealed. Ipak ce kaludev da ga radi. Zapisi ovo negde, pa ce kaludev da pokrene reveal 06 kod sebe, a nastavak rade opus i sol kod njega.

*Šta je preneto na karticu (čitanje modela koji je zapisao, nije Lukina reč):* sealed pass-ovi ostaju kakvi jesu, `claude-pass.md` (Fable 5.2) i `gemini-pass.md` (Gemini); `reveal 06` pokreće kaludev na svom računaru; lead je od tada Claude (Opus), reviewer GPT (Sol).

**kaludev, 2026-12-06 03:29, chat u Claude Code sesiji (Fable 5.2) na kaludev-ovom računaru (git korisnik `kaludev`):**

> reveal 06

*Šta je preneto (čitanje modela koji je zapisao, nije kaludev-ova reč):* sesija je neposredno pre toga napisala da kartica za `reveal 06` imenuje Opus, a da je ona Fable 5.2, i ponudila prebacivanje modela. Kapija je zatim stigla u istu sesiju, pa ju je izvršio Fable 5.2. O modelu za nastavak nije rečeno ništa; važi Lukina reč iznad, Opus i Sol.

**kaludev, 2026-12-06 oko 04:00, chat u istoj sesiji (Fable 5.2), posle kartice od 03:40 i objašnjenja kriterijuma 2, 4, 7 i 9:**

> continue 06 sve po preporuki sta dalje

*Šta je preneto (čitanje modela koji je zapisao, nije kaludev-ova reč):* kartica je za odgovor nudila `po preporuci`. Po tome: odluka A, okvir da · odluka B, bezbednost suženo · odluka C, red i sečenje da · pitanja 1, 3, 5, 6, 7 i 10 po preporuci lead-a. Pitanja 2 i 8 odlučuje Luka i ovim nisu odgovorena. Kartica je za `continue 06` imenovala Opus i tražila da se Fable izričito izabere uz kapiju; kapija je stigla u Fable sesiju bez te reči, pa je i ovu kapiju izvršio Fable 5.2 i upisan je kao lead.

**Iz taska 02, za lead-a taska 06: Lukina odluka koja menja sloj za salu.** Upisao lead taska 02, 2026-12-06 oko 04:32, po Lukinom nalogu iz chata uz `apply 02`: „ovo za taskove 04 i 06 napisi tamo gde ce lead da vidi". Kartica ovog taska nije menjana; dopisan je samo ovaj blok.

Luka je u tasku 02 odlučio (2026-12-06 oko 04:05 i 04:08). Doslovne reči su u `02-dizajn/task.md`, „Relayed human input"; zapis je u `decisions.md`, „Bez dodatnog života; kod za upis su cifre (task 02-dizajn)".

> otkud to da odobravamo +1 life iz booth koda, jel to odluceno negde ili si sam odlucio, posto se secam da je plan bio samo review by friend

Na pitanje šta da radimo sa dodatnim životom izabrao je: „Izbaci ga".

> booth kod neka budu brojevi, jednostavnije je

**Šta to znači za task 06:**

1. **Za dodatni život nema šta da se pravi.** Otpadaju:
   - polje `life` u odgovoru `POST /api/bank`;
   - ključevi `game.life.*` i `game.lives` na telefonu;
   - provera „jedna runda, jedan život" i ista granica rizika u checkpoint-u.

   Upis na štandu donosi samo mesto na tabeli sata. Posle pada runda se nastavlja samo oživljavanjem. Ekran pada ima samo GET REVIVED i Finish round: `design/ekrani/tel-pad@2x.png`.
2. **Kod za upis su tri cifre, od 0 do 9** (`bankSymbols: 10`), a ne tri sličice. Ekran za unos je tastatura 3×4, kao na telefonu: `design/ekrani/tel-upis@2x.png`.

Skice su na grani `task/02-dizajn`, commit `32695c1`; pravila su u `docs/dizajn.md`, odeljci 1, 4 i 10. Ugovor menja task 04, vlasnik `docs/ugovor.md`; ista beleška je i na njegovoj kartici.
