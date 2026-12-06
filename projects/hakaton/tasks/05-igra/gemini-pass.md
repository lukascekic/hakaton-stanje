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

---

## Review 05 — krug 1

**Task:** `05-igra` · **Opseg:** `faza 1` · **Verzija zahteva (stanje):** `8afd839` · **Commit koda:** `e0a5d4c` (grana `task/05-igra`, u odnosu na `origin/main` `97ea51e`; provereno i prema `origin/task/06-server-i-sala` `ea8d7dd`).
**Do roka (2026-12-06 11:15):** 2026-12-06 07:47 — ostalo ~3 h 28 min (> 3 h).
**Lokalne provere pokrenute u pregledu na `e0a5d4c`:** `tsc --noEmit` (PASS), `vitest` (`sim` 40/40, `client` 67/67), plus dve determinističke reprodukcije nad `sim/src/index.ts` navedene ispod.

---

### Fokus 1 — Ugovor i invarijante `sim/`

#### Nalaz 1 — Zaštita prvih 15 s (`grace`) zaglavi Kodee-ja bez dostižne platforme posle prolaza kroz red kapija
- **Težina:** `high` *(krši `docs/dizajn.md` §1 „Zaštita prvih 15 sekundi” i AC 2)*
- **Dokaz / reprodukcija:**
  - `sim/src/index.ts`: `trigger()` (linije 539–577) ne pomera `s.touchY` (ostaje na `approach` platformi na `row.y - 60 px`), a iznad nje je zona reda kapija bez običnih platformi do `exit` platformi na `row.y + 132 px` (`192 px` iznad `approach`, dok je običan skok `144 px`).
  - Posle **prave kapije**, lansiranje diže `anchorY` na `row.y + 487 px`, pa `prune()` (linije 417–423) sa `floor = anchorY - 440 = row.y + 47 px` briše samu `approach` platformu (`row.y - 60 < row.y + 47`). Ako igrač u prvih 15 s promaši platforme iznad i padne ispod `anchorY - 240`, povratak u zaštiti (linije 792–799) vraća Kodee-ja na `s.y = s.touchY = row.y - 60` u prazan prostor, odakle nijedna platforma nije dostižna ni u skoku (`+144 px < +192 px`) ni ispod, pa ostaje u beskonačnoj petlji vraćanja dok ne istekne 15 s i odmah ne pogine.
  - Posle **pogrešne kapije**, `approach` nije obrisana, ali red je već potrošen (`triggered = true`), pa Kodee posle povratka na `approach` (`row.y - 60`) skače samo do `row.y + 84 < row.y + 132` (`exit`) i ne može da se popne dok ne dođe roj.
  - **Reprodukcija na `e0a5d4c`** (`seed = 42`, `configFor(2)`, `trapsPerPair = [1, 2, 2, 1]`): prolaz kroz pravu kapiju reda 0 u koraku `238` (`y = 646.0`), promašaj platformi pri padu → povratak u zaštiti u koraku `311` sa `y = 862.0` na `y = 540.0`, dostižne platforme u `[300, 684]`: `[]` (`0` komada) → zaglavljen u praznini do smrti čim istekne zaštita (korak `917`, `15.28 s`).
- **Predložena akcija:** U `trigger()` podići `s.touchY` na visinu izlazne platforme reda (`row.y + c.band + c.exitAbove`, `s.touchX` na centar izabrane ploče — ta visina `row.y + 132` je uvek iznad `floor = row.y + 47` posle lansiranja i iznad nje kreću obične platforme na ≤ `104 px`), i u povratku zaštite obezbediti da ako je platforma na `touchY` ipak uklonjena, Kodee stane na najnižu postojeću ne-`fake` platformu iznad `anchorY - fallDepth` ili dobije sigurnu platformu. Dodati test u `sim/test/rules.test.ts`.

#### Nalaz 2 — `CONTINUE` posle pada ispod pogrešne kapije postavlja platformu u mrtvu zonu bez izlaza
- **Težina:** `high` *(osporava prihvaćenu odluku „Platforma za CONTINUE stoji na visini nogu u koraku pada” i krši `docs/dizajn.md` §1 „Nastavak posle pada”)*
- **Dokaz / reprodukcija:**
  - `sim/src/index.ts`, `applyContinue()` (linije 708–724): kad Kodee prođe kroz pogrešnu kapiju (`lineY = row.y + 46`, običan skok `144 px` → vrh `row.y + 190`), linija pada je `row.y + 190 - 240 = row.y - 50`. Ako promaši `exit` platformu (`row.y + 132`) i padne, noge prelaze liniju pada oko `s.y ≈ row.y - 50` (unutar prazne zone već potrošenog reda kapija).
  - `applyContinue()` stavlja platformu `continue` na `s.y`. Najveća visina skoka sa nje je `s.y + 144 ≈ row.y + 94`, što je `~38 px` ispod `exit` platformi (`row.y + 132`). Red kapija je već potrošen, običnih platformi u zoni nema, pa oživljeni igrač ne može nijednim potezom da se popne iznad `continue` platforme i gubi jedino oživljavanje čim ga stigne roj.
  - **Reprodukcija na `e0a5d4c`** (`seed = 42`, `configFor(2)` sa `graceMs = 0`, `swarmStartMs = 700000`): pogrešna kapija reda 0 u koraku `238` (`y = 646.0`), promašaj `exit` i `approach` → pad u koraku `293` na `y = 549.8`; `restore(..., [...inputs, [293, 3, 0]], 294)` postavlja `continue` na `y = 549.8`, `maxJumpY = 693.8 < exitY = 732.0`, dostižne platforme iznad: `[]`.
- **Predložena akcija:** U `applyContinue()` proveriti da li je `s.y` u mrtvoj zoni nekog već potrošenog reda kapija (`r.triggered && s.y >= r.y - c.approach - c.thick && s.y + jumpHeight <= r.y + c.band + c.exitAbove`; `jumpHeight = 144 px` ili tačno iz `jumpVel` i `gravity`) i u tom slučaju podići `s.y`, `continue` platformu, `anchorY` i `touchY` na `r.y + c.band + c.exitAbove` (ili postaviti `continue` na bezbednu visinu sa koje je `exit` dostižan). Dodati test u `sim/test/rules.test.ts`.

#### Nalaz 3 — `sim/tools/report.ts` ograničava i tim na prve tri runde po igraču
- **Težina:** `medium` *(utiče na AC 3 — merenje trajanja runde)*
- **Dokaz:**
  - `sim/tools/report.ts` (linije 82–84):
    ```ts
    for (const list of byPlayer.values()) {
      for (const r of list.slice(0, 3)) (teamSet.has(r.nick) ? teamLengths : otherLengths).push(r.steps / 60);
    }
    ```
  - AC 3 i dopuna plana u `task.md` eksplicitno prave razliku: „Medijana runde je od 40 do 90 s za čoveka koji igra prvi put, na njegove prve tri runde. Medijana tima je najviše oko 120 s. Meri se iz izvoza servera alatom `sim/tools/report.ts`, na bar 15 rundi ukupno. Ako stranaca nema, meri se samo tim”; „`--team <nadimci>` odvaja tim, a za ostale se uzimaju prve tri runde.”
  - Kada tim (3–4 člana) odigra ≥ 15 rundi ukupno bez stranaca, `list.slice(0, 3)` odbacuje sve runde od 4. nadalje, pa `teamLengths` ne može ni da sakupi 15 rundi i meri samo prve tri runde svakog člana.
- **Predložena akcija:** Primenjivati `.slice(0, 3)` samo za igrače koji nisu u `--team`, a za `--team` računati sve runde; prilagoditi ispis i test u `sim/test/report.test.ts`.

#### Nalaz 4 — Sitne nepreciznosti u `sim/src/index.ts` (ne blokiraju)
- **Težina:** `low`
- **Dokaz:**
  - Linija 852 (`view()`): `nextStepIn: s.swarmSpeed >= c.swarmMax ? 0 : c.swarmEvery - (elapsed % c.swarmEvery)`. Na koraku neposredno pre ubrzanja (`elapsed > 0 && elapsed % c.swarmEvery === 0`), `nextStepIn` skoči na `600` umesto na `0`/`1`, pa HUD puls ima jednofrejmski preskok. Ne utiče na ishod ni otisak.
  - Linije 759–765 (`step()`): pri istovremenom preklapanju `fake` i prave `stair` na istom `y` (preko 12 px razmaka, jer `feetReach = 20 px`), petlja bira prvu po redosledu kolona — kad je `fake` levo (`col 0`) stepenica puca, a kad je `fake` desno (`col 1`) igrač odskače sa prave.
- **Predložena akcija:** Opciono pri popravci nalaza 1–2: za `p.y === hit.y` dati prednost ne-`fake` platformi, a `nextStepIn` poravnati na `elapsed % c.swarmEvery === 0 ? 0 : ...`.

#### Šta je provereno i uredno u Fokusu 1
- **Determinističnost i isti ishod:** `sim/src/index.ts` koristi isključivo cele 32-bitne brojeve (`Math.imul`, `idiv`), nema `Date`/spoljnog RNG/floating-point računa, stabilan `sort`. `SIM_VERSION = 2`.
- **Protokol `CONTINUE` (`nalozi/05-1.md`, tačka 4):** deluje samo na `s.fellAtStep === k` posle fizike, najviše jednom (`continueUsed`), `replay(..., false)` ga ignoriše, pogrešan korak i drugi pokušaj nemaju dejstvo, `restore(..., [...inputs, [k, 3, 0]], k + 1)` daje identičan ishod kao `replay(..., true)`.
- **`hashOf` i `maxHeight`:** `hashOf` pokriva sva polja stanja koja utiču na buduće korake i ispravno izostavlja `allowContinue` (da bi `step`/`restore` i `replay(..., false)` bez CONTINUE davali isti otisak). `maxHeight` pokriva `max(jumpVel, launch, stairVel)` bez 32-bitnog preliva do `MAX_STEPS = 36000`.
- **Pravila `docs/dizajn.md` §1 i pamćenje mesta kapije:** svih 63 ključa `configFor(1|2|3)` poklapaju se sa `check-tuning.mjs`; granice ploča (180 px; 121 i 239 px, granica levo), lansiranje 441 px, 4 para u krugovima, 3 ploče tek od reda 5 (Normal) / 3 (Hard) / nikad (Easy) za parove sa 2 zamke, IDE sijalica, Air stepenice (nikad lažna u 1. redu ni dva reda zaredom, 600 px bez kapija posle) i mešanje `(step + 1, x)` u `gateRng` za `id > 0` su uredni.

---

### Fokus 2 — Granica `client/src/ui` i `client/src/hall`

#### Nalaz 5 — `hall-port.ts` i `resumeFrozen()` u `main.ts` zaostaju za novim poljem `pack: Pack | null` u `frozenRun()` na grani taska 06
- **Težina:** `medium` *(predlog: popraviti u ovom krugu uz nalaze 1–3, ili upisati u `Deferred` sa okidačem spajanja taska 06 jer `export * from '../hall'` i ovako kompajlira)*
- **Dokaz:**
  - Na stvarnoj grani `origin/task/06-server-i-sala:client/src/hall/index.ts` (`ea8d7dd`, javljeno na kartici u 07:15), `frozenRun()` vraća `(Fall & { reviveId: string; pack: Pack | null }) | null`, čitajući paket iz `game.pack.{packHash}`.
  - `client/src/ui/hall-port.ts` (linija 42) još ima potpis `(Fall & { reviveId: string }) | null` bez `pack`, a `client/src/main.ts` (`resumeFrozen`, linija 166) i dalje odbacuje zamrznutu rundu čim `frozen.round.packHash !== info.round.packHash`, umesto da koristi `frozen.pack` (i prosledi ga u `startRound`, `replay`, `endOfRound`, `gateLogOf` i `pickLesson`). Time izmena koju je task 06 napravio za očuvanje runde pri promeni paketa ostaje neiskorišćena.
  - Svi ostali potpisi u `hall-port.ts` (`onFall`, `dropFrozen`, `recruitMission`, `offerBank`, tipovi `Fall`, `FallResult`, `Mission`, `BoothResult`) potpuno se poklapaju sa `origin/task/06-server-i-sala:client/src/hall/index.ts`.
- **Predložena akcija:** Dodati `pack: Pack | null` u povratni tip `frozenRun()` u `hall-port.ts`; u `resumeFrozen()` u `main.ts` uzeti `const pack = frozen.pack ?? (frozen.round.packHash === info.round.packHash ? info.pack : null)`, odbaciti sa `dropFrozen` samo kad je `pack === null` ili `simVersion !== SIM_VERSION`, i taj `pack` proslediti u `startRound` / `replay` / `endOfRound`.

#### Nalaz 6 — Kašnjenje izveštaja regruta ako regrut padne tačno na koraku 900 uz uključeno oživljavanje (ne blokira)
- **Težina:** `low`
- **Dokaz:** `client/src/ui/round.ts` (linije 86–127): ako regrut u istom frejmu pređe korak 900 i padne na koraku `fellAtStep >= 900` (npr. na Hard težini kad roj stigne igrača odmah po isteku zaštite) dok je `mayRevive === true`, `onFrame` preskače `reportMission` jer je `v.alive === false`, a `onEnd` prvo otvara `onFall` i zove `finish()` tek po povratku — pa onaj ko čeka oživljavanje čeka dok regrut ne izabere opciju na svom ekranu pada.
- **Predložena akcija:** Na početku `onEnd` (pre provere `mayRevive`) pozvati isti uslov `if (end.steps >= MISSION_STEPS && (fellAt === null || fellAt >= MISSION_STEPS)) reportMission(end.inputs)`.

#### Šta je provereno i uredno u Fokusu 2
- **Tok posle pada (`ui/round.ts`, `main.ts`, `game/recorder.ts`):** isti `runId` ide od početka runde kroz `Fall` i `submitRun({ ..., runId, permit })`; na `continue` se prosleđuje `resume: { inputs: [...inputs, [fellAtStep, 3, 0]], steps: fellAtStep + 1 }`; `mayRevive` se gasi posle prvog pada i na obnovljenoj rundi (`plan.resume !== undefined`), pa drugi pad ne zove `onFall`; `reviveEnabled: false` i kraj zbog granice (`steps`/`inputs`) ne zovu `onFall`.
- **`reserveInputs`:** postavljen na `1` samo dok `mayRevive === true`; `Recorder` čuva oba upisa (`MOVE` i `POWER`) ispod `limit = MAX_INPUTS - 1 = 5999`, pa dodatak `[fellAtStep, 3, 0]` nikad ne prelazi `MAX_INPUTS = 6000`.
- **`offerBank` i `recruitMission`:** `offerBank` se otvara iz sloja iznad ekrana samo za `why === 'needs_bank'` i na `banked` osvežava ekran kraja (`setBanked`); `recruitMission` prikazuje red na ulazu i šalje `inputs` pre koraka `900` sa `steps = 900` (`POST /api/revive/{id}/ready` u tasku 06).

---

### Pitanja za Luku

*(Nema pitanja za Luku — svi nalazi su tehnički i provereni reprodukcijom ili čitanjem stvarnog ugovora.)*

REVIEW_READY 05 krug 1

---

## Confirm 05 — krug 2

- **Task:** `05-igra` (`Opseg: faza 1` — Fokus 1: `sim/` ugovor, invarijante i ugovor v4; Fokus 2: granica `client/src/ui` – `client/src/hall`)
- **Verzija zahteva (stanje):** `1c9b728`
- **Commit koda:** `693c024` (promene u odnosu na krug 1: `e0a5d4c..693c024`)
- **Vreme do roka (Pravilo dana 5):** `10:42` → rok predaje **`11:15`** (~**33 min** preostalo — **< 2 sata**).
  > **Podsetnik (< 2 sata do predaje):** obezbediti rezervu demoa (slike/video), uraditi jedan prolaz prezentacije naglas, predati i proveriti prijem.

### Verifikacija na `693c024`
- `npm run check` (`tsc --noEmit`): **PASS**
- `npm test --workspace sim`: **PASS** (16 fajlova, 85/85 testova — uključujući sve adversarial testove iz `27f6ff9`, `review.test.ts`, `overlap.test.ts`, `rules.test.ts`)
- `npm test --workspace client`: **PASS** (15 fajlova, 101/101 test)
- `npm test --workspace server`: **PASS** (10 fajlova, 111/111 testova)
- `node design/check-tuning.mjs`: **PASS** (`all rules hold`)

---

### Status nalaza iz kruga 1

| Nalaz (krug 1) | Težina | Status | Dokaz na `693c024` |
|---|---|---|---|
| **Nalaz 1** (`graceReturn` soft-lock ispod iskorišćenog reda kapija) | `high` | **zatvoren** | `f75501f`, `d114814`, `845e899`: `trigger()` podiže `touchY`/`touchX` na `exitY`, `graceReturn()` bira najvišu živu ne-`fake` platformu `<= touchY` (ili `addSafe`), `takeOff()` daje `contBoost` (`1260 px/s`, 441 px) kad nema realne platforme iznad u dometu `jumpUp`, a emituje se `'return'` pa `Recorder` poravnava cilj. Pokriveno u `sim/test/review.test.ts` i `sim/test/adversarial/grace-swarm.test.ts`. |
| **Nalaz 2** (`CONTINUE` mrtva zona ispod iskorišćenog reda kapija) | `high` | **zatvoren** | `f75501f`, `d114814`: `applyContinue()` podiže `s.y` na `exitY` za svaki `r.triggered` red gde je `s.y < exitY`, prolazi `underBands`, postavlja `addSafe`, daje `takeOff(s)` i 7 s zaštite (`contGraceUntil`, `inGrace = k < c.graceSteps || k < s.contGraceUntil`); `maxHeight()` sada uključuje `c.contBoost`. Empirijska proba (`fellAt=985` → `y = maxExit = 3277`, `graceLeft = 420`) i `sim/test/review.test.ts` + `adversarial/max-height.test.ts` prolaze. |
| **Nalaz 3** (`sim/tools/report.ts` sečenje `--team` na 3 runde) | `medium` | **zatvoren** | `48ace2f`: za igrače u `teamSet` uzimaju se sve runde, za ostale prve 3. Tutorial redovi (`pairIndex < 0`) uvek imaju sijalicu pa ne utiču na meru redova bez sijalice (C2). |
| **Nalaz 4** (`nextStepIn` off-by-one i `fake` vs `stair` na istoj visini) | `low` | **zatvoren** | `f75501f`: `landRank()` daje prednost `stair (2) > ostale realne (1) > fake (0)`; `nextStepIn` koristi `since === 0 ? 1 : c.swarmEvery - since + 1` (provereno aritmetički i u `sim/test/review.test.ts`: `1` tačno korak pre ubrzanja, opada za 1 svakog koraka). |
| **Nalaz 5** (`hall-port.ts` stub i `resumeFrozen` bez sopstvenog `pack`-a) | `medium` | **zatvoren** | `1d894e4`, `5f9d2d3`, `7a310fd`: `client/src/ui/hall-port.ts` je tanak `export * from '../hall'`; `frozenRun()` čita `game.pack.{packHash}` iz `store`; `resumeFrozen()` u `client/src/main.ts` koristi `frozen.pack ?? (isti packHash ? current.pack : null)` i prosleđuje `{ ...current, pack }`. |
| **Nalaz 6** (kašnjenje izveštaja regruta kad padne posle koraka 900 uz `onFall`) | `low` | **zatvoren** | `5f9d2d3`: `client/src/ui/round.ts` poziva `reportIfLived(end)` na samom početku `onEnd()` pre `onFall()`. |
| **Adversarial A1/A2** (preklapanja platformi / Air stepenice i spajanje adversarial testova) | — | **zatvoren** | `efadbfc` (`clearFor`/`underBands` + `overlap.test.ts`) i `27f6ff9` spojen u `c49be2a`; svih 6 fajlova u `sim/test/adversarial/` prolazi. |

---

### Novi nalazi iz izmena `e0a5d4c..693c024` i ivica regresije

#### Nalaz C1 — `ReadyBody` odbija validnu rundu regruta sa 901+ potezom pod ugovorom v4
- **Težina:** `high`
- **nastalo prepravkom:** `da` (commit `63dd201` — ugovor v4)
- **Gde:** `server/src/routes/revive.ts` (linija 34, `ReadyBody`)
- **Dokaz:**
  - Ugovor v4 (`63dd201`, `contract/src/index.ts`, `docs/ugovor.md`) promenio je `MOVE_EVERY_STEPS` sa `6` na `1` i podigao `READY_BODY_LIMIT` na `32 * 1024` uz eksplicitan komentar na liniji 20 fajla `server/src/routes/revive.ts`:
    `900 steps with at most one MOVE and one POWER per step (contract v4), 16 bytes each, plus the round: under 32 KB.`
  - Međutim, TypeBox šema `ReadyBody` na liniji 34 je ostala na:
    `inputs: Type.Array(InputTuple, { maxItems: RECRUIT_STEPS })` (`maxItems: 900`).
  - **Empirijska reprodukcija na `693c024`:** `Recorder` (sa `MOVE_EVERY_STEPS = 1`) na Easy (`diff=1`, `seed=42`) za 900 koraka gde regrut neprekidno pomera palac i jednom aktivira Air (koji se puni već posle 2 tutorial reda na Easy, ili 4 reda na Normal) proizvodi:
    `RECRUIT diff=1: steps=900, alive=true, gates=2, inputs=901, powers=1`.
  - `client/src/ui/round.ts:81` šalje sve poteze sa `x[0] < 900` (`901` potez) na `POST /api/revive/:reviveId/ready`. Fastify odbija zahtev sa **HTTP 400** zbog `maxItems: 900`, a `claimMission.report()` u `client/src/hall/flow.ts` na status 400 ne ponavlja zahtev i odmah vraća `'failed'` — ispravno oživljavanje propada.
- **Predložena akcija:** U `server/src/routes/revive.ts:34` promeniti `maxItems: RECRUIT_STEPS` u `maxItems: RECRUIT_STEPS * 2` (usklađeno sa komentarom na liniji 20 i limitom tela `32 * 1024`) i dodati test u `server/test/revive.api.test.ts` za `POST /api/revive/:reviveId/ready` sa 900 `MOVE` + 1 `POWER` (`901` potez).

#### Nalaz C2 — Zastarelo tvrdo upisano `simVersion: 2` u `tools/match.mjs` (ne blokira, za Deferred)
- **Težina:** `low`
- **nastalo prepravkom:** `ne`
- **Gde:** `tools/match.mjs` (linija 97)
- **Dokaz:** Browser strana `match.mjs` koristi `simVersion: S.SIM_VERSION` (`6`), dok Node strana na liniji 97 prosleđuje `replay({ seed: job.seed, simVersion: 2 }, ...)`. Trenutno ne izaziva neslaganje jer `sim` ne grana na `round.simVersion`, ali odstupa od sim v6.
- **Predložena akcija:** Zameniti `2` sa `SIM_VERSION` iz `@hakaton/sim` (može u ovom prolazu ili u `Deferred`).

---

### Ostale proverene izmene bez nalaza (`e0a5d4c..693c024`)
- **Sim v5/v6 (`sim/src/index.ts`, `client/src/game/layout.ts`, `client/src/ui/lesson.ts`):** `seenPairs` bitmaska (bezbedna za `maxItems: 20` parova u ugovoru), `r.first` u `dropPending` i `hashOf`, `TUTORIAL_ROWS = 2` (`pairIndex = -1, -2`) uredno preskočeni u `lesson.ts`, mapirani u `layout.ts` (`pairOf`) i zaštićeni od gubitka u `dropPending`. Sva promenljiva polja `RunState` ulaze u `hashOf`.
- **Granica `hall/flow.ts` – `hall/index.ts`:** `fallFlow` direktno otvara oživljavanje i prikazuje QR bez ekrana izbora, čuva offline granu (`await deps.giveUp`) i ne menja `onFall` / `frozenRun` / `dropFrozen` ugovor.
- **Ugovor v4 za `/api/run` (`contract/src/index.ts`, `docs/ugovor.md`, `client/src/game/recorder.ts`):** `MAX_INPUTS = 36000` × 16 B = 576 KB < `RUN_BODY_LIMIT = 640 KB`, a `Recorder` seče na `MAX_INPUTS - reserveInputs`, pa `/api/run` ne može da pređe granicu (za razliku od `ReadyBody` u Nalazu C1).

### Zaključak kruga 2
- Svi nalazi iz kruga 1 (Nalazi 1–6 i A1–A2) su **zatvoreni**.
- Ostaje **1 novi nalaz težine `high`** nastao prepravkom (`C1`, jednolinijska ispravka u `server/src/routes/revive.ts:34` + test) i 1 `low` (`C2`, može u `Deferred`).

CONFIRM_READY 05 krug 2