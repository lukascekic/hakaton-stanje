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
