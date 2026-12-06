## Za Luku — 2026-12-06 11:11 (task vodi kaludev)

Stanje: `closed`. Kod je u `main`, `06cf389`, potvrđeno u `origin/main`. Server se nije menjao: na javnoj adresi i dalje radi stara verzija, sa ključem operatera, dok se ne objavi.
Od poslednjeg puta:
- K3 je prošao: kaludev se prijavio pravim Google nalogom, lokalno, posle ispravke vlasnika u probnoj bazi;
- B1 i B2 su prihvaćen rizik („samo blockere"), u `decisions.md`.

**Za objavu, posle predaje** (`deploy/README.md`, „Prijava u panel"):
1. u `/srv/hakaton/.env` proveri `OWNER_EMAIL` i upiši svež `DISPLAY_KEY`;
2. `node deploy/deploy.mjs`;
3. prijava i nov link za iPad;
4. K1, drugi deo: kontrolna vrednost u dnevniku Caddy-ja.

Nema akcije za Luku.

Sledeća kapija: za task 10 nema.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 10-prijava-operatera

**Tip:** software
**Status:** closed — 2026-12-06 11:10, kod u `main`, `06cf389`; B1 i B2 prihvaćeni kao rizik (kaludev)
**Oznaka:** Deep (`reveal 10`, 09:17; dopunjeno u 09:32). Okidači:
- tajne i bezbednost: prijava, admini, ključevi prikaza, pristup panelu na javnoj adresi (oba pass-a);
- ugovor u upotrebi: odeljak 8 koriste panel, alati i testovi, a pravilo „pristup pre sačuvanog ishoda" već postoji (oba);
- više razumnih alternativa: prvi admin, Google tok, gde stoje admini i prijave (oba);
- migracija: pristup postojećem događaju se menja dok događaj traje (GPT);
- jaka zavisnost od korisnika: drugi član, na čistom uređaju (GPT); kod Claude-a je to bio događaj „uputstvo za čoveka";
- lični podaci: imejlovi admina (lead, posle izmene okvira);
- nestabilan spoljni API i sveže znanje: Google prijava (lead, posle izmene okvira).

**Suženo** (kaludev, oko 09:25, `decisions.md`): okidač „tajne i bezbednost" je sužen kao u taskovima 06 i 07. Falsifier ide u istom pozivu sa `challenge 10`, a bezbednost je odeljak review-a.
**Lead:** Claude (Opus 5.5), sesija kod kaludev-a · **Reviewer:** GPT (Sol); Gemini kao zamena, po `config.md`
**Sealed:** da — task nije u grafu `00-init`, pa izuzetak D49 ne važi
**Graf:** — (otvoren posle grafa, iz chata)
**Radi:** svi — task menja Janin `operator/` i ugovor; na pitanje 2 kaludev: „panel kida to zanemari"
**Vodi:** kaludev
**Otvoren:** 2026-12-06 08:55
**Dira:** `server/src/` (prijava, admini, putanje `/api/op/*`, ključ prikaza, `env.ts`, događaji) · `operator/src/` (admin panel) · `tablet/`, samo ako opoziv linka traži izmenu ekrana · `contract/` i `docs/ugovor.md`, odeljak 8 · `docs/arhitektura.md`, odeljak 9 · `deploy/README.md`, `deploy/.env.example` · `README.md` · alati u `tools/` koji koriste `OPERATOR_KEY` · testovi u `server/test/`, `operator/test/` i `tablet/test/`
**Zavisi od:** task 07 je otvoren, ali je spojen u `origin/main` (`442debe`) i izrada polazi odatle; kaludev je rekao da se pitanje o Jani zanemari · ugovor v4 · Google OAuth klijent, koji pravi kaludev
**Next step:** nema — task je zatvoren. Van taska: objava v5 na server (K5) i drugi deo K1, po `deploy/README.md`; popravka B1 i B2 ako se igra koristi posle hakatona.

### Aktivirani elementi

*Upisao `reveal 10`, 2026-12-06 09:17, iz okidača i događaja koje imenuju sealed pass-ovi (Claude i GPT); dopunjeno u 09:32 posle kaludev-ovih odgovora. Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — Claude 09:10, GPT 09:13 |
| Član koji vodi task odobrava okvir | Deep, uvek | da — kaludev, oko 09:25, uz izmene |
| `recommend 10` (oba modela), pa sinteza lead-a u `continue 10` | više razumnih alternativa (oba) | da — preporuke 09:39 i oko 09:40, sinteza 09:46; tri tehnička neslaganja (N1–N3) idu u `challenge 10` |
| Ciljana provera zvanične dokumentacije: Google prijava, tok i provera tokena | nestabilan spoljni API i sveže znanje (lead) | da — 09:45, `claude-pass.md`; otvoreno: PKCE (K3), „In production" (K2) |
| Zapis odluke u `decisions.md` | način pristupa panelu je odluka koju svi dele i koja se skupo vraća | da — okvir 09:32, tehnički izbor 10:10 |
| Plan: ugovori, invarijante, testovi, prelaz, vraćanje verzije, checkpoint-i | događaj: isporuka je softver | da — 09:47, `## Plan` i `## Checkpoints` |
| `challenge 10`, model koji nije pisao plan, sa falsifier-om **u istom pozivu** | događaj: isporuka je softver; falsifier: tajne i bezbednost, sužen (kaludev) · migracija · lični podaci | da — GPT (Sol), 5 high i 2 medium; svi obrađeni 10:09, a jedan deo nalaza 6 je osporen |
| Review, poziv A: ugovor i invarijante (odeljak 8, pristup pre sačuvanog ishoda) | ugovor u upotrebi (oba) | |
| Review, poziv B: ispravnost podataka i lični podaci, sa **odeljkom** bezbednosnih provera: prijava na svakoj putanji panela i pre sačuvanog ishoda · obrisan admin · opoziv linka za iPad · ništa od prijave u dnevniku, adresi i izvozu · imejlovi van repoa | lični podaci (lead) · migracija (GPT) · bezbednost sužena na odeljak (kaludev) | |
| Rollout gate: objava i vraćanje verzije na javnoj adresi, van demoa | tajne i bezbednost · migracija · ugovor u upotrebi | |
| Checkpoint-i sa pet polja (među njima: Google klijent postoji), rana proba sa članom, checkpoint „prva stvarna upotreba" (drugi član, čist uređaj) | jaka zavisnost od korisnika (GPT) | |
| Provera da kaludev doslovno izvrši uputstvo | događaj: uputstvo za čoveka (Claude) | |
| Implementer i autor adversarial testova su različiti modeli | događaj: izrada sa jakim oracle-om (testovi pristupa) | |

*Nije aktivirano:* zaseban poziv za falsifier i zaseban bezbednosni poziv (suženo, kaludev) · deep research (provera dokumentacije je dovoljna dok ne ostane nešto otvoreno) · teach-back (nijedan pass ne imenuje okidač „Luka ne bi prepoznao grešku").

---

## Intake

*Braindump je prepisan doslovno. Ostatak intake-a je formalizovao Claude (Opus) na kaludev-ov zahtev („formalizuj ovo bolje"). To je opis problema i uslova, a ne rešenje. Šta kaludev nije rekao označeno je kao predlog lead-a ili `unknown`. Rešenje predlažu sealed pass-ovi.*

### Braindump

*(preneto iz chata, 2026-12-06 08:50, kaludev)*

> init; Hocu da sredimo workflow oko operator key-a nije mi bas jasno i malo mi je retardirano kako oni to dobijaju kljuc cuuva se u env i tako dalje generalno losa je praksa deliti nesto iz env dal da imas nekog kao admin login ili tako to da dodamo admina u bazu nesto nesto formalizuj ovo bolje ja sam ovo otprilike

### Kako je sada

*Provereno u kodu, `origin/main` `bda9d47`, 08:50.*

1. `OPERATOR_KEY` je red u `/srv/hakaton/.env` na serveru. Upisuje ga ručno onaj ko ima ssh (`deploy/README.md`, odeljak „Kad stigne prava igra"). U produkciji server bez njega ne startuje (`server/src/env.ts`, `readEnv`); lokalno važi `dev-operator-key`.
2. Operater u panelu `/operator/` ukuca ključ u polje „Operator key". Panel ga čuva u `localStorage` i šalje uz svaki zahtev kao `Authorization: Bearer` (`operator/src/main.ts`, `logic.ts`, `command.ts`).
3. Server na svakoj putanji `/api/op/*` poredi zaglavlje sa `OPERATOR_KEY` u konstantnom vremenu (`server/src/routes/opState.ts`, `operatorOk`), i to pre nego što vrati sačuvan ishod komande (`decisions.md`, task 01, „Pristup panelu se proverava pre vraćanja sačuvanog ishoda").
4. Link za iPad (`/tablet/#k=…`) panel dobija od servera. Ključ prikaza je izveden iz `EVENT_SECRET`, ili je `DISPLAY_KEY` iz `.env`.
5. Isti `OPERATOR_KEY` koriste alati (`tools/verify`, `load`, `kill`, `crash`, `revive`) i testovi servera i panela.

**Posledica:** operater pristup dobija samo tako što mu neko sa pristupom serveru prosledi vrednost iz `.env`. Svi dele istu vrednost. Ona ne ističe, ne može da se oduzme jednoj osobi, a menja se samo izmenom `.env` i restartom kontejnera.

### Cilj

*Okvir je odobrio kaludev oko 09:25, uz izmene (`Relayed human input`). Važi umesto ranijeg predloga lead-a: lozinke više nema, a prijava preko Google-a više nije van opsega.*

Panel (`/operator/`) postaje admin panel. U njega ulazi samo admin, i to svojim Google nalogom, ako je njegov imejl na spisku admina. Admin dodaje i briše admine po imejlu i generiše i opoziva link za iPad (ključ prikaza). Prvog admina, kaludev-a, jednom postavlja neko sa pristupom serveru; to je opcija (a) sa kartice. Posle toga se niko ne oslanja na vrednost iz `.env` koju bi neko prosleđivao.

### Acceptance kriterijumi

*Prepisani u 09:30 po odgovorima člana; predlog lead-a koji je član odobrio sa okvirom.*

1. U panel ulazi samo admin: prijava preko Google naloga čiji je imejl na spisku admina. Za imejl van spiska odgovor je odbijanje. Nijednom čoveku ne treba vrednost iz `/srv/hakaton/.env`.
2. Prvi admin je kaludev i postavlja se jednom, sa servera; kaludev je jedini koji ima pristup serveru. Onaj ko prvi otvori javnu adresu ne može sam sebe da napravi adminom.
3. Admin dodaje i briše admine po imejlu. Svi admini su jednaki, s jednim izuzetkom: prvog admina niko ne može da obriše iz panela. Brisanje admina mu odmah oduzima pristup, i prijavu koju već ima.
4. Admin generiše link za iPad i opoziva ga. Posle opoziva stari link više ne radi, i to i na ekranu koji je već otvoren.
5. Svaka putanja `/api/op/*` traži važeću prijavu admina; bez nje je odgovor 401, i za ranije prihvaćenu komandu. Obrisan admin sa starom prijavom dobija 401 i za ponovljenu i za novu komandu. Admin koji je još na spisku, sa novom prijavom, za ponovljenu komandu dobija isti ishod, bez drugog upisa (test iz GPT-ovog sealed pass-a).
6. Restart servera ne odjavljuje admina. Reset događaja (`POST /api/op/reset`) ne briše admine ni linkove za iPad.
7. Ništa što služi prijavi ne ide u dnevnik servera, u adresu ni u izvoz (`/api/op/export`): Google tokeni, prijava u browseru, ključevi prikaza. Izuzetak je ključ prikaza u `#k=`, kao i danas. Imejlovi admina su lični podaci: ne ulaze u repo i ne pojavljuju se nigde van panela.
8. Lokalno `npm start` radi bez Google podešavanja, uz razvojnu prijavu koju produkcija odbija. Testovi rade bez Google-a i bez mreže.
9. Alati (`tools/verify`, `load`, `kill`, `crash`, `revive`) i postojeći testovi rade. Kako se alati prijavljuju, odlučuje plan. Mašinska tajna u `.env` je dozvoljena, jer je ne dobija nijedan čovek.
10. Vraćanje verzije na `bda9d47` radi; zato `OPERATOR_KEY` ostaje u `.env` dok je vraćanje moguće (moj sealed pass).
11. Ugovor, odeljak 8, i `contract/` prelaze na verziju 5, zajedno sa kodom. `docs/arhitektura.md` (odeljak 9), `deploy/README.md`, `deploy/.env.example` i `README.md` opisuju nov tok. Uputstvo za kaludev-a (Google podešavanje, prvi admin, dodavanje admina, link za iPad) kaludev izvršava doslovno.
12. Prva stvarna upotreba: drugi član, koga kaludev doda po imejlu, prijavi se na čistom uređaju i otvori link za iPad, za manje od 2 minuta.

*Izmene kriterijuma u `continue 10` (lead, posle sinteze; kaludev može da ih vrati). Kriterijum 4: otvoren ekran sklanja sliku pri sledećem čitanju. Kriterijum 5: „svaka putanja `/api/op/*` koja menja stanje ili upravlja pristupom"; `Bearer OPERATOR_KEY` važi samo na `GET /api/op/state` i `GET /api/op/export` (N3). Kriterijum 7: kratkotrajan, jednokratni kod u adresi povratka je dozvoljen, ali se ne upisuje u dnevnik.*

### Non-goals

- Lozinke. Prijava bez Google naloga. Uloge osim „admin" i zaštićenog prvog admina.
- Ključ kojim bi član štanda bez Google naloga ušao u panel. Na pitanje „šta su ključevi" član je izabrao samo link za iPad. Ako takav ključ treba, to je nova odluka.
- Ključevi za alate u panelu (nije izabrano).
- `EVENT_SECRET` i tajna Google klijenta ostaju u `.env`. To su tajne servera i ne dobija ih nijedan čovek.

### Ograničenja

- Vreme: kaludev je oko 09:20 rekao „odma sada vreme nije problem". Po pravilu 5 se u ovom tasku više ne pita. Rok predaje je 11:15, a repo postaje javan najkasnije u 10:45 (task 09).
- `operator/` je Janin folder, a task 07 je još otvoren. Na pitanje ko vodi task i da li se Jana slaže, kaludev je rekao „panel kida to zanemari". Task vodi kaludev. Izrada polazi od `origin/main`, gde je task 07 već spojen (`442debe`).
- Google OAuth klijent (Google Cloud Console) pravi kaludev svojim nalogom. Tajna klijenta ide samo u `/srv/hakaton/.env`.
- Stanje se izvodi iz tabele događaja (I4, `docs/arhitektura.md`).
- Objava ide samo kroz `node deploy/deploy.mjs`. Tajne nikad ne idu u chat ni u repo. Pre nego što repo postane javan, mora da prođe sken tajni (`deploy/scan-secrets.mjs`).

### Otvoreno za `recommend 10`

- Kako se sa servera postavlja prvi admin: imejl u `.env`, komanda preko ssh-a, ili nešto treće.
- Koji Google tok: serverski tok sa kodom ili Google Identity Services sa ID tokenom, i kako server proverava prijavu.
- Gde stoje admini, prijave i ključevi prikaza: u tabeli događaja (I4, ali se ništa ne briše i sve ide u izvoz) ili u posebnoj tabeli.
- Kako se prijava čuva u browseru (kolačić ili zaglavlje), kako se poništava i kako preživljava restart.
- Kako opoziv linka za iPad radi uz današnji ključ izveden iz `EVENT_SECRET` ili zadat u `DISPLAY_KEY`, i uz ekran koji je već otvoren.
- Kako se prijavljuju alati.
- Kako se ograničava pogađanje, kad server za sve klijente vidi adresu Caddy-ja (moj sealed pass, odluka 6).

### Noseći ulazi

| Ulaz | Status |
|---|---|
| Tok ključa opisan u „Kako je sada" | verified locally (`origin/main`, `bda9d47`, 08:50) |
| „Deljenje vrednosti iz env-a je loša praksa" | user assertion (vrednosni sud, kaludev) |
| Kriterijum žirija „Operator Experience" (15%): netehnički tim podiže štand i vodi ga ceo dan | verified locally (`postavka.md`) |
| Ko radi u panelu | user assertion: admini preko Google-a, dodaju se po imejlu; prvi je kaludev (oko 09:28) |
| Google OAuth klijent: ID, tajna, dozvoljene adrese | referenced but unavailable — pravi ga kaludev |
| Kako Google prijava radi i šta server mora da proveri | unknown — ciljana provera zvanične dokumentacije u `continue 10` |

---

## Plan

*Autor plana: Claude (Opus 5.5), lead, 2026-12-06 09:47, posle sinteze preporuka (`claude-pass.md`, „Continue — 10"). `challenge 10` radi GPT (Sol), sa falsifier-om u istom pozivu (suženje, `decisions.md`) i sa tri otvorene tačke N1–N3.*

**Izmene posle `challenge 10` (10:09; obrazloženje u `claude-pass.md`, „obrada `challenge 10`"). Važe ispred teksta ispod gde se razlikuju:**
- `Bearer OPERATOR_KEY` na `GET /api/op/state` daje mašinski pogled bez `me`, `tabletLinks` i `tabletUrl`. Izuzetak od kriterijuma 5 je odobrio član.
- Tablet u v5 prima samo ključeve aktivnih redova. `DISPLAY_KEY` iz `.env` i stari ključ „v1" ne važe. Svež `DISPLAY_KEY` ide u `.env` pre objave v5.
- Ulaz imaju samo Gmail i Workspace identiteti: `@gmail.com`, ili `hd` jednak domenu, uz `email_verified`. Dozvola, vezivanje `sub` i prijava idu u jednoj transakciji.
- Vlasnik se upisuje jednom (`meta.owner_email` i `admins.owner`). Ako se `OWNER_EMAIL` kasnije ne poklapa, server ne startuje.
- Alati: `kill`, `rollback`, `load` i `revive` se prilagođavaju (nalaz 5).
- `login_pending`: čišćenje isteklih pre kvote, atomarno trošenje, testovi sa satom.
- K1 se proverava kontrolnom vrednošću kroz Caddy. `op_login` dobija `Secure` na https.

**Grana i polazište.** `task/10-prijava-operatera`, od svežeg `origin/main` (`bda9d47` ili noviji). Izrada počinje tek posle `challenge 10` i obrade nalaza. Bez faza; posle svakog koraka checkpoint gde je naveden. Review je jedan, `Opseg: završni`.

### Ugovor v5 (odeljak 8 i nov odeljak „Prijava")

| Putanja | Ko | Šta |
|---|---|---|
| `GET /api/op/login` | svako | Pravi zapis na čekanju (`state`, `nonce`, PKCE verifier, rok 10 min), postavlja kolačić `op_login` (`state`; `HttpOnly`, `SameSite=Lax`, `Path=/api/op/`) i vraća 302 ka Google-u (`scope=openid email`, `prompt=select_account`). Kad je zapisa na čekanju već 100, odgovor je 429 |
| `GET /api/op/callback?code&state` | svako | `state` mora da bude jednak kolačiću i zapisu na čekanju; zapis se troši jednom. Kod se razmenjuje za tokene sa tajnom klijenta i PKCE verifier-om. Iz ID tokena se proveravaju `iss`, `aud`, `exp`, `nonce` i `email_verified === true`. Admin se nalazi po `sub`; ako `sub` još nije vezan, po imejlu, i tada se `sub` veže. Uspeh: nova prijava (32 nasumična bajta; u bazi SHA-256 i rok od 12 h), kolačić `op_session` (`HttpOnly; SameSite=Lax; Path=/api/op/`, uz `Secure` kad je `PUBLIC_URL` https) i 302 na `/operator/`. Neuspeh: 302 na `/operator/#login=denied`, bez razloga u adresi |
| `POST /api/op/logout` | admin | briše prijavu i kolačić |
| `GET /api/op/dev-login` | samo van produkcije i bez Google podešavanja | prijava za `OWNER_EMAIL` (podrazumevano `dev@localhost`). U produkciji putanja ne postoji (404) |
| `GET /api/op/state` | admin **ili** `Bearer OPERATOR_KEY` | kao v4, plus `me: {email, owner}` (samo uz prijavu admina), `tabletLinks: [{id, label, url}]` i `tabletUrl` = najnoviji aktivan link ili `null` |
| `GET /api/op/export` | admin **ili** `Bearer OPERATOR_KEY` | kao v4; i dalje samo tabela `events` |
| `GET /api/op/players`, `PUT /api/op/settings`, `POST /api/op/reset`, `POST /api/op/hide` | admin | kao v4 |
| `GET /api/op/admins` · `POST /api/op/admins {email}` · `POST /api/op/admins/remove {email}` | admin | spisak `[{email, owner, signedIn}]`; dodavanje je idempotentno; brisanje vlasnika je 409 `owner`; brisanje i prijave tog admina idu u istoj transakciji. Ovo nisu komande iz odeljka 1 i ne idu u tabelu događaja |
| `POST /api/op/links {label}` · `POST /api/op/links/revoke {id}` | admin | nov link za iPad i njegov opoziv |

**Pravila za sve `/api/op/*`:**
- Bez važeće prijave i bez dozvoljenog `Bearer`-a odgovor je 401 `unauthorized`, i to pre sačuvanog ishoda (pravilo iz taska 01 ostaje).
- Za POST i PUT sa kolačićem `Origin` mora biti jednak `PUBLIC_URL`; inače je odgovor 403 `origin`.
- Admin se proverava pri svakom zahtevu: prijava postoji, nije istekla, a admin je i dalje na spisku.
- Ključ prikaza na `/api/tablet` = HMAC-SHA256(`EVENT_SECRET`, „display-key:" + id), prva 32 hex znaka. Važi samo za ID iz `tablet_links` koji nije opozvan, ili kad je to `DISPLAY_KEY` iz `.env` (hitna zamena). Stari ključ izveden sa „display-key:v1" više ne važi (N1, tačka 4 sinteze).

### Podaci

Nove tabele u `events.sqlite`. Pravi ih v5, a v4 ih ne čita:
- `admins(email PRIMARY KEY, sub UNIQUE NULL, added_by, added_ts)`;
- `sessions(id_hash PRIMARY KEY, email, exp)`;
- `login_pending(state PRIMARY KEY, nonce, verifier, exp)`;
- `tablet_links(id PRIMARY KEY, label, created_ts, revoked_ts NULL)`.

Pri startu se red vlasnika (`OWNER_EMAIL`) upiše ili potvrdi. Ako je `tablet_links` prazna, server napravi jedan link, „booth"; posle opoziva svih linkova novi se ne pravi. Reset događaja ne dira nove tabele. Imejlovi i `sub` su lični podaci: nalaze se samo u bazi i u kopijama baze, a ne u izvozu, dnevniku ni repou.

### Podešavanje

Produkcija ne startuje bez:
- `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` i `OWNER_EMAIL`;
- `OPERATOR_KEY`, koji ostaje i dalje: za alate i za vraćanje na v4.

U `deploy/.env.example` stoji samo `GOOGLE_CLIENT_SECRET=` kao red sa imenom. `GOOGLE_CLIENT_ID` i `OWNER_EMAIL` nisu tajne i ulaze kao komentar, kao `PUBLIC_URL`, jer sken tajni svaki red `IME=` tretira kao tajnu.

Van produkcije, bez Google podešavanja, start ispiše `operator: http://localhost:8080/api/op/dev-login`. Dnevnik servera ne beleži kolačiće, `Authorization`, `X-Display-Key`, niti upit u adresama `/api/op/callback` i `/tablet/`.

### Koraci izrade

1. **Server** (`server/src/`):
   - `env.ts`: nova podešavanja i pravila za produkciju;
   - `store.ts`: tabele;
   - nov modul za prijavu: prijave, prijave na čekanju, razmena koda; Google adrese se u testovima zamenjuju kroz `ctx`, ne kroz okruženje;
   - zamena za `operatorOk`, uz `Bearer` samo na dve GET putanje i proveru `Origin`;
   - putanje za admine i linkove, `routes/tablet.ts` za linkove;
   - dnevnik;
   - `contract/` → `CONTRACT_VERSION = 5`.

   Testovi su opisani niže. Postojeći testovi koji koriste `DEV_OPERATOR_KEY` za komande dobijaju pomoćnu funkciju `adminSession(m)`.
2. **Tablet** (`tablet/src/logic.ts`): na 401 slika se uklanja; test.
3. **Panel** (`operator/src/`):
   - bez polja za ključ i bez zaglavlja `Authorization`;
   - na 401 dugme „Sign in with Google" (link na `/api/op/login`);
   - ime prijavljenog admina i „Sign out";
   - odeljak „Admins": spisak, dodavanje, brisanje; vlasnik nema dugme za brisanje;
   - odeljak „iPad links": oznaka, link i QR, novi link, opoziv;
   - `#login=denied` → poruka.

   Testovi i e2e: lažni server sa kolačićem.
4. **Alati:** `tools/revive` bez `PUT /api/op/settings`, uz poruku da se oživljavanje uključuje iz panela. Ostali alati se ne menjaju.
5. **Dokumentacija:**
   - `docs/ugovor.md`, v5, i dnevnik izmena;
   - `docs/arhitektura.md`, odeljak 9 (tabela podešavanja; pristup kao poseban domen pored I4);
   - `deploy/README.md`: Google Console korak po korak, `.env`, prvi ulazak, dodavanje admina, link za iPad, vraćanje sa svežim `DISPLAY_KEY`;
   - `deploy/.env.example`, `README.md`.

### Testovi (implementer: Claude; adversarial: GPT, u `review 10`)

| Šta se proverava | Očekivano |
|---|---|
| Lažni Google na `localhost`: ispravan tok | prijava i kolačić |
| Pogrešan `state` | odbijeno |
| Potrošen `state` | odbijeno |
| Pogrešan `aud` | odbijeno |
| Pogrešan `iss` | odbijeno |
| Istekao `exp` | odbijeno |
| Pogrešan `nonce` | odbijeno |
| `email_verified: false` | odbijeno |
| Imejl van spiska | odbijeno |
| Drugi `sub` za vezan imejl | odbijeno |
| Kolačić obrisanog admina, ponovljena komanda | 401 |
| Kolačić obrisanog admina, nova komanda | 401 |
| Nova prijava admina koji je na spisku, ponovljena komanda | isti ishod, bez drugog upisa (GPT-ov test, kriterijum 5) |
| Vlasnik se ne može obrisati preko API-ja | 409 |
| Istekla prijava | 401 |
| Restart | prijava i dalje važi |
| Reset | admini i linkovi ostaju |
| `Bearer OPERATOR_KEY` na komandi, adminima i linkovima | 401 |
| `Bearer OPERATOR_KEY` na `state` i `export` | 200 |
| POST sa kolačićem i stranim `Origin` | 403 |
| `dev-login` u produkciji | 404 |
| Produkcija bez `GOOGLE_*` ili `OWNER_EMAIL` | ne startuje |
| Opozvan link | 401, i tablet sklanja sliku |
| Stari ključ „v1" | 401 |
| Izvoz | nema imejlova ni tajni |
| Dnevnik | nema kolačića, koda ni ključeva |
| 101. zapis na čekanju | 429 |

Testovi rade bez mreže.

### Vraćanje verzije i objava

**Vraćanje:** `OPERATOR_KEY` ostaje u `.env`. Pre `node deploy/rollback.mjs` na v4 u `.env` se postavi svež `DISPLAY_KEY` (`openssl rand -hex 32`), pa iPad dobija nov link iz v4 panela. v4 ignoriše nove tabele.

**Objava:**
- samo van demoa;
- tek posle K1–K4;
- tek kad su `GOOGLE_*` i `OWNER_EMAIL` u `/srv/hakaton/.env`.

Bez njih produkcija ne startuje, a alat za objavu sam vraća prethodnu verziju (`deploy/README.md`).

### Prihvaćeni rizici (otvoreni)

- Vlasništvo adrese koja nije Gmail ni Workspace: dokumentacija ne kaže ništa (sinteza, tačka 3). Ublaženo je vezivanjem za `sub` pri prvom ulasku i sa `email_verified`. Ostaje rizik da prvi ulazak obavi neko ko je preuzeo tuđu adresu.
- Admin vidi sve linkove za iPad i sve admine. Za tim od nekoliko ljudi to je namerno; svi su jednaki.
- Kopije baze (`hakaton-backup`, `pull-backup`) sadrže imejlove, `sub` i heševe prijava.

### Odluke na koje se plan oslanja

`decisions.md`: task 10 (okvir, suženje okidača) · task 01 (pristup pre sačuvanog ishoda; `EVENT_SECRET` se ne menja dok događaj traje) · task 06 (dnevnik bez ključeva) · task 07, tačka 4 (Safari na MacBook-u).

---

## Checkpoints

```
Granica rizika: K1 — izlaz ka Google-u i dnevnik Caddy-ja (izlaz: pre izrade; dnevnik: pre objave)
Šta mora da važi: kontejner `hakaton-game` dobija HTTP odgovor sa https://oauth2.googleapis.com/token; Caddy ne beleži upit u adresi za hakaton.autoservisx.rs, ili se to isključi
Oracle / provera: kaludev: `ssh SERVER docker exec hakaton-game node -e "fetch('https://oauth2.googleapis.com/token',{method:'POST'}).then(r=>console.log(r.status))"` → očekuje se 400; zatim `ssh SERVER grep -n "log" /root/AutoServisX/infra/Caddyfile` (samo čitanje)
Uslov za stop ili rollback: nema izlaza → stop; član bira pravilo za izlaz ili odustajanje od Google-a
Ishod: izlaz ka Google-u — da, „Ispisalo je 400" (kaludev, oko 10:05). Dnevnik — još nije provereno: posle objave v5 `GET /api/op/callback?code=K1PROBE&state=K1PROBE`, pa se `K1PROBE` traži u dnevniku Caddy-ja i u `docker logs hakaton-game` (nalaz 7).
```

```
Granica rizika: K2 — Google klijent (kaludev, u Google Cloud Console)
Šta mora da važi: OAuth klijent tipa „Web application" sa adresama za povratak https://hakaton.autoservisx.rs/api/op/callback i http://localhost:8080/api/op/callback; opsezi openid i email; status „In production", ili „Testing" uz admine kao test korisnike; ID, tajna i OWNER_EMAIL su u /srv/hakaton/.env i u lokalnoj ljusci za K3, a nisu u chatu
Oracle / provera: kaludev potvrdi u chatu samo „K2 gotovo" i koji je status izabrao, bez vrednosti
Uslov za stop ili rollback: bez K2 nema K3 ni objave; izrada i testovi bez mreže idu dalje
Ishod: „K2 gotovo" (kaludev, oko 10:05). Status objave klijenta (Testing ili In production) nije javljen.
```

```
Granica rizika: K3 — prava prijava, lokalno, posle koraka 1–3 izrade
Šta mora da važi: kaludev se prijavi na http://localhost:8080/operator/ svojim Google nalogom; doda drugog člana; drugi član uđe; imejl van spiska je odbijen; obrisan admin posle osvežavanja dobija poziv na prijavu; PKCE i nonce prolaze kod Google-a
Oracle / provera: ruka i oči člana, uz `GET /api/op/admins`
Uslov za stop ili rollback: Google odbije PKCE → PKCE se izbacuje (ostaju state i tajna klijenta) i to se beleži; svaki drugi pad → popravka pre objave
Ishod: prošao za vlasnika, oko 11:08 (kaludev: „ma ovo sve radi pushuj odma"). Prvi pokušaj je odbijen, jer server nije dobio `OWNER_EMAIL` (vlasnik u probnoj bazi je bio `dev@localhost`); lead je u probnoj bazi upisao kaludev-ovu adresu kao vlasnika, pa je prijava prošla, sa razmenom koda i PKCE-om. Drugi član, odbijen nalog i Remove nisu javljeni kao posebno probani.
```

```
Granica rizika: K4 — vraćanje verzije na kopiji pravih podataka
Šta mora da važi: v4 → v5 → v4 nad kopijom iz `node deploy/pull-backup.mjs`: v5 startuje i čita sve događaje; posle povratka v4 startuje sa istim .env (OPERATOR_KEY je tu) i panel v4 radi sa ključem; izvoz je isti na obe verzije; sa svežim DISPLAY_KEY stari link ne važi
Oracle / provera: lokalno pokretanje oba commit-a nad istim DATA_DIR, poređenje `GET /api/op/export`
Uslov za stop ili rollback: v4 ne startuje ili izvoz nije isti → nema objave
Ishod: lokalni deo prošao 10:20 (`tools/rollback.mjs --old` sa izgradnjom `bda9d47`: upisi u v5 200, v4 opet startuje, iste runde, tabela i podešavanja, `pass: true`). Ostaje na serveru: automatski i ručni povratak sa svežim `DISPLAY_KEY` (K5).
```

```
Granica rizika: K5 — objava i prva stvarna upotreba (rollout gate)
Šta mora da važi: posle `node deploy/deploy.mjs` /healthz pokazuje nov commit; kaludev uđe preko Google-a; drugi član, na čistom uređaju, uđe za manje od 2 minuta i otvori link za iPad; opozvan link na otvorenom ekranu nestaje za oko 2 s
Oracle / provera: štoperica, ekran drugog člana; `node deploy/status.mjs`
Uslov za stop ili rollback: bilo koji pad → svež DISPLAY_KEY u .env, pa `node deploy/rollback.mjs`
Ishod:
```

---

## Review

Opseg: završni
Review krug: 1
Fokus: poziv A — ugovor v5 (odeljci 7, 8 i 8a) prema kodu, i invarijante: pristup pre sačuvanog ishoda, mašinski ključ samo za čitanje, `tabletUrl` i linkovi samo za admina. Poziv B — ispravnost podataka i lični podaci (tabele pristupa, transakcije, vlasnik, vraćanje na v4), sa odeljkom bezbednosti: prijava na svakoj putanji panela · obrisan admin · opoziv linka i tablet bez slike · ništa od prijave u dnevniku, adresi i izvozu · imejlovi van repoa · Google tok (state, PKCE, nonce, iss, aud, exp, Gmail/Workspace). Adversarial testove piše GPT (implementer: Claude).
Šta se pregleda: grana `task/10-prijava-operatera`, od `bda9d47` do `a788f34` (spajanje `origin/main` u `33f9c8f` nije deo izmene).
Prepravka materijalna: ne (poziv A: dve putanje, jedan uslov, tekst ugovora; `5e064f3`)

Odluka za krug 1 (završni): kaludev, chat, 2026-12-06 oko 10:45: „apply 10, ali samo blockere, jer nemamo mnogo vremena do predaje". Blocker-a nema; B1 (high) i B2 (medium) se ne primenjuju i prihvaćeni su kao rizik (`decisions.md`). A1 i A2 su primenjeni i potvrđeni u pozivu B.

---

## Deferred

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

---

## Relayed human input

*(Odgovori člana koji vodi task, preneti doslovno, sa vremenom i kanalom. `luka.md` piše samo on.)*

- **2026-12-06, chat, ova sesija:** kapije bez odgovora na pitanja sa kartice: u 09:08 `sealed 10`, u 09:11 i 09:14 `reveal 10`. Lead u svom sealed pass-u kapiju čita kao „nastavi" samo za taj pass. To nije odgovor na pitanje 1 (sada ili posle) ni na pitanje 2 (ko vodi, Jana).
- **2026-12-06 oko 09:20, chat, odgovor na karticu iz `reveal 10`** (doslovno, sa citatom kartice koji je član zadržao):

  > Odgovori prvo na ova dva pitanja (ostala su na kartici):
  > 1. Da li radimo sada, uprkos ovom računu? Preporučujem posle predaje. Do tada ključ samo jednom ukucaš u panel na MacBook-u, a u README-u napišemo da je sledeći korak nalog operatera u bazi. odma sada vreme nije problem
  > 2. (GPT) Ako se radi pre predaje: ko preuzima task i da li je Jana potvrdila izmenu panela? Po config.md ovakav task vodi Luka.panel kida to zanemari

  Lead: pitanje 1 → „sada". Pravilo 5: član svesno nastavlja i u ovom tasku se više ne pita. Pitanje 2 → zanemaruje se; task vodi kaludev.
- **2026-12-06 oko 09:25, chat, dijalog sa izborima, prvi** (pitanje → izabrano, doslovno):
  - „Task 10 (prijava operatera): da li odobravaš okvir i šta tačno rešavamo? (a) = da niko više ne deli jednu trajnu vrednost iz .env; (b) = da ni prvi nalog ne pravi neko sa pristupom serveru (na javnoj adresi to nosi rizik da nalog napravi neko drugi)." → „Odobravam, rešavamo (a)"
  - „Task 10: jedna lozinka za ceo štand ili nalog po osobi? (GPT pita i: moraš li da možeš da ukineš pristup jednoj osobi dok ostali ostaju prijavljeni?)" → „Jedna lozinka (Recommended)"
  - „Task 10 (GPT): ko ima pristup serveru pri prvom postavljanju, i može li ta osoba da vrati operateru pristup tokom smene ako zaboravi lozinku?" → upisan tekst: „Samo ja imam pristup serveru napravi mi admin panel  gde mogu da dodajem admine da generisem kljuceve i drugi admini isto login nek bude preko google-a i dodajem nove ljude po mejlu "
  - „Task 10: da li skraćujemo bezbednosnu proveru kao u taskovima 06 i 07 (falsifier u istom pozivu sa challenge, bezbednost kao odeljak review-a)? Ovaj task je baš kod za pristup panelu." → „Da, skraćeno kao 06/07"
- **2026-12-06 oko 09:28, chat, dijalog sa izborima, drugi** (lead ga je postavio jer se „jedna lozinka" razlikuje od upisanog teksta o adminima i Google-u):
  - „Task 10: izabrao si „jedna lozinka", a u odgovoru o serveru si napisao „admin panel, admini se dodaju po mejlu, prijava preko Google-a". Šta važi za prijavu u panel?" → „Google za admine + ključ"
  - „Task 10: šta su „ključevi" koje admin generiše u admin panelu?" (više izbora) → „Link za iPad"
  - „Task 10: da li su svi admini jednaki (svaki dodaje i briše admine i ključeve)?" → „Jednaki, prvi se ne briše (Recommended)"

  Lead: „Google za admine + ključ" i „Link za iPad" zajedno čitam ovako: ključ je link za iPad. Ključ kojim bi član štanda bez Google naloga ušao u panel nije izabran (kartica, „Odlučio lead").
- **2026-12-06 oko 10:05, chat, dijalog sa izborima, posle `continue 10`** (pitanje → izabrano, doslovno):
  - „Task 10 (GPT, high nalaz 1): OPERATOR_KEY ostaje u .env samo zbog vraćanja verzije i alata za proveru (verify, kill, crash). Ne dobija ga nijedan čovek. Sme li on u novoj verziji i dalje da čita stanje (bez linkova za iPad i bez admina) i ceo izvoz dnevnika igre?" → „Da, samo čitanje (Recommended)"
  - „Task 10 (GPT, high nalaz 3): Google garantuje ko je vlasnik adrese samo za Gmail i Google Workspace (gde spadaju i fakultetske Google adrese). Da li admini smeju samo sa takvim adresama?" → „Samo Gmail i Workspace (Recommended)"
  - „Task 10, checkpoint K1: …" → „Ispisalo je 400"
  - „Task 10, checkpoint K2: …" → „K2 gotovo"
- **2026-12-06, chat, oko 10:45–11:08** (doslovno, osim imejla, koji je izostavljen jer je repo javan):
  - „apply 10, ali samo blockere, jer nemamo mnogo vremena do predaje"
  - „jel funkcionise google prijava za normalno koriscenje"
  - „Pa probaj odma istestiraj to"
  - „daj mi komande da dodam stvari u terminal"
  - „Implementiraj zapravo kaze mi da nisam admin jel admin [imejl člana] ako nije postavi da jeste"
  - „ma ovo sve radi pushuj odma"
