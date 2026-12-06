## Za Luku — 2026-12-06 06:30 (task vodi Luka)

**Do roka: 4 h 45 min** (rok je 11:15).

Stanje: `closed` — task 04 je zatvoren posle čistog završnog pregleda (krug 2, `confirm`). Kod je u `main`, commit `97ea51e`.
Od poslednjeg puta:

- Gemini-jeva potvrda: svih devet nalaza iz kruga 1 je zatvoreno, a novih nema.
- Spajanje u `main` po `CLAUDE.md`: proveru nad `97ea51e` (105 testova, tip-provera, lint, gradnja i proba gašenja, 24 od 24) prošao je baš taj commit, koji je potvrđen u `origin/main`.
- C1: vaša proba, „utisak je odličan".
- Lokalno pokretanje bez ijednog podešavanja je provereno (kriterijum 5).
- Ishodi su u `outcome.md`.

Predato tasku 06, u bloku na dnu ovog fajla: nova objava `main`, `kill -9` na serveru i čitanje brojača neslaganja.

Taskovi 05, 06 i 07 grade na `main` (`97ea51e`).

Nema akcije za Luku.

Sledeća kapija: za task 04 nema.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 04-najtanji-put

**Tip:** software
**Status:** closed — 2026-12-06 06:30, kod u `main`, `97ea51e`
**Oznaka:** Deep — okidači: ugovor u upotrebi, veliki domet: prvi kod koji sprovodi ugovor, a `contract/`, interfejs simulacije, tabelu događaja i koren repoa nasleđuju taskovi 05 do 08 (oba pass-a) · istovremeni zahtevi i stanje koje preživljava restart: `POST /api/run` drži I1 i I2, kriterijum 3 (oba) · slab oracle, kasni signal, zavisnost od korisnika: C1 je proba sa ljudima, iPhone nemamo (oba) · tajne i bezbednost, u uskom obliku: `EVENT_SECRET`, ključ prikaza, nadimak kao tekst na stranici za iPad (oba). `decisions.md` nema Lukino odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** Gemini; GPT (Astra) za jedan poziv završnog pregleda, ako ga limit dozvoli
**Autor okvira i plana:** Claude (Fable), 2026-12-06. **Lead od 04:05:** Claude (Opus 5.5); Luka nema više reseta limita, sledeći automatski je u 08:40. **Autor isporuke:** lead (Opus) za kostur, `contract/`, ugovor i `tools/`; nalozi `04-1`, `04-2` i `04-3`: pod-agenti Claude (Opus) iz sesije lead-a, Lukinom odlukom (oko 04:45). Review zato radi Gemini, a GPT završni ako ima poziv. Model svakog izvršioca upisuje se iz primopredaje, da `review` ne radi autor.
**Zamena:** Gemini za GPT — sealed, challenge i falsify; razlog: GPT je blizu limita, ima možda jedan poziv, a limit se vraća u 07:00 (Luka, chat, 2026-12-06 03:34). Sealed pass je stigao sa Janinog računara, commit stanja `1146f01`.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** kostur repoa `hakaton`: `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `nalozi/`, koren (README, podešavanja). `content/` pripada tasku 08. Dopunjeno u `continue 04`, uz Lukine odgovore 2 i 8: `contract/`, `tools/`, `docs/ugovor.md` (verzija 2), `content/kotlin.json` (primer iz ugovora). `deploy/Dockerfile` i dva reda u `deploy/deploy.config.json` čekaju odgovor na pitanje 14.
**Zavisi od:** 01 (arhitektura i ugovor) i 03 (server), oba zatvorena · **Blokira:** izradu u 05, 06 i 07
**Stanje zavisnosti (04:10):** 01 je zatvoren, ugovor je u `main` (`0b82a61`). 03 nije zatvoren: `review, krug 3`, kod `92b6cfd`; `deploy/` još nije u `main`, pa ga ova grana uzima spajanjem `origin/task/03-server`. Luka je odlučio da 04 ide uporedo.
**Sesija za slanje:** ne kao celina — sesije po nalozima se ne šalju; lead-ova sesija je rezervni kandidat
**Next step:** nema — task je zatvoren (2026-12-06 06:30), kod je u `main` (`97ea51e`). Provere na serveru su predate tasku 06, u bloku na dnu ovog fajla. Ishodi su u `outcome.md`.

### Aktivirani elementi

*Upisao `reveal 04`, 2026-12-06 02:44, iz okidača koje imenuju sealed pass-ovi (Claude i Gemini). Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-06, oba pass-a |
| Luka odobrava okvir | Deep, uvek | da — 2026-12-06 03:34, chat uz `continue 04`: „A - prihvatam, uz napomenu iz pitanja 6" (`Relayed human input`) |
| Plan sa fazama (ugovori, invarijante, testovi, puštanje i vraćanje, checkpoint-i, rizici), pa `challenge 04` → model koji nije pisao plan | događaj: isporuka je softver i ima faze | da — plan 2026-12-06 03:40; `challenge 04` (Gemini) 03:56: devet nalaza, sedam high; svi primenjeni 04:10 |
| Falsifier u zasebnom pozivu: `falsify 04`. Sme da teče dok lead pravi kostur | okidači: tajne i bezbednost, uski oblik (oba); istovremeni zahtevi (oba) | da — `falsify 04` (Gemini) 03:58: šest scenarija; primenjeni 04:10, dva dela osporena sa razlogom (`claude-pass.md`) |
| Review, fokus ugovor i invarijante: I1, I2, I3, I8, vlasništvo foldera, i tabela „urađeno · isečeno · još nije urađeno" po odeljku ugovora | okidač: ugovor u upotrebi, veliki domet (oba) | da — krug 1: 05:30, Gemini, poziv A, obrađen 05:45; krug 2 (`confirm`) čist, 05:48 |
| Review, fokus bezbednost i ispravnost podataka, u zasebnom pozivu | okidači: istovremeni zahtevi (oba); tajne i bezbednost (oba) | da — krug 1: 05:29, Gemini, poziv B, obrađen 05:45; krug 2 (`confirm`) čist, 05:48 |
| Kapija puštanja: Luka odobrava prvu objavu pravog koda na javnu adresu, i trenutak od kog taskovi 05, 06 i 07 grade na ovom kodu | okidači: ugovor u upotrebi, istovremeni zahtevi, bezbednost | unapred odobreno, Lukini odgovori 5, 7 i 9: kostur sme na javnu adresu; 05, 06 i 07 kreću kad provere 2 i 3 prođu tamo. Objavu spojenog koda Luka potvrđuje u fazi 2 |
| Checkpoint-i u pet polja na granicama rizika: kostur u kontejneru i na javnoj adresi · poklapanje simulacije · C1 | okidač: slab oracle, kasni signal (oba) | upisani K-A, K-B, K-C i C1; ishodi čekaju |
| Rani prototip: vođenje palcem na telefonu, samo klijent, pre spajanja | okidač: kasni signal (Claude; Gemini traži rani prototip sa Lukom) | ne radi se — Lukina odluka, 2026-12-06 03:34, odgovor 6: bez formalnog merenja; nas troje dajemo povratnu reč kad probamo |
| Checkpoint „prva stvarna upotreba": tri telefona preko javne adrese (C1 iz `00-init/task.md`) | okidači: slab oracle, zavisnost od korisnika (oba) | upisan kao C1, bez formalnog merenja |
| Izvršena proba `node:sqlite` u kontejneru sa ograničenjima iz `deploy/compose.yml`, u okviru provere kostura | napomena u Gemini-jevom pass-u. Dokumentacija je proverena u tasku 01, pa ovde ostaje samo proba | deo checkpoint-a K-A |
| Provera da izvršilac može doslovno da izvrši svoj nalog | događaj: isporuka sadrži uputstva za ljude i agente (Claude) | delom — 2026-12-06 04:26: komande provere sva tri naloga prolaze na kosturu (`e3a016c`). Doslovno izvršenje pokazuju primopredaje |
| Provere za kriterijume 2 i 3 piše model koji nije pisao server | događaj: izrada sa čvrstom proverom | plan: piše lead (Fable) u `tools/`, a server piše izvršilac naloga `04-2`. Ako server piše isti model, provere otkaza piše reviewer u `review 04` |

*Falsifier: `zaseban poziv` (okidač bezbednost).*

*Nije aktivirano:* `recommend` (nijedan pass ne imenuje više razumnih alternativa) · unakrsno ispitivanje (u poređenju pass-ova nema materijalnog neslaganja) · deep research · teach-back · provera migracije i zastarevanja.

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Jedan put koji radi od početka do kraja, na javnoj adresi: telefon otvori igru, odigra rundu golog skakača, runda stigne na server, server je obradi onako kako je odlučio task 01, sačuva je, a stranica za iPad je prikaže. Ovo je prvi task izrade (pravilo 2): spaja arhitekturu i server pre nego što se gradi dubina.

### Acceptance kriterijumi

1. Na javnoj HTTPS adresi telefon otvori igru i odigra rundu, bez instalacije i bez naloga. Goli skakač: pravougaonici, platforme iz semena, vođenje palcem, pad je kraj.
2. Rezultat runde na serveru je isti kao na telefonu, onako kako propisuje `docs/arhitektura.md`. Test: 20 snimljenih rundi, 20 poklapanja.
3. Posle `kill -9` procesa servera i ponovnog pokretanja, rezultat je i dalje na stranici za iPad.
4. Kod poštuje `docs/ugovor.md` i vlasništvo foldera. Svako odstupanje je zapisano na kartici i vraćeno tasku 01, a ne rešeno u hodu.
5. Isti kod se pokreće lokalno jednom komandom; komanda piše u README.
6. Checkpoint C1 iz `00-init/task.md`: troje nas je odigralo sa svojih telefona. Poželjno, a ne uslov: dvoje ljudi iz drugih timova krene da igra za manje od 5 s; ako ih nema, važi proba tima sa zapisom. Ishod je upisan.

### Non-goals

Kapije, roj, moći, izgled, sadržaj na kraju runde, oživljavanje, upis, tabela po satu, rad bez mreže, panel operatera (samo kostur stranice).

### Provera (oracle)

Test poklapanja (kriterijum 2) · skripta gašenja i restarta (kriterijum 3) · ručna proba sa tri telefona i dva stranca (kriterijum 6).

### Faze

1. Lead piše tri naloga u `nalozi/`, po ugovoru iz taska 01.
2. Uporedo, na grani taska, svako u svojim folderima: Luka `sim/` i `client/`; kaludev `server/`; Jana `tablet/` i `operator/`, kostur koji čita podatke za iPad.
3. Spajanje, provere 2 i 3, pa C1.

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
| Javna HTTPS adresa i slanje verzije jednom komandom | referenced but unavailable — nastaju u tasku 03 |
| Da li se skakač razume za 5 s i dobro vodi palcem | unknown — meri C1 |
| Jana i kaludev rade po nalogu (`DIRECT nalog`) na grani taska | pravilo repoa (`CLAUDE.md`, „Rad po nalogu") |

---

## Plan

*Autor plana: Claude (Fable), 2026-12-06 03:40. Radi se po ugovoru iz `main`, nacrt 5, commit `0b82a61`; ovaj plan ga podiže na verziju 2. `challenge 04` i `falsify 04` radi Gemini. Završni review pokriva ugovore između faza i acceptance, i samo on zatvara task.*

### Šta je odlučeno pre plana

- **Luka (chat, 03:34; doslovno u „Relayed human input"):** okvir prihvaćen · ugovor, verzija 2, sve tri izmene, kod granice poteza opcija (a) · kostur ide prvi · taskovi 05, 06 i 07 smeju da krenu sa grane taska 04 čim provere 2 i 3 prođu na javnoj adresi · kaludev sme da objavljuje granu taska 04 · C1 je bez formalnog merenja: nas troje probamo i kažemo šta smo videli · `challenge` i `falsify` radi Gemini, a GPT ima možda jedan poziv do 07:00.
- **Lead (lako se vraća):** `POST /api/pos` ne ulazi · `sim/` usvaja skalu taska 02 · mrežni kod klijenta ide u `client/src/net/` · ključ prikaza je prva 32 heksadecimalna znaka `HMAC-SHA256(EVENT_SECRET, "display-key:v1")`, a opcioni `DISPLAY_KEY` ga zamenjuje ako zatreba hitna promena · provere za kriterijume 2 i 3 piše lead u `tools/`, jer GPT nema poziva za to; provere otkaza dodaje reviewer.

### Rez po odeljku ugovora

Tri stanja: **urađeno** · **isečeno** onako kako ugovor dozvoljava (odeljak 13) · **još nije**, uz task koji to radi. „Još nije" nije odstupanje. Sve što bi bilo urađeno drugačije od ugovora ide na karticu.

| Odeljak ugovora | U tasku 04 |
|---|---|
| 1. Opšta pravila | Urađeno: tri zaglavlja na svakom odgovoru pod `/api`, oblik greške, granice veličine i koraka, ključ radnje i redosled obrade za `run`, učestalost runde po igraču |
| 2. Igrač | Urađeno: identitet i nadimak nastaju na telefonu, server ih upoznaje iz prve runde. Još nije: `POST /api/player` (06) |
| 3. Opis runde | Urađeno: `GET /api/round` sa potpisom, `config_issued` i `pack_seen` pre izdavanja (ugovor, verzija 3: polja `lives` nema); paket na `/content/{packId}.{packHash}.json` |
| 4. Runda | Urađeno: `POST /api/run` za rundu iste verzije, ponavljanje na serveru, `mismatch`, isti ključ najviše jednom, 409 za drugo telo; runda druge verzije se potvrđuje kao `none`; `late`; pravila tabele sata 1 do 4 i 6. Još nije: potezi POWER (05) i CONTINUE (06). Do tada ih server odbija sa 400 `invalid`, ali samo u rundi iste verzije simulacije; runda druge verzije se ne tumači i potvrđuje se kao `none`. Runda koja se završi na granici koraka ili poteza ima `alive: true` i prima se; `GET /api/table` i sakrivanje (06). `hour_final` je urađen u nalogu `04-2` |
| 5. Položaj za kulu | Još nije (06). `tower` je prazan |
| 6. Sloj za salu | Isečeno: `reviveEnabled: false`, `bankRequired: false` |
| 7. Stranica za iPad | Urađeno: `GET /api/tablet` uz ključ prikaza; `table` i `record` su pravi, `tower` i `recruiters` prazni, `bank.code` je `null` |
| 8. Panel operatera | Urađeno samo: `GET /api/op/state` uz ključ operatera, sa pravim `tabletUrl`, `server` i brojačem `mismatches`. Ostalo još nije (07, 06) |
| 9. Paket | Urađeno: `content/kotlin.json` je primer iz ugovora, dok ga task 08 ne zameni; Jana to zna pre nego što fajl uđe |
| 10. Simulacija | Urađeno: ceo interfejs. Pravila su golog skakača |
| 11. Čuvanje na telefonu | Urađeno: `game.player` pod bravom, `game.nick`, `game.round`, `game.pack.*`, `game.cmd.run:*`, `game.displayKey`, `game.opKey`. Isečeno: `game.frozen.*`, `game.life.*` |
| 12. Server iznutra | Urađeno: tabela događaja po ugovoru; događaji `server_started`, `config_issued`, `pack_seen`, `run_accepted`; `/healthz`; `FAULT_EXIT_AFTER_COMMIT`. Još nije: izvoz i `FAULT_DROP_AFTER_COMMIT` (06) |

Za odeljke 7 i 8: odgovor ima sva polja iz ugovora; ono što još nije urađeno vraća praznu vrednost (`tower: []`, `recruiters: []`, `bank.code: null`, brojači 0). `hour.label` je u zoni `Europe/Belgrade`.

Invarijante koje ovaj kod sprovodi: I1, I2, I3, I4, I5, I6, I7, I8, I10. I7 se ovde odnosi na čuvanje na telefonu: svaki pristup `localStorage`-u ima rezervu u memoriji, a igrač tada vidi „Ne zatvaraj stranicu dok se rezultat ne pošalje". I9 nije u obimu.

### Ugovor, verzija 2

Menja lead, u `docs/ugovor.md` i `contract/`, sa redom u dnevniku izmena. Oblik postojećih poruka se ne menja.

1. `/healthz` dobija polje `commit`: vrednost promenljive `APP_VERSION`, koju image dobija pri gradnji. Razlog: alat za objavu taska 03 prihvata verziju tek kad javna adresa javi baš taj commit; bez polja zna samo da adresa odgovara. Isto polje treba i ovom tasku, da svaka provera na javnoj adresi kaže koji commit je proverila.
2. `index.html`, `sw.js` i stranice `/tablet/` i `/operator/` nose `Cache-Control: no-cache`. Ostali statički fajlovi imaju heš u imenu.
3. Snimač poteza upisuje najviše jedan potez MOVE na šest koraka. Granica od 6000 poteza ostaje. Simulacija u igri dobija iste poteze koji se šalju serveru, pa telefon i server računaju isto.

### Faze

**Faza 0 — kostur (lead).** Teče dok Gemini radi `challenge` i `falsify`; tako je Luka odobrio okvir. Nalozi ne kreću dok nalazi nisu rešeni.

1. Grana `task/04-najtanji-put` od svežeg `origin/main`, u worktree-u `hakaton-wt/04-najtanji-put`.
2. Koren: npm radni prostori `contract/`, `sim/`, `server/`, `client/`, `tablet/`, `operator/`, `tools/`; sve zavisnosti i lockfile; `.gitattributes` sa `eol=lf`, da otisak paketa bude isti na Windows-u i na serveru; komande `npm run dev`, `npm run build`, `npm start`, `npm test`; README.
3. Ugovor, verzija 2, i `contract/`: `CONTRACT_VERSION = 2`, opisi poruka za pet putanja (`/healthz`, `GET /api/round`, `POST /api/run`, `GET /api/tablet`, `GET /api/op/state`), telo greške i paket; granice kao konstante; jedna funkcija za kanonski JSON (rekurzivno sortirani ključevi), koju koriste i `configHash` i poređenje tela za 409.
4. `sim/` sa celim interfejsom i telom golog skakača, u celim brojevima, pa `replay` radi i testovi servera ne čekaju nalog `04-1`; `server/` koji služi tri stranice, `/content/`, `/healthz` i upisuje `server_started` u `events.sqlite` po šemi iz odeljka 12; `client/index.html`, `client/src/main.ts` i `client/src/net/index.ts` sa zamrznutim potpisima i privremenim telom; prazne stranice u `tablet/` i `operator/`; `content/kotlin.json`.
5. `deploy/Dockerfile` za pravu igru (bazni image `node:22.23.5-alpine`, isti kao kontejner za kopije; `ARG VERSION` → `ENV APP_VERSION`; `HEALTHCHECK` na `/healthz`; korisnik `node`, `PORT=8080`, `DATA_DIR=/data`), tri polja u `deploy/deploy.config.json` (`dockerfile`, `healthPath: "/healthz"`, `versionField: "commit"`) i red `PUBLIC_URL=` u `deploy/.env.example`, kako `deploy/README.md` taska 03 sam predviđa. Folder `deploy/` dolazi spajanjem `origin/main` kad se task 03 zatvori; ako do tada nije zatvoren, spajanjem `origin/task/03-server`.
6. Checkpoint K-A, lokalno. Zatim tri naloga u `nalozi/`. Pre slanja lead na kosturu pokreće komandu provere iz svakog naloga, da se vidi da nalog može da se izvrši doslovno.
7. Checkpoint K-B, na javnoj adresi. Objavu radi kaludev. Teče uporedo sa nalozima i ne zadržava ih.

**Faza 1 — tri naloga uporedo.** Svaki izvršilac radi na grani taska, samo u svojim folderima, i ne menja koren ni lockfile. Kome treba nova zavisnost, javlja lead-u. Pre push-a `git pull --rebase`; bez `--force`.

| Nalog | Folderi | Šta isporučuje | Provera koju izvršilac sam pokreće |
|---|---|---|---|
| `04-1` igra | `sim/`, `client/src/game/`, `client/src/ui/` | Goli skakač po pravilima za `sim/` iz arhitekture: platforme iz semena, MOVE po skali taska 02, pad je kraj. Petlja sa stalnim korakom, snimač poteza po izmeni 3, crtanje pravougaonicima, start jednim dodirom, ekran kraja sa stanjem slanja | `npm test -w sim`: isti ulaz daje isti otisak; jedan promenjen potez menja ishod; igranje korak po korak i `replay` daju isto; `restore` daje isto; lint zabranjuje sat, slučajnost i razlomke |
| `04-2` server | `server/`, `client/src/net/` | Tabela događaja na `node:sqlite` sa tri operacije; redosled obrade komande; `GET /api/round`, `POST /api/run`, `GET /api/tablet`, `GET /api/op/state`, `/healthz`; statičke stranice sa zaglavljima iz izmene 2; provera nadimka; odbijanje pokretanja sa podrazumevanim tajnama kad je `NODE_ENV=production`. U `client/src/net/`: identitet, opis runde, slanje runde sa čuvanjem i ponavljanjem po pravilu telefona | `npm test -w server`: isti ključ i isto telo daju isti ishod i jedan događaj; drugo telo daje 409; lažna visina daje serverovu visinu i `mismatch`; loš potpis 422; preveliko telo 413; stanje posle ponovnog čitanja tabele je isto |
| `04-3` iPad i panel | `tablet/`, `operator/` | Stranica za iPad: ključ iz `#k=`, čitanje jednom u sekundi, tabela i rekord, oznaka kad veze nema, nikad prazna. Kostur panela: polje za ključ i veza ka stranici za iPad iz `GET /api/op/state` | Test: nadimak sa HTML-om se prikaže kao tekst; stranica radi nad primerom iz ugovora |

Svaki nalog nosi: commit ugovora, svoje foldere, komandu za pokretanje, proveru, i šta ne dira. Primopredaja navodi reviziju naloga, commit koda, ishod provere i model koji je radio. Ko izvršava naloge `04-2` i `04-3` odlučuje se kad budu spremni: Jana i kaludev ako su slobodni, inače Luka u dva worktree-a.

**Dopune naloga posle challenge-a i falsifier-a** (2026-12-06 04:10; odgovor po nalazu je u `claude-pass.md`):

- **Svi nalozi:** `CONTRACT_VERSION`, granice i tipovi se uvoze iz `contract/`, nikad se ne kucaju. Interfejs `client/src/net/index.ts` je zamrznut u fazi 0; ko mora da ga menja, javlja lead-u.
- **`04-1`:** u `sim/` ide samo izlaz snimača (`Input[]` za taj korak), nikad položaj palca · korak petlje je ograničen na najviše 100 ms po sličici, pa skrivena kartica pauzira igru umesto da preskoči · vođenje po zapisu taska 02: relativno prevlačenje u donjoj polovini ekrana, zid na ivicama · runda se završava na padu, na 36.000 koraka ili na 6000 poteza · testovi na granicama: `steps` 36.000 (`alive: true`), 6000 poteza, potez na koraku 0 i na `steps - 1`, `restore` na sredini · zlatni test snimljene runde sa otiscima na svakih 600 koraka, pre i posle sudara, koji pada kad se otisak promeni, a `SIM_VERSION` ne · lint u `sim/` zabranjuje `Math.*` osim `imul`, `clz32`, `abs`, `min`, `max`, zatim `**`, decimalne literale, `Date`, `performance`, i operator `/` van funkcije `idiv` · stranica `/check`: ponovi snimljenu rundu i pokaže otisak pored očekivanog.
- **`04-2`:** obrada komande između koraka 3 i 7 nema nijedan `await`; stanje se menja samo kroz `applyEvent(state, event)`, koju zovu i start i živa obrada · `bodyLimit` po putanji (128 KB za `run`, 2 KB za ostalo) · ključ operatera i ključ prikaza se porede kroz `timingSafeEqual` · produkcija odbija start bez `OPERATOR_KEY`, `EVENT_SECRET` i `https://` adrese u `PUBLIC_URL` · `tabletUrl` i `joinUrl` dolaze iz `PUBLIC_URL`, nikad iz zaglavlja `Host`. Testovi: dva ista `POST /api/run` istovremeno, i sa drugim redom ključeva → oba 200, jedan događaj · isti `runId` sa izmenjenim poljem → 409 · stanje pre i posle ponovnog čitanja baze je isto, uključujući drugu rundu istog igrača sa drugim nadimkom (nadimak se ne menja) · telo od 200 KB → 413 · `POWER` u rundi iste verzije → 400, u rundi druge verzije → 200 `none` · bez ključa → 401 sa `no-store` · ključ prikaza je isti posle restarta i nije `EVENT_SECRET` · u `client/src/net/`: `localStorage` koji baca grešku → runda se i dalje šalje iz memorije; odgovor 200 ili 403 bez `X-Contract-Version` je greška mreže i ne briše sačuvanu rundu.
- **`04-3`:** stranica za iPad posle čitanja `#k=` briše ga iz adrese (`history.replaceState`) · odgovor bez `X-Contract-Version` znači „nema veze", nikad prazan ekran · test sa odgovorom 502 u HTML-u.

**Faza 2 — spajanje i provere.** Lead spaja, pokreće sve testove, pa provere iz `tools/`. Checkpoint K-C. Zatim kapija puštanja: Luka kaže „objavi", kaludev objavljuje granu, i provere 2 i 3 se ponavljaju na javnoj adresi. Od tog trenutka taskovi 05, 06 i 07 smeju da krenu sa ove grane.

**Faza 3 — proba tima i završni review.** C1 i review teku uporedo.

### Provere i ko ih piše

- **Izvršilac naloga** piše testove iz tabele iznad i potvrđuje da padaju iz očekivanog razloga pre nego što kod postoji.
- **Lead, u `tools/`:**
  - `tools/match` (kriterijum 2): Playwright vodi pravog klijenta u Chromium-u i WebKit-u, u dva ritma crtanja, i šalje runde pravom serveru. Prolaz: svaka runda ima `verify: "replay"`, `mismatch: false`, `onTable: true`. Dve kontrole moraju da padnu: runda sa jednim promenjenim potezom i runda sa lažnom visinom dobijaju `mismatch: true`. Automatski deo je 20 rundi: deset iz Chromium-a i deset iz WebKit-a, svaka sa svojim `playerId`, visinom većom od nule i bar deset poteza; bar jedna runda ima pomeraje palca gušće od jednog na šest koraka. Uz to bar četiri runde sa naših telefona preko javne adrese, i stranica `/check` u Safari-ju na Mac mini-ju i na kaludev-ovom MacBook-u.
  - `tools/kill` (kriterijum 3), dva režima. **Lokalni:** kontejner sa ograničenjima iz `deploy/compose.yml`; runda je potvrđena, proces `node` dobija `kill -9`, kontejner se sam vrati, runda je i dalje u `GET /api/tablet`; jednom i sa `FAULT_EXIT_AFTER_COMMIT=1`: potvrda ne stigne, isti zahtev posle povratka dobija 200, i u tabeli je jedan događaj; zatim `deploy/backup/backup.js --once` i `inspect.js` nad istim volumenom. **Javni:** samo `kill -9` procesa `node` preko ssh-a, bez probnih promenljivih; ključ prikaza se čita iz promenljive okruženja na laptopu, nikad iz argumenta komande.
- **Reviewer** u `review 04` dodaje provere otkaza koje lead nije napisao.
- **Šta svi testovi drže stalnim, i najmanji test koji to menja:** engine (zato WebKit i Safari) · ritam crtanja (zato dva ritma) · sat (testovi servera dobijaju sat spolja; jedna runda na granici sata) · kraj reda u fajlu paketa (zato `.gitattributes`) · težinu i paket: jedan `config` i jedan paket, i to ostaje tako do taska 05.

### Puštanje i vraćanje

- Objava: `node deploy/deploy.mjs`, kaludev, sa grane taska. Pre prve objave igre `--drill-health-path`, kako traži `deploy/README.md`. U `/srv/hakaton/.env` idu `OPERATOR_KEY` i `EVENT_SECRET`; `EVENT_SECRET` se posle toga ne menja.
- Vraćanje: `node deploy/rollback.mjs` vraća prethodnu verziju; podatke ne dira.
- Podaci: jedan fajl, `/data/events.sqlite`, sa šemom iz odeljka 12 ugovora od prve objave kostura. Kostur upisuje samo `server_started`, događaj koji ugovor već poznaje, pa task 06 ne menja format. Žurnal je podrazumevani (`DELETE`), uz `synchronous = FULL`.
- Pre K-B: u `/srv/hakaton/.env` idu i `PUBLIC_URL=https://hakaton.autoservisx.rs`; Cloudflare pravilo Full strict za naše ime, kako traži `deploy/README.md`. Server pod `NODE_ENV=production` odbija start bez `OPERATOR_KEY`, `EVENT_SECRET` i `https://` adrese u `PUBLIC_URL`.
- Adresa stranice za iPad nosi ključ. Ne lepi se u chat, repo ni stanje.

### Otvoreni rizici

- **R1.** `node:sqlite` ne radi u kontejneru sa korenom samo za čitanje. Hvata K-A. Izlaz: dnevnik u fajlu iza iste tri operacije.
- **R2.** Gradnja image-a na serveru sa produkcijom troši memoriju; alat taska 03 odbija ispod praga. Hvata K-B. Izlaz: gradnja preko GitHub Actions, koju plan taska 03 već opisuje.
- **R3.** Deset poteza u sekundi daje trzavo vođenje. Hvata proba tima. Izlaz: opcija (b) iz odluke B.3, upisana u „Deferred".
- **R4.** Jana ili kaludev nisu slobodni kad nalozi stignu. Izlaz: naloge pokreće Luka.
- **R5.** Tri izvršioca na jednoj grani. Ublaženo: folderi se ne preklapaju, koren je zaključan.
- **R6.** Task 03 nije zatvoren, pa `deploy/` nije u `main`. Izlaz je u fazi 0, korak 5.
- **R7.** Vreme, niže.

### Vremena

Procene, nisu merene. Faza 0 počinje oko 03:45, pola sata kasnije nego u framing diff-u.

| Korak | Kraj |
|---|---|
| Faza 0 do K-A i nalozi napisani; `challenge` i `falsify` primenjeni | 04:35 |
| Faza 1 | 05:35 |
| Faza 2: spajanje, objava, provere 2 i 3 na javnoj adresi | 06:05 |
| Faza 3: review i proba tima | 06:40 |

Taskovi 05, 06 i 07 kreću oko 06:05 i imaju oko 2 h 55 min do 09:00.

---

## Checkpoints

*Aktivirano: slab oracle i kasni signal. Ishod upisuje lead.*

```
K-A — kostur u lokalnom kontejneru (faza 0)
Granica rizika: gradnja, kontejner i SQLite prvi put rade zajedno.
Šta mora da važi: image se gradi iz `git archive HEAD` sa `deploy/Dockerfile`, bez lokalnih `node_modules`; kontejner radi pod ograničenjima iz `deploy/compose.yml` (koren samo za čitanje, korisnik `node`, 256 MB, pola jezgra); `/healthz` vraća `ok: true` i `commit` jednak doslovno vrednosti `--build-arg VERSION`; upis u `events.sqlite` na volumenu preživi `kill -9` procesa; `backup.js --once` i `inspect.js` prolaze nad tom bazom; zabeleženo je trajanje `replay` za 36.000 koraka i 6000 poteza unutar kontejnera; `npm start` bez ijedne promenljive služi sve tri stranice i `/api` na jednom portu (kriterijum 5).
Oracle / provera: komande u `tools/kill` (lokalni režim) i jedna komanda merenja; izlaz se lepi na karticu.
+Ishod:
```

```
K-B — kostur na javnoj adresi (faza 0, uporedo sa nalozima)
Granica rizika: spoj taskova 03 i 04: alat za objavu, Caddy, Cloudflare.
Šta mora da važi: `node deploy/deploy.mjs` prihvata kostur; `https://hakaton.autoservisx.rs/healthz` javlja njegov commit; telefon i stranica za iPad dobiju odgovor sa zaglavljem `X-Contract-Version`; `index.html` stiže sa `no-cache`; upis preživi `kill -9` na serveru; postojeći servisi prolaze `check-existing`.
Oracle / provera: izlaz alata za objavu i tri zahteva spolja.
Uslov za stop ili rollback: `node deploy/rollback.mjs` vraća probu. Ako objava ne prođe za 30 minuta, lead i kaludev rade samo na tome; nalozi teku dalje.
Ishod: PROŠAO — objavio kaludev, posle 05:15; `/healthz` na javnoj adresi vraća `commit` `93daa82` i `contractVersion` 3 (lead proverio spolja, 05:38); `tools/match` na javnoj adresi 20 od 20 (05:40). `kill -9` na serveru: predato tasku 06.
```

```
K-C — poklapanje simulacije (faza 2)
Granica rizika: telefon i server računaju različito.
Šta mora da važi: `tools/match` prolazi u Chromium-u i WebKit-u, u oba ritma; obe kontrole padaju; brojač `mismatches` je 0 posle rundi sa telefona i iz Safari-ja.
Oracle / provera: izlaz `tools/match` i `GET /api/op/state`.
Uslov za stop ili rollback: neslaganje se popravlja pre objave. Rezervni režim ne postoji, pa bez poklapanja nema tvrdnje „server sam računa rezultat".
Ishod: lokalno PROŠAO — 2026-12-06 05:00, `node tools/match.mjs` nad image-om `2de3392` u kontejneru sa ograničenjima servera: 20 od 20 rundi (10 Chromium, 10 WebKit; jedna od 36.000 koraka i 6000 poteza) sa `verify: "replay"`, `mismatch: false`, `onTable: true`; Node daje isti otisak kao browser; obe kontrole padaju. Kriterijum 3 lokalno: `node tools/kill.mjs --local` nad `bb99d10`, prava runda na stranici za iPad posle tri `kill -9`, i proba sa `FAULT_EXIT_AFTER_COMMIT` (jedna runda, isti ishod). Na javnoj adresi PROŠAO — 05:40, `node tools/match.mjs --base https://hakaton.autoservisx.rs` nad `93daa82`: 20 od 20 rundi i obe kontrole, kroz Cloudflare i Caddy. Tvrdnja je sužena po nalazu A3: automatski deo dokazuje simulaciju i server; pravog klijenta dokazuju runde sa telefona (C1) i brojač neslaganja 0 na panelu. Safari (`/check`): čeka se.
```

```
C1 — proba tima (faza 3; iz `00-init/task.md`, izmenjen Lukinom odlukom 2026-12-06 03:34)
Granica rizika: gradimo dubinu na igri koja se loše vodi palcem.
Šta mora da važi: nas troje je odigralo preko javne adrese, svako na svom telefonu, i svako je rekao šta je video. Formalnog merenja nema.
Oracle / provera: tri kratke izjave, zapisane ovde.
Uslov za stop ili rollback: ako vođenje deluje trzavo ili kasni, prvo se gleda opcija (b) iz „Deferred".
Ishod: PROŠAO — 2026-12-06 oko 06:15, Luka u chatu: „Probali smo svi da igramo i utisak je odlican". Troje je igralo na javnoj adresi; pojedinačne rečenice nisu zapisane. Vođenje palcem: bez primedbe, pa opcija (b) iz Deferred ostaje zatvorena.
```

---

## Review

Opseg: završni
Review krug: 2
Krug 1: 2026-12-06 05:29 i 05:30, Gemini, pozivi A i B. Dva high, četiri medium, tri low; sedam primenjeno, dva low u Deferred (`claude-pass.md`, „Apply — 04, krug 1"). Kod posle ispravki: `fec7dd0`.
Krug 2: `confirm 04` → Gemini, nad `fec7dd0`: da li su nalazi kruga 1 zatvoreni, i da li ispravke unose nov problem.
Reviewer: Gemini (zamena za GPT, Lukina odluka 03:34). Autor isporuke je Claude (Opus): lead i tri pod-agenta.
Predmet: grana `task/04-najtanji-put`, commit `93daa82`, razlika prema `main` (`0b82a61`). `deploy/` je kod taska 03 spojen sa njegove grane; od toga je predmet samo `deploy/Dockerfile`, `deploy/deploy.config.json` i `deploy/.env.example`. Primopredaje i ishodi provera: `claude-pass.md`, odeljak „Faza 1 i 2". Ponavljanje: `npm ci`, `npm test`, `npm run check`, `npm run lint`; `node tools/kill.mjs --local` (traži Docker); `node tools/match.mjs --base <adresa servera>`.
Fokus, poziv A — ugovor i invarijante: I1, I2, I3, I6, I8, I10 prema `docs/arhitektura.md`; da li kod sprovodi `docs/ugovor.md`, verzija 3, i tabelu „Rez po odeljku ugovora" iz plana; vlasništvo foldera; interfejs `client/src/net/` prema `client/src/game/` i `ui/`; poklapanje telefona i servera, sa snimačem poteza.
Fokus, poziv B — bezbednost i ispravnost podataka: ključ operatera i ključ prikaza (poređenje, izvođenje, gde se pojavljuju); granice ulaza i redosled obrade komande; isti ključ najviše jednom, i pri istovremenim zahtevima; stanje samo kroz `applyEvent`; trajni upis; odbijanje starta u produkciji; nadimak kao tekst; `#k=` na stranici za iPad.
Provere otkaza: reviewer sme da doda testove otkaza (`server/test/review-*.test.ts`, `client/test/review-*.test.ts`). Ne commit-uje ih; to radi lead.
Van opsega ovog kruga: provere na javnoj adresi (kriterijum 1, kriterijum 3 na serveru, kriterijum 6) i C1. Teku uporedo, a ishod upisuje lead.
Prepravka materijalna: da — redosled obrade komande na serveru i pravilo potvrde na telefonu
Krug 2 (`confirm`, Gemini, 05:48): svih devet nalaza zatvoreno, novih nema. Završni pregled je čist; task se zatvara.

---

## Deferred

*(Svaka stavka mora imati revisit trigger.)*

```
Nalaz: granica od 6000 poteza. Izabrana je opcija (a): snimač upisuje najviše jedan potez MOVE na šest koraka, to jest deset u sekundi. Opcija (b) je odložena: granica raste na 36.000 poteza, oko 580 KB po rundi, uz izmenu ugovora i granice veličine zahteva na serveru.
Zašto sada ne blokira: Lukina odluka B.3, 2026-12-06 03:34: „moze a, samo zabelezi negde da se vratimo na b ako bude potrebe". Uz (a) cela dozvoljena runda staje u granicu.
Revisit trigger: u probi tima (C1) vođenje deluje trzavo ili kasni za palcem. Tada lead vraća Luki opciju (b) sa brojevima: veličina zahteva, trajanje ponavljanja na serveru. Drugi okidač (challenge, N9): taskovi 05 i 06 dodaju poteze POWER i CONTINUE, koji dele isti budžet od 6000 poteza; ako runda duga deset minuta tada udari u granicu poteza pre granice koraka, vraća se isto pitanje.
```

---


```
Nalaz: pretraga tajni (`deploy/scan-secrets.mjs`, task 03) ne hvata ključ prikaza u adresi (`#k=`) ni u zaglavlju `X-Display-Key` (falsifier, scenario 1).
Zašto sada ne blokira: ključ prikaza u tasku 04 otvara samo ono što piše na ekranu iPad-a. Ispravka jeste jedan red (`k` u obrascu `token-in-url`), ali bi razvojni ključ, koji lokalni server ispisuje u terminalu, postao lažan nalaz u zapisima sesija. Luka je tražio ispravku samo ako nema šanse za regresiju (chat, oko 04:45). Ublaženo: stranica za iPad briše `#k=` iz adrese, a `DISPLAY_KEY` menja ključ bez diranja `EVENT_SECRET`.
Revisit trigger: (1) task 09 pre slanja sesija pušta pretragu nad zapisima: tada ide ispravka, zajedno sa hešom razvojnog ključa u `deploy/revoked.sha256`, pa se on prijavljuje, ali na njemu ne pada; (2) task 06 stavi kod za upis u `/api/tablet`.
```


```
Nalaz: nadimak od samih razmaka prolazi; opseg ćirilice u obrascu nadimka uključuje kombinujuće znake (review 04, krug 1, A5(2), low).
Zašto sada ne blokira: nadimak se svuda prikazuje samo kao tekst (I8); telefon sam pravi nadimak oblika Kodee-4821, a promena nadimka (`POST /api/player`) je task 06.
Revisit trigger: task 06 uvodi `POST /api/player`; tada obrazac traži bar jedan znak koji nije razmak, bez kombinujućih znakova.
```

```
Nalaz: kad telefon ne može da čuva podatke i nema mreže, dodir na „nova runda" vodi na ekran „Nema veze", čiji dodir učitava stranicu ponovo i briše nepotvrđenu rundu iz memorije (review 04, krug 1, A5(3), low).
Zašto sada ne blokira: tri uslova odjednom (privatni režim ili pun disk, bez mreže, dodir); igrač je već video poruku da ne zatvara stranicu.
Revisit trigger: task 05 menja ekrane kraja runde, ili task 06 menja `client/src/net/`.
```

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

- 2026-12-06 02:29, chat (ova sesija): „sealed 04". Kapija je stigla pre nego što su taskovi 01 i 03 zatvoreni. Na kartici taska 01 stoji Lukina odluka: „`sealed 04` kreće uporedo sa krugom 3 (oko 02:28)".
- 2026-12-06 02:40, chat (ova sesija): „reveal 04; Nisam preneo tasku 01 nista, jel ima potrebe sad to da uradim?" Odgovor lead-a je u odluci B na kartici.
- 2026-12-06 03:34, chat (ova sesija), uz kapiju `continue 04`. Kartica je bila ista kao kad sam je napisao (`refs/kartice/04`), verzija zahteva `5bee136`. Doslovno:

  > Odgovori na pitanja
  > 1. moze
  > 2. slazem se
  > 3. moze
  > 4. moze
  > 5. moze
  > 6. ne vidim poentu merenja ovde jer svakako necemo imati vremena za neki znacajno drugaciji pristup, a oduzima nam vreme. mislim da je dovoljno da samo nas troje damo feedback kada probamo, bez formalnog merenja
  > 7. moze
  > 8. moze
  > 9. moze
  > 10. dostupan je, a takodje je dostupan i kaludevov macbook air 13"
  > 11. ne znam, videcemo u 4:00
  > 12. pokrenuo sam
  > 13. geminiju jer je gpt blizu limita. Imam mozda za jedan poziv, pa mogu to kao zavrsni review. Limit se resetuje u 7:00
  >
  > Odluke
  > A - prihvatam, uz napomenu iz pitanja 6
  > B.1 - nije mi jasno zasto? ako postoji opravdan razlog, moze
  > B.2 - moze
  > B.3 - moze a, samo zabelezi negde da se vratimo na b ako bude potrebe
- 2026-12-06 oko 04:05, chat (ova sesija), uz kapiju `continue 04`. Kartica je bila ista kao kad sam je napisao (`refs/kartice/04`), verzija zahteva `fcd8949`. Doslovno: „Pitanje 14: moze, kaludev se slaze; resetovao sam limit ali moramo da koristimo opus, zbog tokena, jer nemam vise reseta, a naredni automatski je u 8:40; continue 04"

**Iz taska 02, za lead-a taska 04: Lukina odluka koja menja ugovor.** Upisao lead taska 02, 2026-12-06 oko 04:32, po Lukinom nalogu iz chata uz `apply 02`: „ovo za taskove 04 i 06 napisi tamo gde ce lead da vidi". Kartica ovog taska nije menjana; dopisan je samo ovaj blok.

Luka je u tasku 02 odlučio (2026-12-06 oko 04:05 i 04:08). Doslovne reči su u `02-dizajn/task.md`, „Relayed human input"; zapis je u `decisions.md`, „Bez dodatnog života; kod za upis su cifre (task 02-dizajn)".

> otkud to da odobravamo +1 life iz booth koda, jel to odluceno negde ili si sam odlucio, posto se secam da je plan bio samo review by friend

Na pitanje šta da radimo sa dodatnim životom izabrao je: „Izbaci ga".

> booth kod neka budu brojevi, jednostavnije je

**Šta to traži od `docs/ugovor.md`:**

1. **Dodatnog života nema.** Otpadaju:
   - `lives` u `GET /api/round`;
   - polje `life` u odgovoru `POST /api/bank`, i pravila o njemu u odeljku 6;
   - dozvola vrste `life`, pa `permit.kind` može biti samo `revive`;
   - ključ `game.lives` u odeljku 11, i trošenje dozvole `life` u `run_accepted`.

   Nastavak posle pada ostaje samo uz oživljavanje.
2. **`bankSymbols` je 10:** kod za upis su tri cifre, od 0 do 9.
3. **Ostali odgovori** koje ugovor čeka od taska 02 (MOVE, POWER, visina, `SimConfig`, sličice, broj parova) su u `docs/dizajn.md`, odeljak 10, na grani `task/02-dizajn`, commit `32695c1`. Task 02 još nije zatvoren; čeka `confirm 02` krug 3.

Ista beleška je i na kartici taska 06.
- 2026-12-06 oko 04:40, chat (ova sesija), bez kapije, na pitanja 15 i 16 i na nalaz o pretrazi tajni. Doslovno:

  > 1. zasto se radi kroz naloge, i jel moze sve u istom tasku, isti modeli (ti i gemini) kod mene, kroz worktree?
  > 2. ostavi mu ovo kroz task 06 da odgovori tamo
  > 3. task 03 je zatvoren. jel taj nalaz blocker za demo?

  Kartica je posle mog poslednjeg upisa dobila blok iz taska 02 (Luka, 04:32, po Lukinom nalogu), pa sam pre upisa tražio potvrdu.
- 2026-12-06 oko 04:45, chat (ova sesija). Doslovno: „potvrdjujem za task 02; pitanje 1 sve kod mene; a za 3, ako je samo jedna linija, ispravi je odmah, ako ne postoji sansa za regresiju i ne dira nista drugo"
- 2026-12-06 oko 05:38, chat (ova sesija), uz kapiju `apply 04`. Doslovno: „gemini review-i su gotovi; kaludev k-b bi trebalo da je gotovo; apply 04". K-B je proveren spolja: `/healthz` na javnoj adresi vraća `commit` `93daa82` i `contractVersion` 3.
- 2026-12-06 oko 06:15, chat (ova sesija), uz kapiju `apply 04`. Doslovno: „sta je brojac mismatches i sta radi check? Probali smo svi da igramo i utisak je odlican; gemini je gotov; apply 04; za korak 2 (kaludev deo), napisi to na dnu taska 04, da moze lead taska 06 da nastavi"

---

**Za lead-a taska 06: nova objava i provere na serveru (iz taska 04).** Upisao lead taska 04, 2026-12-06 06:30, po Lukinom nalogu iz chata: „za korak 2 (kaludev deo), napisi to na dnu taska 04, da moze lead taska 06 da nastavi". Task 04 je zatvoren; ovo su provere na serveru koje u njemu nisu urađene. Ishod upisuje lead taska 06 na svoju karticu; kartica taska 04 se više ne menja.

1. **Nova objava.** Kod taska 04 je u `main`, `97ea51e`; na javnoj adresi je još `93daa82`, sa grane taska. Ispravke posle pregleda (zatvaranje sata, potvrda na telefonu, provere ulaza, prazan `DISPLAY_KEY`) tamo još nisu. Na laptopu: `git fetch`, `git switch main`, `git pull`, pa `node deploy/deploy.mjs`. Od sada se objavljuje `main` (dopuna grafa R7). Provera: `curl -s https://hakaton.autoservisx.rs/healthz` vraća `"commit": "97ea51e"`, ili noviji commit iz `main`.
2. **Kriterijum 3 na serveru.** Neko odigra rundu sa telefona na javnoj adresi. Zatim `ssh SERVER docker exec hakaton-game pkill -KILL -x node`; ne `docker kill`, po `deploy/README.md`. Posle 10 s `/healthz` odgovara sa malim `startedSecAgo`, a runda je i dalje na stranici za iPad.
3. **Brojač neslaganja.** Panel `/operator/`, sa ključem operatera iz `/srv/hakaton/.env`, pokazuje `mismatches`: koliko je rundi server ponovio i dobio drugu visinu ili drugi otisak nego telefon. Posle rundi sa telefona očekuje se 0. Ako nije 0, snimač poteza ili petlja na telefonu ne rade isto što i server; to je greška igre i ide tasku 05, sa brojem i vremenom.
4. **Po želji:** `node tools/match.mjs --base https://hakaton.autoservisx.rs` posle objave. Tabela tog sata dobija 24 probne runde sa imenima `match-…`.
