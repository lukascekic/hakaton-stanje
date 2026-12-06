## Za Luku — 2026-12-06 09:17 (task vodi kaludev)

**Do roka (11:15): 1 h 58 min.** Ostalo je manje od dva sata. Proveri da postoji rezerva za demo (slike ili snimak), da je prezentacija bar jednom izgovorena naglas i da se zna ko predaje rad i proverava da je primljen.

**Odlučio lead (lako se vraća):** oznaka je Deep, po oba pass-a. GPT-ove okidače „migracija" i „zavisnost od korisnika" prihvatam (razlog je u framing diff-u u `claude-pass.md`).

Stanje: `revealed`. Oba sealed pass-a su gotova i framing diff je napisan. Task čeka tvoj odgovor na pitanja 1 i 2 i odobrenje okvira. Dok toga nema, ništa se ne gradi.
Od poslednjeg puta: GPT (Sol) je napisao svoj pass u 09:13. Oba pass-a se slažu oko oznake Deep i oko glavnih odluka. GPT je video dve stvari koje ja nisam: ko vraća pristup kad operater zaboravi lozinku usred smene, i da stara prijava posle promene lozinke ne sme da dobije sačuvan ishod komande.

Pitanja (doslovno). Prvo 1 i 2; ostala važe ako je odgovor „sada", ili kad se task nastavi posle predaje:
  1. [Claude] Kapija `sealed 10` je stigla bez odgovora na pitanja 1 do 3 sa kartice. Da li to znači „radimo sada, do 10:15", uprkos računu od 105 do 140 min? Preporuka: posle predaje. Do tada ključ jednom ukucaš u panel na MacBook-u, a README kaže „sledeći korak: nalog operatera u bazi".
  2. [GPT] Može li se sačekati predaja? Ako se radi pre predaje, ko preuzima zadatak i da li je Jana potvrdila izmenu panela posle taska 07?
  3. [Claude] Jedna lozinka za ceo štand ili nalog po osobi? Preporuka: jedna lozinka, koja se menja iz panela.
  4. [GPT] Da li moraš da možeš da ukineš pristup jednoj osobi dok ostatak ekipe ostaje prijavljen?
  5. [Claude] Šta ti tačno smeta: (a) što svi dele jednu trajnu vrednost iz `.env`, koja se prosleđuje i ne ističe, ili (b) i to što neko sa pristupom serveru mora jednom da napravi prvi nalog? Preporuka: rešavamo (a). (b) se na javnoj adresi ne može izbeći bez rizika da nalog napravi neko drugi.
  6. [GPT] Ko ima pristup serveru pri prvom postavljanju i može li ta osoba da vrati operateru pristup tokom smene?
  7. [Claude] Ako radimo, da li važi isto suženje okidača „tajne i bezbednost" kao u taskovima 06 i 07: falsifier u istom pozivu sa `challenge`, bezbednost kao odeljak review-a? Preporuka: ne. Ovaj task je baš kod za pristup, pa bezbednosni pregled dobija svoj poziv.
Odluke:
- **Sada ili posle (1 i 2).** Preporuka: posle. Do roka je 1 h 58 min, a ostatak toka traje 130 do 165 min; i najuži put, oko 100 min, završava posle 10:15 i posle 10:45. Od ovoga zavisi sve ostalo.
- **Ko vodi (2).** Po `config.md` task koji menja Janin `operator/` i ugovor je zajednički i vodi ga Luka. Ako radimo sada, treba Lukina reč da ga vodiš ti, i Janina potvrda.
- **Pitanja 3 do 7** ulaze u `recommend 10`; pitanje 7 bira koliko poziva sledi.
Posle tvog odgovora: lead ga doslovno prepiše u `Relayed human input`. Ako je odgovor „posle", task ostaje `revealed` do posle predaje. Ako je „sada" (ili posle predaje), odgovaraš na 3 do 7 i odobravaš okvir.
Sledeća kapija: ako je odgovor „posle", do predaje nema kapije. Ako je „sada", ili kad nastavljamo posle predaje: odgovori i odobrenje okvira (u chatu ili u `luka.md`), pa `recommend 10` → Claude i GPT (Sol), u isto vreme; zatim `continue 10` → Claude (Opus).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 10-prijava-operatera

**Tip:** software
**Status:** revealed — čeka odgovor na pitanja 1 i 2 i odobrenje okvira (2026-12-06 09:17)
**Oznaka:** Deep (`reveal 10`, 09:17). Okidači:
- tajne i bezbednost: lozinke, prijave, pristup panelu na javnoj adresi (oba pass-a);
- ugovor u upotrebi: odeljak 8 koriste panel, alati i testovi, a pravilo „pristup pre sačuvanog ishoda" već postoji (oba);
- više razumnih alternativa: jedan nalog ili nalog po osobi, kako nastaje prvi nalog, gde stoji tajna naloga (oba);
- migracija: pristup postojećem događaju se menja dok događaj traje (GPT);
- jaka zavisnost od korisnika: netehnički član, na čistom uređaju (GPT); kod Claude-a je to bio događaj „uputstvo za čoveka".

`decisions.md` nema odbijanje za ovaj task. Suženje okidača „tajne i bezbednost", kakvo je bilo u taskovima 06 i 07, ovde nije odlučeno (pitanje 7).
**Lead:** Claude (Opus 5.5), sesija kod kaludev-a · **Reviewer:** GPT (Sol); Gemini kao zamena, po `config.md`
**Sealed:** da — task nije u grafu `00-init`, pa izuzetak D49 ne važi
**Graf:** — (otvoren posle grafa, iz chata)
**Radi:** svi — predlog lead-a: task menja `operator/` (task 07) i ugovor (pitanje 2)
**Vodi:** kaludev, dok pitanje 2 ne dobije odgovor
**Otvoren:** 2026-12-06 08:55
**Dira:** `server/src/` (pristup panelu, putanje `/api/op/*`, `env.ts`, događaji) · `operator/src/` (prijava) · `contract/` i `docs/ugovor.md`, odeljak 8 · `docs/arhitektura.md`, odeljak 9 · `deploy/README.md`, `deploy/.env.example` · `README.md` · alati u `tools/` koji koriste `OPERATOR_KEY` · testovi u `server/test/` i `operator/test/`
**Zavisi od:** 07, zbog istog foldera `operator/`; dok je 07 otvoren, ovaj task ne dira `operator/` · ugovor v4
**Next step:** kaludev odgovara na pitanja 1 i 2 sa kartice (sada ili posle predaje; ko vodi; Jana). Ako je odgovor „posle", task čeka predaju. Ako je „sada": pitanja 3 do 7, odobrenje okvira, pa `recommend 10` za oba modela. Pre toga se ništa ne gradi.

### Aktivirani elementi

*Upisao `reveal 10`, 2026-12-06 09:17, iz okidača i događaja koje imenuju sealed pass-ovi (Claude i GPT). Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — Claude 09:10, GPT 09:13 |
| Član koji vodi task odobrava okvir | Deep, uvek | ne — čeka pitanja 1 i 2 |
| `recommend 10` (oba modela), pa sinteza lead-a u `continue 10` | više razumnih alternativa (oba) | |
| Zapis odluke u `decisions.md` | način pristupa panelu je odluka koju svi dele i koja se skupo vraća | |
| Plan: ugovori, invarijante, testovi, prelaz, vraćanje verzije, checkpoint-i | događaj: isporuka je softver | |
| `challenge 10`, model koji nije pisao plan | događaj: isporuka je softver | |
| Falsifier, **zaseban poziv** (`falsify 10`) | tajne i bezbednost (oba); migracija (GPT) traži isti poziv, ali bezbednost traži zaseban | |
| Review, fokus bezbednost i ispravnost podataka, **u svom pozivu** | tajne i bezbednost (oba); migracija (GPT) | |
| Review, fokus ugovor i invarijante (odeljak 8, pristup pre sačuvanog ishoda) | ugovor u upotrebi (oba) | |
| Rollout gate: objava i vraćanje verzije na javnoj adresi, van demoa | tajne i bezbednost · migracija · ugovor u upotrebi | |
| Checkpoint-i sa pet polja, rana proba sa članom, checkpoint „prva stvarna upotreba" (netehnički član, čist uređaj) | jaka zavisnost od korisnika (GPT) | |
| Provera da član doslovno izvrši uputstvo | događaj: uputstvo za čoveka (Claude) | |
| Implementer i autor adversarial testova su različiti modeli | događaj: izrada sa jakim oracle-om (testovi pristupa) | |

*Nije aktivirano:* provera zvanične dokumentacije i deep research (nijedan pass ne imenuje sveže ili sporno spoljno znanje) · teach-back (nijedan pass ne imenuje okidač „Luka ne bi prepoznao grešku").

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

Pristup panelu operatera ide preko naloga (admin) u bazi igre, to jest u tabeli događaja, a ne preko vrednosti iz `.env`. Član štanda dobija pristup, a niko ne kopira tajnu servera iz `.env` i ne prosleđuje je.

### Acceptance kriterijumi

*Predlog lead-a; kaludev ih potvrđuje ili menja.*

1. Nijednom članu štanda ne treba vrednost iz `/srv/hakaton/.env` da bi koristio panel.
2. Nalog je u tabeli događaja. Lozinka se čuva samo kao spor heš sa solju, nikad otvoreno, i ne pojavljuje se u dnevniku servera, u adresi, u izvozu (`/api/op/export`) ni u odgovoru servera.
3. Svaka putanja `/api/op/*` traži važeću prijavu. Bez nje je odgovor 401 `unauthorized`, i za ranije prihvaćenu komandu (pravilo iz taska 01 ostaje).
4. Prvi nalog se pravi bez prenosa tajne servera. Onaj ko prvi otvori javnu adresu ne može sam sebi da napravi nalog.
5. Restart servera ne odjavljuje operatera. Reset događaja (`POST /api/op/reset`) ne briše nalog.
6. Lozinka se menja iz panela, a posle promene stare prijave više ne važe.
7. Pogađanje lozinke je ograničeno: broj pokušaja u vremenu.
8. Lokalno `npm start` radi bez ikakvog podešavanja, sa razvojnim nalogom koji se ispiše na početku, kao što se sada ispiše razvojni ključ.
9. Alati (`tools/verify`, `load`, `kill`, `crash`, `revive`) i postojeći testovi rade. Kako se alati prijavljuju, odlučuje plan.
10. Ugovor, odeljak 8, i `contract/` prelaze na verziju 5 zajedno sa kodom. `docs/arhitektura.md` (odeljak 9), `deploy/README.md`, `deploy/.env.example` i `README.md` opisuju nov tok.
11. Netehnički član štanda doslovno prati uputstvo iz README-a i bez pomoći pravi nalog ili se prijavljuje.

### Non-goals

*Predlog lead-a.*

- Uloge i prava po osobi, osim ako odgovor na pitanje 3 ne kaže drugačije. Prijava preko Google-a ili GitHub-a, vraćanje lozinke imejlom, prijava u dva koraka.
- `EVENT_SECRET` i ključ prikaza za iPad ostaju kakvi jesu. Tajna servera u `.env` sama po sebi nije problem. Problem je što je ista vrednost i lozinka ljudi.

### Ograničenja

- Rok predaje je 11:15 (`decisions.md`, 2026-12-06), a repo postaje javan najkasnije u 10:45 (task 09). Važe pravila dana iz `00-init/task.md`. Po pravilu 5 vreme za novu izradu je prošlo (pitanje 1).
- `operator/` je folder taska 07, gde posle 08:15 nema nove izrade (odgovor F na kartici taska 07). Dok je 07 otvoren, ovaj task ne dira `operator/`.
- Stanje se izvodi iz tabele događaja (I4, `docs/arhitektura.md`), pa su nalog i promena lozinke događaji.
- Objava ide samo kroz `node deploy/deploy.mjs`. Tajne žive samo u `/srv/hakaton/.env`, nikad u chatu ni u repou. Pre nego što repo postane javan, mora da prođe sken tajni (`deploy/scan-secrets.mjs`).

### Otvoreno za sealed pass

- Kako nastaje prvi nalog a da niko ne prenese tajnu servera? Na primer: server pri prvom pokretanju u svoj dnevnik ispiše jednokratni kod, ili se nalog pravi komandom na serveru preko ssh-a, ili nešto treće.
- Kako se prijavljuju alati: posebnom mašinskom tajnom u `.env`, koju ljudi ne dobijaju, ili nalogom?

### Noseći ulazi

| Ulaz | Status |
|---|---|
| Tok ključa opisan u „Kako je sada" | verified locally (`origin/main`, `bda9d47`, 08:50) |
| „Deljenje vrednosti iz env-a je loša praksa" | user assertion (vrednosni sud, kaludev) |
| Kriterijum žirija „Operator Experience" (15%): netehnički tim podiže štand i vodi ga ceo dan | verified locally (`postavka.md`) |
| Koliko ljudi radi na panelu i da li svakom treba svoj nalog | unknown (pitanje 3) |

---

## Plan

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

---

## Review

Opseg: završni
Review krug: 1
Fokus:
Prepravka materijalna:

Odluka za krug N (opseg):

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
