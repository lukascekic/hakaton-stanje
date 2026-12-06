## Za Luku — 2026-12-06 08:55 (task vodi kaludev; vidi pitanje 2)

**Do roka (11:15): 2 h 20 min. Pravilo 5:** vreme za novu izradu je prošlo (ostalo je manje od tri sata). Ovo bi bila nova izrada na putu koji se pokazuje: panel je u demou, a K3 (suva proba na zamrznutom commit-u) počinje u 09:00.

**Odlučio lead (lako se vraća):** task je `10-prijava-operatera`; `Sealed: da`, jer task nije u grafu `00-init`.

Stanje: `intake`. Tvoj braindump je prepisan doslovno, a ispod je formalizovan: kako je sada, cilj, kriterijumi i šta nije cilj. Dok ne odgovoriš na pitanje 1, ništa se ne gradi.
Od poslednjeg puta: task je otvoren u 08:55, iz chata.

Pitanja (doslovno):
  1. [Claude] Radimo li ovo sada (do 10:15) ili posle predaje? Preporuka: posle predaje. Za demo ključ niko ne dobija preko chata: ti ga jednom ukucaš u panel na MacBook-u, a panel ga zapamti. U README-u piše tačno šta je: „pristup panelu je ključ iz podešavanja servera; sledeći korak je nalog operatera u bazi".
  2. [Claude] Samo ako je odgovor „sada": task menja `operator/`, Janin folder iz taska 07 (tamo posle 08:15 nema nove izrade, odgovor F), i ugovor, odeljak 8. Po `config.md` je zato zajednički, a zajednički task vodi Luka. Ko ga vodi, i slaže li se Jana? Preporuka: vodiš ti, ako Luka to kaže u chatu; Jana potvrđuje izmenu panela.
  3. [Claude] Jedna lozinka za ceo štand ili nalog po osobi? Preporuka: jedna lozinka, koja se menja iz panela.
Odluke: pitanje 1 određuje sve ostalo. Ako je odgovor „posle", task čeka predaju, a na pitanja 2 i 3 se odgovara tada. Ako je „sada", pre `sealed 10` treba odgovor na pitanje 2.
Posle tvog odgovora: lead tvoj odgovor prepiše u `Relayed human input`. Ako je „sada", šalje se `sealed 10`.
Sledeća kapija: tvoj odgovor na pitanja 1 do 3 (u `luka.md` ili u chatu) → Claude (Opus). Ako je odgovor „sada", posle njega `sealed 10` → Claude i GPT (Sol), u isto vreme.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 10-prijava-operatera

**Tip:** software
**Status:** intake
**Oznaka:** Deep, očekivano. Okidači: tajne i bezbednost (pristup panelu, lozinke, prijave) · ugovor u upotrebi (odeljak 8 koriste panel, alati i testovi) · uputstvo za ljude na štandu (provera da ga netehnički član izvrši doslovno). Konačnu oznaku daje `reveal 10`. Luka je u taskovima 06 i 07 suzio okidač „tajne i bezbednost" (`decisions.md`); za ovaj task to nije odlučeno.
**Lead:** Claude (Opus 5.5), sesija kod kaludev-a · **Reviewer:** GPT (Sol); Gemini kao zamena, po `config.md`
**Sealed:** da — task nije u grafu `00-init`, pa izuzetak D49 ne važi
**Graf:** — (otvoren posle grafa, iz chata)
**Radi:** svi — predlog lead-a: task menja `operator/` (task 07) i ugovor (pitanje 2)
**Vodi:** kaludev, dok pitanje 2 ne dobije odgovor
**Otvoren:** 2026-12-06 08:55
**Dira:** `server/src/` (pristup panelu, putanje `/api/op/*`, `env.ts`, događaji) · `operator/src/` (prijava) · `contract/` i `docs/ugovor.md`, odeljak 8 · `docs/arhitektura.md`, odeljak 9 · `deploy/README.md`, `deploy/.env.example` · `README.md` · alati u `tools/` koji koriste `OPERATOR_KEY` · testovi u `server/test/` i `operator/test/`
**Zavisi od:** 07, zbog istog foldera `operator/`; dok je 07 otvoren, ovaj task ne dira `operator/` · ugovor v4
**Next step:** kaludev odgovara na pitanja 1 do 3 sa kartice. Pre toga se ništa ne gradi.

### Aktivirani elementi

*Upisuje ih `reveal 10`, iz okidača koje imenuju sealed pass-ovi. Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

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
