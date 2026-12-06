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
