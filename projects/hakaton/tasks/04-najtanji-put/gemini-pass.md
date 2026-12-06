# Gemini pass — 04-najtanji-put

**Do roka (2026-12-06 12:00):** oko 9 h 25 min (stanje u ~02:35).

## Sealed pass — 04

Odluke koje vidim:
1. **Tačan minimalni presek ugovora za 04:** ugovor (`docs/ugovor.md`, nacrt 4) pokriva ceo sistem, a `04` gradi samo najtanji put. Potrebno je izričito odrediti koje putanje ulaze sada (`GET /healthz`, `GET /api/round`, `GET /content/{packId}.{packHash}.json`, `POST /api/run`, `GET /api/tablet`, statički `/`, `/tablet/`, `/operator/`), da li `POST /api/pos` ostaje za `06` (pa je `tower: []`), da su podrazumevana podešavanja `bankRequired: false` i `reviveEnabled: false` (inače runda dobija `why: "needs_bank"` i ne pojavljuje se na iPad-u, što ruši kriterijume 1 i 3), i kako `/tablet/#k=...` dobija `X-Display-Key` dok panel operatera (`07`) još nema funkcionalnost — bez upisivanja tajni u repo ili URL query.
2. **Usklađivanje foldera i vlasništva između `task.md`, ugovora i narednih taskova (`05`–`08`):**
   - `docs/ugovor.md` i `docs/arhitektura.md` uvode radne prostore `contract/` (Luka) i `tools/` (kaludev), koji nisu navedeni u `Dira:` taska `04`.
   - `client/src/net/` po ugovoru pripada kaludev-u (`06`), dok faza 2 taska `04` ceo `client/` daje Luki; bez čiste granice odmah u `04`, taskovi `05` i `06` će se sudarati.
   - `content/` pripada tasku `08`, ali `GET /api/round` i `sim/` traže bar jedan validan paket (`packHash`, `PackShape`) da bi put radio po ugovoru bez zaobilaženja.
   - Redosled rada na zajedničkoj grani `task/04-najtanji-put`: koren repoa (radni prostori, `contract/`, tipovi, lint pravila za `sim/`, `Dockerfile`) mora biti spreman pre paralelnih naloga da se tri laptopa ne sudare na zajedničkim fajlovima.
3. **Zavisnosti koje još nisu zatvorene (`01`, `02`, `03`) i usklađivanje ugovora sa `deploy/`:**
   - `01-arhitektura` je u krugu 3 (`8fab0e2`); nalozi za izradu moraju se osloniti na zaključan ugovor, a svako odstupanje vraćati tasku `01` (kriterijum 4).
   - `03-server` je još u fazi 1 (procena kraja ~04:15, dok je za C1 ciljan 04:00). U `03` fazi 1 probna aplikacija koristi `/health` na portu `8080`, dok `docs/ugovor.md` propisuje `/healthz`; takođe `deploy/compose.yml` pokreće kontejner sa `read_only: true`, `/data` volumenom, `tmpfs: /tmp`, `256 MB` memorije, `0.5` CPU, `pids_limit: 128` i `cap_drop: ALL`. Potrebna je odluka da li `04` kreće lokalno čim se zatvori `01` (a javno puštanje i C1 spaja kad `03` završi), i da se ugovor kontejnera (`PORT`, `DATA_DIR`, `/healthz`, prava nad `/data`, `.env` promenljive) uskladi pre puštanja.
   - `02-dizajn` je već zapisao u `decisions.md` pravilo za `MOVE` (`0..1023` → `vrednost × 90` u jedinicama `1/256 px`, svet širok `360 px`, zidovi na ivicama) — treba odlučiti da li `04` odmah usvaja tu koordinatnu skalu u `sim/` da `05` ne bi bacao simulaciju i testne runde.
4. **Obim prvih provera (`P5` i `P3` iz `docs/arhitektura.md` vs kriterijumi 2 i 3):** arhitektura zahteva da P5 (jednakost simulacije u Node-u, Chromium-u, WebKit-u i `/check` u Safari-ju na Mac mini-ju) i P3 (`kill -9` + `FAULT_EXIT_AFTER_COMMIT=1` u kontejneru sa volumenom) budu prvi koraci taska `04`. Potrebno je odrediti šta tačno zatvara `04`, a šta ostaje za `06` (`P1`, `P2`, `P4`, `P6`, `P7`), bez rupa između njih.
5. **Minimalna upotrebljivost golog skakača za C1:** dovoljno jasan prikaz i odziv palca da proba od 5 s (C1) zaista meri mehaniku i upravljanje, bez ulaska u non-goals (kapije, moći, izgled).

Najvažnija pretpostavka:
Da se stvarni zapis poteza sa telefona (uz promenljiv ritam crtanja, kvantizaciju prevlačenja palca u `0..1023` i tačan trenutak pada) bez ijednog neslaganja ponavlja na serveru kroz isti `sim/` kod, i da `node:sqlite` tabela događaja u ograničenom Docker kontejneru taska `03` (`read_only: true`, `/data` volumen, `256 MB`) trajno čuva rezultat preko `kill -9` i prikazuje ga na stranici za iPad po ugovoru — sve dovoljno brzo da ne zadrži `05`–`07`.

Najverovatniji način na koji ovo pukne:
Lokalna proba u jednom browseru prođe, ali ceo put pukne na spoju realnih ograničenja: (a) razilaženje `sim/` ponavljanja (`mismatch: true`) zbog razlomka u fizici, razlike između sirove pozicije palca i kvantizovanog `MOVE`, ili greške za jedan korak (`steps` vs poslednji potez / pad) između browsera i Node-a; ili (b) otkaz na pravom kontejneru/serveru — `node:sqlite` puca pod `read_only: true` / pravima na `/data` volumenu / WAL fajlovima, ili `03` deploy i `04` server se raziđu na `/health` vs `/healthz` i `.env` ključevima (`EVENT_SECRET`, `DISPLAY_KEY`), ili podrazumevani `bankRequired: true` tiho sakrije prihvaćenu rundu sa iPad tabele.

Jedan test ili provera koji bi to razlikovao:
Pokrenuti izgrađenu sliku aplikacije lokalno u Docker kontejneru sa istim ograničenjima kao `deploy/compose.yml` (`read_only: true`, `tmpfs: /tmp`, volumen `/data`, `256 MB`, `cap_drop: ALL`, `init: true`), zatim automatski odigrati/pustiti 20 snimljenih rundi (uključujući prolaz kroz Chromium i WebKit u Playwright-u pri dva ritma crtanja) preko `GET /api/round` → `POST /api/run` uz proveru da je svih 20 `verify: "replay"`, `mismatch: false` i `onTable: true`, potom ubiti proces servera sa `kill -9` (i jednom kroz `FAULT_EXIT_AFTER_COMMIT=1`) i proveriti da posle automatskog povratka `GET /healthz` radi i da isti rezultat ostaje vidljiv na `GET /api/tablet` uz `X-Display-Key`.

Sigurnost (za prethodna dva reda): high

Deep — okidač i razlog, ili "ne":
**Deep.** Aktiviraju se četiri okidača iz mape rizika:
1. **Ugovor u upotrebi / veliki domet (public API or contract in use · large blast radius):** prvi kod koji postavlja kostur repoa, `contract/`, `sim/` interfejs i tabelu događaja; na njega se direktno oslanjaju `05`, `06`, `07` i `08`, a deploy ulazi na deljeni server iz taska `03`. Aktivira: review sa fokusom na ugovor i invarijante · kapiju puštanja na javni server.
2. **Istovremeni zahtevi i trajnost stanja (concurrency / data integrity):** implementacija SQLite tabele događaja (`node:sqlite`, `COMMIT` pre potvrde), idempotentnosti `run:{runId}` i preživljavanja `kill -9` (kriterijum 3, P3). Aktivira: falsifier (u istom pozivu sa `challenge`, osim ako se prihvati okidač bezbednosti za zaseban poziv) · review fokus na ispravnost podataka · kapiju puštanja.
3. **Slab oracle / kasni signal / zavisnost od korisnika (weak oracle · late signal · strong dependence on a user):** checkpoint C1 zavisi od stvarnih telefona i osećaja vođenja palcem za manje od 5 s (a iPhone/iPad nemamo, pa je Safari provera samo na Mac mini-ju), sa tvrdim uslovom za stop/popravku iz `00-init`. Aktivira: checkpoint-e sa pet polja · rani prototip sa Lukom (C1) · checkpoint prve stvarne upotrebe.
4. **Tajne i bezbednost (u uskom obimu):** `EVENT_SECRET`, `X-Display-Key` (`/tablet/#k=...`, nikad u query-ju ni u repou) i I8 (nadimak samo kao tekst na stranici za iPad) ulaze u kod već u ovom tasku, a `03` je već imao incident sa žetonom u chatu. (Dodatno: `node:sqlite` je „release candidate" u Node-u 24 — dovoljno je kratko proveriti tačne zastavice/ponašanje u Node 24 kontejneru i lokalnom Node-u 22, bez deep research-a.)

Pitanja za Luku:
1. [Gemini] **Početak izrade dok traje task 03:** Pošto `03-server` ima procenu kraja oko 04:15, da li `04` kreće sa lokalnim kosturom, `sim/` (P5) i serverom čim se zatvori `01`, pa se javna objava i C1 spajaju čim `03` preda deploy, ili čekamo da i `03` bude potpuno zatvoren? **Preporuka:** krenuti lokalno odmah po zatvaranju `01`, da ne blokiramo `05`–`07`, a javnu objavu i C1 uraditi čim `03` završi.
2. [Gemini] **Vlasništvo foldera i minimalni paket u 04:** Da li u opseg `04` izričito dodajemo `contract/` (Luka) i jedan minimalni 1-parni paket (npr. primer `content/kotlin.json` iz odeljka 9 ugovora, dok ga `08` ne zameni), i odmah odvajamo `client/src/net/` po ugovoru za kaludev-a (`06`) umesto da ostane pomešan u `client/`? **Preporuka:** da za sve tri tačke, da `05`, `06` i `08` posle `04` rade bez sukoba.
3. [Gemini] **Obim stranice za iPad u 04 (`POST /api/pos`):** Da li u `04` stranica za iPad prikazuje samo tabelu i rekord završenih rundi (`table` i `record` iz `GET /api/tablet`, uz `bankRequired: false` i ključ prikaza iz okruženja), bez `POST /api/pos` (kula uživo ostaje prazna do `06`/`07`)? **Preporuka:** da, bez `POST /api/pos` u `04`, da najtanji put ostane što kraći do C1.
4. [Gemini] **Koordinatna skala iz taska 02 u `sim/`:** Da li `04` odmah uvodi usvojenu skalu iz `decisions.md` (svet 360 px, `MOVE` 0..1023 → `vrednost × 90` u `1/256 px`, zidovi na ivicama) u golog skakača, da `05` ne bi morao da menja `sim/` i lomi snimljene runde? **Preporuka:** da, usvojiti tu skalu odmah, a finu fiziku i kapije ostaviti za `05`.

SEALED_READY 04

---

## Falsifier — 04

*Model: Gemini (zamena za GPT, zaseban poziv po okidaču bezbednosti) · 2026-12-06 03:58 · Do roka (12:00): ~8 h 2 min · Verzija zahteva: `a2a3554` · Provereni ref-ovi u repou: `origin/main` (`0b82a61`), `origin/task/03-server` (`1157aae`).*

Pretpostavka za pre-mortem: ova izmena (kostur repoa, `contract/`, `sim/`, `server/`, `client/`, `tablet/`, `operator/` i prvi `deploy/Dockerfile`) izazvala je ozbiljan kvar za tri meseca (ili već u taskovima 05–08 i na samom događaju/demou). Ispod je šest najverovatnijih uzroka, signali koji su već sada vidljivi u planu, ugovoru i `deploy/` kodu, i provere koje treba dodati pre faze 1 i faze 2.

---

### 1. Curenje ključa prikaza bez mogućnosti rotacije i slepa tačka u skeneru tajni (bezbednost)

- **Šta je pošlo po zlu:** Adresa stranice za iPad (`/tablet/#k=...`) procurela je sa ekrana štanda (fotografija trake adrese), iz istorije browsera deljenog laptopa ili greškom zalepljena u chat/stanje. Pošto se ključ prikaza izvodi isključivo iz `EVENT_SECRET`, tim u sred događaja nije mogao da ga rotira bez promene `EVENT_SECRET` — a promena `EVENT_SECRET` bi poništila sve potpisane opise rundi (`round.sig`) keširane na telefonima igrača (`docs/arhitektura.md`, odeljak 9). U tasku 06 napadač sa tim ključem na daljinu čita jednominutni `bank.code` sa `GET /api/tablet` i upisuje runde bez dolaska na štand. Dodatno, skener tajni (`deploy/scan-secrets.mjs`) je vratio prolaz (`exit 0`) i nije uhvatio curenje.
- **Signali već vidljivi unapred:**
  1. Plan taska 04 odlučuje da se ključ prikaza izvodi iz `EVENT_SECRET` bez zasebne promenljive okruženja.
  2. U `origin/task/03-server:deploy/scan-secrets.mjs` (linija 51) izraz `token-in-url` traži `[#?&](?:t|token|access_token|key|api_key|apikey|secret)=([A-Za-z0-9._~-]{16,})` — **ne pokriva `#k=`** niti vrednosti kraće od 16 znakova (primer u `docs/ugovor.md`, odeljak 8 ima `#k=4f3e2d1c`, samo 8 znakova). Ni `token-field` ne pokriva zaglavlje `X-Display-Key`.
  3. Plan za nalog `04-3` (`tablet/`) ne propisuje da stranica odmah ukloni `#k=...` iz adrese (`history.replaceState`) čim ga sačuva u `localStorage`, pa ključ ostaje vidljiv na ekranu štanda i u istoriji.
  4. Plan ne pominje `crypto.timingSafeEqual` ni domenski razdvojen HMAC za izvođenje ključa.
- **Provere i mere koje dodajemo:**
  - Izvoditi ključ prikaza domenski razdvojenim `HMAC-SHA256(EVENT_SECRET, "display-key:v1")` u dužini od najmanje 32 hex znaka (128 bita), uz podršku za opcioni `DISPLAY_KEY` iz `.env` ako nekad zatreba hitna rotacija bez diranja `EVENT_SECRET`. Poređenje `OPERATOR_KEY` i ključa prikaza raditi preko `crypto.timingSafeEqual` (uz proveru dužine).
  - U nalogu `04-3` obavezati `tablet/` da odmah po učitavanju `#k=` očisti fragment sa `history.replaceState(null, "", location.pathname + location.search)`.
  - Dopuniti `deploy/scan-secrets.mjs` (ili u dogovoru sa kaludev-om / taskom 03) da hvata `[#?&]k=` i `X-Display-Key`, i u `04-2` dodati test da `/api/tablet` i `/api/op/state` vraćaju `401` sa `Cache-Control: no-store` bez važećeg ključa.

---

### 2. Tihi kvar kopija i sukob SQLite-a sa `hakaton-backup` kontejnerom pod `read_only: true` i `kill -9` (trajnost podataka)

- **Šta je pošlo po zlu:** Server igre je prošao lokalni `tools/kill` i radio tokom dana, ali su se automatske kopije (`hakaton-backup`) tiho rušile (`LAST_ERROR`) ili su posle `kill -9` ostale nečitljive; ili je R1 aktivirao rezervni dnevnik u fajlu pa je `backup.js` kopirao presečen JSON red usred upisa. Uz to je u trajnom volumenu `/data` zauvek ostao fajl baze kostura pored baze prave igre, zbunjujući `inspect.js` i alate za oporavak.
- **Signali već vidljivi unapred:**
  1. U `origin/task/03-server:deploy/backup/backup.js` (linije 51–56) kontejner `hakaton-backup` otvara bazu igre sa **`new DatabaseSync(source, { readOnly: true })`** i pokreće `VACUUM INTO`. Ako `server/` koristi `PRAGMA journal_mode = WAL`, posle `kill -9` ili kad je baza prljava, `SQLITE_OPEN_READONLY` konekcija u SQLite-u ne može da izvrši WAL oporavak (`SQLITE_READONLY_RECOVERY`), a `VACUUM INTO` pod `read_only: true` (sa `tmpfs: /tmp`) može da zakaže ili blokira ako temp fajlovi ili WAL nisu usklađeni.
  2. Plan za K-A i `tools/kill` pokreće samo kontejner igre — **ne pokreće `hakaton-backup` ni `deploy/backup/inspect.js`** uz njega na istom volumenu `/data`.
  3. `deploy/compose.yml` i `deploy/remote.sh` koriste **`node:22.23.5-alpine`** za `backup` i `restore-test`. Ako `deploy/Dockerfile` za igru uzme drugu verziju Node-a (npr. Node 24 sa novijim SQLite-om), dva procesa dele isti SQLite fajl sa različitim verzijama SQLite biblioteke.
  4. Plan kaže da „kostur piše u svoj fajl baze, prava igra u svoj", dok `backup.js` i `inspect.js` obilaze **sve** fajlove u `/data` (`listFiles(DATA_DIR)`), pa probna baza ostaje zauvek u svakoj kopiji.
  5. Ako se aktivira izlaz za R1 (dnevnik u fajlu sa dopisivanjem na kraj), komentar u `backup.js` (linija 8) izričito upozorava da se ne-SQLite fajlovi kopiraju običnim `fs.copyFileSync` i da aplikacija mora da ih zamenjuje preko `rename` — dnevnik sa dopisivanjem to ne radi, pa kopija može da uhvati polu-upisan red.
- **Provere i mere koje dodajemo:**
  - U `deploy/Dockerfile` zaključati istu baznu sliku kao u tasku 03 (`node:22.23.5-alpine`, što usput štedi disk i RAM na deljenom serveru jer deli slojeve slike).
  - Proširiti K-A i `tools/kill` tako da uz igru pokreću i `deploy/backup/backup.js --once` (pre i odmah posle `kill -9` i tokom opterećenja upisima), pa zatim `deploy/backup/inspect.js` nad nastalom kopijom — u istom režimu `journal_mode` i `synchronous = FULL` koji ide u produkciju.
  - Pre faze 2 ukloniti probni fajl baze kostura (ili kostur koristi isti fajl u lokalnom K-A, a na javnom K-B se njegov fajl briše/resetuje pre puštanja prave igre, pošto se baza prave igre ionako pokreće čista). Ako R1 pređe na dnevnik u fajlu, odmah dodati i pravilo za kopiranje i toleranciju presečenog poslednjeg reda pri čitanju.

---

### 3. Zastoj objave i pokvarene javne adrese (`PUBLIC_URL`, `deploy.config.json`, `HEALTHCHECK`)

- **Šta je pošlo po zlu:** Prva objava prave igre (K-B ili faza 2) ili je pala u 60-sekundnu petlju i stalni automatski rollback, ili je prošla proveru zdravlja ali je stranica operatera vratila `tabletUrl: "http://localhost:8080/tablet/#k=..."` a iPad generisao QR kod ka `localhost:8080` jer `PUBLIC_URL` nikad nije upisan na serveru.
- **Signali već vidljivi unapred:**
  1. `origin/task/03-server:deploy/.env.example` sadrži samo `PROBE_TOKEN`, `OPERATOR_KEY` i `EVENT_SECRET` — **`PUBLIC_URL` ne postoji** ni u `.env.example`, ni u `deploy/compose.yml`, ni u odeljku „Puštanje i vraćanje" plana taska 04 („U `/srv/hakaton/.env` idu `OPERATOR_KEY` i `EVENT_SECRET`"). Bez toga `server/` nema odakle da sastavi `tabletUrl` i `joinUrl` iz ugovora (odeljci 1, 7, 8).
  2. Plan u fazi 0 (korak 5) i pitanju 14 navodi „**dva reda** u `deploy/deploy.config.json`", a fajl u `origin/task/03-server` ima **tri** polja koja se menjaju pri prelasku sa probe na igru: `dockerfile` (`deploy/Dockerfile`), `healthPath` (`/healthz`) i `versionField` (`commit`, jer je sada `"version"`). Ako ostane `"version"` dok `/healthz` vraća `"commit"`, `deploy/release.mjs` (linija 104: `body[spec.versionField] === tag`) obara svaku objavu i vraća probu.
  3. `deploy/deploy.mjs` (linija 48) i `deploy/remote.sh` šalju `--build-arg VERSION=<7-znakovni tag>` (ili `<tag>-drill` za vežbu). Ako `deploy/Dockerfile` ne prosledi `ARG VERSION` u `ENV APP_VERSION=$VERSION`, ili ako `server/` izračuna pun 40-znakovni SHA umesto doslovnog `process.env.APP_VERSION`, strogo poređenje u `release.mjs` pada.
  4. `deploy/Dockerfile.probe` ima `HEALTHCHECK` na `http://127.0.0.1:8080/health` (timeout 2 s). Ako se taj red prekopira u `deploy/Dockerfile` bez izmene u `/healthz`, Docker stalno označava `hakaton-game` kao `unhealthy`.
- **Provere i mere koje dodajemo:**
  - Dodati `PUBLIC_URL` u `deploy/.env.example` i u spisak za `/srv/hakaton/.env` (ili postaviti `PUBLIC_URL=https://hakaton.autoservisx.rs` u `deploy/compose.yml` / `.env`), a u `04-2` odbiti pokretanje pod `NODE_ENV=production` ako nedostaje ili nije `https://` URL bez završne kose crte (pored provere tajni).
  - Izmeniti sva **tri** polja u `deploy/deploy.config.json` (`dockerfile`, `healthPath`, `versionField: "commit"`) i `HEALTHCHECK` u `deploy/Dockerfile` na `/healthz`.
  - U K-A proveriti da `/healthz` vraća doslovnu vrednost `--build-arg VERSION=abc1234` (i `abc1234-drill`), i da `GET /api/op/state` vraća `tabletUrl` sa pravim `PUBLIC_URL`, a ne `localhost` niti `Host` zaglavljem iz zahteva.

---

### 4. Trka istovremenih zahteva, pogrešan `409 id_conflict` i gušenje jednog procesa (konkurentnost i ispravnost podataka)

- **Šta je pošlo po zlu:** (a) Pod lošim Wi-Fi-jem dva ponovljena `POST /api/run` za istu rundu stigla su istovremeno; pošto je između provere ključa i SQLite `COMMIT`-a postojao `await`, drugi je udario u `UNIQUE(key)` i vratio 500. (b) Ponovljen zahtev sa drugačijim redosledom ključeva u JSON-u (ili nakon ponovne serijalizacije na telefonu) dobio je `409 id_conflict`, a telefon je po pravilu za 4xx trajno obrisao važeću rundu. (c) Posle `kill -9` prikaz tabele, `mismatches` ili nadimaka se promenio jer je živi handler menjao memoriju drugačije nego funkcija za čitanje tabele događaja pri pokretanju. (d) Zlonameran ili pokvaren zahtev veći od 128 KB napunio je 256 MB RAM-a i oborio kontejner (OOM), ili je sinhrono ponavljanje više rundi od 36.000 koraka na `cpus: 0.5` zaglavilo event loop duže od 2 s (`HEALTHCHECK` timeout) i 8 s (timeout telefona), izazivajući lavinu ponovnih slanja.
- **Signali već vidljivi unapred:**
  1. `docs/ugovor.md` (odeljak 1) zahteva da poređenje tela za `409 id_conflict` ne zavisi od redosleda ključeva, a `configHash` (odeljak 3) zahteva sortirane ključeve nad ugnježdenim objektom `config` (koji sadrži `config.sim`). Naivno `JSON.stringify` sa sortiranjem samo prvog nivoa lomi oba.
  2. `docs/ugovor.md` (odeljak 2) propisuje da runde posle prve ne menjaju nadimak — lako se pogreši kad se stanje u memoriji menja direktno u ruti umesto kroz jedinstveni reducer nad događajima.
  3. Kontejner u `deploy/compose.yml` ima oštre granice: `mem_limit: 256m`, `cpus: 0.5`, `pids_limit: 128`. Plan taska 04 nigde ne meri trajanje ponavljanja maksimalne runde (36.000 koraka / 6.000 poteza) pod `cpus: 0.5`, niti zahteva prekid čitanja toka zahteva čim pređe 128 KB.
- **Provere i mere koje dodajemo:**
  - Jedna funkcija za rekurzivnu kanonizaciju JSON-a u `contract/`, korišćena i za `configHash` i za poređenje tela kod idempotentnosti (`409 id_conflict`).
  - Pravilo u nalogu `04-2`: nula `await`-ova između koraka 3 (provera ključa) i koraka 7 (izmena memorije); sva izmena stanja ide isključivo kroz jednu čistu funkciju `applyEvent(state, event)` koju zovu i start servera i živa obrada.
  - Testovi u `npm test -w server`: (1) dva istovremena `POST /api/run` preko `Promise.all` sa istim `runId` (i drugačijim redosledom ključeva u JSON-u) → oba 200 i jedan događaj; (2) drugi zahtev sa istim `runId` i izmenjenim poljem → 409; (3) duboka jednakost celog stanja (`tablet`, `op/state`, `nick`, `mismatches`) pre i posle ponovnog podizanja iz iste baze (uključujući drugu rundu istog igrača sa drugim `nick`-om); (4) slanje tela od 200 KB prekida tok i vraća `413` bez alokacije celog bafera.
  - Jedno merenje u K-A ili fazi 2: trajanje `replay()` za 36.000 koraka i 6.000 poteza unutar kontejnera sa `cpus: 0.5` (da odmah znamo da li je ~5 ms ili ~500 ms pre nego što 05 doda kapije i roj).

---

### 5. Razilaženje simulacije i snimača poteza na ivicama (`MOVE` na 6 koraka, `steps`, `alive`, lint i CRLF)

- **Šta je pošlo po zlu:** Kriterijum 2 je prošao na kratkim probnim rundama u `tools/match`, ali na stvarnim telefonima (120 Hz ekran, naglo prebacivanje aplikacije, duga runda ili brzi pokreti palcem) runde dobijaju `mismatch: true` ili `400 invalid`, pa ih klijent briše. Ili je u tasku 05 u `sim/` neprimetno ušlo deljenje `/` sa razlomkom jer je lint proveravao samo `Math.random`, `Date` i `Math.sin`.
- **Signali već vidljivi unapred:**
  1. Izmena 3 ugovora uvodi ograničenje snimača na najviše jedan `MOVE` na 6 koraka. Česta greška u petlji sa fiksnim korakom je: (a) simulacija čita tekući položaj palca pre kvantizacije/ograničenja na 6 koraka, ili (b) potez se zabeleži sa korakom `steps` umesto `steps - 1` (ugovor: `korak` je `0 .. steps - 1`), ili (c) pri gubitku fokusa kartice `dt` skoči za nekoliko sekundi i petlja izvrši stotine koraka bez novog unosa (ubijajući igrača čim se vrati u karticu).
  2. Ugovor kaže da snimač završava rundu na 36.000 koraka ili 6.000 poteza — tada je `result.alive === true`! Ako `server/` odbaci rundu za koju je `alive === true`, svaka maksimalna runda pada sa `400`.
  3. U TypeScript-u/JS-u obični operatori `/` i `**` i decimalni literali proizvode pokretni zarez, a `a * b` bez `Math.imul` gubi 32-bitnu determinističnost — lint pravilo u planu pominje samo „sat, slučajnost i razlomke", bez preciznog AST spiska šta zabranjuje.
  4. Plan priznaje da svi testovi drže stalnim jedan `config` i jedan paket, i oslanja se na `.gitattributes` za `packHash` — na Windows-u fajl koji je već napravljen ili generisan sa CRLF pre `.gitattributes` ili bez normalizacije daje drugačiji `packHash` lokalno nego u `git archive HEAD` na serveru!
- **Provere i mere koje dodajemo:**
  - U nalogu `04-1` propisati: (a) klijent **nikad** ne šalje poziciju palca direktno u `sim/`, nego samo izlaz snimača poteza (`Input[]`) za taj korak; (b) `dt` po frejmu ograničen (npr. maks. 100 ms / 6 koraka), da skok posle pauze ne pojede rundu; (c) testovi u `sim/` pokrivaju runde gde je `steps === 36000` (`alive: true`), gde je `inputs.length === 6000`, gde je potez na koraku `0` i `steps - 1`, i `restore()` na sredini runde; (d) `server/` prihvata završenu rundu i kada je `alive === true` na granici `36000` koraka ili `6000` poteza (ili jasno definiše pravilo u `contract/`).
  - Lint za `sim/` treba eksplicitno da blokira: `Math.random`, `Date`, `performance`, sve `Math.*` osim eksplicitne bele liste (`Math.imul`, `Math.clz32`), decimalne literale, `**` i operator `/` (ako treba celobrojno deljenje, ide kroz jednu proverenu pomoćnu funkciju sa `| 0` ili bit-pomeranje).
  - U `tools/match` bar jedna Playwright runda mora slati gušće pomeraje palca od 1/6 koraka (proverava da snimač zaista ograničava na ≤1 `MOVE` na 6 koraka i da se poklapa sa serverom) i proveriti da `packHash` iz lokalnog fajla i iz `git archive HEAD` ima isti SHA-256.

---

### 6. Sudar pri spajanju faze 1 i tihi lom I7 (nedefinisan TS interfejs `ui/` ↔ `net/`, ESM/TS gradnja i `localStorage`)

- **Šta je pošlo po zlu:** Tri naloga u fazi 1 prošla su svoje pojedinačne testove, ali se u fazi 2 kod nije ni kompajlirao niti pokrenuo u kontejneru — potrošeno je dragocenih 60–90 minuta pred rok na krpljenje interfejsa. Zatim se na prvom tuđem telefonu u privatnom režimu Safari-ja (ili sa punim skladištem) igra srušila pri prvom otvaranju pre prvog skoka (prekršen I7).
- **Signali već vidljivi unapred:**
  1. Nalog `04-1` radi `client/src/ui/` (start, ekran kraja sa stanjem slanja), dok nalog `04-2` radi `client/src/net/` (identitet, `GET /api/round`, slanje i ponavljanje `POST /api/run`). Plan u fazi 0 zamrzava `contract/` i `sim/`, ali **ne zamrzava TypeScript interfejs `client/src/net/`** koji `client/src/ui/` mora da poziva! Bez potpisa tih funkcija u fazi 0, `04-1` i `04-2` će neminovno izmisliti nespojive potpise.
  2. `contract/` i `sim/` uvoze i browser (bundler) i Node.js (`server/` u `deploy/Dockerfile`). Različite navike oko ESM ekstenzija (`.js` vs bez ekstenzije), `tsconfig` `moduleResolution` ili propušteni fajlovi (`content/kotlin.json`, izgrađeni `client/dist`, `tablet/dist`, `operator/dist`) u `deploy/Dockerfile` klasičan su kvar koji ne hvataju pojedinačni unit testovi.
  3. Ugovor verzija 2 podiže `X-Contract-Version` sa `1` na `2` (a primeri u nacrtu 5 ugovora pokazuju `1`). Ako izvršioci naloga čitaju nacrt 5 umesto `CONTRACT_VERSION` iz `contract/`, `client/src/net/`, `server/` i `tablet/` će se razići na broju verzije.
  4. `client/src/net/` drži `localStorage` ključeve i proveru zaglavlja `X-Contract-Version`. Ako `localStorage` nije umotan u `try/catch` sa radom u memoriji (I7), ili ako `net/` ne odbacuje odgovore bez `X-Contract-Version` kao grešku mreže, privatni režim Safari-ja ili Wi-Fi portal u sali obaraju igru ili brišu rundu.
- **Provere i mere koje dodajemo:**
  - U fazi 0 (pre slanja naloga) u `client/src/net/` staviti zamrznut TypeScript interfejs sa privremenim telom (isto kao za `sim/`): npr. `initNet()`, `getRound()`, `submitRun(payload)`, `subscribeRunStatus(runId, cb)`, `getNick()`, tako da `04-1` i `04-2` rade protiv istog ugovora i kompajliraju se od prvog trenutka.
  - U fazi 0 potvrditi da `npm run build` i `deploy/Dockerfile` uspešno grade i pokreću ceo lanac (`contract` + `sim` + `server` + prazni `client`/`tablet`/`operator` + `content/kotlin.json`) u čistom `git archive HEAD` kontekstu (K-A), bez `node_modules` sa lokalne mašine.
  - Svi nalozi uvoze `CONTRACT_VERSION` i granice isključivo iz `contract/` (nikad tvrdo kodirano `1` ili `2`).
  - U `04-2` dodati obavezan test za `client/src/net/`: (a) `localStorage` baca `SecurityError`/`QuotaExceededError` → klijent i dalje igra i šalje rundu u memoriji (I7); (b) odgovor 200 ili 403 **bez** `X-Contract-Version` tretira se kao greška mreže i **ne briše** sačuvanu komandu `game.cmd.run:*`.

---

### Sažetak prioriteta pre faze 1 (niski trošak, visoka zaštita)

| # | Gde | Najmanja provera / dopuna |
|---|---|---|
| 1 | Faza 0 (`deploy/`) | Izmeniti sva **3** polja u `deploy.config.json` (`dockerfile`, `healthPath`, `versionField: "commit"`), `HEALTHCHECK` u `/healthz`, bazna slika `node:22.23.5-alpine`, dodati `PUBLIC_URL` u `.env.example` i proveru pri startu u produkciji |
| 2 | Faza 0 (K-A) | Pokrenuti `deploy/backup/backup.js --once` + `inspect.js` zajedno sa `game` kontejnerom pre i posle `kill -9`; izmeriti `replay()` od 36.000 koraka pod `cpus: 0.5` |
| 3 | Faza 0 (pre naloga) | Zaključati TS interfejs `client/src/net/` i rekurzivnu JSON kanonizaciju u `contract/` (za `configHash` i `409 id_conflict`) |
| 4 | Nalog `04-2` + `04-3` | `HMAC-SHA256` + `DISPLAY_KEY` opcioni override + `timingSafeEqual`; `tablet/` čisti `#k=` sa `history.replaceState`; nula `await`-ova u koracima 3–7; `applyEvent` kao jedini izvor stanja; `413` prekid toka; `localStorage` `try/catch` + provera `X-Contract-Version` |
| 5 | Nalog `04-1` + `tools/match` | Stroži lint u `sim/` (zabrana `/` i decimalnih literala); test `36000` koraka (`alive: true`) i `6000` poteza; Playwright test sa gustim pomerajima palca kroz ograničenje na 6 koraka; provera `packHash` iz `git archive` |
| 6 | Bezbednost (`deploy/`) | Proširiti `deploy/scan-secrets.mjs` da hvata `#k=` i `X-Display-Key` (uz `DISPLAY_KEY` u `.env.example` ako se uvede) |

FALSIFY_READY 04
---

## Challenge — 04

*Model: Gemini (zamena za GPT) · 2026-12-06 ~03:56 · Do radnog roka (nedelja 2026-12-06 12:00) ostalo je ~8 sati i 4 minuta · Verzija zahteva (stanje): `a2a3554` · `workflow.md` verzija `0.4.0` odgovara `bootstrap.md` `0.4.0` · Provereno nad `origin/main` (`0b82a61`) i `origin/task/03-server` · Samo sočivo 1 (usklađenost plana); falsifier ide u zasebnom pozivu `falsify 04`.*

### N1 — Nesaglasnost sa taskom 03 oko `deploy/deploy.config.json`, `/healthz` i statusa zavisnosti

- **Nalaz:** Plan na kartici tvrdi da je task 03 „sam prešao na `/healthz`“, u zaglavlju navodi „Zavisi od: 01 i 03, oba zatvorena“, a u fazi 0 (korak 5) menja „dva reda“ u `deploy/deploy.config.json`. U stvarnom repou task 03 je još u `review, krug 2`, `deploy/` nije u `origin/main`, a `deploy/deploy.config.json` i dalje ima tri polja koja moraju da se promene za pravu igru (`dockerfile`, `healthPath`, `versionField`). Ako `versionField` ostane `"version"` ili `healthPath` ostane `"/health"`, `deploy/deploy.mjs` će odbiti svaku objavu u K-B i vratiti prethodnu verziju.
- **Ozbiljnost:** high
- **Dokaz:** `origin/task/03-server:deploy/deploy.config.json` (`"dockerfile": "deploy/Dockerfile.probe"`, `"healthPath": "/health"`, `"versionField": "version"`); `deploy/release.mjs:110` poredi `body[spec.versionField] === tag` (7-znakovni SHA prosleđen kroz `--build-arg VERSION=` u `deploy/remote.sh:85`); `deploy/README.md:63`; `03-server/task.md` status je `review, krug 2`; `git ls-tree origin/main` ne sadrži `deploy/`.
- **Predložena akcija:** U fazi 0 izmeniti sva **tri** polja u `deploy/deploy.config.json` (`dockerfile: "deploy/Dockerfile"`, `healthPath: "/healthz"`, `versionField: "commit"`). U `deploy/Dockerfile` eksplicitno mapirati `ARG VERSION=dev` → `ENV APP_VERSION=`, postaviti `HEALTHCHECK` na `/healthz` i raditi kao korisnik `node` sa `/data` i `PORT=8080`. Ispraviti zaglavlje `task.md` da odražava stvarni status taska 03 dok ne uđe u `main`.

### N2 — `PUBLIC_URL` i Cloudflare Full strict preduslov izostaju iz plana puštanja

- **Nalaz:** Ni odeljak „Puštanje i vraćanje“ u planu, ni `deploy/.env.example`, ni `deploy/compose.yml` ne postavljaju promenljivu `PUBLIC_URL`. Bez nje server u produkciji ne zna svoju javnu adresu za `joinUrl` (`GET /api/tablet`) i `tabletUrl` (`GET /api/op/state`), pa će panel operatera izdavati lokalnu adresu ili server neće startovati. Takođe izostaje obavezan preduslov iz `deploy/README.md` (Cloudflare pravilo Full strict za `hakaton.autoservisx.rs` pre prelaska na prave tajne).
- **Ozbiljnost:** high
- **Dokaz:** `docs/arhitektura.md:263,269` navodi `PUBLIC_URL` kao promenljivu okruženja koju daje onaj ko podiže server; `docs/ugovor.md:19,450,483`; `origin/task/03-server:deploy/.env.example` sadrži samo `PROBE_TOKEN`, `OPERATOR_KEY`, `EVENT_SECRET`; `origin/task/03-server:deploy/README.md:65` traži Cloudflare Full strict pravilo.
- **Predložena akcija:** Dodati `PUBLIC_URL` u `deploy/.env.example` i u korak „Puštanje i vraćanje“ (`PUBLIC_URL=https://hakaton.autoservisx.rs` u `/srv/hakaton/.env`), kao i Cloudflare Full strict preduslov pre K-B. U nalogu `04-2` u `NODE_ENV=production` odbiti pokretanje ako `PUBLIC_URL` nije postavljen na `https://...`, a u K-B proveriti da `GET /api/op/state` i `GET /api/tablet` vraćaju javnu HTTPS adresu.

### N3 — Nedostaje ugovoreni interfejs između paralelnih naloga `04-1` i `04-2` unutar `client/` i vlasnik `client/src/main.ts`

- **Nalaz:** Faza 1 pokreće `04-1` (`sim/`, `client/src/game/`, `client/src/ui/`) i `04-2` (`server/`, `client/src/net/`) uporedo. `04-1` mora da učita opis runde i paket, pošalje završenu rundu i prikaže sva stanja slanja sa ugovora (uključujući neuspeh čuvanja), a to živi u `client/src/net/`. Plan nigde ne definiše izvozni TypeScript interfejs za `client/src/net/`, ne određuje vlasnika za `client/src/main.ts` i `client/index.html`, niti garantuje da privremeni `sim/` iz faze 0 ima determinističan `replay` za samostalne testove naloga `04-2`.
- **Ozbiljnost:** high
- **Dokaz:** `task.md`, tabela Faza 1: `04-1` dira samo `sim/`, `client/src/game/`, `client/src/ui/`; `04-2` dira samo `server/`, `client/src/net/`; `client/src/main.ts` nije dodeljen nikome, a granica `ui/`+`game/` ↔ `net/` nije opisana u fazi 0.
- **Predložena akcija:** U fazi 0 (pre izdavanja naloga) zaključati `client/src/net/index.ts` sa potpisima funkcija i tipovima stanja slanja (sa privremenim telom) i odrediti vlasnika `client/src/main.ts` (kostur u fazi 0 koji povezuje ugovorene module, ili izričito u `04-1`). Takođe u fazi 0 obezbediti da privremeni `sim/` ima determinističan `createRun`/`step`/`result`/`replay` tako da `npm test -w server` (uključujući test za `mismatch`) radi nezavisno od završetka `04-1`.

### N4 — Protivrečnost za proveru 3 (`tools/kill`) na javnoj adresi i neproverena kompatibilnost SQLite baze sa `hakaton-backup`

- **Nalaz:** Faza 2 zahteva da se „provere 2 i 3 ponavljaju na javnoj adresi“, a K-B traži „upis preživi `kill -9` na serveru“. Tu postoje tri rupe: (1) `docs/ugovor.md:696` izričito zabranjuje `FAULT_EXIT_AFTER_COMMIT=1` na javnoj adresi, pa taj deo `tools/kill` ne sme da se pokreće na produkcionom serveru; (2) postojeći `deploy/kill-test.mjs` gađa `/health` i `/number` probne aplikacije i ne radi na pravoj igri, a plan ne definiše SSH režim za `tools/kill` niti kako čita `GET /api/tablet` bez lepljenja ključa; (3) `deploy/compose.yml` pored igre podiže `hakaton-backup` (`node:22.23.5-alpine`, `deploy/backup/backup.js:51`) koji nad SQLite fajlom u `/data` radi `new DatabaseSync(source, { readOnly: true })` + `VACUUM INTO`, dok plan ne određuje verziju baznog Node image-a u `deploy/Dockerfile` (`docs/arhitektura.md:48` kaže Node 24, a `deploy/` koristi Node 22.23.5), ni režim žurnala SQLite-a (`WAL` vs `DELETE`), niti u K-A proverava da `backup.js --once` prolazi nad otvorenom bazom pod `read_only: true`.
- **Ozbiljnost:** high
- **Dokaz:** `docs/ugovor.md:696` („u kontejneru na javnoj adresi nisu postavljene“); `origin/task/03-server:deploy/kill-test.mjs:53` (`/health`, `/number`); `deploy/README.md:55` (ne `docker kill`, nego `kill -9` na `node` procesu); `deploy/compose.yml:40-78` i `deploy/backup/backup.js:50-67`; `docs/arhitektura.md:48`.
- **Predložena akcija:** Razdvojiti `tools/kill` na lokalni režim (`kill -9` procesa `node` + `FAULT_EXIT_AFTER_COMMIT=1` + jedan prolaz `deploy/backup/backup.js --once`) i javni režim (samo `kill -9` procesa `node` preko SSH-a, bez `FAULT_EXIT_AFTER_COMMIT`, uz čitanje ključa iz okruženja/lokalnog fajla). U fazi 0 izričito izabrati bazni image za `deploy/Dockerfile` (usklađeno sa `docs/arhitektura.md:48`) i u K-A uključiti prolaz `backup.js --once` nad otvorenom SQLite bazom da `hakaton-backup` ne ode u `unhealthy` posle 15 minuta.

### N5 — Pogrešna tvrdnja o invarijanti I7, izostavljeno pravilo za `X-Contract-Version` i nedefinisano izvođenje ključa prikaza

- **Nalaz:** Plan navodi „I7 važi sam po sebi, jer dodataka još nema“, što protivreči definiciji I7 u arhitekturi: I7 pokriva i rad bez trajnog čuvanja (`localStorage`), a `04-2` već koristi `localStorage` za identitet, opis runde, paket i komande. Pored toga: (1) plan nigde u nalozima `04-2` i `04-3` ne prenosi pravilo iz ugovora da odgovor bez zaglavlja `X-Contract-Version` nije naš server i tretira se kao greška mreže (kritično za `client/src/net/` i za `tablet/` kad Cloudflare/Caddy vrati 502/503 tokom restarta); (2) odluka lead-a da se `displayKey` izvodi iz `EVENT_SECRET` nema propisanu formulu, pa postoji rizik da implementacija koristi nasumičan ključ po startu (puca na restartu) ili direktno `EVENT_SECRET` (otkrivanje tajne za potpisivanje rundi).
- **Ozbiljnost:** high
- **Dokaz:** `docs/arhitektura.md:41` („Bez service worker-a, Wake Lock-a i trajnog čuvanja igra se i dalje igra i šalje rezultat dok je stranica otvorena“); `docs/ugovor.md:100,306,467,634-644`; `task.md` „Rez po odeljku ugovora“ i „Šta je odlučeno pre plana“.
- **Predložena akcija:** Dopuniti naloge: (1) u `04-2` svaki pristup `localStorage`-u obaviti sa rezervom u memoriji i povratnim signalom ka `ui/` za poruku „Ne zatvaraj stranicu dok se rezultat ne pošalje“, uz unit test sa onemogućenim `localStorage`-om; (2) u `04-2` (`client/src/net/`) i `04-3` (`tablet/`) dodati obaveznu proveru `X-Contract-Version` i test za 200/502 HTML odgovor bez tog zaglavlja; (3) propisati tačno determinističko izvođenje ključa prikaza (npr. `HMAC-SHA256(EVENT_SECRET, "display-key")` skraćeno na 32 heksadecimalna znaka, poređenje sa `crypto.timingSafeEqual`), uz test da je ključ isti posle restarta i različit od `EVENT_SECRET`.

### N6 — Nesaglasnost sa odeljkom 4 (potezi druge verzije simulacije), nepotpun obim `contract/` i `GET /api/op/state`, i neoznačen `CONTRACT_VERSION = 2`

- **Nalaz:** Četiri ugovorna detalja u planu odstupaju od `docs/ugovor.md` ili su nedorečena: (1) plan u tabeli za odeljak 4 kaže da server odbija poteze `POWER` i `CONTINUE` sa `400 invalid` bez ograde da to važi **samo za istu `simVersion`** — za rundu druge verzije ugovor izričito zabranjuje tumačenje vrste poteza i traži potvrdu sa `verify: "none"` (I10); (2) faza 0 korak 3 navodi `contract/` „za četiri poruke“, iako 04 sprovodi pet HTTP putanja (`/api/round`, `/api/run`, `/api/tablet`, `/api/op/state`, `/healthz`), plus oblik greške i paket sadržaja; (3) za `GET /api/op/state` plan navodi samo `tabletUrl`, `server` i `mismatches`, bez zahteva da ostatak odgovora (`settings`, `packs`, `hours`, ostali brojači u `stats`) poštuje punu šemu ugovora; (4) podizanje ugovora na verziju 2 podrazumeva `X-Contract-Version: 2` i `contractVersion: 2` u `/healthz` i `/api/op/state`, što nije izričito upisano u plan. Takođe, nalog `04-2` nema test pravila iz odeljka 2 da druga runda istog `playerId` ne menja već upisan `nick`, niti navodi vremensku zonu za `hour.label` u `GET /api/tablet`.
- **Ozbiljnost:** high
- **Dokaz:** `docs/ugovor.md:108,199,451,477-490,693`; `task.md` „Rez po odeljku ugovora“, „Ugovor, verzija 2“ i „Faza 0“, korak 3.
- **Predložena akcija:** Precizirati u planu i nalogu `04-2`: (1) odbijanje nepoznatih vrsta poteza (uključujući `POWER`/`CONTINUE` u 04) važi samo kad je `round.simVersion === SIM_VERSION`, a za drugu verziju server proverava samo da su elementi `inputs` trojke celih brojeva i prihvata rundu kao `verify: "none"` (uz test oba slučaja); (2) `contract/` u fazi 0 obuhvata svih pet putanja, telo greške, šemu paketa i konstantu `CONTRACT_VERSION = 2`; (3) `GET /api/op/state` i `GET /api/tablet` vraćaju sva obavezna polja po ugovoru (sa `hours: []`, `bank.code: null`, i `hour.label` u `Europe/Belgrade`); (4) dodati test u `04-2` da kasnija runda ne prepisuje `nick`.

### N7 — Provera P5 i kriterijum 2: nedostaju stranica `/check`, zlatni test za `SIM_VERSION`, 20 samostalnih automatizovanih rundi i ograničenja snimača/učestalosti

- **Nalaz:** Arhitektura propisuje P5 kao prvi korak taska 04, uključujući snimljenu rundu sa otiscima neposredno pre i posle sudara, otisak na svakih 600 koraka, test koji pada ako se otisak promeni bez rasta `SIM_VERSION` i stranicu `/check` za pravi Safari na Mac mini-ju. Plan nigde ne pominje `/check` niti test za `SIM_VERSION` i međukorake. Dalje, `tools/match` automatizuje samo 16 rundi (8 Chromium + 8 WebKit) i oslanja se na 4 ručne runde sa telefona da stigne do 20 (što znači da K-C lokalno ne proverava 20 rundi), ne zahteva da runde dostignu nenultu visinu i više odskoka (pa bi i runda sa trenutnim padom na visini 0 prošla `mismatch: false`), i ne navodi kako izbegava ograničenje učestalosti od 1 runde na 5 s po `playerId` (`ugovor.md:104`). Najzad, nalog `04-1` ne navodi obavezno završavanje runde na 36.000 koraka / 6.000 poteza niti odluku iz `decisions.md` da je vođenje relativno prevlačenje palca u donjoj polovini ekrana sa zidovima na ivicama.
- **Ozbiljnost:** medium
- **Dokaz:** `docs/arhitektura.md:86-87,227,231`; `docs/ugovor.md:102,104`; `decisions.md` („Upravljanje i potez MOVE (task 02-dizajn)“); `task.md` Acceptance kriterijum 2 i opis `tools/match` i `04-1`.
- **Predložena akcija:** (1) Dodeliti stranicu `/check` nalogu `04-1` (ili izričito zabeležiti odstupanje ako se u Safari-ju na Mac mini-ju i MacBook-u pušta druga deterministička skripta nad istom snimljenom rundom); (2) u `04-1` dodati zlatni test snimljene runde za `SIM_VERSION` sa otiskom pre/posle sudara i na svakih 600 koraka, završavanje runde na granici 36.000 koraka / 6.000 poteza, i eksplicitno preneti iz `decisions.md` relativno prevlačenje u donjoj polovini + zidove na ivicama; (3) u `tools/match` podići automatizovani deo na najmanje 20 rundi (npr. 10 Chromium + 10 WebKit u dva ritma), sa uslovom da svaka runda ima nenultu visinu i više poteza i zaseban `playerId` (da ne udari u 429), plus 4+ runde sa telefona i 2 iz Safari-ja.

### N8 — Aktivirani element za doslovno izvršavanje naloga, provera kriterijuma 5 i pravilo nezavisnosti testova nisu ugrađeni u faze plana

- **Nalaz:** (1) Tabela „Aktivirani elementi“ sadrži „Provera da izvršilac može doslovno da izvrši svoj nalog“, ali plan u fazama 0–3 nema korak koji to proverava pre slanja naloga `04-1`–`04-3`. (2) Kriterijum 5 („Isti kod se pokreće lokalno jednom komandom; komanda piše u README“) nema eksplicitan korak provere niti plan opisuje kako jedna komanda (`npm run dev` / `npm start`) služi sve tri stranice (`/`, `/tablet/`, `/operator/`), `/content/` i `/api` na jednom portu bez podešavanja (i kako se lokalno saznaje podrazumevani `OPERATOR_KEY` za otvaranje iPad stranice). (3) U testovima naloga `04-2` nedostaje provera da server odbija pokretanje sa podrazumevanim tajnama kad je `NODE_ENV=production`.
- **Ozbiljnost:** medium
- **Dokaz:** `task.md`, „Aktivirani elementi“, Acceptance kriterijum 5, Faze 0–2 i tabela naloga `04-2`; `docs/arhitektura.md:53,261`.
- **Predložena akcija:** (1) Na kraju faze 0 (pre izdavanja naloga) dodati proveru izvodljivosti svakog naloga nad stvarnim kosturom (sve putanje, tipovi i test komande rade odmah posle `git switch`); (2) u fazi 0 i fazi 2 proveriti kriterijum 5: `npm start` bez promenljivih okruženja diže jedan proces na `localhost` koji služi sve tri stranice i `/api`, a u `README.md` stoji tačna komanda i podrazumevani lokalni ključ operatera (samo za razvoj); (3) u testove `04-2` dodati proveru odbijanja starta u `NODE_ENV=production` bez `OPERATOR_KEY`, `EVENT_SECRET` i `PUBLIC_URL`, i zabeležiti u fazi 3 da reviewer dodaje nezavisne testove otkaza ako je server pisao isti model (Claude) koji piše `tools/`.

### N9 — Budžet od 6000 poteza u izmeni 3 ugovora v2 nema rezervu za buduće vrste poteza

- **Nalaz:** Izmena 3 ograničava snimač na 1 `MOVE` na 6 koraka uz granicu od 6000 poteza i 36.000 koraka (`36000 / 6 = 6000`). U tasku 04 postoji samo `MOVE`, pa to staje tačno, ali čim taskovi 05 i 06 dodaju poteze `POWER` i `CONTINUE`, desetominutna runda sa neprekidnim prevlačenjem preći će 6000 poteza i biće prekinuta pre 36.000 koraka.
- **Ozbiljnost:** low
- **Dokaz:** `task.md` „Ugovor, verzija 2“, tačka 3, i `docs/ugovor.md:102`.
- **Predložena akcija:** U `04-1` obavezno sprovesti završavanje runde na bilo kojoj od dve granice (`steps === 36000` ili `inputs.length === 6000`), a u `Deferred` belešci uz opciju (a)/(b) dodati napomenu da `POWER` i `CONTINUE` dele isti budžet od 6000 poteza.

CHALLENGE_READY 04
---

## Review 04 — krug 1 (poziv B)

*Task: `04-najtanji-put` · Opseg: `završni` · Krug: `1` (poziv B) · Reviewer: Gemini · 2026-12-06 05:29 · Do roka (11:15 po `45d5695`): ~5 h 46 min · Verzija zahteva: `7f093d4` (stanje pri upisu: `fca5784`) · Commit koda: `93daa82` (grana `task/04-najtanji-put`, worktree `hakaton-wt/04-najtanji-put`).*

Fokus: bezbednost i ispravnost podataka — ključ operatera i ključ prikaza (poređenje, izvođenje, gde se pojavljuju) · granice ulaza i redosled obrade komande · isti ključ najviše jednom i pri istovremenim zahtevima · stanje samo kroz `applyEvent` · trajni upis · odbijanje starta u produkciji · nadimak kao tekst · `#k=` na stranici za iPad.

**Dodati testovi otkaza (nisu commit-ovani, po uputstvu kartice):**
- `server/test/review-b.test.ts` — 12 testova: **6 pada** (reprodukcije nalaza B1, B3, B4), **6 prolazi** (konkurentni sukob ključa, odbačena komanda bez traga, `__proto__` / loš JSON / neuređeni potezi / zaglavlja, 404 zaglavlja, `Bearer` rubni slučajevi, sačuvan ishod posle `event_reset`).
- `client/test/review-b.test.ts` — 3 testa: **1 pada** (reprodukcija nalaza B2), **2 prolaze** (`QuotaExceededError` samo na ključu runde, `403` bez `X-Contract-Version` ne briše rundu).
- `npm run check` (`tsc --noEmit`) prolazi bez greške i sa novim testovima. Postojećih 90 testova i `npm run lint` prolaze.

---

### Nalaz B1 — `hour_final` se upisuje samo u `onRequest`, pa komanda ili čitanje preko granice sata kvare redosled događaja i dobitnika

- **Nalaz:** `closeHours(ctx)` se poziva samo u Fastify `onRequest` hook-u (`server/src/app.ts:59`), pre asinhronog čitanja tela zahteva i pre nego što sama ruta pročita `ctx.now()`. Ako sat pređe `hourBoundary(hour)` između `onRequest` i tela handlera (npr. spor 100 KB `POST /api/run` preko Wi-Fi-ja u sali, ili otkucaj sata između `onRequest` i `GET /api/op/state`): (1) `POST /api/run` upiše `run_accepted` (sa `ts >= hourBoundary`, `late: true`) **pre** nego što je `hour_final` uopšte upisan u tabelu događaja, suprotno ugovoru (odeljak 12: *"`hour_final` … u prvom koraku obrade na granici sata ili posle nje, pre same komande"*); u tasku 06 ista šema dopušta da `POST /api/op/hide` stigne preko granice i sakrije dobitnika **pre** upisa `hour_final`; (2) `GET /api/op/state` vraća `final: true` uz `winner: null` iako važeći dobitnik postoji.
- **Težina:** `high` (narušava redosled tabele događaja, ugovor odeljak 12 / P6 i kriterijum 4).
- **Dokaz ili reprodukcija:** `server/src/app.ts:55-61`, `server/src/routes/run.ts:42`, `server/src/routes/opState.ts:20,46-52`. Reprodukovano sa dva pada u `server/test/review-b.test.ts`:
  - `writes hour_final BEFORE a command whose handler timestamp is at or after hourBoundary` → `finalIdx === -1` (`run_accepted` je upisan bez prethodnog `hour_final`).
  - `GET /api/op/state never reports final: true with winner: null when a winning run exists` → `hourEntry.final === true`, `hourEntry.winner === null`.
- **Predložena akcija:** Dodati parametar `ts: number = ctx.now()` u `closeHours(ctx, ts)` (`server/src/table.ts:44`) i pozivati `closeHours(ctx, ts)` sinhrono unutar svake `/api` rute sa istim `ts` odmah nakon `const ts = ctx.now()` (pre upisa komande u `run.ts`, pre čitanja `state.finals` u `opState.ts`, i u `round.ts`/`tablet.ts`), umesto oslanjanja na `onRequest`.

---

### Nalaz B2 — Presečeno telo `200 OK` odgovora briše sačuvanu rundu sa telefona i ruši prikaz rezultata

- **Nalaz:** U `client/src/net/index.ts:151-156`, `call()` guta grešku iz `await res.json()` i vraća `{ status: 200, json: null }`. Zatim `send()` (`client/src/net/index.ts:222-227`) proverava samo `res.status >= 200 && res.status < 300`, odmah poziva `remove(key)` (trajno briše `game.cmd.run:{runId}` iz `localStorage`) i šalje slušaocima `{ kind: 'accepted', runId, response: null as RunResponse }`. U `client/src/ui/texts.ts:32`, `s.response.height` baca `TypeError` (koji `emit` proguta), pa runda nestaje sa telefona bez ponovnog slanja, a ekran kraja ostaje zauvek na „Sačuvano na telefonu, šalje se". Za razliku od `tablet/src/logic.ts` i `operator/src/logic.ts` (koji proveravaju oblik JSON-a i pri kvaru tela ostaju u `offline`), `client/src/net/` ne proverava telo `2xx` odgovora pre brisanja komande.
- **Težina:** `high` (gubitak potvrde / sačuvane runde pri prekidu veze usred tela odgovora — direktno krši I1/I2 i pravilo telefona iz odeljka 1 ugovora).
- **Dokaz ili reprodukcija:** `client/src/net/index.ts:151-156, 222-227`, `client/src/ui/texts.ts:32`. Reprodukovano u `client/test/review-b.test.ts`:
  - `truncated 200 JSON body (mid-stream drop with X-Contract-Version) must NOT delete the stored run` → `storage.getItem(key)` je `null` posle prvog presečenog odgovora `new Response('{"runId":', { status: 200, headers: OUR })`.
- **Predložena akcija:** U `call()` ne gutati grešku parsiranja JSON-a za `2xx` (baciti `NetError` da bi `send()` sačuvao komandu i ponovio zahtev); dodatno u `send()` pre `remove(key)` proveriti da `res.json` ima oblik `RunResponse` (`runId === cmd.body.runId`, `typeof height === 'number'`, `status === 'accepted'`), a inače ga tretirati kao grešku mreže i ponoviti slanje.

---

### Nalaz B3 — `POST /api/run` prihvata i trajno upisuje neispravan `permit` (bez poteza vrste 3) i `MOVE` van opsega `0..1023`

- **Nalaz:** `server/src/routes/run.ts` ne sprovodi dva izričita ograničenja iz odeljka 4 ugovora pre trajnog upisa `run_accepted` u append-only tabelu događaja:
  1. `permit` se prihvata (`200`, `onTable: true`, `permitUsed: false`) i upisuje u `events.body` čak i kad među `inputs` nema nijednog poteza vrste 3 (`CONTINUE`), suprotno pravilu: *"`permit`: postoji samo ako među potezima ima vrsta 3."*
  2. Za istu verziju simulacije (`sameVersion === true`), `run.ts:52` proverava samo `input[1] !== INPUT_MOVE`, ali nikad ne proverava da je vrednost `input[2]` u opsegu `0 .. MOVE_MAX` (`0..1023`, konstanta već izvezena iz `@hakaton/contract`). Iako `sim/src/index.ts:169` tiho odseca vrednost na `0..1023`, neispravni potezi (`-1`, `1024`) prolaze kao `200` i trajno ulaze u `events.sqlite`.
- **Težina:** `medium` — utiče na acceptance kriterijum 4 (poštovanje `docs/ugovor.md`, odeljak 4, i čistoća zapisa u tabeli događaja koju nasleđuju taskovi 05 i 06).
- **Dokaz ili reprodukcija:** `server/src/routes/run.ts:24-27, 51-54`, `contract/src/index.ts:102-113`. Reprodukovano u `server/test/review-b.test.ts`:
  - `rejects permit when there is no CONTINUE (kind 3) input` → vraća `200` umesto `400 invalid`.
  - `rejects out-of-range MOVE values (< 0 or > 1023) for same simVersion` → vraća `200` umesto `400 invalid`.
- **Predložena akcija:** (1) U koraku 1 (`run.ts`, ili pomoćnoj funkciji u `contract/`) odbiti sa `400 invalid` ako postoji `body.permit` a u `body.inputs` nema poteza vrste `INPUT_CONTINUE` (3); (2) u koraku 4 (`if (sameVersion)`) proveriti `input[1] !== INPUT_MOVE || input[2] < 0 || input[2] > MOVE_MAX` i vratiti `400 invalid`.

---

### Nalaz B4 — Prazan `DISPLAY_KEY=` (kao u `deploy/.env.example`) obara start u produkciji; provera `PUBLIC_URL` propušta neispravne URL-ove

- **Nalaz:** `deploy/.env.example:18` sadrži liniju `DISPLAY_KEY=` bez vrednosti (`# Leave it out normally.`). Pod Docker Compose `env_file: .env`, prazna linija `DISPLAY_KEY=` postavlja `process.env.DISPLAY_KEY = ""` (ne `undefined`). U `server/src/env.ts:36`, uslov `src.DISPLAY_KEY !== undefined && src.DISPLAY_KEY.length < 32` odbija prazan string i **ruši pokretanje servera u produkciji**, iako linija 50 (`src.DISPLAY_KEY || deriveDisplayKey(eventSecret)`) tretira prazan string kao nepostavljen. Uz to, izraz `!/^https:\/\/[^/]+$/.test(publicUrl)` (`server/src/env.ts:35`) prihvata `https://hakaton.autoservisx.rs?x=1` i `https://user:pass@hakaton.autoservisx.rs`, što bi pokvarilo `tabletUrl` i `joinUrl`.
- **Težina:** `medium` — utiče na acceptance kriterijum 1 / K-B (start i objava na javnom serveru ako se `/srv/hakaton/.env` pravi iz `deploy/.env.example`).
- **Dokaz ili reprodukcija:** `server/src/env.ts:35-36, 50`, `deploy/.env.example:18`. Reprodukovano u `server/test/review-b.test.ts`:
  - `empty DISPLAY_KEY="" (as copied from deploy/.env.example) falls back to derived key instead of crashing` → baca `refusing to start in production: DISPLAY_KEY, when set, must be at least 32 characters`.
  - `rejects malformed PUBLIC_URL with query string or credentials` → ne baca grešku.
- **Predložena akcija:** U `server/src/env.ts:36` promeniti proveru u `if (src.DISPLAY_KEY && src.DISPLAY_KEY.length < 32)` (da prazan string pada na `deriveDisplayKey`, usklađeno sa linijom 50), a `publicUrl` proveriti preko `new URL(publicUrl)`: `u.protocol === 'https:' && u.pathname === '/' && !u.search && !u.hash && !u.username && !u.password`.

---

### Obavezno pitanje za adversarni prolaz (`workflow.md`, §4.5)

- **Koju dimenziju ulaza, stanja ili okruženja svi postojeći testovi drže stalnom, i koji je najmanji test koji menja najrizičniju?**
  1. Svi postojeći testovi servera držali su **sat konstantnim tokom jednog HTTP zahteva** (pretpostavljajući da `now()` u `onRequest` uvek daje isto vreme kao `now()` u samom handleru posle čitanja tela), što je sakrilo B1. Najmanji test koji to menja je prvi test u `server/test/review-b.test.ts` (sat prelazi sa `boundary - 1` na `boundary` između poziva 1 i poziva 2).
  2. Svi postojeći testovi `client/src/net/` držali su **JSON telo svakog `200 OK` odgovora sa `X-Contract-Version` kompletnim i ispravnim**, što je sakrilo B2. Najmanji test koji to menja je prvi test u `client/test/review-b.test.ts` (odgovor `200` sa `X-Contract-Version` i presečenim JSON telom `{"runId":`).

---

### Provereno bez nalaza (poziv B)

- **Ključ operatera i ključ prikaza:** domenski razdvojen `HMAC-SHA256(EVENT_SECRET, "display-key:v1").slice(0, 32)` (`server/src/env.ts:25`), poređenje u konstantnom vremenu preko SHA-256 + `timingSafeEqual` (`server/src/sign.ts:24-28`), `Bearer` rubni slučajevi odbijeni sa `401` i `no-store`, u produkciji ključevi se ne štampaju u log (`server/src/main.ts:43-47`).
- **`#k=` na stranici za iPad i panel operatera:** `tablet/src/main.ts` čita `#k=`, čuva u `localStorage` i odmah briše fragment sa `history.replaceState`; `operator/src/view.ts` proverava `safeHttpUrl` i stavlja `rel="noopener noreferrer"`; `input.type = 'password'` i `autocomplete = 'off'`.
- **Nadimak kao tekst (I8):** nijedan fajl u `tablet/src/`, `operator/src/`, `client/src/` ne koristi `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval` ni `new Function`; sav tekst servera ide isključivo kroz `textContent`.
- **Isti ključ najviše jednom i konkurentnost:** nula `await`-ova između `findByKey` i `ctx.record()` u `run.ts` (i u `round.ts`); sinhroni `node:sqlite` (`PRAGMA synchronous = FULL`, `busy_timeout = 5000`, `key TEXT UNIQUE`); istovremena dva `POST /api/run` sa istim `runId` i **različitim** telima daju tačno jedan `200`, jedan `409` i jedan događaj; odbijena runda ne ostavlja trag i isti `runId` posle toga uspeva; prihvaćen `runId` vraća sačuvan `200` i posle `event_reset`; `__proto__`, loš JSON, `text/plain`, neuređeni potezi, `step === steps`, `steps === 0`, višak polja i `404 /api/*` svi vraćaju ispravan kod sa `X-Contract-Version` i `Cache-Control: no-store`.
- **Stanje samo kroz `applyEvent`:** provera celog `server/src/` potvrđuje da se `state` nigde ne menja van `server/src/state.ts:applyEvent`.
- **Statički fajlovi i paketi:** učitani jednom u memoriju (`Map`) pri pokretanju (`server/src/files.ts`) — bez čitanja sa diska po zahtevu, path traversal nemoguć.
- **I7 i captive portal u `client/src/net/`:** `QuotaExceededError` samo na ključu runde pada u memoriju i runda se ipak šalje; `403` bez `X-Contract-Version` ne briše sačuvanu rundu.

### Pitanja za Luku

*(Nema — sva četiri nalaza su jasna po ugovoru v3 i `deploy/.env.example`, rešava ih lead u `apply 04`.)*

REVIEW_READY 04 krug 1

---

## Review 04 — krug 1 (poziv A)

- **Preostalo vreme do roka (`2026-12-06 11:15`, `decisions.md` `45d5695`):** ~5 h 45 min (u 05:30).
- **Task:** `04` (`04-najtanji-put`) · **Verzija zahteva:** `fca5784` · **Commit koda:** `93daa82` (diff protiv `main` `0b82a61`).
- **Opseg:** završni · **Review krug:** 1 · **Fokus (poziv A):** invarijante `I1`, `I2`, `I3`, `I6`, `I8`, `I10` (`docs/arhitektura.md`); usklađenost sa `docs/ugovor.md` verzija 3 i tabelom „Rez po odeljku ugovora“; vlasništvo foldera; interfejs `client/src/net/` prema `client/src/game/` i `client/src/ui/`; poklapanje telefona i servera uključujući snimač poteza. *(Van opsega ovog poziva: poziv B, provere na javnoj adresi i C1.)*
- **Nezavisno pokrenute provere nad `93daa82`:** `npm test` — 90/90 prošlo (`contract` 7, `sim` 12, `server` 19, `client` 21, `tablet` 24, `operator` 7); `npm run check` (`tsc --noEmit`) — prošlo; `npm run lint` (`eslint sim/src`) — prošlo.

### Kratka ocena oblasti bez nalaza (u opsegu poziva A)

- **Invarijante I3, I6, I8, I10:** Server za istu `simVersion` uvek računa visinu preko `replay` (I3); iPad stranica i panel čitaju samo od servera, čuvaju samo ključ, proveravaju `X-Contract-Version` i oblik tela i drže poslednju sliku bez veze (I6); u celom `client/src/`, `tablet/src/` i `operator/src/` nema nijednog `innerHTML` / `outerHTML` / `insertAdjacentHTML` / `document.write` — sve ide kroz `textContent`, uz proveru `safeHttpUrl` za link u panelu (I8); druga `simVersion` se potvrđuje bez tumačenja vrsta poteza sa `verify: "none"` i `why: "old_version"`, a klijent osvežava stranicu sa `?sim=` zaštitom od petlje (I10).
- **Vlasništvo foldera i granice modula:** Sva tri spojena pod-naloga (`15cf6a7` za `04-1`, `10e745b` za `04-2`, `97512ad` za `04-3`) strogo su poštovala vlasništvo foldera. `client/src/game/` uopšte ne uvozi `client/src/net/` ni `client/src/ui/`, `client/src/ui/` uvozi samo tip `RunState` iz `../net`, a povezivanje je izolovano u `client/src/main.ts`.
- **Interfejs `client/src/net/`:** Zamrznuti potpisi (`initNet`, `loadRound`, `submitRun`, `onRunState`) i dodaci za task 06 iz `93daa82` (opcioni `permit` i `runId` u `FinishedRun`, `reportPosition`) čisti su, povratno kompatibilni i ne ubacuju `permit: undefined` u JSON telo.
- **Snimač poteza (`client/src/game/recorder.ts`) i `sim/src/index.ts`:** `sim/` prima isključivo poteze koje snimač zapiše (najviše jedan `MOVE` na 6 koraka, `0..1023`), runda se završava na padu, `36000` koraka ili `6000` poteza, a `sim/src/index.ts` koristi čistu 32-bitnu celobrojnu aritmetiku bez uvoza.

### Nalazi

Fokus: invarijante `I1`, `I2`, `ugovor.md` §1 i §4, interfejs `client/src/net/`

- **A1 — Skraćen ili ne-JSON odgovor `2xx` u `client/src/net/index.ts` trajno briše sačuvanu rundu i tiho ruši prikaz potvrde** · **Težina:** `medium` *(utiče na kriterijum prihvatanja 4 / I1, I2 i ugovor §1, §4 — za ispravku pre spajanja)* · **Dokaz ili reprodukcija:** U `client/src/net/index.ts:194-200`, `call()` hvata svaku grešku u `res.json()` i vraća `{ status: 200, json: null }`. Zatim `send()` (`client/src/net/index.ts:272-277`) za svaki `2xx` bez provere tela odmah zove `remove(key)` (briše `game.cmd.run:{runId}`) i šalje `emit({ kind: 'accepted', runId, response: res.json as RunResponse })`. Ako veza na mobilnoj mreži pukne posle prijema zaglavlja (`X-Contract-Version` je stiglo) a pre kraja JSON tela, `client/src/ui/texts.ts:31` baca `TypeError` na `s.response.height`, `emit()` (`client/src/net/index.ts:239`) tiho guta izuzetak, komanda je već obrisana pa se ne ponavlja, i igrač ostaje zaglavljen na „Sačuvano na telefonu, šalje se“ umesto da ponovljeni idempotentni zahtev dobije celo 200 telo i prikaže „Upisano: {visina}“. (Poređenja radi, `tablet/src/logic.ts:73-74` i `operator/src/logic.ts:47-48` ispravno tretiraju nevalidan 200 JSON kao `offline`.) · **Predložena akcija:** U `send()` pre `remove(key)` i `emit('accepted')` proveriti da je `res.json` validan `RunResponse` objekat (`status === 'accepted'`, `typeof height === 'number'`, `typeof runId === 'string'`, `why === null || typeof why === 'string'`); u suprotnom zadržati komandu i ponoviti slanje po pravilu telefona. Dodati test u `client/test/net.test.ts`.

Fokus: usklađenost sa `docs/ugovor.md` verzija 3 (§4 „Dobitnik sata“)

- **A2 — `closeHours()` se izvršava u `onRequest` hook-u sa drugim `ctx.now()` nego handler, pa radnja sa `ts >= hourBoundary` može da stigne pre `hour_final`** · **Težina:** `medium` *(krši eksplicitno pravilo `docs/ugovor.md:274` i pogađa task 06; za samo zatvaranje kriterijuma taska 04 može po `config.md` u `Deferred` ako je tesno sa vremenom, ali je ispravka ~5 linija i preporučuje se sada)* · **Dokaz ili reprodukcija:** `docs/ugovor.md:274` propisuje da se na početku svakog koraka obrade, pre same komande, upiše `hour_final`, tako da *„nijedna radnja sa `ts` na granici ili posle nje ne može da stigne pre `hour_final`“*. U `server/src/app.ts:59`, `closeHours(ctx)` se poziva u asinhronom `onRequest` hook-u (pre čitanja i parsiranja tela do 128 KB i pre provere ključa na `/api/tablet` i `/api/op/state`), dok `server/src/routes/run.ts:39` čita `const ts = ctx.now()` tek kasnije u handler-u. Ako sat pređe `hourBoundary(hour)` dok telo zahteva putuje preko mreže, `closeHours` ne zatvara sat, pa se `run_accepted` upisuje sa `ts >= hourBoundary(hour)` pre `hour_final`. U tasku 06 ista pukotina omogućava da `POST /api/op/hide` čije je zaglavlje stiglo tik pre granice, a telo na/posle granice, sakrije igrača pre upisa `hour_final` i promeni dobitnika sata (`ugovor.md:274,277`). Pored toga, neautorizovan zahtev na `/api/op/state` ili `/api/tablet` okida upis `hour_final` pre odbijanja 401. · **Predložena akcija:** Dodati parametar `ts` funkciji `closeHours(ctx, ts)`, ukloniti poziv iz `onRequest` (`server/src/app.ts:59`), i pozivati `closeHours(ctx, ts)` sinhrono u svakom `/api` handler-u posle parsiranja tela i provere pristupa sa istim `ts = ctx.now()` koji koristi sama obrada. Ako se odloži u `Deferred`, obavezan okidač: pre uvođenja `POST /api/bank` i `POST /api/op/hide` u tasku 06.

Fokus: poklapanje telefona i servera (P5, Kriterijum 2)

- **A3 — `tools/match.mjs` ne vodi pravog klijenta (`/`), `Recorder`, `FixedStep` ni dva ritma crtanja kako traži P5** · **Težina:** `medium` *(utiče na verodostojnost dokaza za Kriterijum 2 / P5 iz `docs/arhitektura.md:227` i plana `task.md`)* · **Dokaz ili reprodukcija:** `docs/arhitektura.md:227` (P5) i plan u `task.md` (`tools/match`) kažu: *„Playwright vodi pravog klijenta u Chromium-u i WebKit-u, u dva ritma crtanja, i šalje runde pravom serveru.“* Međutim, `tools/match.mjs:42-88` otvara praznu stranicu (`about:blank`), ubacuje esbuild paket `sim/src/index.ts` + `sim/test/bot.ts`, pokreće `S.botRun` (koji direktno generiše poteze bez `Recorder`, `FixedStep`/`runLoop`, `game.ts` i `client/src/net/index.ts`) i šalje `POST /api/run` iz Node-ovog `fetch`. Time je dobro dokazan determinizam samog `sim/` između Chromium-a, WebKit-a i Node-a (20 rundi + granica 36.000/6.000 + 2 negativne kontrole), a `Recorder` je pokriven jediničnim testom u Node-u (`client/test/recorder.test.ts`), ali stvarna browser putanja (`/` → `Recorder` → `FixedStep` u dva ritma → `submitRun`) nije pokrivena u `tools/match.mjs`. · **Predložena akcija:** Dodati u `tools/match.mjs` bar po jednu rundu u Chromium-u i WebKit-u kroz učitanu stranicu `/` (ili kroz `Recorder` + `FixedStep` u dva ritma frejmova sa slanjem preko `client/src/net/`); ili, ako se zbog roka 11:15 ne menja `tools/match.mjs`, izričito suziti tvrdnju dokaza za Kriterijum 2 na kartici (Pravilo 3) na `sim/` + `botRun`, uz obavezan ručni prolaz pravog klijenta na telefonima i Safari-ju (K-C).

Fokus: vlasništvo foldera i zatvorena granica `sim/` (`docs/ugovor.md` §10)

- **A4 — Šira površina izvoza `sim/` i nedostajuće ESLint pravilo za operator množenja** · **Težina:** `low` · **Dokaz ili reprodukcija:** (1) `sim/src/index.ts:77` izvozi `idiv`, čega nema na zatvorenom spisku u `docs/ugovor.md:587-610` (niko ga van `sim/` ne uvozi). (2) `client/src/check.ts:5-6` direktno uvozi `../../sim/test/golden.json` i `../../sim/test/golden` (već zabeleženo u `claude-pass.md`; oba foldera pripadaju Luki u 04/05). (3) `eslint.config.js` zabranjuje `/`, `/=`, `**`, decimalne literale, `Math.*` i `import`, ali ne zabranjuje `*` / `*=` (iako `docs/arhitektura.md:82` traži `Math.imul`); u trenutnom `sim/src/index.ts` nema `*`, ali pravilo je zaštita za task 05. · **Predložena akcija:** Ukloniti `export` sa `idiv` u `sim/src/index.ts:77`, i pre proširenja simulacije u tasku 05 dodati zabranu `*` / `*=` u `eslint.config.js`.

Fokus: sitna usklađenost sa ugovorom v3 i rubni slučajevi klijenta

- **A5 — Manja odstupanja validacije, rubni slučaj bez `localStorage` i zaostali redovi u tabeli plana** · **Težina:** `low` · **Dokaz ili reprodukcija:** (1) `server/src/routes/run.ts:51-54` za `sameVersion` ne proverava opseg vrednosti `MOVE` (`0..1023`, `ugovor.md:193`; `sim/src/index.ts:170` tiho seče na opseg) niti odbija polje `permit` kada među potezima nema vrste 3 (`ugovor.md:189`). (2) `contract/src/index.ts:18` (`NICK_PATTERN`) dozvoljava nadimak od samih razmaka (`"   "`) i ćirilične kombinujuće znakove (`U+0483–U+0489` u opsegu `Ѐ-ӿ`); ne narušava I8 jer se sve prikazuje kao tekst. (3) `client/src/main.ts:70-80`: kada `localStorage` ne radi (`first.kind === 'memory'`) i `fetchRound()` padne bez mreže, dodir na „Dodirni za novu rundu“ vodi na `noRound()` čiji dodir poziva `location.reload()` i briše nepotvrđenu rundu iz memorije (`client/src/net/index.ts:61`). (4) Tabela „Rez po odeljku ugovora“ u `task.md` još pominje `lives prazan` (§3) i drži `hour_final` u koloni „Još nije“ (§4), dok je kod već ispravno usklađen sa ugovorom v3 (`lives` uklonjen, `hour_final` radi u `server/src/table.ts:59-67`); takođe ekrani (`client/src/ui/screens.ts:44` i HTML `<title>`) još koriste „Kodee skače“ umesto „Kodee Jump“ (`decisions.md`, task 02). · **Predložena akcija:** Tačku (1) zatvoriti pri uvođenju `CONTINUE`/`permit` u tasku 06; tačku (4) uskladiti u `task.md` pri `apply 04` (ime u tasku 05); (2) i (3) po potrebi zabeležiti u `Deferred`.

### Pitanja za Luku

Nema.

REVIEW_READY 04 krug 1

---

## Confirm 04 — krug 2

- **Preostalo vreme do roka (`2026-12-06 11:15`, `decisions.md` `45d5695`):** ~5 h 27 min (u 05:48).
- **Task:** `04` (`04-najtanji-put`) · **Verzija zahteva:** `355fd04` · **Commit koda:** `fec7dd0` (diff `93daa82..fec7dd0`).
- **Opseg:** završni · **Krug:** 2 (`confirm 04` nad nalazima kruga 1 iz poziva A i B).
- **Nezavisno pokrenute provere nad `fec7dd0`:** `npm test` — 105/105 prošlo (`contract` 7, `sim` 12, `server` 31 uključujući svih 12 iz `server/test/review-b.test.ts`, `client` 24 uključujući sva 3 iz `client/test/review-b.test.ts`, `tablet` 24, `operator` 7); `npm run check` — prošlo; `npm run lint` — prošlo; `npm run build` — prošlo.

### Status nalaza iz kruga 1

| Nalaz | Težina | Status | Provera nad `fec7dd0` i `task.md` |
|---|---|---|---|
| **B1 · A2** (`hour_final` u `onRequest` sa drugim `ctx.now()`) | high | **zatvoren** | Poziv uklonjen iz `onRequest` (`server/src/app.ts:55-58`); `closeHours(ctx, ts = ctx.now())` (`server/src/table.ts:60`) poziva se sinhrono sa istim `ts` u `run.ts:28`, `round.ts:27`, `tablet.ts:18` i `opState.ts:21` (posle provere pristupa na `tablet` i `opState`). Oba prilagođena testa u `server/test/review-b.test.ts:414-461` realno proveravaju redosled `hour_final` i `final: true` sa dobitnikom; oba prolaze. |
| **B2 · A1** (presečen/ne-JSON `2xx` briše sačuvanu rundu) | high | **zatvoren** | `call()` (`client/src/net/index.ts:198-200`) baca `NetError` na nečitljivo telo za `2xx`; `send()` (`client/src/net/index.ts:253-284`) proverava `isRunResponse(res.json, runId)` (`runId`, `status === 'accepted'`, `height`, `verify`, `onTable`, `why`) pre `remove(key)` i `emit('accepted')`. Test u `client/test/review-b.test.ts:92-117` prolazi. |
| **B3 · A5(1)** (`permit` bez `CONTINUE` i `MOVE` van `0..1023`) | medium | **zatvoren** | `server/src/routes/run.ts:26-28` odbija `permit` bez `INPUT_CONTINUE` sa `400 invalid`; `server/src/routes/run.ts:60-61` za `sameVersion` odbija `input[2] < 0 || input[2] > MOVE_MAX` sa `400 invalid`. Oba testa u `server/test/review-b.test.ts:465-481` prolaze. |
| **B4** (prazan `DISPLAY_KEY=` ruši start; slab `PUBLIC_URL`) | medium | **zatvoren** | `server/src/env.ts:28-35, 49-50`: `if (src.DISPLAY_KEY && src.DISPLAY_KEY.length < 32)` usklađeno sa fallback-om na `deriveDisplayKey`; `isPlainHttpsOrigin()` proverava `new URL` (`https:`, `pathname === '/'`, bez query/hash/user/pass i `value === u.origin`, posle skidanja završnog `/`). Oba testa u `server/test/review-b.test.ts:492-499` prolaze. |
| **A3** (`tools/match` ne vodi pravog klijenta) | medium | **zatvoren** | Primenjena druga ponuđena opcija iz nalaza: u `task.md` (`Za Luku` i `K-C`, linija 279) tvrdnja je izričito sužena na dokazivanje simulacije i servera (20/20 lokalno i 20/20 na javnoj adresi), dok put pravog klijenta nose C1 sa telefonima + brojač `mismatches: 0` i `/check` u Safari-ju. |
| **A4** (`idiv` izvezen van §10; lint bez zabrane `*`) | low | **zatvoren** | `export` uklonjen sa `idiv` (`sim/src/index.ts:77`); `eslint.config.js:18-19` zabranjuje `*` i `*=` u `sim/src`. `npm run lint` i `npm test` prolaze. |
| **A5(2)** (`NICK_PATTERN` razmaci i kombinujući znaci) | low | **zatvoren (Deferred)** | Upisano u `task.md` `## Deferred` (linije 330-333) sa jasnim revisit trigger-om (task 06, `POST /api/player`). |
| **A5(3)** (`memory` runda pri `noRound()` reload-u) | low | **zatvoren (Deferred)** | Upisano u `task.md` `## Deferred` (linije 336-339) sa jasnim revisit trigger-om (task 05 ili 06). |
| **A5(4)** (tabela „Rez po odeljku ugovora“ i ime igre) | low | **zatvoren** | Tabela u `task.md` (linije 154-155) usklađena sa ugovorom v3 (bez `lives`, `hour_final` označen kao urađen); „Kodee Jump“ ostavljen za task 05. |

### Provera neposrednih ivica regresije

- **`client/src/net/index.ts`:** Za ne-`2xx` odgovore (`4xx`, `429`, `5xx`) `call()` i dalje vraća `json: null` bez bacanja greške, pa rukovanje greškama i ponavljanje ostaju netaknuti; u `loadRound()` prekinut `200` sada baca `NetError` i uredno pada na sačuvanu rundu iz `localStorage`; `isRunResponse` pokriva sva polja koja čitaju `runStateLines` i `reloadsAfter` (`height`, `why`).
- **`server/src/routes/run.ts`:** Provera `MOVE` opsega (`0..1023`) je unutar `if (sameVersion)`, pa runde drugih verzija simulacije i dalje prolaze bez tumačenja poteza (`I10` očuvan); provera `permit` bez `CONTINUE` u koraku 1 usklađena je sa `docs/ugovor.md:189,237`; između `findByKey` i `ctx.record` i dalje nema `await`-a.
- **`server/src/routes/{tablet,opState}.ts`:** Neautorizovan zahtev (`401`) izlazi pre `closeHours(ctx, ts)`, pa ne može da okine upis u SQLite.
- **`server/src/env.ts`:** `PUBLIC_URL` sa završnim `/` se normalizuje na liniji 41 pre `isPlainHttpsOrigin`, pa prolazi ispravno, dok query, fragment, putanja, kredencijali i `http://` bivaju odbijeni u produkciji.

### Novi nalazi

Nema novih nalaza (`nastalo prepravkom: ne`).

### Pitanja za Luku

Nema.

CONFIRM_READY 04 krug 2
