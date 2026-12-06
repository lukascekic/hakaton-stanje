# Gemini pass — 02

**Do roka:** 11 h 48 min (nedelja, 2026-12-06 12:00; granica grafa za task 02: 02:00 — 1 h 48 min). *(Zabeleženo: 2026-12-06 00:12)*

*(Zamena za GPT na kapiji `sealed 02`; `claude-pass.md` i `gpt-pass.md` nisu otvarani.)*

## Sealed pass — 02

Odluke koje vidim:
1. **Upravljanje jednim palcem i ergonomija ekrana (360×640):** kako igrač vodi Kodee-ja levo-desno (relativno prevlačenje u donjoj zoni vs dodir leve/desne polovine) i gde stoji zona za palac da prst ne zaklanja donje platforme, kapije ni roj koji se penje odozdo.
2. **Prikaz problema i rešenja u brzini (glavno pitanje, min. 2 varijante u `design/`):** raspored najave neprijatelja (2–3 s unapred), 2 pa 3 kapije sa čipovima, sijalice za pomoć/IDE moć, povratne slike za pogodak (0,5 s ispravljen kod) i promašaj (približavanje roja + kratak bljesak tačnog rešenja), tako da čitanje stane u ≤ 1 s bez zaklanjanja putanje skoka.
3. **Pravila sa brojevima i ugovor fajla podešavanja (veza sa 01 i 05):** parametri skoka, razmaka platformi, krive ubrzanja (cilj: srednja runda 40–90 s, početnik preživi prvih 15 s), učestalosti kapija, prelaza sa 2 na 3 kapije, ponašanja roja/života, bodovanja i pragova/trajanja IDE i Air moći — zapisani i kao mašinski čitljiv fajl podešavanja čije jedinice (npr. logička mreža i ms/tikovi) odgovaraju determinističkom `sim/` iz taska `01-arhitektura`.
4. **Tvrdi budžeti za sadržaj (ugovor za task 08):** maksimalan broj znakova/reči za naziv neprijatelja, čip na kapiji (posebno pri 3 kapije na širini od 360 px — ~105 px po kapiji), ispravljen primer koji stoji 0,5 s, i pitanje za čoveka sa štanda na kraju runde — tako da rade i za kratke Kotlin simbole (`?.`, `!!`) i za paket „agenti i Air" (reči/ikonice).
5. **Vizuelni jezik, pristupačnost i sredstva (Kodee + oblik uz boju):** paleta, tipografija (JetBrains Mono za čipove/kod + čitljiv UI font), prepoznatljivi oblici nezavisni od boje (obična platforma, kapija, žuta „izmišljena" Air stepenica, neprijatelj, roj), i status grafike (zvanični fajlovi Kodee/logo vs geometrijski SVG crtež u Canvas-u).
6. **Informaciona hijerarhija ekrana i graciozno sečenje (ugovor za 05 i 07):**
   - Telefon (360×640): ulaz bez forme, HUD u igri, kraj runde (visina, učinak po činovima, bug koji je mučio + pitanje za štand, brz restart), oživljavanje (QR, 10 min tajmer, 3-2-1 nastavak), upis (3 sličice dodirom).
   - iPad (1024×768, čitljiv sa 3 m): kako rasporediti kulu sa aktivnim igračima, tabelu sata, tabelu regruta, kod od 3 sličice i QR bez gužve — i kako ekran izgleda kada operater isključi oživljavanje ili upis (ili ako se te opcije iseku po redu sečenja iz `00-init`).
   - Panel operatera: start jednim dodirom, reset sata, izbor paketa, podešavanja iz postavke (ime događaja, težina, nagrade), prekidači (oživljavanje, obavezan upis) i statistika uživo.
7. **Osećaj igre (DR-9, odeljak 5):** koje stavke osećaja (nulto kašnjenje dodira, trenutni restart, popustljivost kolizije, krive ubrzanja, bljesak/potres/kratki zastoj na pogotku i promašaju — bez zvuka u bučnoj sali) ulaze obavezno u prvu izradu taska 05, a koje se ostavljaju za kraj.
8. **Ime igre:** kratko, originalno englesko ime (bez preuzimanja iz postojećih igara) koje pokriva sve pakete sadržaja i o kome se slaže ceo tim.

Najvažnija pretpostavka:
Da igrač na telefonu od 360×640 u pokretnom skakaču koji ubrzava može istovremeno da upravlja skokom jednim palcem, poveže najavu neprijatelja na vrhu sa 2–3 čipa na kapijama i pogodi pravu kapiju za ≤ 1 s — i da će statična proba čitanja (slika pokazana 1 s) pouzdano izdvojiti dizajn koji opstaje i u pokretu, uključujući 3 kapije u redu i tekstualne pojmove iz paketa „agenti i Air", a ne samo dvoslovne Kotlin simbole.

Najverovatniji način na koji ovo pukne:
1. **Kolizija čitljivosti i prostora na 360 px (primarni kvar):** dizajn prođe mirnu statičnu probu na monitoru sa kratkim Kotlin čipovima (`?.` vs `!!`), ali na pravom telefonu palac zaklanja donju zonu, 3 kapije jedna pored druge (~105 px svaka) budu preuske za čitljiv tekst iz paketa „agenti i Air" i za sigurno sletanje, pa igrači počnu da ignorišu problem i skaču naslepo — čime propadaju JetBrains mehanika (M5) i povod za razgovor (M4).
2. **Raskorak ugovora i pretrpan iPad (sekundarni kvar):** brojevi u fajlu podešavanja ne odgovaraju jedinicama/šemi `sim/` iz taska 01 pa 05 mora da ih preračunava, ili skica iPad-a (1024×768) sabije svih 5 blokova odjednom tako da se sa 3 m ne čitaju ni kula ni kod od 3 sličice.
3. **Probijanje granice 02:00:** previše vremena ode na vizuelno doterivanje desetak ekrana umesto čvrstih žičanih/SVG skica u stvarnoj razmeri i budžeta za 05, 07 i 08, čime se zakasnelo otključava drugi talas izrade.

Jedan test ili provera koji bi to razlikovao:
**Proba čitanja od 1 s na pravom telefonu (360×640, ne na monitoru) u najtežem slučaju:** ispitanik (poželjno 3 osobe van tima, ili članovi koji nisu crtali varijantu) drži telefon jednom rukom sa palcem na predviđenoj zoni upravljanja; za svaku varijantu prikaza vidi 1 s kadar najave neprijatelja, pa tačno 1 s kadar sa **3 kapije** — jednom sa Kotlin simbolima i jednom sa rečima/sličicama za paket „agenti i Air" — zatim se slika sakrije i ispitanik odmah pokazuje prstom koju kapiju bira i kaže šta je problem. U istoj sesiji proveriti skicu iPad-a (1024×768 u stvarnoj razmeri) sa tačno 3 m da se potvrdi čitljivost kule, rekorda i koda od 3 sličice. Uspeh: ≥ 2/3 ispitanika tačno prepozna problem i kapiju bez zaklanjanja palcem na oba tipa čipa, i svi elementi iPad-a namenjeni daljini čitaju se sa 3 m.

Sigurnost (za prethodna dva reda): med — statična 1 s proba na telefonu sa palcem u položaju igranja najjeftinije hvata probleme čitljivosti i ergonomije pre pisanja koda, ali ne meri pun kognitivni teret u pokretu (to konačno dokazuje tek prvi pokretni prototip u tasku 05, checkpoint C1).

Deep — okidač i razlog, ili "ne":
**Da — Deep.** Aktiviraju se dva okidača rizika i jedan događaj iz mape u `.workflow/bootstrap.md`:
1. **Slab oracle i jaka zavisnost od korisnika:** čitljivost kapija za 1 s, čitljivost iPad-a sa 3 m, prirodnost kontrole palcem i utisak tima nemaju automatsku proveru. *Aktivira:* checkpoint-e sa pet polja, ranu proveru sa timom/ispitanicima (proba od 1 s na telefonu i 3 m na iPad-u) i prenos „prve stvarne upotrebe" na prvi pokretni prototip u 05.
2. **Više razumnih alternativa:** prikaz problema i kapija (obavezno min. 2 varijante), šema upravljanja jednim palcem, raspored 5 elemenata na iPad-u i ime igre. *Aktivira:* `recommend 02` (nezavisne preporuke oba modela, pa sinteza lead-a) — preporuka je da ga suzimo na najrizičnije izbore zbog granice 02:00 (pitanje 6 ispod).
3. **Događaj — deliverable je specifikacija/handoff za ljude i naredne taskove (05, 07, 08):** *Aktivira:* doslovnu proveru izvodljivosti u `review 02` za sva tri potrošača specifikacije (05 igra, 07 iPad/operater, 08 sadržaj), kao i usklađenost formata fajla podešavanja sa ugovorom iz taska 01.

*(Napomena: deep research u ovom tasku ne predlažem jer je granica 02:00 blizu, DR-6 i DR-9 su već tu, a otvoreno pitanje čitljivosti u 1 s je empirijsko i rešava se probom na telefonu.)*

Pitanja za Luku:
1. **[Gemini] Upravljanje jednim palcem:** Da li igrač vodi Kodee-ja relativnim prevlačenjem palca u donjoj zoni ekrana ili dodirom leve/desne polovine ekrana? *Preporuka:* relativno prevlačenje u donjoj traci ispod linije roja — daje preciznije ciljanje između 3 kapije bez zaklanjanja platformi i bez traženja dozvola za senzore.
2. **[Gemini] Sredstva za Kodee-ja i logo:** Da li već imamo zvanične SVG/PNG fajlove za Kodee-ja i JetBrains logo, ili dizajn treba da predvidi čiste geometrijske SVG siluete koje se lako crtaju u Canvas-u/HTML-u? *Preporuka:* ako zvanični fajlovi nisu već spremni, predvideti geometrijski SVG izgled sa jasnim slotom za zamenu zvaničnim fajlom ako stigne, da 02 i 05 ne čekaju.
3. **[Gemini] Jedinice u fajlu podešavanja (veza sa taskom 01):** Da li `02-dizajn` zadaje JSON podešavanja u logičkim/relativnim jedinicama i milisekundama (npr. širina polja `1000`, trajanja u `ms`) koje 01/05 čitaju direktno, ili čekamo da 01 prvo zada tačnu šemu za `sim/`? *Preporuka:* odmah zadati JSON sa celim brojevima u logičkim jedinicama (širina `1000`, vreme u `ms`) da 02 ne čeka 01, uz belešku da 01 samo potvrdi putanju fajla i konverziju u tikove od 1/60 s.
4. **[Gemini] Raspored iPad-a (1024×768) sa 3 m:** Da li svih pet elemenata (kula, tabela sata, tabela regruta, kod od 3 sličice, QR) moraju biti vidljivi istovremeno, ili kula + QR + kod stoje stalno dok se tabela sata i tabela regruta smenjuju svakih ~10 s? *Preporuka:* kula (levo), QR i krupni kod od 3 sličice (desno gore) stalno na ekranu radi čitljivosti sa 3 m, a dve tabele se smenjuju ili staju kompaktno desno dole — uz predviđen izgled kad su regruti/upis isključeni.
5. **[Gemini] Pravac za ime igre:** Da li ime igre treba da naglasi Kodee-ja/akciju skakanja (da radi i za paket Kotlin i za paket „agenti i Air"), ili konkretno Kotlin/Air? *Preporuka:* kratko akciono ime na engleskom (2–3 reči, lako za „Have you tried …?") vezano za Kodee-ja ili penjanje kroz kod, a JetBrains/Air u kratkom podnaslovu, da ime ostane tačno za sve pakete.
6. **[Gemini] Opseg `recommend 02` zbog granice 02:00:** S obzirom na to da je granica taska 02 u 02:00 (~1 h 45 min), da li `recommend 02` sužavamo samo na najrizičnije odluke (varijante prikaza kapija, upravljanje palcem, iPad raspored i predlozi imena), dok ostala pitanja i skice odmah razrađuje lead u `continue 02`? *Preporuka:* da — suženi `recommend 02` daje nezavisna rešenja tamo gde je najveći rizik, a čuva vreme da 05, 07 i 08 krenu na vreme.

SEALED_READY 02

---

## Review 02 — krug 1

**Do roka:** 9 h 36 min (nedelja, 2026-12-06 12:00; granica grafa 02:00 je prošla za 24 min). *(Zabeleženo: 2026-12-06 02:24)*
**Task:** `02-dizajn` · **Opseg:** završni · **Verzija zahteva (stanje):** `b6eacac` · **Commit koda:** `096c80b` (`origin/task/02-dizajn`), provereno uz `docs/ugovor.md` na `8fab0e2` (`origin/task/01-arhitektura`)
**Provera brojeva:** `node design/check-tuning.mjs` → izlazni kod 0, svih 16 pravila prolazi.

Fokus:
1. Ugovori i doslovna izvodljivost za task 05 (`docs/dizajn.md` + `design/tuning.json`), task 07 (ekran štanda i panel operatera) i task 08 (sadržaj iz odeljka 9).
2. Usklađenost sa `docs/ugovor.md` (`8fab0e2`): `MOVE`, `POWER`, visina, `bankSymbols`, polja ekrana štanda i panela, format paketa.

### Prvo pitanje koje je svaki potrošač morao da postavi (doslovna provera)

- **Task 05 (igra i `sim/`):** Kada igrač padne, zašto na skici završenog i već poslatog rezultata (`Saved: 842`, `tel-kraj@2x.png`) stoje zajedno dugmad `Get revived` i `Enter booth code`, kad ugovor (§6) traži da se oživljavanje pokrene pre slanja `POST /api/run` — i kako/kad igrač troši `+1 life`? (Odmah iza toga u `sim/`: kako se ugnježdeni `design/tuning.json` pretvara u pljosnati `SimConfig = Record<string, number>`, koliko stepenica po redu zida Air da jedna lažna ne ubije igrača padom od 240 px, i koja kapija važi kad stopala sa oproštajem od 40 px preklope procep od 10 px između dve kapije?)
- **Task 07 (ekran štanda i panel operatera):** Za ekran štanda: da li se tabela sata i tabela regruta smenjuju na 10 s u jednom bloku (`docs/dizajn.md` §5) ili stoje jedna pored druge po 5 redova (`tablet@2x.png`), i kako označiti `verifyMode: "lenient"` i redove gde `verify !== "replay"`? Za panel operatera: kako da pozovem `POST /api/op/hide` (traži `playerId` i `hidden: true|false` uz `GET /api/op/players`) kad skica ima samo slobodno polje „Nickname" i dugme „Hide", i gde prikazujem `hours` (dobitnike zatvorenih sati)?
- **Task 08 (sadržaj):** Koliko ukupno parova paket mora da ima (i koliko sa po 2 zamke za red sa 3 kapije), i koliko znakova sme da ima `chip` ako dodam sličicu (`right.icon` / `traps[].icon`) na kapiju od 108 px gde 6 znakova već zauzima 93,6 od 96 px?

### Šta je provereno i usklađeno sa ugovorom (nema nalaza)

- **`MOVE`:** `vrednost = round(cilj × 1024 / 360)` i `vrednost × 90` u `sim/` daje tačno `1024 × 90 = 92160 = 360 × 256` subpiksela, centar `512 × 90 = 180 × 256`.
- **`POWER`:** vrednost `1` za Air, bez drugih moći u v1; IDE je automatski i bez poteza.
- **Visina:** `floor(najviša visina nogu u px / 12)` (`linePx: 12`), jasno i dosledno u svim ekranima.
- **`bankSymbols`:** `8`, tačan redosled `0..7` (`λ # @ & % ? {} =>`), usklađen sa primerom `[3, 0, 5]` (`& λ ?`) na skicama i u ugovoru.
- **Pristupačnost i font:** boja nigde nije jedini nosilac značenja (`tokens.css` i `proba.html`), `font-variant-ligatures: none` čuva doslovne čipove (`?.`, `!!`, `=>`).
- **Brojevi:** `node design/check-tuning.mjs` potvrđuje da se svi brojevi pretvaraju bez ostatka i da svih 16 ograničenja važi.

### Nalazi

1. **Nalaz:** Tok pada, oživljavanja (`revive`), korišćenja dozvole `life` i tekstovi stanja slanja kose se sa `docs/ugovor.md` §4 i §6.
   - **Težina:** `high`
   - **Dokaz ili reprodukcija:**
     - `design/ekrani.html` (redovi 340, 374–375; `design/ekrani/tel-kraj@2x.png`) prikazuje `Get revived` i `Enter booth code` na istom ekranu na kom već piše `Saved: 842 · #7 this hour`. Po `docs/ugovor.md` §6 (redovi 347–365, 420), `POST /api/revive` zamrzava rundu **pre** slanja `POST /api/run` (nastavak dodaje potez `[atStep, 3, 0]` u isti `runId`), dok se `POST /api/bank` nudi **tek pošto** je runda potvrđena (red 317). Ta dva dugmeta ne mogu postojati u istom stanju runde.
     - `design/ekrani.html` (red 390; `design/ekrani/tel-ozivljavanje@2x.png`) prikazuje `Kodee-9077 is playing… 9 s to go`, ali `GET /api/revive/{reviveId}` (`docs/ugovor.md` §6, redovi 383–386) vraća samo `state`, `byNick` i `expiresInSec` (istek poziva od 600 s) — server ne šalje preostale sekunde regrutove igre.
     - `docs/dizajn.md` §1 (red 100) i §4 (`tel-ulaz` ima bedž `+1 life`) ne navode kako i kad igrač troši postojeću dozvolu `life` pri padu (automatski ili na upit pre slanja runde).
     - `docs/dizajn.md` §4 (red 236) izostavlja tri `why` teksta iz `docs/ugovor.md` §4 (red 300): `old_event`, `old_version` (uz ponovno učitavanje stranice) i `permit_invalid`.
   - **Predložena akcija:** U `docs/dizajn.md` §4 i `design/ekrani.html` razdvojiti stanje **prvi pad pre slanja runde** (ako postoji `life` ili je `reviveEnabled`: kratak izbor `Use +1 life` / `Get revived` / `Finish run`) od ekrana **završene runde** (`tel-kraj`, posle `POST /api/run`: samo `Enter booth code` kad je `why: "needs_bank"` i `PLAY AGAIN`). Na `tel-ozivljavanje` ukloniti `9 s to go` (npr. `Kodee-9077 joined — playing 15 s…`). Dopuniti engleske tekstove u §4 (red 236) za `old_event`, `old_version` i `permit_invalid`.

2. **Nalaz:** Nedostaju mapiranje `design/tuning.json` → `SimConfig` (`docs/ugovor.md` §10) i tri deterministička pravila za `sim/` u tasku 05 (Air stepenice, kolizija na procepu dve kapije, stanje reda posle pogrešne kapije).
   - **Težina:** `high`
   - **Dokaz ili reprodukcija:**
     - `docs/ugovor.md` §10 (red 594) i §3 (red 157) definišu `SimConfig = Readonly<Record<string, number>>` (pljosnata mapa samo celih brojeva). `design/tuning.json` je ugnježden, ima ista imena ključeva u različitim blokovima (`platforms.thicknessPx` i `gates.thicknessPx`) i tekstualna polja (`about`, `units.*`, `difficulty.*.label`). `docs/dizajn.md` §1 (red 35) ne navodi tačne ključeve ni jedinice (dizajn-jedinice vs subpikseli/koraci) koje `configFor(difficulty)` vraća, niti da `display` ne ulazi u `config.sim`.
     - `docs/dizajn.md` §1 (red 90) i `design/tuning.json` (redovi 62–69) navode `stairEveryPx: 168`, `stairWidthPx: 96`, `fakeOneIn: 5`, bez broja stepenica po redu. Ako je po redu samo 1 stepenica i ona se raspadne pod nogama, igrač sa vrha skoka (225 px) pada u prazno preko granice pada (`anchorBelowPx: 240 px`, red 61) i završava rundu od sopstvene Air moći. (U `00-init/task.md` red 887 zamisao je bila više stepenica uporedo od tri agenta.)
     - `docs/dizajn.md` §1 (redovi 55, 65–68) daje širinu stopala sa oproštajem `28 + 2×6 = 40 px`, dok je razmak između 2 kapije `16 px` a između 3 kapije `10 px`, pa Kodee redovno dodiruje dve kapije odjednom bez pravila razrešavanja. Takođe nije napisano šta se dešava sa redom kapija posle pogrešnog izbora (da li ostaje obična platforma bez ponovne kazne), niti da li `sim/` seče `x` na `14..346` (`feetWidthPx/2`) ili `20..340` (`widthPx/2`), ni da li ignoriše nepoznat `POWER !== 1`.
   - **Predložena akcija:** U `docs/dizajn.md` §1 dopisati: (a) pravilo ravnanja `tuning.json` → `SimConfig` (npr. prefiksovani ključevi celih brojeva bez `display`, `about`, `units`, `label`, uz jasnu oznaku da su u dizajn-jedinicama), (b) koliko stepenica po redu zida Air (npr. 3 stepenice širine 96 px u redu, najviše 1 lažna u redu — uvek postoje bar 2 prave), (c) pravilo sletanja na procep dve kapije (odlučuje centar `x` Kodee-ja), da se red kapija razoružava posle prvog dodira i ostaje čvrsta platforma, granicu zida u `sim/` (`14..346`) i ignorisanje `POWER !== 1`.

3. **Nalaz:** Panel operatera (`docs/dizajn.md` §6, `design/ekrani/operater@2x.png`) kosi se sa `docs/ugovor.md` §8 za moderaciju i izostavlja obavezna polja iz nacrta 4 ugovora (`hours`/`winner`, `verifyMode`, `notReplayed`).
   - **Težina:** `high`
   - **Dokaz ili reprodukcija:**
     - `docs/dizajn.md` §6 (red 269) i `design/ekrani.html` (redovi 549–553) predviđaju unos teksta `Nickname` i samo dugme `Hide`. U `docs/ugovor.md` §8 (redovi 497–503, 531–543) nadimci nisu jedinstveni, moderacija radi isključivo po `playerId` (`POST /api/op/hide` sa `hidden: true | false`), a za izbor igrača služi `GET /api/op/players`. Skica nema ni izbor iz liste ni vraćanje igrača (`Unhide`).
     - `docs/ugovor.md` §8 (redovi 475–485) daje `hours` (dobitnik svakog konačnog sata `winner` iz `hour_final`, biran samo među `replay` rundama, uz `top` i `verify`), `stats.notReplayed` i `server.verifyMode`. Bez bloka `hours` operater ne vidi kome dodeljuje nagradu sata; u redu `Health` (`ekrani.html` red 547) fale `verifyMode` i `notReplayed`.
   - **Predložena akcija:** U `docs/dizajn.md` §6 i `design/ekrani.html` (`operater`): (a) zameniti slobodno polje „Nickname + Hide" pretragom/listom iz `GET /api/op/players` sa `Hide / Unhide` po `playerId`, (b) dodati odeljak „Hours / Winners" iz `hours` (sa jasnom oznakom kad se `winner` razlikuje od `top`), i (c) u red `Health` dodati `verifyMode` i `notReplayed`.

4. **Nalaz:** Ekran štanda (`docs/dizajn.md` §5, `design/ekrani/tablet@2x.png`) izostavlja obavezne oznake iz `docs/ugovor.md` §7 (`verifyMode: "lenient"`, `verify !== "replay"`, stanje „Connecting") i protivreči sam sebi oko rasporeda dve tabele.
   - **Težina:** `high`
   - **Dokaz ili reprodukcija:**
     - `docs/ugovor.md` §7 (red 453) izričito propisuje: „Uz `lenient` stranica pokazuje da nove rezultate server samo prima. Red tabele čiji `verify` nije `replay` stranica označava." Red 458 propisuje početno stanje „Povezivanje" (`Connecting…`) pre prvog uspešnog čitanja. Ništa od toga nije opisano u `docs/dizajn.md` §5 niti nacrtano u `design/ekrani.html`.
     - `docs/dizajn.md` §5 (red 255) i `design/ekrani.html` (red 420) kažu: „Kad su uključene obe tabele, smenjuju se na 10 s", dok sama skica `tablet@2x.png` (`ekrani.html` redovi 166, 480–495) crta obe tabele stalno jednu pored druge sa po 5 redova (iako `GET /api/tablet` šalje do 10 redova).
     - Uz to, osa kule na `tablet@2x.png` (`ekrani.html` red 123, 428–430) je fiksna `0..1600`, dok model u `check-tuning.mjs` daje medijanu `1809` za dobrog i `2922` za vrlo dobrog igrača; task 07 nema pravilo skaliranja kule (ni mesto oznake `+38 more` iz §5 red 256).
   - **Predložena akcija:** U `docs/dizajn.md` §5 i `design/ekrani.html` uskladiti jedan raspored tabela (vidi pitanje 1 ispod), dodati izgled za `verifyMode === "lenient"` i oznaku oblika+boje za red sa `verify !== "replay"`, dodati početno stanje `Connecting…`, te definisati dinamički plafon kule (npr. `max(1600, ceil(maxVisina / 200) * 200)`) i mesto za `+N more`.

5. **Nalaz:** Odeljak 9 (ugovor za task 08) ne navodi koliko parova paket treba da ima i dopušta kombinaciju `6 znakova + sličica` koja ne staje na kapiju od 108 px.
   - **Težina:** `medium` (utiče direktno na ugovor sa taskom 08 i 05, i otvorenu tačku iz `docs/ugovor.md` §14 red 708)
   - **Dokaz ili reprodukcija:**
     - `docs/ugovor.md` §9 (red 573) i §14 (red 708) delegiraju u `docs/dizajn.md` koliko parova paket treba da ima. `docs/dizajn.md` §9 to ne navodi (samo §1 red 69 navodi 4 para po rundi; fali minimum paketa, preporučen broj za raznolikost, koliko parova mora imati 2 zamke za 3 kapije, i ponašanje `sim/` kad paket ima < 4 para).
     - `docs/dizajn.md` §9 (red 326) dopušta da paket „agenti i Air" stavi reč do 6 znakova (`Review`) **i** sličicu na isti čip, ali `check-tuning.mjs` (redovi 60–62) dokazuje da 6 znakova na 26 px zauzima `93,6 px` od `96 px` upotrebljive širine kapije (ostaje 2,4 px — sličica ne može da stane).
     - `docs/dizajn.md` §3 (red 219) kaže da sličice uz čip (`eye`, `split`, `plan`, `test`, `branch`, `two`) „crta task 08", dok po grafu task 08 dira samo `content/` (JSON), a crtanje pripada tasku 05 (`client/src/game/`).
   - **Predložena akcija:** U `docs/dizajn.md` §9 upisati: (a) paket ima bar 4 para (preporučeno 8–12, od toga bar 4 sa po dve zamke; za test-paket sa manje od 4 para `sim/` ponavlja dostupne parove), (b) budžet za čip sa sličicom (ili samo tekst do 6 znakova bez sličice, ili sličica 18 px + tekst do 4 znaka), i (c) da `client/src/game/` (task 05) crta sličice po imenima iz §3, a task 08 samo navodi ime sličice u JSON-u.

### Predlozi za `Deferred` (ne blokiraju zatvaranje taska 02)

```
Nalaz: Rubni slučajevi ekrana `tel-kraj` (`YOUR NEMESIS` kad igrač nema nijedan promašaj ili nije stigao do kapije, i pravilo izjednačenja za najgori par; precizna definicija kolona `By hand` / `IDE` / `Air`).
Zašto sada ne blokira: Ne menja ugovor ni arhitekturu; task 05 može da postavi jednostavan fallback (npr. ako nema promašaja, prikazati poslednju pogođenu kapiju ili sakriti karticu kad nije bilo kapija).
Revisit trigger: Početak izrade ekrana `tel-kraj` u tasku 05.
```

```
Nalaz: U `design/proba.html` (red 386), u režimu `moving` pre `enterAt = 1400 ms`, `rowY` počinje od `-37 px`, pa pločica problema varijante B ulazi u kadar ispod HUD-a pre `enterAt`, dok u varijantama A i C gornji baner prekriva kapije tokom prvih 30–55% putanje (naročito na visini 528 px).
Zašto sada ne blokira: Ne sprečava tim da odmah uradi probu na `proba.html`; samo je važno uzeti u obzir malu prednost B u vidljivosti pri tumačenju rezultata i, ako se izaberu A ili C, u tasku 05 sakriti baner čim red kapija uđe u gornju trećinu ekrana.
Revisit trigger: Tumačenje ishoda probe u `apply 02` i crtanje izabrane varijante u tasku 05.
```

```
Nalaz: `docs/dizajn.md` §6 nema skicu prvog unosa ključa operatera (`game.opKey` iz `docs/ugovor.md` §11).
Zašto sada ne blokira: Jedno polje za ključ na odgovoru 401 (ili čitanje iz `#k=`) je trivijalan detalj u tasku 07 i ne utiče na druge taskove.
Revisit trigger: Početak izrade `operator/` u tasku 07.
```

### Pitanja za Luku

1. **[Gemini] Tabele na ekranu štanda (`tablet`):** Da li na ekranu štanda ostavljamo obe tabele stalno jednu pored druge (top 5 sata + top 5 regruta, kao na `tablet@2x.png`), ili jednu punu tabelu koja se smenjuje na svakih 10 s (do 10 redova, kako piše tekst u `docs/dizajn.md` §5)? *Preporuka:* obe stalno jednu pored druge sa po 5 redova kao na `tablet@2x.png` — krupno, bez skakanja pred očima i bez tajmera, a kad regruta nema tabela sata se raširi na celu širinu (do 10 redova).

REVIEW_READY 02 krug 1

---

## Confirm 02 — krug 2

**Do roka:** 7 h 51 min (nedelja, 2026-12-06 12:00). *(Zabeleženo: 2026-12-06 04:09)*
**Task:** `02-dizajn` · **Opseg:** završni · **Verzija zahteva (stanje):** `746f37a` · **Commit koda:** `5d9e59b` (`origin/task/02-dizajn`, opseg promena `096c80b..5d9e59b`), provereno uz `docs/ugovor.md` na `0b82a61` (`origin/task/01-arhitektura`)
**Provera brojeva:** `node design/check-tuning.mjs` → izlazni kod 0, svih 26 pravila prolazi; `node design/check-tuning.mjs --config 2` → 63 ključa celih brojeva bez duplikata.

### Status nalaza iz kruga 1

1. **N1 (`high` — tok pada, oživljavanja, `+1 life` i tekstovi stanja):** **zatvoreno.**
   - Dodat je zaseban ekran `tel-pad@2x.png` (`design/ekrani-telefon.html`) strogo **pre** `POST /api/run` (prikazuje se samo na prvom padu ako igrač ima `life` ili je `reviveEnabled`, sa `USE +1 LIFE`, `Get revived by a friend` i `Finish round`).
   - `tel-kraj@2x.png` je strogo **posle** `POST /api/run` (`Saved: 842 · not on the table yet`, `Enter booth code` samo za `why: "needs_bank"`, `PLAY AGAIN`, bez `Get revived`).
   - Na `tel-ozivljavanje@2x.png` uklonjen je `9 s to go` (`Kodee-9077 joined — playing their first 15 s…`), usklađeno sa `GET /api/revive/{reviveId}`.
   - U `docs/dizajn.md` §4 dopunjeni su svi engleski tekstovi uključujući `old_event`, `old_version` (sa ponovnim učitavanjem) i `permit_invalid`.

2. **N2 (`high` — mapiranje `tuning.json` → `SimConfig`, Air stepenice, kolizija i stanje kapija, granice zida, `POWER !== 1`):** **zatvoreno.**
   - Pravilo ravnanja za `SimConfig` je zadato u `docs/dizajn.md` §1 i `design/tuning.json` i potvrđeno skriptom (`--config 2` daje 63 jedinstvena cela broja, bez `formatVersion`, `about`, `units`, `display`, `label`).
   - Air stepenice su u potpunosti određene: `stairsPerRow: 3`, `stairWidthPx: 96`, `columnGapPx: 12`, `marginPx: 24` (`24×2 + 3×96 + 2×12 = 360`), `fakeEveryRows: 2`, nikad u prvom redu i nikad dva reda zaredom (uvek ≥ 2 prave stepenice i prava na 168 px ispod, manje od 240 px).
   - Kapije su prerađene po Lukinoj odluci (03:10) u prozirnu traku kroz koju se proleće (`bandHeightPx: 92`, `triggerAtPx: 46`, `approachPx: 60`, `approachWidthPx: 96`, `exitAbovePx: 40`), sa jasnim granicama po centru Kodee-ja (`180 px`; `121` i `239 px`; tačna granica → leva ploča), običnim odskokom (`720 px/s`) na pogrešnoj ploči koji doseže izlaznu platformu (`86 px` iznad linije okidanja ≤ 80% od `144 px`), i razoružavanjem trake posle prvog prolaza.
   - Granice zida (`minCenterPx: 20`, `maxCenterPx: 340`) simetrične su na telefonu i u `sim/`, a `POWER !== 1` se preskače bez greške.

3. **N3 (`high` — panel operatera: moderacija po `playerId`, `hours`/`winner`, `verifyMode` i `notReplayed`):** **zatvoreno.**
   - `docs/dizajn.md` §6 i `operater@2x.png` (`design/ekrani-stand.html`) imaju listu/pretragu iz `GET /api/op/players` sa `Hide` / `Unhide` po `playerId` (važi i posle promene nadimka).
   - Dodat je odeljak `Hours and winners` iz `hours` (`final`/`open`, `Winner:` vs `Top: ... · received only`) i proširen red zdravlja (`Verify mode`, `not replayed`, `mismatches`, `rejected`, `late`, `restarts`).

4. **N4 (`high` — ekran štanda: `verifyMode: "lenient"`, `verify !== "replay"`, `Connecting…`, raspored tabela, skaliranje kule):** **zatvoreno.**
   - Usklađen je jedan raspored tabela (`tablet@2x.png`, `tablet-1440x900@2x.png`, `docs/dizajn.md` §5): obe stalno jedna pored druge po 5 redova, a kad regruta nema tabela sata zauzima celu širinu do 10 redova.
   - Dodate su oznake oblika + reči za `verify !== "replay"` (prazan krug + `received` i legenda), status pilula za `verifyMode: "lenient"` (`receiving only — scores are not replayed`) i za gubitak veze (`offline — showing last data`), početni ekran `tablet-povezivanje@2x.png` (`Connecting…`), dinamički plafon kule (`max(1600, ceil(maxVisina / 200) * 200)`) i bedž `+38 more`.

5. **N5 (`medium` — odeljak 9 za task 08: broj parova, budžet `čip + sličica`, vlasništvo crtanja sličica):** **zatvoreno.**
   - `docs/dizajn.md` §9 eksplicitno navodi minimum 4 para (preporuka 8–12, bar 4 sa po 2 zamke; ponavljanje za test-pakete sa < 4 para) i budžet čipa sa sličicom (sličica 18 px + najviše 4 znaka, ili tekst do 6 znakova bez sličice, ili sama sličica).
   - §3 jasno dodeljuje crtanje sličica uz čip tasku 05 (`client/src/game/`), dok task 08 u JSON-u navodi samo ime sličice.

### Novi nalazi (na izmenjenim delovima `096c80b..5d9e59b` i rubovima regresije)

Nema novih blokirajućih nalaza. Novi izgled JetBrains IDE-a na svim ekranima (`design/ekrani/*.png`), licencna napomena za Kodee (`CC BY 4.0` na ulazu i ekranu štanda), zvanični JetBrains logo na beloj pločici, mehanika prolazne trake kapija i usklađenost sa `docs/ugovor.md` (`0b82a61`, nacrt 5) prošli su bez regresije.

### Predlozi za `Deferred` (ne blokiraju zatvaranje taska 02)

```
Nalaz: U pravilima za prolaznu traku kapija (`docs/dizajn.md` §1) nisu eksplicitno navedena tri interna detalja generatora: da se `firstAtPx`/`everyPx` meri do donje ivice trake, da se obične platforme ne postavljaju unutar pojasa između prilazne (`approachPx`) i izlaznih platformi (`exitAbovePx`), i da izlazne platforme imaju trenutnu širinu obične platforme (68 px na `ekrani-igra.html`). (nastalo prepravkom: da)
Zašto sada ne blokira: `sim/` je jedan deljeni modul u vlasništvu taska 05 koji izvršavaju i telefon i server, pa ovi detalji ne menjaju ugovor ni druge taskove i rešavaju se usput pri pisanju generatora.
Revisit trigger: Implementacija generatora reda kapija u `sim/` (task 05).
```

```
Nalaz: U `docs/ugovor.md` na `0b82a61` (nacrt 5), kod konačnog sata (`final`) polja `winner` i `top` u `hours` mogu se razlikovati i zato što je operater naknadno sakrio igrača, ne samo zato što `top` nije `replay` — dok `docs/dizajn.md` §6 pominje samo razliku zbog `received only`. (nastalo prepravkom: ne — došlo iz novijeg nacrta taska 01)
Zašto sada ne blokira: Panel operatera u tasku 07 već čita i `winner` i `top`; dovoljno je da prikaže oba reda kad se razlikuju (sa `received only` samo kad `top.verify !== "replay"`).
Revisit trigger: Izrada bloka `Hours and winners` u `operator/` (task 07).
```

CONFIRM_READY 02 krug 2

---

## Confirm 02 — krug 3

**Do roka:** 7 h 22 min (nedelja, 2026-12-06 12:00). *(Zabeleženo: 2026-12-06 04:38)*
**Task:** `02-dizajn` · **Opseg:** završni · **Verzija zahteva (stanje):** `eea0662` · **Commit koda:** `32695c1` (`origin/task/02-dizajn`, opseg promena `5d9e59b..32695c1`), provereno uz `docs/ugovor.md` na `0b82a61` (`origin/task/01-arhitektura`) i beleške poslate taskovima 04 i 06 (`9411f27`, `3ca25ba`)
**Provera brojeva:** `node design/check-tuning.mjs` → izlazni kod 0, svih 26 pravila prolazi; `node design/check-tuning.mjs --config 2` → 63 ključa celih brojeva bez duplikata.

### Šta je provereno u krugu 3 (`5d9e59b..32695c1`)

1. **Dve dopune iz kruga 2 (`32695c1`) — zatvoreno i čisto:**
   - `docs/dizajn.md` §1 sada eksplicitno određuje sva tri detalja generatora reda kapija (`firstAtPx` i `everyPx` do donje ivice trake, bez običnih platformi između prilazne i izlaznih platformi, izlazna platforma širine obične platforme na toj visini), usklađeno sa `design/check-tuning.mjs`.
   - `docs/dizajn.md` §6 eksplicitno pokriva i slučaj kada se `winner` i `top` konačnog sata razlikuju zbog naknadnog sakrivanja igrača, uz prikaz oba reda.

2. **Lukine izmene od 04:05 / 04:08 (`3b12b64`) — usklađene u tekstu, HTML-u, slikama i sredstvima:**
   - **Bez dodatnog života:** uklonjen je bedž `+1 life` na `tel-ulaz@2x.png` (`ekrani-igra.html`), uklonjeno je dugme `USE +1 LIFE` na `tel-pad@2x.png` (`ekrani-telefon.html`; ostaju samo `GET REVIVED` uz napomenu za rad bez mreže `No connection` i `Finish round`), uklonjen `+1 life next round` sa `tel-upis@2x.png`, a `docs/dizajn.md` §1, §4 i §10 (nalaz 9) dosledno beleže uklanjanje i prenos izmene ugovora na task 04 (i task 06). Nema preostalih zaostalih referenci na `+1 life` u izmenjenim fajlovima.
   - **Kod za upis od 3 cifre (`bankSymbols: 10`, `0–9`):** `tel-upis@2x.png`, `tablet@2x.png`, `tablet-1440x900@2x.png`, `tablet-tabele@2x.png` i `docs/dizajn.md` §4, §5 i §10 usklađeni su na cifre `0–9` (tastatura 3×4 sa tasterima ~104×60 px ≥ 56 px minimuma dodirne površine); izmena `bankSymbols: 10` preneta je u §10 i na task 04.
   - **Pojednostavljen kraj runde (`tel-kraj@2x.png`):** uklonjen je red sa brojevima po činovima (`By hand / IDE / Air`) iz teksta, HTML-a i slike; ostatak toka posle `POST /api/run` ostao je netaknut.
   - **Ekran štanda u dva pogleda + sekcije kule po JetBrains IDE-ovima:** `tablet@2x.png`, `tablet-1440x900@2x.png` i `tablet-tabele@2x.png` čisto dele ekran na stalnu desnu kolonu (`KODEE JUMP`, QR, `Booth code`) i levu koja se smenjuje na 5 s između `Tower` i `Leaderboard` (u `Leaderboard` staju svih 10 redova sata po 6 cqmin unutar dostupnih 71,6 cqmin bez prelivanja). Svih 10 IDE ikona iz `design/brand/ide/` i svih 6 SVG poza Kodee-ja korišćenih u `ekrani-stand.html` (`jumping`, `waving`, `greeting`, `sitting`, `naughty`, `regular`) prisutni su na disku, a `design/brand/IZVORI.md` beleži zvanične izvore i napomenu za proveru pravila logoa u tasku 09. Svaka sekcija kule nosi i ikonu i ime uz boju, pa boja ne nosi značenje sama.

### Novi nalazi (na izmenjenim delovima `5d9e59b..32695c1` i rubovima regresije)

Nema blokirajućih nalaza ni regresija. Sva tri potrošača (`05`, `07`, `08`) i beleške za izmenu ugovora (`04`, `06`) usklađeni su i spremni za zatvaranje taska `02-dizajn`.

### Predlog za `Deferred` (ne blokira zatvaranje taska 02)

```
Nalaz: U skici `design/ekrani-stand.html` (redovi 436–447), petlja za sekcije kule crta zasebnu `Air` traku i natpis `Air` za svakih 200 linija iznad 2000 (npr. na 2000 i 2200) umesto jedne spojene sekcije `2000+` kako piše tabela u `docs/dizajn.md` §5, a linije mreže `.s-codeax` su fiksne na 12,5% (za 1600). (nastalo prepravkom: da)
Zašto sada ne blokira: `ekrani-stand.html` je statička skica na visini 1600, a ne produkcioni kod; task 07 pravi stvarnu kulu po tabeli iz §5 (`2000 i više → jedna Air sekcija`) i dinamičkoj visini ose.
Revisit trigger: Implementacija dinamičke kule za visine > 1600 / > 2000 u `tablet/` (task 07).
```

CONFIRM_READY 02 krug 3
