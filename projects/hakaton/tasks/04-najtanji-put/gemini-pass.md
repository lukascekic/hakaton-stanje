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