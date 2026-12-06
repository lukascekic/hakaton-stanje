# Gemini pass — 07-ipad-i-operater

**Do roka:** 7 h 5 min (2026-12-06 04:55 · radni rok: nedelja, 2026-12-06 12:00).

## Sealed pass — 07

**Odluke koje vidim:**
1. **Usklađivanje kriterijuma 1 i 2 sa ugovorom v3 (`task/04-najtanji-put`, `6f76bec`) i dizajnom (`docs/dizajn.md`, `e9f4f8b`):** intake traži „kod od tri sličice" koji se čita sa 3 m, dok zatvoreni dizajn i ugovor v3 propisuju **tri cifre** (`bankSymbols: 10`) u sloju „izbliza, do 1,5 m" (sa 3 m se čitaju kula, linija rekorda sa imenom i visinom prvog, naslov i „Scan to play"). Treba odlučiti da li ažuriramo kriterijume 1 i 2 po dizajnu ili menjamo skicu da kod bude čitljiv sa 3 m.
2. **Sukob smene pogleda na 5 s i kriterijuma 3 (≤ 3 s za novi upis):** `docs/dizajn.md` §5 smenjuje Kulu (Tower) i Tabele (Leaderboard) na svakih 5 s, a `GET /api/tablet` čita na 1 s. Ako novi upis stigne čim se prebaci na Kulu, tabela je skrivena 5 s, što probija granicu od 3 s („tako da se vidi da je stigao"). Treba odlučiti da li novi upis u `table` trenutno prebacuje na pogled tabela uz vidljivo isticanje reda, ili se menja tumačenje kriterijuma 3.
3. **„Reset sata" ne postoji u ugovoru (kriterijumi 5 i 6):** `docs/ugovor.md` §8 nema ručni reset sata (sat se sam zatvara 120 s posle punog sata); operater ima samo `POST /api/op/reset` (`START NEW EVENT`, novi `epoch` uz potvrdu). Treba uskladiti kriterijume 5 i 6 i tačan spisak radnji za probu od 2 minuta sa stvarnim putanjama ugovora.
4. **Obim panela operatera i nedostajući delovi skice:** ugovor §8 i dizajn §6 obuhvataju i polja/ekrane koji nisu nabrojani u intake-u (`eventName`, `prizes`, `difficulty`, `hours` sa razlikom `winner` vs `top`/`verify`, lista igrača sa pretragom i `Hide`/`Unhide` po `playerId`, `tabletUrl` kopiranje/otvaranje, brojači zdravlja servera). Nasuprot tome, skica `design/ekrani-stand.html` nema ekran za unos/izmenu `OPERATOR_KEY` (i 401 tok) ni uputstvo za operatera kako da spreči gašenje ekrana (kriterijum 4). Potrebno je i jasno razgraničenje u odnosu na osnovu koju nalog `04-3` već piše u `tablet/` i `operator/`.
5. **Pravi lokalni QR kod i sredstva iz `design/`:** skica `ekrani-stand.html` ima lažan SVG `#fakeqr` koji se ne može skenirati, a u `package.json` grane 04 nema QR biblioteke. QR za `joinUrl` mora nastati lokalno bez spoljnog servisa, a fontovi, ikone IDE-ova i Kodee slike iz `design/` moraju pouzdano da se ugrade i služe pod `/tablet/` i `/operator/`.
6. **Raspored na kuli i granična stanja podataka:** `GET /api/tablet` za `tower` šalje do 50 parova `{ nick, height }` bez `playerId` i bez X koordinate, a nadimci nisu jedinstveni; `record`, `table`, `recruiters` i `bank.code` mogu biti `null` ili prazni. Potrebna su jasna pravila za stabilan raspored do 12 igrača bez preklapanja (uključujući iste nadimke) i za prazna/isečena stanja (`bank.code === null` → veći QR; `recruiters: []` → puna širina tabele sata).
7. **Uređaj za proveru i demo:** pravog iPad-a nema; u demou ekran štanda ide na MacBook-u (od 1024×768 naviše), dok se WebKit kompatibilnost proverava kroz Playwright WebKit (i Safari na macOS-u ako je dostupan), a iPadOS Wake Lock oslanja na zvaničnu dokumentaciju već upisanu u `docs/arhitektura.md`.
8. **Jezik interfejsa:** `docs/dizajn.md`, `design/ekrani-stand.html` i odluka u tasku 08 koriste engleski UI, dok kostur naloga `04-3` koristi srpske probne poruke („Povezivanje", „nema veze"). Potrebna je jedna dosledna odluka.
9. **Obim provera za okidač „tajne i bezbednost":** da li radimo pun zaseban falsifier i security poziv, ili suženo kao u tasku 06.

**Najvažnija pretpostavka:**
Da član koji nije pravio panel može bez pomoći i sa hladnog browsera za manje od 2 minuta da podesi i vodi štand (15% ocene žirija — *Operator Experience*), i da ekran štanda na 1024×768 i na MacBook-u ostaje čitljiv, bez preklapanja i bez gubitka oporavka pri padu servera ili lošem Wi-Fi-ju, iako ga gradimo bez pravog iPad-a i delimično pre završetka servera iz taska 06.

**Najverovatniji način na koji ovo pukne:**
1. **Tajming i osvežavanje na ekranu štanda:** pri 1 s čitanju `GET /api/tablet`, naivno preskakanje prikaza kad je `v` isto zamrzava odbrojavanja (`closesInSec`, `changesInSec`), dok ponovno pravljenje celog DOM-a svake sekunde kvari animacije, traku od 5 s i troši memoriju (P1); uz to, bez trenutnog prebacivanja na Tabele pri novom upisu, kriterijum 3 (≤ 3 s) pada kad je aktivan pogled Kule.
2. **Živo osvežavanje panela, ponovni pokušaji i XSS:** periodično čitanje `GET /api/op/state` može da pregazi neupisane izmene u formi podešavanja dok operater bira paket; dvostruki klik ili mrežni prekid posle upisa na `START NEW EVENT` sa novim `changeId` izaziva dupli reset; a preuzimanje `innerHTML` šablona iz skice `design/ekrani-stand.html` unosi XSS (kršenje I8) na stranici gde u `localStorage` stoji `OPERATOR_KEY`.
3. **Prva stvarna upotreba i WebKit razlike:** netehnički član zapne na unosu `OPERATOR_KEY`, ne vidi jasno potvrdu da su izmene sačuvane ili uputstvo za Auto-Lock, pa probije 2 minuta; ili se u WebKit-u (`container-type: size`, `cqmin`, `color-mix`, `background-clip: text`, `navigator.clipboard`, skeniranje QR-a sa ekrana) raspored ili kopiranje linka slomi pri 1024×768.

**Jedan test ili provera koji bi to razlikovao:**
1. **Playwright WebKit proba (1024×768 i 1440×900)** nad serverom (ugovornim pa pravim): ubacivanje novog upisa dok je Kula aktivna meri vreme do vidljivog prikaza (≤ 3 s); prekid veze / lažni 502 HTML bez `X-Contract-Version` pa povratak servera proverava zadržavanje slike i oporavak bez dodira; nadimak `<img src=x onerror=alert(1)>` proverava I8; pravi telefon skenira QR kod sa ekrana.
2. **Proba sa štopericom i čitanjem sa 3 m:** član koji nije pravio panel sa hladnog browsera unosi ključ, otvara ekran štanda, menja paket, čuva podešavanja i pokreće reset uz potvrdu (< 2 min, beleži se vreme i prvo pitanje koje je morao da postavi), uz proveru čitanja sa 3 m na ciljnom ekranu.

**Sigurnost (za prethodna dva reda):** med *(ugovor v3, `docs/dizajn.md`, `docs/arhitektura.md`, `design/ekrani-stand.html` i `nalozi/04-3.md` su provereni lokalno u repou; ponašanje člana, čitljivost sa 3 m i Playwright WebKit izvršavanje nisu još izmereni).*

**Deep — okidač i razlog, ili "ne":**
**Da — Deep.** Aktiviraju se dva rizična okidača iz mape:
- **Slab oracle · kasni signal · jaka zavisnost od korisnika:** kriterijum 2 (čitanje sa 3 m), kriterijum 6 (netehnički operater izvodi tok za < 2 min bez pomoći — 15% ocene žirija) i rad bez pravog iPad-a. → Aktivira: **checkpoint-e sa pet polja**, **rani prototip / proveru sa Janom** i **checkpoint „prva stvarna upotreba"**.
- **Tajne i bezbednost (`secrets or security`):** rukovanje `OPERATOR_KEY` (`Authorization: Bearer`, `game.opKey` u `localStorage`) i `DISPLAY_KEY` (`#k=` brisanje, `X-Display-Key`), uz prikaz tuđih nadimaka (I8 — XSS u `operator/` kompromituje `OPERATOR_KEY`; skica koristi `innerHTML`). → Po mapi okidača aktivira: **falsifier u zasebnom pozivu**, **security fokus u zasebnom pozivu pregleda** i **rollout gate** *(uz predlog za sužavanje u pitanju 5 ispod, po uzoru na task 06)*.
- *Događaji:* softver u dve faze → **plan + `challenge 07`**; uputstvo operateru za ekran (kriterijum 4) i spisak za probu (kriterijum 6) → **doslovna provera izvršivosti** od strane intended korisnika.
- *Ne aktivira se:* sveže spoljno znanje za deep research (Wake Lock za Safari/iPadOS je već proveren u zvaničnoj dokumentaciji u `docs/arhitektura.md`; dovoljno je lokalno proveriti WebKit CSS/Clipboard).

**Pitanja za Luku:** *(za Janu, koja vodi task 07)*
1. `[Gemini]` **Kriterijumi 1 i 2 (kod za upis i čitanje sa 3 m):** Da li ažuriramo kriterijume 1 i 2 po zatvorenom dizajnu (`docs/dizajn.md` §5) i ugovoru v3 — kod su tri cifre čitljive izbliza (≤ 1,5 m), a sa 3 m se čitaju kula, linija rekorda (ime i visina prvog) i „Scan to play"? **Preporuka:** da, uskladiti sa zatvorenim dizajnom i ugovorom v3 da ne rušimo skicu ekrana.
2. `[Gemini]` **Kriterijum 3 vs smena pogleda na 5 s:** Kad stigne novi upis u tabelu dok je na ekranu Kula, da li ekran treba odmah da prebaci na Tabele (uz vidljivo isticanje novog reda) da ispuni rok ≤ 3 s, ili ostaje strogi ciklus od 5 s? **Preporuka:** odmah prebaciti na Tabele na 5 s uz isticanje novog reda, jer to zadovoljava i kriterijum 3 i živ utisak u demou.
3. `[Gemini]` **„Reset sata" u kriterijumima 5 i 6:** Pošto ugovor nema ručni reset sata nego `POST /api/op/reset` (`START NEW EVENT` uz potvrdu), da li kriterijume 5 i 6 i spisak za probu od 2 min vezujemo za „novi događaj" (unos ključa → otvaranje ekrana štanda → promena paketa i čuvanje → `START NEW EVENT` uz potvrdu)? **Preporuka:** da, bez izmene ugovora, kako predlaže `docs/dizajn.md` §6.
4. `[Gemini]` **Jezik interfejsa i QR generator:** Da li svi tekstovi u `tablet/` i `operator/` idu na engleskom (kao u `docs/dizajn.md`, `ekrani-stand.html` i odluci za task 08, zamenjujući srpske probne poruke iz naloga `04-3`), i da li je u redu lokalni QR generator (mala zavisnost ili sopstveni SVG modul, bez mreže)? **Preporuka:** da za engleski UI i da za lokalni QR generator bez spoljnih poziva.
5. `[Gemini]` **Sužavanje okidača „tajne i bezbednost":** S obzirom na ~7 h do roka, da li sužavamo `secrets or security` kao u tasku 06 — falsifier u istom pozivu sa `challenge 07`, a bezbednosne provere (I8 bez `innerHTML`, `OPERATOR_KEY` van URL-a, provera `X-Contract-Version`, brisanje `#k=`, potvrda pre reseta) u glavnom `review 07` — uz zapis u `decisions.md`? **Preporuka:** da, jer su pravila ključeva i pristupa već prošla falsifier i 3 kruga pregleda u tasku 01.

SEALED_READY 07

---

## Challenge — 07

**Task:** `07-ipad-i-operater` · **Verzija zahteva (stanje):** `3e6a0c8` · **Commit koda (`main`):** `97ea51e` (provereno i `origin/task/06-server-i-sala`, `f640107`).
**Do roka:** 4 h 35 min (2026-12-06 06:40 · radni rok: nedelja, 2026-12-06 11:15 po `decisions.md`).
**Opseg:** Sočivo 1 (usklađenost plana sa kriterijumima, odlukama i kodom) + Sočivo 2 (falsifier u istom pozivu, odluka E).

### Sočivo 1 — usklađenost plana

1. **Nalaz C1 — Matematička protivrečnost u pravilu B (`rotation.ts`): grana „odmah prelazi" je nedostižan kod.**
   - **Ozbiljnost:** blocker
   - **Dokaz:** Plan u `task.md` (redovi 256–260) kaže istovremeno: (a) *„Kula je na ekranu: ako je bila bar 5 s, ekran odmah prelazi na tabelu; ako nije, prelazi kad kula navrši 5 s"* i (b) *„Bez novih redova pogledi se smenjuju strogo na 5 s."* Pri strogoj smeni na 5 s kula **nikad** nije na ekranu ≥ 5 s (u `t = 5 s` već je prešla na tabelu). Posledica: grana „odmah prelazi" nikad se ne izvršava, svaki nov upis tokom kule čeka do kraja njenih 5 s (do 6 s i kad je sala potpuno mirna — krši kriterijum 3 i odluku B iz `decisions.md`, koja traži *„bar 5 s između dva prebacivanja"*), a Playwright test u redu 284 (*„kad je kula bila 5 s"*) testira nemoguće stanje. Uz to, pravilo B ima dva nedefinisana granična slučaja: (i) kad upis stigne u `t = 1 s` kule i čeka do `t = 5 s`, 3 s isticanja mora početi tek kad tabela postane **vidljiva**, inače isticanje istekne pre prebacivanja; (ii) poređenje parova `(nick, height)` kao skupa propušta drugog igrača sa istim `(nick, height)` (nadimci nisu jedinstveni).
   - **Predložena radnja:** U `rotation.ts` uvesti donju granicu samo posle **prinudnog** prebacivanja (npr. `minTowerUntil = returnedToTowerAt + 5000` kad se vratimo sa prinudno prikazane tabele, ili meriti vreme od poslednjeg prinudnog prebacivanja): kad nema aktivne zabrane, nov red tokom kule **odmah** prebacuje na tabelu (≤ 1–2 s); tek sledeći upis u gužvi čeka da kula navrši 5 s (≤ 6 s). Pokrenuti 3 s isticanja u trenutku kad tabela postane aktivna i porediti multiskup (broj pojavljivanja `(nick, height)`). Ažurirati Playwright test u redu 284 prema tome.

2. **Nalaz C2 — Protivrečnost sa dizajnom na kuli („do 50" umesto najviše 12) i nespecifikovan raspored / granična stanja.**
   - **Ozbiljnost:** high
   - **Dokaz:** Plan u redu 243 kaže *„Kodee za svakog iz `tower` (do 50), na njegovoj visini"* (i test u redu 272: `50 igrača`). Suprotno tome, `docs/dizajn.md` §5 (red 338) i `design/ekrani-stand.html` (redovi 103, 285) izričito propisuju: **prikazuje se najviše 12 najviših igrača, a ostali kao broj pri dnu (`+38 more`)**. Crtanje 50 Kodee-ja (`10.6cqmin`) u levoj koloni od 58% pretvara kulu u nečitljivu gomilu i odstupa od skice (kriterijum 1, checkpoint 1). Uz to, plan ne definiše: (a) kako `tower.ts` računa horizontalni položaj (`left %`) kad `GET /api/tablet` šalje samo `{ nick, height }` bez `playerId` i bez X koordinate (a nadimci nisu jedinstveni; u skici je X ručno upisan); (b) ponašanje kad je `tower: []` ili `record: null` (u skici `Math.max(record.height, ...)` puca na `null`/`[]`); (c) visinu preko 2000 (u skici petlja po 200 crta više zasebnih „Air" sekcija umesto jedne `2000..top`).
   - **Predložena radnja:** U `tower.ts` izabrati najviše 12 najviših igrača i izračunati `moreCount = Math.max(0, tower.length - 12)` (prikaz `+{moreCount} more` kad je > 0). Definisati deterministički raspored u 3–4 trake po širini (bez iskakanja nadimka van desne ivice i bez skakanja na svaku sekundu pri istom nadimku, uz indeks pojavljivanja za iste nadimke), bezbedan rad sa `record === null` i `tower.length === 0` (`top = 1600`), i jednu spojenu `Air` sekciju iznad 2000. Dodati unit testove za sve te slučajeve.

3. **Nalaz C3 — Potpuno ponovno građenje DOM-a svake sekunde i nepotpuna provera oblika odgovora iz kostura 04-3.**
   - **Ozbiljnost:** high
   - **Dokaz:** Plan u redu 215 kaže *„Kostur se proširuje, ne piše se ponovo."* U kosturu `main` (`97ea51e`):
     - `tablet/src/view.ts` (red 69) na svakom čitanju (1 s) poziva `root.replaceChildren(...parts)`. Ako ostane tako, svakih 1 s brišu se i ponovo stvaraju QR SVG, sve Kodee/IDE slike, traka od 5 s i istaknuti red — što kida 3 s animaciju (kriterijum 3), kvari klik na „Click for full screen" i gomila memoriju tokom 8 h (P1 u `docs/arhitektura.md` §7 i Framing diff #6).
     - `tablet/src/logic.ts` (`isTabletResponse`, redovi 51–57) proverava samo `joinUrl`, `verifyMode`, `hour.label`, `table` i `record` — **ne proverava** `event`, `bank`, `tower`, `recruiters`, `stats`, `hour.closesInSec` ni `v`. Slično, `operator/src/logic.ts` (`isOpState`, red 36) proverava samo `tabletUrl`, `server`, `stats` — **ne proverava** `settings`, `packs`, `hours`. Nepotpun ili oštećen odgovor baca grešku u crtanju i ruši „nikad nije prazna" / sam oporavak (kriterijum 4).
   - **Predložena radnja:** U planu faze 1 i 2 izričito uvesti: (a) postojanu DOM strukturu u `tablet/src/view.ts` gde se QR gradi samo kad se promeni `joinUrl`, sekcije kule samo kad se promeni `top`, a odbrojavanja, položaji i tekstovi ažuriraju na mestu (bez `replaceChildren` nad celim ekranom); (b) dopuniti `isTabletResponse` i `isOpState` (i dodati `isOpPlayersResponse`) za sva polja koja stranice čitaju, uz vitest za delimičan/pokvaren JSON.

4. **Nalaz C4 — Panel operatera: `changeId` pri izmeni posle neuspeha (`409 id_conflict`), izostavljena provera `X-Contract-Version` na komandama, `crypto.randomUUID()`, sinhronizacija sa serverom iz 06 i beskonačni 401 polling.**
   - **Ozbiljnost:** high
   - **Dokaz:** Provereno u `origin/task/06-server-i-sala:server/src/routes/op.ts` (`f640107`) i `operator/src/main.ts` (`97ea51e`):
     1. `op.ts` (red 44) vraća `409 id_conflict` ako isti `changeId` stigne sa drugačijim telom. Plan (red 301) kaže da ponovljen pokušaj šalje isti `changeId`, ali ne navodi da promena bilo kog polja pre ponovnog slanja mora napraviti **nov `changeId`** (niti zaključavanje dugmeta dok zahtev traje).
     2. Plan ne navodi proveru zaglavlja `X-Contract-Version` na `PUT /api/op/settings`, `POST /api/op/reset` i `POST /api/op/hide` (ugovor §1, red 100: odgovor bez tog zaglavlja je greška mreže, pa `changeId` ostaje isti za ponavljanje).
     3. `crypto.randomUUID()` (red 301) ne postoji u nebezbednom HTTP kontekstu (npr. lokalna mreža po IP adresi); ugovor §1 (red 25) izričito traži UUID v4 iz `crypto.getRandomValues`.
     4. `op.ts` (redovi 20–27, 53–57) odbija `eventName` prazan ili > 60 znakova, `prizes` > 120 znakova (`400 invalid`), `unknown_pack` (`422`), i **spušta** `reviveEnabled`/`bankRequired` na `false` kad server nema te opcije uključene (`REVIVE_READY`/`BANK_READY`). Plan ne navodi ograničenja unosa, prikaz poruka greške/potvrde, ni osvežavanje forme iz prihvaćenog `settings` u 200 odgovoru.
     5. Postojeći `operator/src/main.ts` (redovi 63–65) posle `401` nastavlja da čita na 5 s i u `pollState` zadržava stari `prev.data`, pa panel ostavlja prikazane stare komande umesto da stane i vrati fokus na polje ključa.
   - **Predložena radnja:** (a) Vezati `pendingChangeId` za kanonski JSON tela komande (isto telo → isti `changeId`, izmena polja → nov `changeId`, 2xx ili konačan 4xx sa našim zaglavljem → brisanje, zaključano dugme dok zahtev traje); (b) UUID v4 praviti preko `crypto.getRandomValues`; (c) proveravati `X-Contract-Version` na svakom `POST`/`PUT` odgovoru; (d) dodati `maxlength`/ne-prazan `eventName`, prikaz statusa (`Saved` / `Error`) i sinhronizaciju forme iz 200 odgovora; (e) na `401` prekinuti polling, skloniti stare podatke iz prikaza i fokusirati unos ključa.

5. **Nalaz C5 — Nepokriveni zahtevi iz `docs/dizajn.md` §5–6 i posluživanje sredstava iz `design/` kroz `server/src/files.ts`.**
   - **Ozbiljnost:** medium
   - **Dokaz:**
     - `server/src/files.ts` (redovi 40–49) služi **samo** četiri HTML stranice i `dist/web/assets/*`; folder `design/` ne služi uopšte. U `design/ekrani-stand.html` (redovi 445, 462) putanje za 10 IDE ikona i 6 Kodee poza grade se spajanjem stringova (`brand/ide/${name}_icon.svg`). Ako se to prepiše u `tablet/`, Vite ih neće ugraditi u `/assets/` (14 od 18 SVG fajlova je ispod 4 KB pa idu u `data:`, 4 idu u `/assets/`), i slike će davati 404 pod `npm start`.
     - Plan u redu 235 ostavlja nedorečen `bank.code === null` (*„ako tamo ne piše, ne prikazuje se"*) i ne pominje prazan `recruiters`, a `docs/dizajn.md` §5 (red 336) jasno kaže oba: `bank.code === null` → veći QR zauzima mesto koda; `recruiters` prazan → tabela sata zauzima celu širinu. Takođe treba izričito zadržati red o autoru Kodee-ja (`CC BY 4.0`), JetBrains logo na beloj pločici i `playingNow`/`playersThisHour` iz skice.
     - U fazi 2 nedostaju: (i) red zdravlja servera u „Now" (`verifyMode`, `notReplayed`, `mismatches`, `rejected`, `late`, `restarts`, iz `docs/dizajn.md` §6 i I3); (ii) prikaz oba reda u `hours` kad se `winner` i `top` razlikuju (npr. `top.verify !== 'replay'` uz prazan krug i „received only", ili sakriven igrač posle granice sata — `docs/dizajn.md` §6, red 351); (iii) kad se poziva `GET /api/op/players` i kako radi pretraga po nadimku bez gaženja klika na `Hide`/`Unhide`.
   - **Predložena radnja:** Statički uvesti svih 18 SVG fajlova (mapa statičkih ES `import`-a) i u Playwright testu proveriti `naturalWidth > 0` na svim `<img>` i 0 neuspešnih zahteva (404). Dodati eksplicitno u plan stanja `bank.code === null` (veći QR), `recruiters: []` (puna širina tabele), red zdravlja servera, dvoredni prikaz `winner` vs `top` u `hours` i osvežavanje/pretragu za `GET /api/op/players`.

6. **Nalaz C6 — Neusklađeni natpisi za kriterijum 6, nejasna tvrdnja za `tabletUrl` i praktične rupe u testovima/checkpoint-ima.**
   - **Ozbiljnost:** medium
   - **Dokaz:**
     - Plan u redu 295 kaže `link „Open stand screen"`, dok `design/ekrani-stand.html` (red 357) kaže `Open booth screen`. Pošto Playwright test za kriterijum 6 (red 173, 318) klikće doslovno po natpisima spiska (`getByRole`), svi natpisi moraju biti usklađeni (preporuka: po skici — `Open booth screen`, `SAVE SETTINGS`, `START NEW EVENT`).
     - Plan u redu 319 kaže *„ključ nije u adresi ni u `tabletUrl` linku"*. `tabletUrl` po ugovoru §8 (i `server/src/routes/opState.ts` red 59) **sadrži** `#k={displayKey}`, a ne sme da sadrži **`OPERATOR_KEY`**.
     - Checkpoint 3 (red 412) proverava promenu paketa nad pravim serverom, ali u `main` i na grani 06 u `content/` postoji samo `kotlin.json` dok task 08 ne spoji drugi paket — `<select>` tada ima jednu stavku.
     - Plan traži Playwright u **tri engine-a (WebKit, Chromium, Firefox)** (redovi 279, 317, 327), dok postojeći `tools/match.mjs` koristi samo Chromium i WebKit; ako Firefox binarni fajl nije instaliran, faza 1 će zastati na preuzimanju.
     - Postojeći testovi u `tablet/test/tablet.test.ts` i `operator/test/operator.test.ts` proveravaju srpske tekstove iz naloga 04-3 i pašće pri prelasku na engleski.
   - **Predložena radnja:** Zaključati tačne engleske natpise prema skici; precizirati u testu reda 319 da se proverava izostanak **`OPERATOR_KEY`**; pre faze 1 proveriti da li je Playwright Firefox instaliran (ili zabeležiti komandu za instalaciju); za checkpoint 3 predvideti privremeni drugi paket u `CONTENT_DIR` ako task 08 još nije u `main`; pri ažuriranju testova iz 04-3 na engleski zadržati sve njihove pokrivene slučajeve (502 HTML bez zaglavlja, `safeHttpUrl`, I8).

---

### Sočivo 2 — Falsifier (isti poziv, odluka E)

*Pretpostavimo da je ova izmena za tri meseca (ili tokom celodnevnog događaja/demoa) izazvala ozbiljan incident — naročito bezbednosni ili operativni.*

1. **Incident F1 (Bezbednost — `high`): Curenje `OPERATOR_KEY` preko istog origina (`localStorage`) i preuzimanje panela usred događaja.**
   - **Najverovatniji uzrok:** `/`, `/tablet/` i `/operator/` služe se sa iste adrese (`docs/arhitektura.md` §1), pa dele isti `localStorage`, uključujući `game.opKey`. Na demou (odluka C) oba taba (`/operator/` i `/tablet/`) otvorena su u istom Safari-ju na MacBook-u. Bilo kakav XSS u igri (`/`), ekranu štanda (`/tablet/`), ili u `tablet/src/vendor/`, ili nezaštićen `href` (`javascript:` iz `joinUrl`/`tabletUrl`), ili kratak fizički pristup MacBook-u na štandu odmah čita `game.opKey` i može da pozove `POST /api/op/reset` ili `POST /api/op/hide`.
   - **Signali unapred:** `design/ekrani-stand.html` koristi `innerHTML` i inline `style=`; postojeći `tablet/index.html` i `operator/index.html` imaju inline `<style>`/`style=`; statički test u 04-3 proverava samo četiri uzorka (`innerHTML|outerHTML|insertAdjacentHTML|document.write`) i samo `.ts` fajlove (ne `.html`); panel nema opciju da obriše ključ iz `localStorage` kad operater završi podešavanje.
   - **Provere i mere koje dodajemo:**
     - Proširiti statički test u `tablet/` i `operator/` da skenira i `.ts` i `.html` za `innerHTML|outerHTML|insertAdjacentHTML|document\.write|createContextualFragment|DOMParser|srcdoc|eval\(|new Function|javascript:|<style|style=`.
     - Obavezno propuštati `tabletUrl` (i `joinUrl` ako ikad postane link) kroz `safeHttpUrl()` i držati `rel="noopener noreferrer"` na `Open booth screen`.
     - U Playwright testu ubaciti payload `<img src=x onerror=alert(1)>` u **sva** tekstualna polja sa servera (`event.name`, `event.prizes`, `tower[].nick`, `table[].nick`, `recruiters[].nick`, `record.nick`, `hours[].winner.nick`, `hours[].top.nick`, `players[].nick`, `packs[].title`) i potvrditi 0 `pageerror`, 0 CSP grešaka i 0 neplaniranih elemenata.
     - Dodati malo dugme **„Lock / Clear key"** na panelu (briše `game.opKey` iz `localStorage` i čisti DOM) za slučaj da operater ostavi MacBook bez nadzora.

2. **Incident F2 (Bezbednost — `high`): Curenje `#k=` (ključa prikaza) ili `OPERATOR_KEY` na ekranu / u istoriji, ili lomljenje CSP-a na Safari-ju.**
   - **Najverovatniji uzrok:** (a) Ako ekran štanda pukne pre `history.replaceState` ili pri `hashchange`, `#k={displayKey}` ostaje u adresnoj traci velikog ekrana, pa prolaznik može da ga slika i daljinski čita `/api/tablet` (i dobija kod za upis na štandu izvan sale); (b) u `operator/` prikaz `tabletUrl` u punom tekstu nosi `#k=…`, pa ako se panel prikaže publici u demou, ključ prikaza je javan; (c) `<meta>` CSP sa `style-src 'self'` ili `form-action 'none'` u Safari-ju blokira neočekivan inline atribut (npr. iz SVG simbola kopiranih iz `ekrani-stand.html`, redovi 224, 250) ili nativni Enter u `<form>`, pa ekran štanda ostane poluprazan ili panel odbije čuvanje.
   - **Signali unapred:** `ekrani-stand.html` ima inline `style=` na `<svg>` i `<text>`; plan koristi `<meta>` CSP uz `style-src 'self'` i `form-action 'none'`; postojeća logika `operator/src/main.ts` ne briše prikaz na `401`.
   - **Provere i mere koje dodajemo:**
     - `takeKeyFromAddress()` mora ostati prvi poziv pre crtanja i pre `fetch`-a; Playwright test proverava `location.hash === ''` i kad `/api/tablet` vrati 500 ili padne mreža.
     - U Playwright testu nad izgrađenim `dist/web` (kroz `page.route` sa tačnim MIME tipovima!) hvatati `console` error, `pageerror` i `securitypolicyviolation` događaj u sva tri engine-a, uključujući Enter u formi panela.
     - Ne oslanjati se na `form` submit bez `e.preventDefault()`; u `operator/` proveriti da se `OPERATOR_KEY` nikad ne pojavi u `document.body.textContent`, `a[href]`, `location.href` ni u `console` logovima. U uputstvu/demou napomenuti da `tabletUrl` sadrži ključ prikaza (ili ga po podrazumevanom sakriti iza dugmeta „Open booth screen" / maskiranog prikaza).

3. **Incident F3 (Operativno — `high`): Slučajan ili dvostruki `START NEW EVENT` pod lošim Wi-Fi-jem briše aktivan događaj usred hakatona.**
   - **Najverovatniji uzrok:** Operater klikne `START NEW EVENT`, potvrdi, server zapiše `epoch = 2`, a Wi-Fi ili Cloudflare vrati 502 HTML bez `X-Contract-Version` (P2 scenario). Panel pogrešno zaključi da zahtev nije prošao i ponudi ponovni pokušaj sa **novim** `changeId` (ili dopusti dupli klik), pa drugi zahtev podigne `epoch = 3` kad su igrači već počeli novu rundu. Alternativno, dugme za potvrdu se pojavi na tačno istom mestu gde je bilo `START NEW EVENT`, pa nervozan dvostruki klik na trackpad-u odmah potvrdi reset.
   - **Signali unapred:** Plan ne opisuje zaključavanje dugmeta dok zahtev traje, ni prostorno razdvajanje dugmeta potvrde od dugmeta `START NEW EVENT`, ni `X-Contract-Version` proveru na mutirajućim komandama.
   - **Provere i mere koje dodajemo:**
     - Potvrda reseta otvara zaseban red sa dugmadima **Cancel** (levo / na mestu prvog klika) i **Confirm reset** (vizuelno odvojeno), uz isključena dugmad dok je zahtev u letu.
     - Unit test: `POST /api/op/reset` dobija 502 HTML bez `X-Contract-Version` ili timeout → ponovljen pokušaj šalje **identičan `changeId`**; klik dok traje zahtev ne šalje drugi zahtev; tek posle 200 (sa našim zaglavljem) sledeći reset dobija nov `changeId`.

4. **Incident F4 (Operativno — `medium`): Nečitljiv QR kod ili tiha degradacija ekrana štanda tokom višesatnog rada bez nadzora.**
   - **Najverovatniji uzrok:** (a) Pošto odluka A ukida fizičko skeniranje QR-a telefonom, sitna greška u SVG renderu (npr. tamna pozadina umesto punog belog `<rect>`, pogrešan `viewBox` koji odseca mirnu zonu od 4 modula, mutno antialias skaliranje u Safari-ju) čini QR neskenirljivim u sali; (b) ako server tokom događaja dobije novu verziju ugovora (`X-Contract-Version` veći od našeg), `tablet/` zaglavi zauvek na `offline — showing last data`; (c) ako se `root.replaceChildren` zadrži, celodnevni rad na 1 s degradira Safari tab.
   - **Signali unapred:** Odluka A ukida fizičku proveru QR-a; plan je ispustio automatsko osvežavanje pri promeni verzije ugovora koje je stajalo u Claude-ovom sealed pass-u i framing diff-u (#4); kostur 04-3 ruši ceo DOM na 1 s.
   - **Provere i mere koje dodajemo:**
     - Automatska provera QR SVG-a u vitest/Playwright-u: puna bela pozadina (`#fff`), čisto crni moduli (`#000`), `shape-rendering="crispEdges"`, mirna zona tačno 4 modula na sve 4 strane u `viewBox`-u, i poređenje matrice za `https://hakaton.autoservisx.rs/` (ECL M) sa poznatim referentnim vektorom.
     - Vitest/Playwright provera stabilnosti DOM-a: posle 10 uzastopnih čitanja sa istim `joinUrl`, referenca na QR `<svg>` čvor ostaje identična (ne stvara se iznova).
     - Ako odgovor nosi `X-Contract-Version` veći od `CONTRACT_VERSION` iz `@hakaton/contract`, jednom osvežiti stranicu (uz jednokratnu zaštitu u `sessionStorage` da ne uđe u petlju).

CHALLENGE_READY 07

---

## Review 07 — krug 1

- **Task:** `07-ipad-i-operater` · **Opseg:** `završni` · **Review krug:** `1` · **Reviewer:** Gemini (zamena za GPT)
- **Datum i vreme:** `2026-12-06 07:41 +01:00` · **Preostalo vreme do roka (`2026-12-06 11:15`, `decisions.md`):** **3 h 34 min**
- **Verzija zahteva (stanje):** `3cb468e` · **Commit koda:** `8e0002e` (grana `task/07-ipad-i-operater`, diff protiv `97ea51e`: tačno 26 fajlova, isključivo u `tablet/` i `operator/` — vlasništvo foldera poštovano).
- **Fokus:**
  1. Usklađeni acceptance kriterijumi 1–8 (`task.md`), `docs/ugovor.md` v3 §7 i §8, kompatibilnost sa `origin/task/06-server-i-sala`, pravilo B (`tablet/src/rotation.ts`) i doslovna izvodljivost uputstva za budan ekran (`caffeinate -d`, `Control-Command-F`).
  2. **Bezbednost (odluka E):** I8 (`textContent`, statički sken `.ts` i `.html`), `<meta>` CSP u oba `index.html` (i provera commita `8e0002e`), `OPERATOR_KEY` (`Authorization` / `localStorage` + `Lock`), `#k=` pre prvog crtanja, `safeHttpUrl`, komande (`changeId`, zaključavanje, potvrda reseta), `Hide`.
  3. **Adversarial testovi (Gemini):** oporavak posle pada servera, I8, kriterijum 3.

### Nezavisno pokrenute provere nad `8e0002e`

- `npm test -w tablet -w operator` — **prošlo (65/65)**: `tablet` 48/48 (`rotation.test.ts` 11, `tower.test.ts` 5, `qr.test.ts` 3, `tablet.test.ts` 29), `operator` 17/17 (`operator.test.ts` 17).
- `npm run check` (`tsc --noEmit`) — **prošlo bez greške**.
- `npm run build` (`vite build && node server/build.mjs`) — **prošlo** (izgrađeni `dist/web/tablet/index.html`, `dist/web/operator/index.html`, svi SVG/WOFF2 resursi i `server/dist/main.mjs`).
- **Adversarial Vitest skup (privremeni testovi, uklonjeni posle pokretanja):** `npx vitest run tablet/test/review-adversarial.test.ts operator/test/review-adversarial.test.ts` — **21 test: 18 prošlo, 3 palo** (reprodukcije nalaza **R1** i **R3**).
- **Nije pokrenuto na ovoj mašini:** `node tablet/test/e2e.mjs` i `node operator/test/e2e.mjs` — Playwright binarni browseri (`chromium-1255`, `firefox-1572`, `webkit-2388`) nisu instalirani na ovoj Windows mašini; oba e2e fajla su pregledana čitanjem koda (nalaz R5).

---

### Nalazi

Fokus: kriterijum 3 / pravilo B (`tablet/src/rotation.ts`)

- **R1 — Nov red koji stigne u trenutku kad tabela dostigne gornju granicu od 8 s (`MAX_TABLE_MS`) ili posle pauze preko 8 s biva pojeden bez prikaza (0 ms) i nikad ne zasvetli** · **Težina:** `medium` *(utiče na acceptance kriterijum 3 / pravilo B — preporučena ispravka pre spajanja)* · **Dokaz ili reprodukcija:** U `tablet/src/rotation.ts:85-88`, pre petlje koja proverava da li je `table` već istekao (`tableEnds(s)` na liniji 103), `advance()` bezuslovno prebacuje `s.pending` u `s.lit` i prazni `s.pending = []` čim je `s.view === 'table'`. Ako je tabela otvorena u `t = 5000`, raniji upisi produžili su je do gornje granice `MAX_TABLE_MS` (`t = 13000`), i u `t = 13050` (50 ms posle granice, pre sledećeg 200 ms `tick()`-a — ili pri povratku uspavane kartice u `t = 13500`) stigne nov red `C`: (1) linija 87 ubacuje `C` u `lit` (`litUntil = 16050`) i briše `pending`; (2) linija 103 računa `end = Math.min(16050, 13000) = 13000`; (3) pošto je `13050 >= 13000`, linija 105 odmah prelazi na `tower` (`since = 13000`) sa praznim `pending`; (4) `C` je vidljiv na tabeli **0 ms**, čeka punih 5 s na kuli (čak i kad je `forced === false` i kula prekidiva!), a kad se tabela vrati u `t = 18000`, `litUntil = 16050` je već istekao pa `C` nikad ne zasvetli. Reprodukovano sa 2 pada u adversarial testovima (`advance(s, 13050, ['300\u0000C'])` i `advance(s, 13500, ['300\u0000C'])` daju `view === 'tower'`, `pending === []`, `litAt` nevidljiv). · **Predložena akcija:** Pomeriti prebacivanje `s.pending` u `s.lit` tako da se izvršava tek ako `s.view === 'table' && now < s.since + MAX_TABLE_MS` (odnosno posle provere da li je trenutna tabela već istekla na `MAX_TABLE_MS`), kako bi red stigao na/posle 8 s ostao u `pending` pri prelazu na kulu i zasvetleo punih 3 s čim tabela postane vidljiva. Dodati ova dva testa u `tablet/test/rotation.test.ts`.

Fokus: oporavak posle pada servera / panel operatera (`operator/src/main.ts`)

- **R2 — `fetchPlayers()` se poziva posle `clearTimeout(stop)`, pa `GET /api/op/players` nema timeout i pri zastoju veze trajno zaustavlja osvežavanje panela operatera** · **Težina:** `medium` *(utiče na otpornost i oporavak panela operatera pri padu servera — kriterijum 5 / fokus oporavak)* · **Dokaz ili reprodukcija:** U `operator/src/main.ts:67-84`, `const stop = setTimeout(() => abort.abort(), OP_TIMEOUT_MS)` se poništava pozivom `clearTimeout(stop)` na liniji 70 čim `pollState()` završi, a zatim linija 76 prosleđuje već „razoružan“ `abort.signal` u `await fetchPlayers(doFetch, key, abort.signal)`. Ako server padne ili mreža zadrži poluzatvorenu TCP vezu između `/api/op/state` i `/api/op/players`, `await fetchPlayers(...)` visi bez isteka vremena, linija 84 (`timer = setTimeout(() => void refresh(), OP_POLL_MS)`) se nikad ne izvršava, i panel ostaje zamrznut na starom `"Server OK"` dok operater ručno ne osveži stranicu. · **Predložena akcija:** Dati `fetchPlayers()` sopstveni `AbortController` + `setTimeout(..., OP_TIMEOUT_MS)` sa `clearTimeout` u `finally` bloku (ili pomeriti `clearTimeout(stop)` u `finally` koji pokriva oba zahteva).

Fokus: bezbednost (odluka E) — `Lock` i `401` (`operator/src/view.ts`, `operator/src/main.ts`)

- **R3 — `Lock` i `401` samo sakrivaju `main` (`hidden = true`), ali u DOM-u ostavljaju `open.href` sa tajnim `#k=<displayKey>`, staru listu igrača, poruke i otvorenu potvrdu reseta** · **Težina:** `medium` *(bezbednost / odluka E: dugme `Lock` služi za zaključavanje deljenog uređaja i treba da očisti i tajni link ekrana štanda i staro stanje iz DOM-a)* · **Dokaz ili reprodukcija:** U `operator/src/view.ts:219-225`, kad `state.data === null` (što postavljaju `Lock` na `main.ts:101-104` i `lostKey()` na `main.ts:53-60`), `render()` radi `main.hidden = true; if (!data) return;` bez uklanjanja `open.href`, `players`, `hours`, `saveMsg`, `resetMsg`, `playersMsg` niti zatvaranja `confirmRow`. Reprodukovano padom u adversarial testu: posle `panel.render({ status: 'ok', data: SAMPLE })` pa `panel.render({ status: 'nokey', data: null })`, `link.href` i dalje sadrži `'https://hakaton.autoservisx.rs/tablet/#k=secret-display-key'`. Takođe `playerList` ostaje u memoriji u `main.ts`, a ako je `confirmRow` bio otvoren pre `Lock`/`401`, ponovo se pojavljuje otvoren pri sledećem prijavljivanju. · **Predložena akcija:** U `view.ts:render()` kad `!data`, pozvati `open.removeAttribute('href')`, isprazniti `hours`, `players`, `saveMsg`, `resetMsg`, `playersMsg`, vratiti `confirmRow.hidden = true; reset.hidden = false;` i u `main.ts` (`lostKey()` i `useKey()`) isprazniti `playerList = []`.

Fokus: komande panela i `changeId` (`operator/src/main.ts`)

- **R4 — `resetPending` ne čisti `changeId` kad `server.epoch` poraste posle izgubljenog odgovora, pa sledeći `START NEW EVENT` tiho ne pokreće nov događaj** · **Težina:** `medium` *(utiče na kriterijum 5 / pouzdanost `START NEW EVENT` posle prekida veze; može i u brzu ispravku od ~3 linije u istom potezu sa R1–R3)* · **Dokaz ili reprodukcija:** U `operator/src/main.ts:167`, `POST /api/op/reset` koristi `resetPending.idFor(RESET_PATH, {})` (prazno telo `{}` koje je isto za svaki reset), a `resetPending.done()` se zove samo na liniji 179 kad sam `POST` dobije odgovor. Scenario: (1) pri `epoch === 1` operater potvrdi reset sa `changeId = U1`; (2) server upiše `event_reset` (`epoch = 2`, čuva ishod za `U1`), ali odgovor 200 pukne u mreži -> `retry`; (3) posle 5 s `GET /api/op/state` stigne sa `epoch === 2` i nultim tabelama, operater vidi da je događaj počeo i klikne `Cancel`; (4) kasnije na novoj sesiji/demo-u operater klikne `START NEW EVENT` -> `Confirm reset` -> šalje se stari `U1` -> server vraća keširani `200 { epoch: 2 }` -> panel ispisuje `New event started (event 2).`, ali **nov događaj (`epoch: 3`) nije pokrenut i stare tabele ostaju**. · **Predložena akcija:** U `refresh()` kad `next.data.server.epoch` poraste u odnosu na prethodno viđeni `epoch`, pozvati `resetPending.done()` (i ako je `confirmRow` bio otvoren posle `retry`, zatvoriti ga sa porukom da je događaj započet), ili vezati `resetPending.idFor(RESET_PATH, { epoch: state.data?.server.epoch ?? 0 })`.

Fokus: čistoća testova (`tablet/test/e2e.mjs`, `operator/test/operator.test.ts`)

- **R5 — Širok filter grešaka u `shoot()` tokom screenshot-a i tipfeler u statičkom regex-u panela** · **Težina:** `low` · **Dokaz ili reprodukcija:** (1) U `tablet/test/e2e.mjs:71-76` (commit `8e0002e`), `shoot()` radi `problems.splice(before)` za *sve* greške (uključujući `pageerror`, `dialog`, HTTP 4xx/5xx i bilo koji CSP) u sva tri browsera tokom `screenshot() + 150 ms` (ranije greške pre `shoot()` i I8/outage blokovi nisu pogođeni, tako da stvarne greške učitavanja i dalje padaju, ali filter je širi nego što treba). (2) U `operator/test/operator.test.ts:93`, `FORBIDDEN` sadrži ` eval\(` (razmak umesto `\b`), za razliku od `tablet/test/tablet.test.ts:242` (`\beval\(`), pa ne bi uhvatio `(eval(x))` ili `;eval(x)`. · **Predložena akcija:** U `shoot()` brisati samo WebKit `CSP style-src` greške nastale tokom `screenshot()` (samo kad `name === 'webkit'`); u `operator/test/operator.test.ts:93` promeniti ` eval\(` u `\beval\(`.

Fokus: vizuelni rubni slučajevi kule (`tablet/src/style.css`, `tablet/src/tower.ts`)

- **R6 — Linija rekorda i penjač pri vrhu ose (`height` blizu ili jednako `axisTop` ≥ 1600) preklapaju traku kartica `.s-tabs`** · **Težina:** `low` · **Dokaz ili reprodukcija:** U `tablet/src/tower.ts:39-43`, `towerTop` vraća tačan umnožak `200` (`Math.ceil(highest / 200) * 200`), pa za `record.height === 1600`, `1800` ili `2000`, `pct(height, axisTop) === 100%`. U `tablet/src/style.css:53, 68-73`, `.s-axis` ima samo `top: 4cqmin` prostora iznad `100%`, dok `.s-rec-label` sedi iznad linije rekorda (`bottom: calc(100% + 1.2cqmin)`) sa `.s-rec-num` visine `8cqmin × 0.9 = 7.2cqmin` (ukupno `8.4cqmin` iznad `100%`, odnosno `4.4cqmin` iznad vrha `.s-editor`), a penjač `.s-p` viri ~`8.6cqmin` iznad `bottom: 100%`. (Postojeći e2e test koristi `1290 / 1600 = 80.6%`, pa to ne pogađa.) · **Predložena akcija:** Ili u `Deferred` (retko u demou), ili spustiti `.s-rec-label` ispod linije kad je `pct > 85`, odnosno dodati 1 sekciju rezerve iznad `highest` kad je `highest` blizu `axisTop`.

Fokus: sitna usklađenost i odbrana po dubini (`operator/src/main.ts`, `tablet/src/view.ts`)

- **R7 — Forma se posle `PUT /api/op/settings` sinhronizuje tek preko naknadnog `refresh()`; `recordView().flagged` neiskorišćen; `joinUrl` bez ograničenja dužine za QR** · **Težina:** `low` · **Dokaz ili reprodukcija:** (1) `operator/src/main.ts:143-146` posle `200 OK` na `PUT /api/op/settings` ne čita `result.body.settings` (iako `claude-pass.md` C4 navodi „Forma se puni iz odgovora 200“), nego poziva `void refresh()`; ako je taj `refresh()` privremeno `offline`, eventualno odsečeni prekidači sa servera 06 (`REVIVE_READY`/`BANK_READY`) kasne u formi do sledećeg uspešnog čitanja. (2) `tablet/src/logic.ts:107-110` izvozi `recordView()` sa `flagged: r.verify !== 'replay'`, ali `view.ts:346-352` ga ne koristi (ugovor §7 eksplicitno traži označavanje redova tabele, što radi, a u `lenient` režimu radi i pilula u statusnoj traci). (3) `tablet/src/view.ts:375` prosleđuje `data.joinUrl` direktno u `qrSvg()` bez hvatanja `RangeError` za predug URL (> 2331 B) i bez `safeHttpUrl` provere (nije XSS jer `tablet/` nikad ne pravi `<a href>`, samo `<svg>` i `textContent`). · **Predložena akcija:** Po potrebi u `Deferred` (ili u `save()` odmah primeniti `result.body.settings` kad je prisutan).

---

### Bezbednost (odluka E)

| Oblast | Nalaz provere | Status |
|---|---|---|
| **I8 (`textContent` jedino, bez markup-a)** | Ručni pregled i prošireni statički sken svih `.ts` fajlova u `tablet/src/` (uključujući `vendor/qrcodegen.ts`) i `operator/src/`, kao i oba `index.html`: **nula** `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `createContextualFragment`, `DOMParser`, `srcdoc`, `eval(`, `new Function`, `javascript:`, `setAttribute('style'`, inline `<style>` i `style=`. Sva dinamička polja servera idu preko `textContent`/`.value`. Adversarial XSS testovi nad svim tekstualnim poljima (`event`, `hour`, `tower`, `table`, `recruiters`, `record`, `packs`, `hours`, `players`) prošli. | **Prošlo** (uz sitan tipfeler u regex-u testa: **R5**) |
| **`<meta>` CSP u oba `index.html`** | Oba `index.html` i oba izgrađena `dist/web/*/index.html` imaju strog `<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; font-src 'self' data:; style-src 'self'; script-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">` — bez `'unsafe-inline'` i bez `'unsafe-eval'`. Dinamičke pozicije u `tablet/src/view.ts` koriste CSSOM (`style.setProperty`), ne `setAttribute('style', ...)`. Commit `8e0002e` ne prikriva greške pre screenshot-a ni u I8 bloku, ali `shoot()` briše sve greške u tom prozoru (**R5**). | **Prošlo** (uz **R5**) |
| **`OPERATOR_KEY` i `Lock`** | Ključ se šalje isključivo u `Authorization: Bearer …`, čuva se u `localStorage` (`game.opKey`), `input.type = 'password'`, `autocomplete = 'off'`, `keyForm` ima `e.preventDefault()`, nikad nije u URL-u, `a[href]`, tekstu ni logovima. `Lock` briše `game.opKey` iz `localStorage` i `keyInput.value`, ali `render()` pri `data === null` ostavlja `tabletUrl` (`#k=<displayKey>`) u `open.href` (**R3**). | **Delimično — R3 (`medium`)** |
| **`#k=` na ekranu štanda** | `tablet/src/main.ts:35-42` poziva `takeKeyFromAddress()` sinhrono pre `createBooth()`, `tick()` i `loop()`, čuva ključ u `localStorage` (`game.displayKey`) i odmah briše fragment sa `history.replaceState(null, '', location.pathname + location.search)`. Radi i na `hashchange`, i kad `/api/tablet` vrati grešku. | **Prošlo** |
| **`safeHttpUrl` za link ekrana štanda** | `operator/src/logic.ts:68-75` prihvata isključivo `http:` i `https:` preko `new URL(url)`; odbija `javascript:`, `JAVASCRIPT:`, `data:`, `vbscript:`, `file:`, `//evil`, prazan string. Link ima `target="_blank"` i `rel="noopener noreferrer"`. `tabletUrl` se nikad ne prikazuje kao tekst (zapisana odluka lead-a na kartici). | **Prošlo** |
| **Komande i `Hide`** | UUID v4 iz `crypto.getRandomValues` (`operator/src/command.ts:27-34`). `X-Contract-Version` proveren na svakom odgovoru komandi i `GET /api/op/players`. Isti `changeId` pri ponavljanju, nov pri izmeni tela; dugmad zaključana tokom slanja; `START NEW EVENT` ima in-page potvrdu bez `window.confirm`, sa `Cancel` levo i `Confirm reset` odvojeno; `Hide`/`Unhide` radi po `playerId`. Dva rubna kvara pri otkazu mreže: **R2** i **R4**. | **Delimično — R2, R4 (`medium`)** |

---

### Usklađenost sa kriterijumima 1–8, ugovorom v3 (§7–§8), taskom 06 i uputstvom za budan ekran

- **Kriterijum 1 (ekran štanda):** Struktura se gradi jednom (`createBooth`), QR se ne pravi iznova kad je `joinUrl` isti; `bank.code === null` uvećava QR na `40cqmin` (provereno računom za `1024×768` i `1440×900` — staje bez prelivanja); `recruiters: []` širi tabelu sata preko cele širine (`solo`); kula ograničava na 12 najviših + `+N more`, 10 IDE sekcija po 200 linija + jedna `Air` sekcija iznad 2000; svi SVG/logo resursi uvezeni statički (`tablet/src/assets.ts`); Nayuki QR (MIT) verifikovan SHA-256 testom protiv upstream-a (`tablet/test/qr.test.ts`), ECL M, mirna zona 4 modula, `crispEdges`, `#000` na `#fff`; red `Kodee by JetBrains s.r.o. · CC BY 4.0` i JetBrains logo prisutni.
- **Kriterijum 2 (mere po skici, odluka A):** Mere odgovaraju `design/ekrani-stand.html` (nisu uvećavane); fizičko čitanje sa 3 m i skeniranje QR-a ispravno nisu tvrdnjom označeni kao potvrđeni.
- **Kriterijum 3 (pravilo B):** Multiskup `(nick, height)`, mirna sala (< 3 s), neprekidiva kula 5 s posle prinudne tabele i puno 3 s isticanje za red na čekanju rade tačno — **osim nalaza R1** na granici `MAX_TABLE_MS` (8 s).
- **Kriterijum 4 (samostalan oporavak i budan ekran):** Ekran štanda čuva poslednju sliku pri 502 HTML, prekidu mreže, timeout-u (`3 s`), captive portal 200 bez zaglavlja, presečenom/neispravnom JSON-u i 401; odbrojavanja se zaustavljaju na `0:00` / `0 s`; automatsko jednokratno osvežavanje na veći `X-Contract-Version` (sa `sessionStorage` zaštitom); Wake Lock + fullscreen na prvi klik + skrivanje napomene posle 30 s.
- **Doslovna izvodljivost uputstva za budan ekran i spiska na panelu (`CHECKLIST` i `AWAKE_NOTE`, `operator/src/view.ts:38-48`):** Provereno doslovno po oznakama u DOM-u:
  1. `Operator key` + `Connect` — tačan natpis.
  2. `START NEW EVENT` → `Confirm reset` — tačni natpisi.
  3. `Content pack` + `SAVE SETTINGS` — tačni natpisi.
  4. `Open booth screen` → na ekranu štanda stoji `Click once for full screen` i klik zove `requestFullscreen()` + `keepAwake()`.
  5. `caffeinate -d` (validna macOS zastavica: sprečava gašenje ekrana dok je Terminal otvoren) i `Control-Command-F` (standardna macOS prečica za pun ekran u Safari-ju/Chrome-u). Nijedno uputstvo ne zahteva pogađanje koraka.
- **Kriterijum 5 i 6 (panel operatera i kompatibilnost sa taskom 06):** Provereno protiv `origin/task/06-server-i-sala:server/src/routes/{tablet,opState,op}.ts` — sva polja zahteva i odgovora (`PUT /api/op/settings` sa 6 polja i `additionalProperties: false`, `POST /api/op/reset`, `POST /api/op/hide`, `GET /api/op/players`, `GET /api/op/state`, `GET /api/tablet`) tačno se poklapaju. Štoperica nije merena po odluci D. Za pouzdanost panela važe nalazi **R2**, **R3**, **R4**.
- **Kriterijum 7 i 8:** Na ekranu štanda posle pokretanja ništa ne traži dodir. Za merodavan dokaz kriterijuma 8 (3 engine-a) i spajanje ostaje važeći rollout gate (Checkpoint 2 nad stvarnim serverom taska 06 + provera na pravom MacBook Safari-ju).

---

### Adversarial testovi (Gemini)

Pokrenuto je 21 nezavisan Vitest test (`tablet/test/review-adversarial.test.ts`: 12 testova, **10 prošlo / 2 pala**; `operator/test/review-adversarial.test.ts`: 9 testova, **8 prošlo / 1 pao**):

- **Palo (reprodukcije nalaza):**
  1. `tablet` — `row arriving when table hits MAX_TABLE_MS (8 s) must NOT vanish with 0 ms visibility and never be lit` (**R1**).
  2. `tablet` — `row arriving when waking from a pause past MAX_TABLE_MS must NOT be lost` (**R1**).
  3. `operator` — `locking / 401 (data: null) does NOT clear tabletUrl (#k=displayKey) from open.href in the DOM` (**R3**).
- **Prošlo (potvrđeno pod opterećenjem/otkazom):**
  - `tablet`: puno 3 s isticanje za red čekan tokom neprekidive kule; granice `4999/5000 ms` i `2999/3000 ms`; multiskup sa 3 ista `(nick, height)`, reset na praznu tabelu i promocija #11 posle `Hide`; `progress` ograničen na `[0, 1]` i pri skoku sata unazad; mešovita sekvenca otkaza (`502 HTML` → `TypeError` → `AbortError` → captive `200` bez zaglavlja → presečen JSON → 5 neispravnih ugnježdenih oblika → `401` → oporavak `200`); odbrojavanja posle 10 min offline (`0:00` i `0 s`); XSS u svim poljima `TabletResponse`; `#k=` sa dodatnim parametrima i belinama; strog statički sken uključujući `vendor/qrcodegen.ts` i CSP.
  - `operator`: svi `retry` otkazi čuvaju isti `changeId` (`502 HTML`, captive `200`/`401` bez zaglavlja, `500`/`429` sa zaglavljem, `TypeError`, `AbortError`); izmena polja pravi nov `changeId`; odbacivanje neispravnih `GET /api/op/state` i `GET /api/op/players` oblika; `safeHttpUrl` protiv 8 zlonamernih šema; XSS u svim poljima panela; strog statički sken i CSP.
- **Obavezno pitanje za adversarni prolaz (`workflow.md` §4.5 — koju dimenziju postojeći testovi drže stalnom):**
  1. `tablet/test/rotation.test.ts` uvek šalje nove redove *pre* `MAX_TABLE_MS` (`8000 ms`) ili u koracima od 100 ms bez dolaska novog reda u istom pozivu kad tabela ističe — promena te dimenzije odmah je otkrila **R1**.
  2. `operator/test/operator.test.ts` i `operator/test/e2e.mjs` proveravaju `401` samo vidljivošću (`isVisible()`), ne i sadržajem skrivenog `a.href`, i nikad ne testiraju zastoj između `/api/op/state` i `/api/op/players` niti drugi `START NEW EVENT` posle `Cancel` i rasta `epoch`-a — promena tih dimenzija otkrila je **R2**, **R3** i **R4**.

---

### Pitanja za Luku

*(Task vodi Jana; nema otvorenih pitanja — nalazi R1–R4 su jasne male ispravke od po 3–8 linija za `apply 07`, dok R5–R7 mogu u isti potez ili u `Deferred`.)*

REVIEW_READY 07 krug 1

---

## Confirm 07 — krug 2

- **Task:** `07-ipad-i-operater` · **Opseg:** `završni` · **Krug:** `2` (`confirm 07` nad `8e0002e..60648b4`: popravke kruga 1 `442debe` + rotacija 7 s / 3 s `60648b4`) · **Reviewer:** Gemini (zamena za GPT)
- **Datum i vreme:** `2026-12-06 09:59 +01:00` · **Preostalo vreme do roka (`2026-12-06 11:15`, `decisions.md`):** **1 h 16 min**
- **Verzija zahteva (stanje):** `60babc0` · **Commit koda:** `60648b4` (grana `task/07-ipad-i-operater`, diff protiv `97ea51e`: 26 fajlova, isključivo u `tablet/` i `operator/` — vlasništvo foldera očuvano).
- **Nezavisno pokrenute provere nad `60648b4`:**
  - `npm test -w tablet -w operator` — **prošlo (69/69)**: `tablet` 52/52 (`rotation.test.ts` 15, `tower.test.ts` 5, `qr.test.ts` 3, `tablet.test.ts` 29), `operator` 17/17 (`operator.test.ts` 17).
  - `npm run check` (`tsc --noEmit`) — **prošlo bez greške**.
  - `npm run build` (`vite build && node server/build.mjs`) — **prošlo**.
  - **Dodatni confirm Vitest skup (5 testova za R1, 7 s/3 s rotaciju, R3 i R7(3), privremeni fajl uklonjen posle pokretanja):** **5/5 prošlo**.
  - **Nije pokrenuto na ovoj mašini:** `node tablet/test/e2e.mjs` i `node operator/test/e2e.mjs` (Playwright browseri nisu instalirani lokalno; izmene e2e testova pregledane u kodu).

### Status nalaza iz kruga 1

| Nalaz | Težina | Status | Provera nad `60648b4` i `task.md` |
|---|---|---|---|
| **R1** (nov red na/posle granice tabele pojeden sa 0 ms prikaza) | medium | **zatvoren** | `tablet/src/rotation.ts:88-92` proverava `now < s.since + MAX_TABLE_MS` pre prebacivanja `pending` u `lit` i označava `forced: true` kad je tabela osvetlila red. Sva 3 nova testa u `tablet/test/rotation.test.ts` + naš confirm test (granica 6 s + 7 s kula + punih 3 s isticanja, i buđenje kartice posle granice) prolaze. |
| **R2** (`fetchPlayers` bez timeout-a zamrzava panel) | medium | **zatvoren** | `operator/src/main.ts:91-101` drži jedan `AbortController` + `setTimeout(..., OP_TIMEOUT_MS)` sa `clearTimeout(stop)` u `finally` koji pokriva i `pollState()` i `fetchPlayers()`; `unauthorized` iz oba poziva vodi u `lostKey()`; `timer = setTimeout(...)` se uvek ponovo zakazuje. Dodat i e2e test (`stallPlayers = true`) u `operator/test/e2e.mjs:165-170`. |
| **R3** (`Lock` i `401` ostavljaju `open.href` sa `#k=` i staro stanje) | medium | **zatvoren** | `operator/src/view.ts:221-230` pri `!data` radi `open.removeAttribute('href')`, prazni `hours`, `players`, `saveMsg`, `resetMsg`, `playersMsg` i zatvara `confirmRow` (`reset.hidden = false`); `operator/src/main.ts:78,116` prazni `playerList = []`. Potvrđeno našom confirm proverom (`5/5`) i novom proverom u `operator/test/e2e.mjs:180-181`. |
| **R4** (`resetPending` ne čisti `changeId` posle rasta `epoch`-a) | medium | **zatvoren** | `operator/src/main.ts:41-63, 210, 215`: `noteEpoch(next)` na rast `server.epoch` uvek poziva `resetPending.done()` (i ako je operater već kliknuo `Cancel`), a uz `resetUnsure` zatvara `confirmRow` i ispisuje `New event started (event N).`. Pokriveno i e2e testom (`loseNextReset = true`) u `operator/test/e2e.mjs:153-164`. |
| **R5** (širok `shoot()` filter i ` eval\(` u regex-u) | low | **zatvoren** | Deo 1 primenjen: `tablet/test/e2e.mjs:75-77` filtrira samo poruke koje sadrže `stylesheet|style-src`, dok sve ostale greške ostaju. Deo 2 (napomena): `operator/test/operator.test.ts:93` i dalje ima vodeći razmak (`\| eval\(`), ne `eval\(` bez `\b`, ali `operator/src/` je čist po našem strogom `\beval\s*\(` skenu pa ne blokira (ostaje `low`). |
| **R6** (preklop rekorda/penjača na tačnim umnošcima 200 ≥ 1600) | low | **zatvoren (Deferred)** | Upisano u `task.md` `## Deferred` (linije 507–511) sa jasnim razlogom i revisit trigger-om. |
| **R7** (forma iz 200 tela, `recordView`, predug `joinUrl`) | low | **zatvoren** | (1) `operator/src/main.ts:172-177` odmah popunjava `state.data.settings` i formu iz `200` odgovora `PUT /api/op/settings`. (2) `recordView` zadržan zbog testova iz taska 04. (3) `tablet/src/view.ts:375-380` hvata grešku iz `qrSvg()` i ostavlja prazan okvir bez rušenja ekrana (potvrđeno confirm testom). |

### Provera dodatne izmene (`60648b4`: rotacija 7 s kula / 3 s tabela) i ivica regresije

- **`tablet/src/rotation.ts`:** `TOWER_MS = 7000`, `TABLE_MS = 3000`, `HIGHLIGHT_MS = 3000`, `MAX_TABLE_MS = 6000`.
  - Bez novih redova: kula tačno 7 s, tabela tačno 3 s; `progress(s, now)` deli sa `TOWER_MS` odnosno `tableEnds(s) - s.since` (potvrđeno na 0.5 za oba pogleda).
  - Mirna sala: nov red na kuli odmah prebacuje na tabelu i svetli 3 s (ispod 3 s po kriterijumu 3).
  - Gužva (Lukin i Janin izbor od 09:23): kula posle prinudne/osvetljene tabele traje punih 7 s (`interruptible: false`), pa nijedan red ne čeka duže od 7 s (+ 1 s čitanja = 8 s); `MAX_TABLE_MS = 6000` omogućava tabeli da drži red koji stigne pred kraj punih 3 s, a red na/posle 6 s prelazi u `pending` bez gubitka.
  - Buđenje uspavane kartice posle dugog zastoja ne gubi nov red i ne upada u petlju.
- **`tablet/src/view.ts:171`:** natpis pored kartica je `${TOWER_MS / 1000} s · ${TABLE_MS / 1000} s` (`"7 s · 3 s"`), izveden iz istih konstanti.
- **`operator/src/main.ts`:** spajanje `pollState` i `fetchPlayers` pod jedan `try/finally` timeout čuva `generation` zaštitu od trke; `save()` bezbedno spaja `accepted` u postojeći `state.data.settings` pre `refresh()`.
- **Bezbednost:** nijedna izmena u `8e0002e..60648b4` nije uvela `innerHTML`/markup, izmenila CSP, niti ugrozila `#k=`, `OPERATOR_KEY` ili `safeHttpUrl`.

### Novi nalazi

Nema novih nalaza (`nastalo prepravkom: ne`). Rollout gate pre spajanja u `main` (spoj sa taskom 06 / 05 i provera na MacBook Safari-ju) ostaje obavezan po kartici.

### Pitanja za Luku

Nema.

CONFIRM_READY 07 krug 2
