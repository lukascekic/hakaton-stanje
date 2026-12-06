# Gemini pass — 05-igra

*Vreme do roka (Pravilo dana 5): 2026-12-06 04:55 · radni rok 2026-12-06 12:00 · ostalo 7 h 05 min (C2 iz `00-init` cilja 06:30, a izrada čeka zatvaranje taska 04).*

## Sealed pass — 05

Odluke koje vidim:
1. **Usklađivanje intake-a sa zatvorenim `docs/dizajn.md` (`e9f4f8b`) i `decisions.md`:** tri stavke u acceptance kriterijumima taska 05 odstupaju od kasnijih odluka taska 02 — (a) AC 5 traži brojeve po činovima i dugmad „ponovo, oživi, upiši“ zajedno na kraju runde, dok je u `docs/dizajn.md` §4 Luka izbacio brojeve po činovima, a `GET REVIVED` (`tel-pad`, pre slanja runde) i `Enter booth code` (`tel-kraj`, posle slanja) nikad nisu na istom ekranu, niti upis daje život; (b) AC 2 i C2 govore o pomoći „pri prvom susretu sa parom“, dok `docs/dizajn.md` §1 daje sijalicu na 1. redu runde i kroz moć IDE (posle 2 tačne kapije na 3 reda, pa 1 red posle greške); (c) AC 9 traži „najmanje prvih pet“ stavki osećaja iz DR-9, dok `docs/dizajn.md` §8 stavku 5 (zamrzavanje i trzaj kamere) označava kao „ako ima vremena“.
2. **Vlasništvo nad `CONTINUE` (potez vrste 3) u `sim/`:** u kosturu taska 04 (`sim/src/index.ts`) stoji komentar da je `CONTINUE` za task 06, ali po `TASKS.md` folder `sim/` pripada isključivo tasku 05, dok `docs/dizajn.md` §1 propisuje fiziku nastavka (`continue.safeWidthPx: 200`, `continue.graceMs: 2000`, reset roja). Potrebna je jasna podela da task 06 ne dira `sim/` i ne menja `SIM_VERSION` naknadno.
3. **Ugovor `sim/` prema serveru (task 06) i testu poklapanja (task 04):** prelazak `configFor(difficulty)` na ravnu mapu od 63 ključa iz `design/tuning.json`, promena jedinice `height` (sa `bestY >> 8` px na linije od 12 px), podizanje `SIM_VERSION` (1 → 2) i usklađivanje `maxHeight(steps, config)` da pokrije lansiranje kroz kapiju (`1260 px/s`) i Air stepenice (`900 px/s`) kako režim `VERIFY_MODE=lenient` ne bi odbijao ispravne runde sa `422 impossible`.
4. **Granica `client/src/ui/` i `client/src/game/` prema `client/src/hall/` i `client/src/net/` (task 06):** jasan ugovor poziva za `tel-pad`, `tel-kraj`, prikaz stanja slanja i gašenje dugmadi kad su oživljavanje ili upis isključeni, bez sudara nad `client/src/main.ts`.
5. **Ivični slučajevi pravila u determinističkoj simulaciji (pre koda):** (a) postavljanje sledećeg reda kapija 840 px iznad mesta prvog sletanja naspram unapred generisanih običnih platformi (`lookAhead`) i pravila da između prilazne i izlaznih platformi nema običnih; (b) interakcija uključivanja Air-a (`noGateAfterPx: 600`) sa već najavljenim ili generisanim redom kapija; (c) povratak tokom zaštite prvih 15 s ako igrač padne posle prolaza kroz kapiju ili za vreme Air-a; (d) bezbedno čitanje `tuning.json` bez izmene koda (AC 7) ako neko promeni broj koji nije umnožak jedinične mreže (`50 ms`, `15 px/s`, `225 px/s²`).
6. **Petlja crtanja i 60 fps u WebKit-u:** razdvajanje fiksnog koraka `sim/` (60 Hz) od promenljive frekvencije ekrana (60/90/120 Hz, `dt` skokovi pri zaključavanju telefona) i podela slojeva (Canvas za svet, lagani DOM za HUD/ekrane), uz brz prekidač `display.platformCode` ako kod na platformama smeta čitanju čipova.

Najvažnija pretpostavka:
Da igrači na telefonu pri rastućem tempu (posebno u drugoj polovini runde, ~1–1,5 s pred redom, sa tri kapije i kodom na platformama) mogu na vreme da pročitaju problem i čipove u traci varijante C i relativnim prevlačenjem palca pogode željenu ploču, kao i da polazni brojevi iz `design/tuning.json` (zasnovani samo na simulaciji pretpostavljenih profila, bez živog igranja) daju rundu od 40 do 90 s.

Najverovatniji način na koji ovo pukne:
U stvarnom igranju na telefonu kapije u varijanti C se pri većoj brzini ne čitaju na vreme ili vizuelni šum koda na platformama guši čipove, pa igrači biraju nasumično (udeo tačnih bez pomoći ispod 50% na C2) i runda ispada van 40–90 s; sekundarni tihi kvar je ugovorni razlaz u `sim/` (jedinica `height`, `maxHeight`, `CONTINUE`, `SIM_VERSION` ili determinizam WebKit vs Node) koji puca tek pri spajanju sa taskom 06.

Jedan test ili provera koji bi to razlikovao:
Rana proba faze 1 (kapije + roj, bez moći i poliranja) na pravom telefonu kroz C2 — automatski zapis svakog reda kapija odvojeno za `sa sijalicom` i `bez sijalice`, merenje 15 rundi i A/B poređenje `platformCode: 1` naspram `0`; za ugovor, proširen test poklapanja iz taska 04 (Playwright WebKit vs Node) nad jednom rundom koja prolazi kroz sve grane (`MOVE`, tačna/pogrešna kapija, zaštita 15 s, `POWER`/Air sa lažnom stepenicom, `CONTINUE` sa `canContinue: true` i `false`, i provera `height <= maxHeight(steps, config)`).

Sigurnost (za prethodna dva reda): med

Deep — okidač i razlog, ili "ne":
Da — Deep. Važe dva okidača iz mape:
- **Slab oracle · kasni signal · jaka zavisnost od korisnika:** osećaj igre, prirodnost relativnog prevlačenja palcem, čitljivost varijante C u brzini (koju task 02 nije merio) i uticaj koda na platformama ne mogu se dokazati automatskim testom nego živim igranjem. Aktivira: petopoljne checkpoint-e (posebno C2 posle faze 1), ranu igrivu probu sa Lukom/timom i checkpoint „prva stvarna upotreba“.
- **Javni API ili ugovor u upotrebi · veliki domet:** `sim/` je deljeni ugovor (`docs/ugovor.md` §10) za taskove 04, 06 i 08, a `client/src/ui/` deli ekran pada i kraja runde sa `client/src/hall/` i `client/src/net/` (task 06). Aktivira: fokus pregleda na ugovore i invarijante (`sim/` determinizam, `SIM_VERSION`, `configFor`, `maxHeight`, `CONTINUE`, granica UI↔hall) i rollout proveru pri spajanju.
*(Događaji koji takođe važe: softver u 3 faze → plan i `challenge`; jak izvršni oracle za determinizam i invarijante `sim/` → autor koda ≠ autor adversarial testova za `sim/`.)*

Pitanja za Luku:
1. [Gemini] Da li za ekran kraja runde, razdvajanje dugmadi posle pada (`tel-pad` vs `tel-kraj`), pravilo za sijalicu i 5. stavku osećaja važi zatvoreni `docs/dizajn.md` (`e9f4f8b`) umesto starijih tačaka u intake-u (AC 2, AC 5, AC 9)? **Preporuka:** da — važi `docs/dizajn.md`, a C2 meri udeo tačnih na svim redovima bez sijalice (`bulb === false`).
2. [Gemini] Da li `CONTINUE` (potez vrste 3, platforma 200 px, 2 s zaštite i `canContinue` u `replay`) ulazi u task 05 u `sim/`, ili ostaje tasku 06? **Preporuka:** ulazi u task 05 odmah po `docs/dizajn.md` §1, da task 06 uopšte ne dira `sim/` i ne diže `SIM_VERSION` naknadno.
3. [Gemini] Pošto izrada taska 05 čeka zatvaranje taska 04, a C2 cilja 06:30, da li fazu 1 (kapije + roj + C2) probamo na telefonu odmah sa minimalnim vizuelnim slojem i nacrtom Kotlin paketa, pre izrade moći i osećaja? **Preporuka:** da — najtanji igrivi presek za C2 prvo, pa tek onda faze 2 i 3.
4. [Gemini] Ako vreme postane tesno posle C2, da li potvrđuješ redosled sečenja: prvo stavke osećaja 5–7 i eventualne oznake IDE sekcija na telefonu, zatim kod na platformama (`platformCode: 0`), a poslednje kapije, IDE sijalica i Air? **Preporuka:** da — jezgro koje se pokazuje u demou seče se poslednje (Pravilo dana 8).

SEALED_READY 05

---

## Challenge — 05

*Vreme do roka (Pravilo dana 5): 2026-12-06 06:25 · radni rok 2026-12-06 11:15 · ostalo 4 h 50 min.*
*Provereno nad: stanje `cdc5d6d` (`05-igra/task.md`, `06-server-i-sala/task.md`, `decisions.md`) · kod `origin/main` (`e9f4f8b`), `origin/task/04-najtanji-put` (`fec7dd0`), `origin/task/06-server-i-sala` (`f640107`).*
*Opseg: Lens 1 — usklađenost plana (falsifier nije aktiviran).*

### Nalaz 1 — Server u taskovima 04 i 06 odbacuje potez `POWER` (`400 invalid`), pa K-S sa Air-om ne može da prođe bez izmene van `Dira:` taska 05
- **Težina:** blocker
- **Dokaz:**
  - `origin/task/04-najtanji-put:server/src/routes/run.ts` (`fec7dd0`): proverava `input[1] !== INPUT_MOVE || input[2] < 0 || input[2] > MOVE_MAX` i za svaki `POWER` (vrsta 2) ili `CONTINUE` (vrsta 3) vraća `400 invalid`.
  - `origin/task/06-server-i-sala:server/src/routes/run.ts` (`f640107`): prihvata samo `INPUT_MOVE` (0..1023) i `INPUT_CONTINUE` (0), a za `INPUT_POWER` vraća `400 invalid` (`"This sim version knows only MOVE (0 .. 1023) and CONTINUE (0) inputs."`).
  - `origin/task/06-server-i-sala:server/src/routes/revive.ts`: proverava `input[1] !== INPUT_MOVE` i odbija regrutovu rundu sa `400 invalid` ako regrut u prvih 15 s (na Easy Air se puni posle 2 tačne kapije) pritisne AIR.
  - Plan taska 05 (05-1 tačka 6 i checkpoint K-S) traži da `tools/match.mjs` prođe protiv lokalnog servera na rundama sa Air-om i `CONTINUE`, a task 05 ne dira `server/`.
- **Predlog radnje:** Odmah proslediti zahtev tasku 06 (preko Luke / kartice taska 06) da `server/src/routes/run.ts` i `server/src/routes/revive.ts` prihvate `INPUT_POWER` (ceo broj; za `SIM_VERSION = 2` vrednost `1` ili bilo koji nenegativan ceo broj po `docs/dizajn.md` §1 gde simulacija preskače nepoznate brojeve moći). U planu K-S razdvojiti: dok server taska 06 nije spojen, runde sa Air-om i `CONTINUE` u `tools/match.mjs` proveravaju se lokalno (`browser vs Node` direktno) ili tek kad server primi `INPUT_POWER` — inače K-S sigurno pada sa `400`.

### Nalaz 2 — Planirani JSON import `design/tuning.json` u `sim/` direktno ruši postojeće `eslint` pravilo `ImportDeclaration`
- **Težina:** blocker
- **Dokaz:**
  - `05-igra/task.md`, Plan → „Odluke lead-a“ (red 198): *„`sim/` ga uvozi kao JSON (`import … with { type: 'json' }`), a `configFor(difficulty)` ga izravnava u 63 ključa“*, a nalog 05-1 tačka 6 zahteva *„lint `sim/` je čist“*.
  - `origin/task/04-najtanji-put:eslint.config.js` (`fec7dd0`, red 21): `{ selector: 'ImportDeclaration', message: 'sim/ imports nothing.' }` za sve fajlove u `sim/src/**/*.ts`.
  - Pored toga, `tools/match.mjs` pakuje `sim/src/index.ts` kroz `esbuild` sa `target: 'es2020'`, dok server koristi `server/build.mjs` (`esbuild`, `target: 'node22'`) i klijent `vite`. Sintaksa `with { type: 'json' }` mora da prođe sva četiri alata (`eslint`, `tsc`, `vite`, `esbuild` u oba fajla i `vitest`).
- **Predlog radnje:** U planu 05-1 izabrati i navesti jedan konkretan mehanizam bez kršenja `npm run lint`: npr. u `eslint.config.js` (dodati ga u `Dira:` ako se menja) dozvoliti isključivo uvoz iz `../../design/tuning.json` (statički podatak, bez runtime API-ja) i koristiti standardni JSON import (`import tuning from '../../design/tuning.json'`, podržan uz `resolveJsonModule: true` u `tsconfig.json`, u `vite`, `esbuild` i `vitest`), uz test u `sim/test/` da `configFor(1|2|3)` daje identičan izlaz kao `node design/check-tuning.mjs --config 1|2|3`.

### Nalaz 3 — Off-by-one rizik kod `[fellAtStep, 3, 0]` (`CONTINUE`): živi `step()` na telefonu i `replay()` na serveru se razilaze bez jasnog protokola
- **Težina:** blocker
- **Dokaz:**
  - U `origin/task/04-najtanji-put:sim/src/index.ts` (redovi 192–195), kada Kodee padne tokom koraka `k`, izvršava se `s.alive = false; s.fellAtStep = k; s.step += 1;` — posle tog poziva `run` je već na koraku `k + 1` (`steps === k + 1`).
  - `origin/task/06-server-i-sala:client/src/hall/flow.ts` šalje `atStep: fall.fellAtStep` na `POST /api/revive`, a `server/src/hall/revive.ts` u `revivePermitValid` proverava `r.atStep === run.continueStep` (`continues[0][0]`).
  - Plan 05-1 (red 231) i 05-3 (red 257) kažu: `CONTINUE` važi samo kao `[fellAtStep, 3, 0]`, a na `continue` igra „dodaje `[fellAtStep, 3, 0]` i nastavlja“.
  - **Problem:** na živom telefonu korak `fellAtStep` (`k`) je već izvršen bez `CONTINUE`, i `run` je na koraku `k + 1`. Ako telefon nastavi pozivom `step(run, [[k, 3, 0]])`, izvršava se korak `k + 1` (drugačije od `replay`-a koji `[k, 3, 0]` dobija u koraku `k`), što garantuje `mismatch: true` na svakoj oživljenoj rundi. Takođe, ako `inputs` već ima `[k, 1, move]` na istom koraku `k`, redosled mora ostati važeći za `inputsInOrder` i broj poteza ne sme preći `MAX_INPUTS` (ako je 6000. potez bio na koraku pada, za `CONTINUE` nema mesta).
- **Predlog radnje:** Zakucati tačan protokol u nalozima 05-1 i 05-3 (bez promene taska 06):
  1. U `sim/src/index.ts`, tokom koraka `k` fizika se izvršava prva; ako Kodee padne (`s.fellAtStep = k`), odmah u istom koraku `k` (pre `s.step += 1`) proverava se da li `inputsForThisStep` sadrži `[k, 3, 0]` (i `canContinue === true` i `!s.continued`) — ako da, Kodee se odmah oživljava (platforma 200 px, `alive = true`, reset roja, 2 s zaštite) i `s.continued = true`.
  2. Na živom telefonu (05-3), kad `onFall` vrati `{ kind: 'continue', permit }`, igra NE zove `step` nad starim `run`-om za korak `k`, već dopisuje `[fellAtStep, 3, 0]` u `inputs` i obnavlja `run` pozivom `restore(round, shape, config, inputs, fellAtStep + 1)` (potpuno isti put kao posle osvežavanja iz `frozenRun()`!), pa nastavlja od koraka `fellAtStep + 1`.
  3. U `Recorder` rezervisati 1 mesto ispod `MAX_INPUTS` ako `reviveEnabled` (ili ne dozvoliti `onFall` ako je `inputs.length >= MAX_INPUTS`), i dodati spec test u 05-1 koji poredi „živi pad → dopisivanje `[fellAtStep, 3, 0]` → `restore` → nastavak“ protiv `replay(..., true)` i `replay(..., false)`.

### Nalaz 4 — `sim/test/bounds.test.ts` i `tools/match.mjs` iz taska 04 padaju čim u `sim/` uđe roj, `POWER` i `CONTINUE`
- **Težina:** high
- **Dokaz:**
  - `origin/task/04-najtanji-put:sim/test/bounds.test.ts` (redovi 22–31) tvrdi da runda od `MAX_STEPS` (`36000`) na `configFor(2)` završava `alive: true` sa `6000` poteza (`expect(full.steps).toBe(MAX_STEPS)` i `expect(r).toMatchObject({ alive: true })`). Sa rojem iz `docs/dizajn.md` §1 (`speedMax: 360 px/s`), roj hvata i savršenog igrača oko 150. sekunde (~9000 koraka), pa taj test garantovano pada.
  - `origin/task/04-najtanji-put:tools/match.mjs` (red 78) pokreće prvu rundu sa `maxSteps = 36000`, šalje runde na `POST /api/run` bez `permit`-a i zove `replay(..., false)` (red 89), a u kontroli izmenjenog poteza (red 104) radi `(x[2] + 512) % 1024` bez provere da je `x[1] === INPUT_MOVE` (ako pogodi `POWER`, šalje nevažeću vrednost `513`). Pritom `tools/match.mjs` nije ni naveden u `Dira:` taska 05.
- **Predlog radnje:** Dodati `tools/match.mjs` u `Dira:` i u nalogu 05-1 precizirati: (a) kako se `bounds.test.ts` ažurira da i dalje testira granicu 36000 koraka / 6000 poteza (npr. test config sa veoma visokim `swarmStartMs` za stres-test granica + normalan `configFor(2)` test da roj zaista završava rundu); (b) da `tools/match.mjs` u kontroli menja isključivo `INPUT_MOVE` potez, i da eksplicitno proveri `CONTINUE` (`canContinue: true` i `false`, poređenjem `browser vs Node`, a protiv servera kad task 06 obezbedi `permit`).

### Nalaz 5 — Stvarni interfejs `client/src/hall/index.ts` i `client/src/net/index.ts` (task 06) razlikuje se od naloga 05-3 i nedostaju tri obavezna poziva (`pack` u `frozenRun`, `recruitMission` na 900. koraku, `reportPosition`)
- **Težina:** high
- **Dokaz:**
  - U `origin/task/06-server-i-sala:client/src/hall/index.ts` i `flow.ts` (`f640107`), `Fall` i `frozenRun()` **ne sadrže `pack`** (za razliku od nacrta u `06-server-i-sala/task.md`, red 204): vraćaju samo `{ runId, round, config, inputs, fellAtStep, height, reviveId }`. Da bi 05-3 obnovio zamrznutu rundu kroz `restore`, mora imati `Pack` za `frozen.round.packHash`, ali `client/src/net/index.ts` (vlasnik `game.pack.{packHash}` po ugovoru §11) ne izvozi funkciju za čitanje paketa po `packHash`.
  - Kad `frozenRun()` na učitavanju stranice vrati zamrznutu rundu, igrač još čeka oživljavanje — 05-3 mora prvo ponovo pozvati `onFall(frozen, host)` (koji nastavlja QR čekanje po `reviveId`), a tek na `{ kind: 'continue', permit }` pozvati `restore` i nastaviti igru; plan (red 259) to meša („vraća rundu kroz `restore`, a zatim `recruitMission()`“).
  - Za `recruitMission()` plan ne navodi ni prikaz reda „Play 15 s to revive {forNick}“ na `tel-ulaz` (`docs/dizajn.md` §4), ni poziv `mission.report(round, inputs, 900)` iz petlje igre kad regrut preživi 900 koraka.
  - Plan nigde ne navodi poziv `reportPosition(view.height)` (već izvezen iz `client/src/net/index.ts` u tasku 04 i implementiran u tasku 06), bez čega je kula na ekranu štanda (task 07) prazna.
  - Nalog 05-3 ne navodi da isti `runId` generisan pre `onFall` mora biti prosleđen u `submitRun({ ..., runId, permit })` (inače `submitRun` generiše nov UUID i server odbija dozvolu), niti da `offerBank` vraća `Promise<BoothResult | null>` posle kog treba osvežiti `tel-kraj`.
  - Za `tel-ulaz` dizajn §4 traži i dugme „change“ za nadimak (`POST /api/player`) i rekord sata (`GET /api/table`), ali `client/src/net/index.ts` ih ne izvozi i plan 05-3 ne kaže da li se rade ili seku.
- **Predlog radnje:** Uskladiti nalog 05-3 tačno sa `origin/task/06-server-i-sala:client/src/hall/index.ts`: (1) dogovoriti sa taskom 06 da `client/src/net/index.ts` izveze čitanje keširanog paketa (`loadPack(packHash)`) ili da `frozenRun()` vrati i `pack`; (2) precizirati tok za `frozenRun()` (`onFall` → `restore` na `continue`), `recruitMission()` (poruka na `tel-ulaz` + `mission.report` na 900. koraku), isti `runId` kroz `onFall` i `submitRun`, `offerBank` rezultat i poziv `reportPosition(view.height)` tokom runde; (3) eksplicitno odlučiti da li se promena nadimka i rekord sata na `tel-ulaz` rade u 05-3 ili se seku.

### Nalaz 6 — Alat `sim/tools/report.ts` za C2 i AC 3 zavisi od `/api/op/export` (task 06) i nedostaju mu ključni detalji za rekonstrukciju rundi i podelu tim/stranci
- **Težina:** high
- **Dokaz:**
  - Plan (red 200 i checkpoint C2) oslanja merenje C2 i kriterijuma 3 (trajanje runde) na `sim/tools/report.ts` nad izvozom događaja sa servera.
  - U `origin/task/04-najtanji-put:server/` ne postoji `/api/op/export` — ta putanja nastaje tek u tasku 06 (`origin/task/06-server-i-sala:server/src/routes/op.ts`, NDJSON format). Plan tu zavisnost faze 2 na objavu taska 06 ne navodi.
  - Događaj `run_accepted` u izvozu nosi samo `configHash` i `packHash` (ne pun `config` ni `shape`), pa `report.ts` mora iz istog NDJSON izvoza da pokupi `config_issued` i `pack_seen` i da prosledi `outcome.body.permitUsed` kao `canContinue`.
  - Plan traži da `report.ts` ispiše i „vreme od najave do linije okidanja“, a `ViewExtra.gateLog` (red 220) nema polja za korak najave ni korak okidanja (`{ rowId, pairIndex, plates, bulb, choice, right }`).
  - AC 3 razdvaja „prve tri runde čoveka koji igra prvi put“ od „medijane tima“, a izvoz nema oznaku ko je u timu.
- **Predlog radnje:** U nalogu 05-1 specificirati tačan ulaz za `sim/tools/report.ts` (NDJSON iz `GET /api/op/export`, čitanje `config_issued` + `pack_seen` + `run_accepted` + `permitUsed`, flag `--team <nadimci>` za odvajanje tima i prvih 3 runde ostalih), dodati `announceStep` i `triggerStep` u `gateLog` (ili ih meriti u `report.ts` tokom `step()`), i u planu zabeležiti da faza 2 zahteva `/api/op/export` iz taska 06 (ili čitanje direktno iz SQLite kopije kao rezervu).

### Nalaz 7 — `DRAG_GAIN` u kosturu taska 04 odstupa od `docs/dizajn.md` §1, a `client/test/texts.test.ts` i `design/tuning.json` (`display`) nisu pokriveni planom
- **Težina:** medium
- **Dokaz:**
  - `origin/task/04-najtanji-put:client/src/game/game.ts` (red 11) ima `const DRAG_GAIN = 1;` i `Recorder` čuva `pos` u punom rasponu `0..1023`, dok `docs/dizajn.md` §1 propisuje `cilj += pomeraj prsta × 1,5` u granicama `20..340 px` (pun put ~215 px, bez mrtve zone od 20 px uz ivice gde palac vuče a Kodee stoji u zidu). Plan 05-2 to ne pominje.
  - Plan (red 201) prebacuje UI na engleski, ali `origin/task/04-najtanji-put:client/test/texts.test.ts` proverava srpske tekstove — `client/test/` nije ni u `Dira:` ni u nalogu 05-3.
  - AC 7 traži da se brojevi čitaju iz `design/tuning.json`, ali plan eksplicitno pominje uvoz `tuning.json` samo za `sim/` (05-1), ne i za `display` blok (`platformCode`, veličine fontova) u `client/src/game/` (05-2).
- **Predlog radnje:** U 05-2 eksplicitno dodati `DRAG_GAIN = 1.5`, sečenje cilja na `minCenterPx..maxCenterPx` i čitanje `display` polja iz `design/tuning.json`; u 05-3 i `Dira:` dodati ažuriranje `client/test/texts.test.ts` na engleske tekstove iz `docs/dizajn.md` §4.

### Nalaz 8 — Nedostaje provera za AC 1 (Fast 4G ≤ 2 s i PLAY AGAIN < 1 s) i preciziranje trenutka mešanja mesta prave kapije za bot-test
- **Težina:** medium
- **Dokaz:**
  - AC 1 (red 163) zahteva merenje prvog poteza ≤ 2 s preko javne adrese sa profilom Playwright „Fast 4G“ i PLAY AGAIN < 1 s, a odeljak „Otvoreni rizici“ (red 307) navodi probu na iPhone SE visini (528 px, Playwright). U nalozima 05-1..4 postoji `?fps` za AC 8, ali nijedan nalog ne pravi skriptu/test za AC 1 ni za 528 px WebKit proveru (posebno važno jer 05-2 uvodi fontove `JetBrainsMono` i Kodee PNG/SVG slike koje mogu odložiti prvi frejm na Fast 4G ako blokiraju učitavanje).
  - U nalogu 05-1 (red 233), za bot-test pamćenja piše: *„mesto prave kapije meša i korak u kome je red nastao“*. Prvi red kapija je fiksno na `600 px` (ako se generiše u `createRun`, korak nastanka je uvek `0`), a na sledećim redovima `lookAhead` može generisati red pre prvog sletanja ako se redosled generisanja ne odvoji. Takođe, ako `hashOf` u `sim/` ne uključi nova polja stanja (kapije, roj, IDE, Air, grace, `continued`), adversarial test za `restore` (05-4) može propustiti razlaz.
- **Predlog radnje:** (1) U 05-2 osigurati da slike i fontovi ne blokiraju prvi potez (crtanje kreće odmah, slike se crtaju čim su spremne uz fallback) i dodati kratku Playwright proveru za AC 1 (Fast 4G ≤ 2 s, PLAY AGAIN < 1 s) i 528 px WebKit. (2) U 05-1 precizirati da se mesto prave kapije za svaki red posle 1. reda određuje tek pri zakazivanju tog reda (prvo sletanje posle prethodnog reda, uz korak i `x`), i da `hashOf` pokriva sva polja stanja simulacije koja utiču na buduće korake.

CHALLENGE_READY 05
