## Za Luku — 2026-12-08 (task vodi Luka)

**Task je zatvoren** (Lukina reč 2026-12-08: „Hakton je gotov, zatvori task."). Kod je u `main`: `cdef3a3` je u `origin/main` preko kaludev-ovog spajanja `717b284`. Nalaz C1 (high) nije popravljen: rizik je prihvaćen i zapisan u `decisions.md` i u „Deferred". Ishod je u `outcome.md`.

Nema akcije za Luku.

---

### Prethodna kartica — 2026-12-06 10:47 (arhiva)

**Do roka (11:15): 28 min.** Kod je zamrznut (10:35). Po tvojoj reči lead **ništa ne menja u kodu**. Podsetnik: rezerva za demo, jedno izgovaranje prezentacije, predaja i provera prijema.

Stanje: `confirm krug 2 gotov` (Gemini, nad `693c024`; razlika do `cdef3a3` je samo širina prilazne platforme u `tuning.json`). Gemini je ponovo pokrenuo sve provere i sve prolaze: tipovi, sim 85, klijent 101, server 111, provera podešavanja.
- **Svih 6 nalaza kruga 1 i oba adversarial su zatvoreni**, sa dokazom.
- **Jedan nov high nalaz (C1)**, koji je lead proverio u kodu:
  - šta se dešava: server odbija regrutov izveštaj ako ima više od 900 poteza (`server/src/routes/revive.ts`, šema `ReadyBody`, `maxItems: 900`). Pod ugovorom v4 se to dešava samo ako regrut **u svojih prvih 15 s pritisne AIR** i palcem pomera skoro u svakom koraku. Tada prijatelj ne bude oživljen;
  - na **Normal** (podrazumevano) Air traži 4 tačna odgovora, a za 15 s se obično pređu 2 probna reda i najviše jedan pravi, pa je to retko. Na **Easy** Air se puni već posle 2 probna reda, pa je verovatno;
  - popravka je jedan red na serveru (`maxItems: 900` na 1800; granica tela od 32 KB to već pokriva) i jedan test. Simulacija se ne menja, ali treba nova objava.
- **Jedan nov low (C2)** u alatu za proveru; upisan je u „Deferred".

Pitanja (doslovno):
1. [Claude] Nalaz C1: popravljamo sada (jedan red i test, oko 5 min, pa nova objava) ili prihvatamo rizik do kraja hakatona? Preporuka: **prihvatiti rizik**, jer je kod zamrznut a aplikacija proverena: igrati na **Normal** i u demou ne pritiskati AIR dok regrut igra prvih 15 s. Ako kaludev ionako objavljuje još jednom, popravka može da uđe u istu objavu.

Odluke: pitanje 1. Ako prihvataš rizik, odgovor je `krug 2: stani`: task se tada zatvara uz prihvaćen rizik zapisan u `decisions.md`, a lead spaja `task/05-igra` u `main`. Ako popravljamo, sledi `confirm 05` krug 3.
Posle tvog odgovora: `apply 05` → Claude (Fable): zapis odluke, pa zatvaranje ili popravka.
Sledeća kapija: tvoj odgovor na pitanje 1, pa `apply 05` → Claude.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

## Pitanja iz sealed pass-ova (doslovno)

*Prepisano iz `claude-pass.md` i `gemini-pass.md`, bez izmena.*

1. [Claude] Da li kriterijume 1, 2, 5 i 9 prepisujem po dizajnu? To znači:
   - na kraju runde nema brojeva po činovima;
   - kad je oživljavanje uključeno, posle prvog pada do nove runde idu dva dodira, a „manje od 1 s" se meri od dodira na PLAY AGAIN;
   - pomoć je sijalica na prvom redu runde i moć IDE;
   - obavezne su četiri stavke osećaja.

   Preporuka: da.
2. [Claude] Svi u istom satu imaju isto seme, pa se mesto prave kapije pamti posle jedne runde. Da li da mesto prave kapije zavisi i od toga kako se runda igra? Platforme ostaju iste za sve u satu, a server i dalje tačno ponavlja rundu. Preporuka: da, ako bot-test (a) pokaže da se mesto pamti.
3. [Claude] C2 sa pragom „bar polovina" prolazi i kad igrači biraju nasumice. Da li prag menjamo na „bar 70% pravih, na bar 30 susreta bez pomoći sa dve kapije", a rok C2 pomeramo sa 06:30 na kraj faze 1 (procena oko 07:30, posle paketa Kotlin)? Preporuka: da.
4. [Claude] Za koga podešavamo rundu od 40 do 90 s: za tim, koji će igrati najbolje, ili za čoveka koji igra prvi put? Preporuka: za prvi put. Meri se na prve tri runde ljudi koji igru nisu igrali, a tim daje samo gornju granicu: medijana tima do oko 120 s je u redu.
5. [Claude] Sme li 05 da počne deo u `sim/` (kapije, roj, moći i bot-testovi) čim je spojen deo taska 04 koji pravi `sim/` i P5 prolazi, pre nego što se ceo 04 zatvori? Preporuka: da. Dobija se oko sat vremena, a telefon i ekrani i dalje čekaju zatvaranje taska 04.
6. [Gemini] Da li za ekran kraja runde, razdvajanje dugmadi posle pada (`tel-pad` vs `tel-kraj`), pravilo za sijalicu i 5. stavku osećaja važi zatvoreni `docs/dizajn.md` (`e9f4f8b`) umesto starijih tačaka u intake-u (AC 2, AC 5, AC 9)? **Preporuka:** da — važi `docs/dizajn.md`, a C2 meri udeo tačnih na svim redovima bez sijalice (`bulb === false`).
7. [Gemini] Da li `CONTINUE` (potez vrste 3, platforma 200 px, 2 s zaštite i `canContinue` u `replay`) ulazi u task 05 u `sim/`, ili ostaje tasku 06? **Preporuka:** ulazi u task 05 odmah po `docs/dizajn.md` §1, da task 06 uopšte ne dira `sim/` i ne diže `SIM_VERSION` naknadno.
8. [Gemini] Pošto izrada taska 05 čeka zatvaranje taska 04, a C2 cilja 06:30, da li fazu 1 (kapije + roj + C2) probamo na telefonu odmah sa minimalnim vizuelnim slojem i nacrtom Kotlin paketa, pre izrade moći i osećaja? **Preporuka:** da — najtanji igrivi presek za C2 prvo, pa tek onda faze 2 i 3.
9. [Gemini] Ako vreme postane tesno posle C2, da li potvrđuješ redosled sečenja: prvo stavke osećaja 5–7 i eventualne oznake IDE sekcija na telefonu, zatim kod na platformama (`platformCode: 0`), a poslednje kapije, IDE sijalica i Air? **Preporuka:** da — jezgro koje se pokazuje u demou seče se poslednje (Pravilo dana 8).

*Pitanja 1 i 6 se preklapaju, ali ih ne spajam: pitanje 1 uključuje i kriterijum 1 (dva dodira), a pitanje 6 uključuje C2 na svim redovima bez sijalice. Pitanja 5 i 8 se takođe ne isključuju: 5 je o tome kada se počinje, a 8 o redosledu.*

---

# Task: 05-igra

**Tip:** software
**Status:** closed — 2026-12-08, kod u `main` (`cdef3a3`, u `origin/main` preko `717b284`); C1 prihvaćen rizik
**Grana:** `task/05-igra`, od `origin/main` `97ea51e`; nalozi na `task/05-igra-1..3`, worktree-i `C:\Users\Luka\hakaton-wt\05-1..3`
**Oznaka:** Deep. Okidači: (1) slab oracle, kasni signal i zavisnost od korisnika: čitanje kapija u brzini, zabava i trajanje runde vide se tek kad ljudi igraju (oba pass-a); (2) ugovor u upotrebi i veliki domet: `sim/` (`SIM_VERSION`, `configFor`, `maxHeight`, CONTINUE) koriste server taska 06 i telefoni u sali, a `client/src/ui/` deli ekrane pada i kraja runde sa `client/src/hall/` (oba). `decisions.md` nema Lukino odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** Gemini (Neon)
**Zamena:** Gemini za GPT — sealed i sve dalje kapije drugog modela, zbog limita; Lukina reč uz `reveal 05` (doslovno u `Relayed human input`), 2026-12-06
**Model lead sesije:** Claude Fable od `reveal 05`, po Lukinoj reči. Claude-ov sealed pass pisao je Claude Opus 5.5. Gemini nije autor ni jednog od njih.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `sim/`, `client/src/game/`, `client/src/ui/`, `client/src/main.ts`, `client/index.html`, `client/test/`, `design/tuning.json`, `design/check-tuning.mjs`, `eslint.config.js`, `tsconfig.json`, `tools/match.mjs`, `nalozi/05-*.md` *(dopune u `continue 05`: `tuning.json` po dizajnu prelazi u task 05; `main.ts` povezuje igru sa salom; ostalo po challenge-u)*
**Autor plana:** Claude (Fable) · **Autor isporuke:** pod-agenti Claude iz sesije lead-a (05-1..3): do 06:55 Fable, od 07:00 Opus, zbog Fable limita do 08:40; Gemini za adversarial testove (05-4)
**Zavisi od:** 02 (dizajn) za sealed pass; 04 (najtanji put) za izradu · sadržaj stiže iz 08
**Sesija za slanje:** kandidat — pregled i usmeravanje agenta na osećaju igre
**Next step:** nalozi 05-1..3 teku (pod-agenti Claude Fable iz sesije lead-a); lead ih spaja u `task/05-igra`; zatim 05-4 → Gemini, K-S, `review 05` (`Opseg: faza 1`) → Gemini.

### Aktivirani elementi

*Upisao `reveal 05`, iz okidača i događaja koje imenuju sealed pass-ovi. Framing diff je u `claude-pass.md`.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Solution-light sealed pass | Deep | da — Claude i Gemini, 2026-12-06 |
| Luka odobrava okvir | Deep | da — 2026-12-06 oko 06:00, uz `continue 05` |
| Zapis odluka u `decisions.md` | odluke koje pogađaju druge taskove: CONTINUE, C2, mesto kapije | da — `continue 05` |
| Checkpoint-i u pet polja: K-S, K-L i novi C2 | slab oracle, kasni signal, zavisnost od korisnika (oba) | upisani u `continue 05`; ishodi čekaju |
| Rana igriva verzija ili checkpoint sa Lukom | isto (oba) | ne |
| Checkpoint „prva stvarna upotreba" (C3 iz `00-init`, za igru u sali) | isto (oba) | ne |
| Review fokus na ugovor i invarijante: isti ishod u Node-u, Chromium-u i WebKit-u (P5 ponovljen sa kapijama, rojem, Air-om i CONTINUE); `SIM_VERSION`; `configFor`; `height ≤ maxHeight(steps)`; zastoj samo u crtanju; granica `ui` i `hall` | ugovor u upotrebi, veliki domet (oba) | ne |
| Rollout gate: nova verzija simulacije se objavljuje dok sala igra samo uz Lukino odobrenje | ugovor u upotrebi (oba) | ne |
| Review faza 1 (Gemini), fokus ugovor i invarijante + granica `ui`–`hall` | Deep, ugovor u upotrebi | ne — čeka `review 05` |
| Plan, pa `challenge` drugog modela (Gemini) | događaj: softver u više faza (oba) | da — plan 06:05; challenge Gemini 06:25 (3 blocker-a, 3 high, 2 medium), svi primenjeni u `continue 05`, 06:40 |
| Autor koda ≠ autor adversarial testova za `sim/` | događaj: jak izvršni oracle za determinizam i invarijante (Gemini) | ne |
| Falsifier | — | n/a — uslov nije aktiviran (nema okidača novac, nepovratnost, tajne, lični podaci, migracija ni konkurentnost) |
| `recommend` i sinteza | — | n/a — uslov nije aktiviran (nijedan pass ne navodi više razumnih alternativa) |
| Unakrsno ispitivanje | — | n/a — uslov nije aktiviran (nema materijalnog neslaganja) |
| Provera izvora ili deep research | — | n/a — uslov nije aktiviran |
| Provera da korisnik može doslovno da izvrši | — | n/a — uslov nije aktiviran |

*Falsifier nije aktiviran.*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Igra koju čovek posle pada odmah pokrene ponovo, i u kojoj se Kotlin i Air vide u samom potezu. Gradi se po `docs/dizajn.md` iz taska 02.

### Acceptance kriterijumi

1. Prvi potez je moguć u roku od 2 s od učitavanja. Posle pada nova runda kreće jednim dodirom, za manje od 1 s.
2. Kapije rade kako propisuje dizajn: najava problema unapred, prava kapija izbaci uvis i kratko pokaže ispravljen kod, pogrešna približi roj i kratko pokaže pravo rešenje, a pri prvom susretu sa parom postoji pomoć.
3. Brzina raste. Srednja runda članova tima traje 40 do 90 s, mereno na 15 rundi.
4. Moći IDE i Air rade kako propisuje dizajn. Air: više agenata uporedo, i jedna stvar koju igrač mora da pregleda i ispravi.
5. Kraj runde: visina, brojevi po činovima (ručno, sa IDE-om, sa Air-om), par koji te je najviše mučio, i pitanje za čoveka sa štanda. Dugmad: ponovo, oživi, upiši (poslednja dva otvaraju ekrane taska 06).
6. Sve što menja ishod je u `sim/`. Test poklapanja iz taska 04 prolazi i sa kapijama, rojem i moćima.
7. Brojevi igre se čitaju iz fajla sa podešavanjima iz taska 02; promena broja ne traži izmenu koda.
8. Igra drži 60 sličica u sekundi na telefonima tima, i radi u WebKit-u (Playwright WebKit, dok ne stigne pozajmljen iPhone).
9. Osećaj: stavke koje je izabrao dizajn, najmanje prvih pet sa liste iz DR-9.
10. Checkpoint C2 iz `00-init/task.md`: na susretima bez pomoći igrači biraju pravu kapiju bar u polovini slučajeva. Poželjno sa ljudima van tima; ako ih nema, igra tim. Ishod je upisan.

### Non-goals

Zvuk kao uslov · „duh" rivala i izazov · vođenje naginjanjem telefona · tresenje · drugi paket sadržaja (stiže iz 08 kao podatak, bez izmene koda).

### Provera (oracle)

Test poklapanja · merenje trajanja 15 rundi · brojač sličica u sekundi · Playwright WebKit · C2 sa ljudima van tima. Da li je zabavno, sudi tim posle igranja; to nije izvršna provera.

### Faze

1. Kapije sa parovima i roj koji se penje (do C2).
2. Rast brzine, moći IDE i Air.
3. Kraj runde i osećaj.

### Ograničenja

**Pravila dana** — doslovno iz `00-init/task.md`:

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: ~~nedelja, 2026-12-06 12:00~~ **nedelja, 2026-12-06 11:15**, predaja kroz Google formu (`decisions.md`, 2026-12-06 05:17; ispravio lead taska 05 u `continue 05`) · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

### Noseći ulazi

| Ulaz | Status |
|---|---|
| `docs/dizajn.md` i fajl sa podešavanjima | referenced but unavailable — nastaju u tasku 02 |
| `docs/ugovor.md`, kostur `sim/` i `client/` | referenced but unavailable — nastaju u taskovima 01 i 04 |
| Paket Kotlin | referenced but unavailable — nastaje u tasku 08; do tada nacrt iz `00-init/task.md`, neproveren |
| Lista stavki za osećaj | DR-9, odeljak 5 (nivo 3) |
| Runda od 40 do 90 s pokazuje rast veštine | unknown — meri kriterijum 3 |

---

### Acceptance kriterijumi — važeća verzija

*Lukina odluka uz `continue 05`, 2026-12-06 oko 06:00: „okvir odobren, sve po preporuci osim 8" (doslovno u `Relayed human input`). Pitanja 1, 3, 4 i 6 menjaju kriterijume 1, 2, 3, 5, 9 i 10. Kriterijum 4 je tumačenje lead-a, koje se lako vraća. Originalni intake iznad ostaje kao istorija. **Važi ova lista.***

1. **Prvi potez** je moguć najviše 2 s posle učitavanja. Meri se preko javne adrese, sa usporenom mrežom (Playwright, profil „Fast 4G") i na jednom telefonu tima. **Nova runda:** posle dodira na PLAY AGAIN prvi potez je moguć za manje od 1 s, bez učitavanja stranice. Kad je oživljavanje uključeno, posle prvog pada ekran pada taska 06 je jedan dodir više; tako propisuje dizajn.
2. **Kapije** rade po `docs/dizajn.md` §1 i §2:
   - najava je u varijanti C;
   - prava kapija lansira Kodee-ja, a ispravljen kod se vidi pola sekunde;
   - pogrešna kapija približi roj za 96 px, a pravo rešenje se vidi pola sekunde;
   - pomoć je sijalica na prvom redu **svakog para** u rundi (Luka, 2026-12-06 oko 09:50: „sijalica na svako novo pitanje prvi put kad se pojavi") i kroz moć IDE.
3. **Medijana runde** je od 40 do 90 s za čoveka koji igra prvi put, na njegove prve tri runde. Medijana tima je najviše oko 120 s. Meri se iz izvoza servera alatom `sim/tools/report.ts`, na bar 15 rundi ukupno. Ako stranaca nema, meri se samo tim, i to se zapiše.
4. **Moći IDE i Air** rade po dizajnu §1, „Moći". Air znači: tri agenta zidaju uporedo, a igrač izmišljenu stepenicu mora da prepozna i zaobiđe. To je tumačenje lead-a za „pregleda i ispravi".
5. **Kraj runde** izgleda kao `tel-kraj` iz dizajna §4:
   - „Fell at line N" i stanje slanja;
   - par koji je igraču najviše smetao: šta je izabrao, zašto to ne valja, pravo rešenje i ispravljen primer;
   - pitanje za čoveka sa štanda;
   - dugme PLAY AGAIN.

   Dugme „Enter booth code" postoji samo uz `why: "needs_bank"`, i zove `offerBank` taska 06. Oživljavanje je pre slanja runde, na ekranu pada taska 06 (`onFall`).
6. **Sve što menja ishod je u `sim/`,** i nastavak posle pada (CONTINUE) takođe. Test poklapanja (`tools/match.mjs`, Chromium i WebKit prema Node-u) prolazi na rundama sa kapijama, rojem, moćima i nastavkom. `SIM_VERSION` je 2.
7. Brojevi igre se čitaju iz `design/tuning.json`. Promena broja ne traži izmenu koda, samo novu objavu.
8. **60 sličica u sekundi:** bar 95% sličica traje najviše 20 ms, u 60 s igre na Normal, na svakom telefonu tima. Igra radi u WebKit-u (Playwright WebKit, dok ne stigne pozajmljen iPhone).
9. **Osećaj:** četiri obavezne stavke iz dizajna §8 (1 do 4). Stavke 5 do 7 se seku po redu sečenja.
10. **C2, nova definicija** (checkpoint C2 niže): na redovima bez sijalice, sa dve kapije, bar 21 tačan izbor od bar 30. Ishod je upisan.

---

## Plan

*Piše lead, `continue 05`, 2026-12-06 06:05. Autor plana: Claude (Fable). Plan proverava Gemini (Neon) u `challenge 05`.*

### Lukine odluke koje plan prati

- Okvir i Deep su odobreni.
- Pitanja 1–7 i 9 idu po preporuci.
- **Pitanje 8 je „ne": „ipak bih sve uradio odmah".** Lead to tumači ovako, i to se lako vraća: nema tankog dela pre ostalog. Kapije, roj, moći, nastavak, kraj runde i osećaj 1–4 grade se odmah i uporedo, a C2 se meri na celoj igri. Prema pitanju 5, deo u `sim/` kreće odmah posle `challenge`, a telefon i ekrani kad se zatvori task 04. Task 04 je sada u confirm krugu. Ako se ne zatvori do 07:00, lead pita Luku da li 05-2 i 05-3 kreću od grane taska 04.

### Odluke lead-a (lako se vraćaju)

- **`design/tuning.json` ostaje gde je,** a u „Dira" ulaze `design/tuning.json` i `design/check-tuning.mjs`. `sim/` ga uvozi kao JSON (`import … with { type: 'json' }`), a `configFor(difficulty)` ga izravnava u 63 ključa, po dizajnu §1.
- **Izrada ide kroz tri naloga uporedo,** kao u tasku 04. Izvršavaju ih pod-agenti Claude iz sesije lead-a, svaki u svom worktree-u (`hakaton-wt/05-1..3`) i na svojoj grani (`task/05-igra-1..3`). Lead ih spaja u `task/05-igra`. Folderi se ne preklapaju. Naloge piše lead u `nalozi/05-*.md`.
- **C2 i trajanje runde mere se iz podataka koje server već čuva:** izvoz događaja, u kome `run_accepted` nosi poteze. Alat `sim/tools/report.ts` ponovi svaku rundu simulacijom i ispiše tabelu: redovi bez sijalice sa dve i sa tri kapije, tačni izbori, vreme od najave do linije okidanja, i trajanje runde po igraču. Ni ugovor ni telefon se ne menjaju, a radi i za tuđe telefone.
- **UI je na engleskom** (dizajn §4). Srpski tekstovi iz taska 04 prelaze na engleski.

### Ugovor između naloga: šta `sim/` daje igri

`View` ima tri polja iz ugovora (`step`, `height`, `alive`). Polja ispod čita samo `client/src/game/` i `client/src/ui/`, a oba foldera su Lukina. Položaji su u jedinicama simulacije: 1/256 px, `y` raste naviše od linije 0. `height` je u **linijama** (`floor(najviša visina nogu u px / 12)`), a ne u px kao u kosturu.

```ts
interface ViewExtra {
  kodee: { x: number; y: number; vy: number };
  bestY: number;                       // camera anchor: bestY is 240 px above the screen bottom
  platforms: { x: number; y: number; w: number; kind: 'plain' | 'approach' | 'exit' | 'stair' | 'fake' | 'continue'; gone: boolean }[];
  gateRows: { id: number; y: number; pairIndex: number;
              plates: { x: number; w: number; choice: number; state: 'idle' | 'right' | 'wrong' | 'faded' }[]; // choice 0 = right, 1..2 = trap index + 1
              bulbPlate: number | null; announced: boolean; onScreenHint: boolean }[];
  announce: { rowId: number; pairIndex: number; choices: number[] } | null;   // popup, variant C, plate order
  swarm: { y: number; speed: number; nextStepInSteps: number } | null;        // null during the first 15 s
  graceLeft: number;                   // steps of the 15 s protection, 0 when over
  ide: { bulbRowsLeft: number }; air: { charge: number; need: number; activeSteps: number };
  events: { kind: 'hit' | 'miss' | 'land' | 'launch' | 'airStart' | 'fakeBreak' | 'continue' | 'swarmUp' | 'fell'; rowId?: number }[]; // this step only
  gateLog: { rowId: number; pairIndex: number; plates: number; bulb: boolean; choice: number; right: boolean }[];
}
```

Imena polja sme da promeni 05-1, ako to javi lead-u pre spajanja. Značenje ne sme da se menja.

### Nalozi

**05-1 — `sim/`.** Kreće odmah posle `challenge`, od `origin/main` (task 04 je zatvoren).
1. `configFor(difficulty)` iz `tuning.json`; `height` u linijama; `SIM_VERSION = 2`.
2. Pravila iz dizajna §1: platforme sa sužavanjem; kapije (prilaz, linija okidanja, lansiranje 1260 px/s, izlaz, red važi jednom, 4 para u krugovima, tri kapije od reda iz `difficulty`); roj (start, koraci, najviše 320 px ispod, hvata); zaštita prvih 15 s, sa povratkom na najvišu platformu; IDE sijalica; Air (POWER 1, stepenice na 168 px, izmišljena po pravilima, bez reda kapija tokom Air-a i 600 px posle); kamera i pad na 240 px.
3. **CONTINUE:** važi samo kao `[fellAtStep, 3, 0]`, jednom po rundi. Kodee stoji na platformi od 200 px na visini pada, roj je na punoj daljini, a 2 s ne može da ga dotakne. `replay(…, false)` CONTINUE ne primenjuje, a `step` na telefonu ga primenjuje (telefon ga šalje samo uz dozvolu).
4. **`maxHeight(steps, config)`** pokriva lansiranje i Air.
5. **Bot-test pamćenja (pitanje 2) ide prvi.** Ako bot koji pamti pogađa preko 90%, mesto prave kapije meša i korak u kome je red nastao. Ishod ide u primopredaju.
6. **Testovi** (spec i integracioni, prvo crveni):
   - po jedan test za svako pravilo iz §1;
   - zlatna runda (golden) ponovo napravljena za verziju 2;
   - `tools/match.mjs` prolazi na rundama sa kapijama, Air-om i CONTINUE (dopuna bota u `sim/test/bot.ts`);
   - `check-tuning.mjs` prolazi;
   - lint `sim/` je čist.
7. **Alat `sim/tools/report.ts`.**

**05-2 — `client/src/game/`.** Kreće odmah; task 04 je zatvoren.
1. Crtanje po dizajnu §2, §3 i §8, i po skicama `design/ekrani/*`:
   - izgled IDE-a; gornja traka sa `Ln` i oznakama IDE i AIR;
   - ploče sa čipovima; prozorčić inspekcije (varijanta C: najava, pa skupljen red, pa nestaje);
   - roj kao panel Problems; sijalica; stepenice Air-a sa šrafurom „made up";
   - Kodee iz zvaničnih slika (bez razvlačenja); kod na platformama, unapred iscrtan na pomoćno platno, uz prekidač `platformCode`.
2. Dugme AIR šalje POWER 1. Dodir do 150 ms pre nego što se Air napuni pamti se u telefonu, a POWER se šalje u koraku punjenja.
3. Osećaj 1–4: pogodak i promašaj u istom frejmu, krive od 80 do 120 ms.
4. Pomoćna stranica `?fps` meri trajanje sličica za kriterijum 8.
5. Simulacija ide po satu, nezavisno od ritma crtanja; to je već tako u `loop.ts`.

**05-3 — `client/src/ui/` i `client/src/main.ts`.** Kreće odmah; task 04 je zatvoren.
1. Ulaz (`tel-ulaz`) i kraj runde (`tel-kraj`), sa najtežim parom iz `gateLog` i tekstovima iz paketa. PLAY AGAIN bez učitavanja stranice: opis sledeće runde se čita unapred.
2. **Spajanje sa salom, po interfejsu taska 06** (`06-server-i-sala/task.md`, odeljak o `client/src/hall/`):
   - pri prvom padu, kad je `reviveEnabled`, igra zove `onFall(fall, host)` i čeka;
   - na `continue` dodaje `[fellAtStep, 3, 0]` i nastavlja; na `end` šalje rundu;
   - posle odgovora `needs_bank` zove `offerBank`;
   - pri otvaranju stranice zove `frozenRun()` i rundu vraća kroz `restore`, a zatim `recruitMission()`.

   Dok task 06 nije spojen, nalog radi sa zamenom (stub) istih potpisa.
3. Tekstovi na engleskom.

**05-4 — adversarial testovi za `sim/`.** Piše ih Gemini (Neon), ne autor koda (događaj „jak oracle"). Kreće kad 05-1 preda kod. Samo testovi, u `sim/test/adversarial/`, bez izmene `sim/src/`. Pošto Gemini možda ne može da piše u `.git`, ostavlja izmene necommit-ovane, a commit radi lead. Teme:
- nasumični potezi na mnogo semena: visina nikad iznad `maxHeight`, isti otisak posle `restore`;
- CONTINUE na pogrešnom koraku, dvaput, i bez dozvole;
- POWER pre punjenja;
- red kapija za vreme Air-a;
- zaštita 15 s posle kapije;
- prava kapija ne sme da bude češće na jednoj strani.

### Dopune posle challenge-a (obavezuju naloge)

*Svih osam Gemini-jevih nalaza je primenjeno; tabela sa dokazima je u `claude-pass.md`, „Odgovor na challenge — 05". Task 04 je zatvoren (`main` `97ea51e`), pa sva tri naloga kreću odmah, od `origin/main`.*

- **05-1, `tuning.json`:** uvozi se sa `with { type: 'json' }`. Lint dobija izuzetak samo za `../../design/tuning.json`, a `tsconfig.json` `resolveJsonModule`.
  - Prolaz: lint, `tsc`, `vitest`, `npm run build` i `tools/match.mjs`.
  - Test: `configFor(1|2|3)` jednak je izlazu `check-tuning.mjs --config 1|2|3`.
  - Rezerva: `sim/src/tuning.gen.ts`, uz test koji pada kad je zastareo.
- **05-1, CONTINUE:** deluje samo u koraku pada `k`, posle fizike tog koraka; drugde, ili po drugi put, nema dejstva. Test: pad uživo, pa `[k, 3, 0]`, pa `restore(…, k + 1)`, pa nastavak daje isti otisak kao `replay(…, true)`. `replay(…, false)` se završava na padu.
- **05-1, granice i roj:** `bounds.test.ts` proverava 36000 koraka i 6000 poteza sa probnim podešavanjima bez roja. Na Normal: igrač koji ništa ne dira završava rundu zbog roja za najviše 30 s (komentar lead-a taska 04), a bot koji ne greši za najviše 180 s.
- **05-1, `tools/match.mjs`:** kontrola menja samo MOVE. Novi režim `--local` poredi pregledač i Node bez servera, za runde sa Air-om i CONTINUE i za najdužu rundu. Protiv servera idu runde samo sa MOVE, dok task 06 ne počne da prima POWER.
- **05-1, mesto kapije i otisak:** mesto prave kapije za red posle prvog određuje se kad se red zakazuje, i meša korak i `x`. `hashOf` pokriva sva polja stanja.
- **05-1, `gateLog`:** dobija `announceStep` i `triggerStep`.
- **05-1, `report.ts`:**
  - ulaz je NDJSON iz `GET /api/op/export` (task 06), sa događajima `config_issued`, `pack_seen` i `run_accepted`;
  - `canContinue` je `permitUsed`;
  - `--team <nadimci>` odvaja tim, a za ostale se uzimaju prve tri runde.
- **05-2:** prevlačenje se pojačava 1,5 puta, a cilj je u granicama 20..340 px; `display` se čita iz `tuning.json`. Slike i fontovi ne zadržavaju prvi potez, jer se do tada crtaju zamenski oblici. Playwright provera za kriterijum 1: Chromium sa RTT 150 ms i 1,6 Mbit/s, i WebKit sa ekranom od 528 px sveta.
- **05-3:** prati stvarne potpise sa `origin/task/06-server-i-sala` (`client/src/hall/index.ts`, `client/src/net/index.ts`):
  - **`frozenRun()`:** prvo `onFall`, pa na `continue` ide `restore`.
  - **`recruitMission()`:** red na ulazu, i `mission.report(round, inputs, 900)` u koraku 900.
  - **`reportPosition(view.height)`:** zove se u svakoj sličici.
  - **`runId`:** isti od početka runde, kroz `Fall` i kroz `submitRun`.
  - **`offerBank`:** vraća Promise; po rezultatu se osvežava ekran kraja runde.
  - **Recorder:** čuva jedno mesto ispod `MAX_INPUTS` dok nastavak nije iskorišćen.
  - **Dok `Fall` nema `pack`:** obnavlja se samo runda sa `packHash` tekuće runde.
  - **Ime:** svuda „Kodee Jump" (`client/index.html`, `screens.ts`).
  - **Testovi:** `client/test/texts.test.ts` prelazi na engleski.
  - **Ne radi se:** promena nadimka i rekord sata na ulazu, jer ih `net/` ne izvozi.
- **„Dira" je proširena** za `eslint.config.js`, `tsconfig.json`, `tools/match.mjs`, `client/index.html` i `client/test/`.

### Faze

**Faza 1 — cela igra.** Nalozi 05-1, 05-2, 05-3 i 05-4. Lead spaja, pokreće sve testove i `match.mjs`, i postavlja igru lokalno. Zatim checkpoint K-S, `review 05` (`Opseg: faza 1`, fokus: ugovor i invarijante `sim/` i granica `ui`–`hall`), pa objava (rollout gate R-1).
**Faza 2 — merenje i podešavanje.** C2, trajanje runde, 60 sličica u sekundi, prvi potez, checkpoint sa Lukom (K-L). Podešavaju se samo brojevi u `tuning.json` i sitne popravke. Zatim završni review.

**Procena** (nije mereno):

| Do | Šta |
|---|---|
| ~06:45 | challenge |
| ~07:45 | nalozi gotovi |
| ~08:15 | spajanje i review faze 1 |
| ~09:15 | faza 2 |
| ~09:45 | završni review |

To je posle grafovog „najkasnije 08:30". Ako faza 1 nije spojena do 08:30, seče se po redu sečenja (pitanje 9), i lead to javlja Luki.

### Red sečenja

Lukina odluka, pitanje 9. Prvo se seku:
1. stavke osećaja 5–7 i oznaka IDE sekcije na telefonu;
2. kod na platformama (`platformCode: 0`).

Poslednje se seku kapije, sijalica i Air. Čestice i vibracija su po dizajnu već prve za sečenje.

### Rollout i povratak

- **R-1:** nova verzija simulacije (2) ide na javnu adresu samo kad su ispunjena dva uslova: K-S je prošao, i server u `main` prima POWER (u `run.ts` i u `revive.ts`, posao taska 06). Inače svaka runda u kojoj je pritisnut AIR dobija 400 i gubi se. Objavljuje kaludev komandom iz taska 03. Povratak je `deploy/rollback.mjs` na verziju taska 04.
- **R-2:** kad sala igra (C3, od 08:00), kod u `sim/` se menja samo uz Lukino odobrenje. Brojevi u `tuning.json` se menjaju bez toga, jer ne menjaju verziju.

### Otvoreni rizici

- **Paket Kotlin** stiže iz taska 08 oko 07:10. Do tada se igra sa jednim parom iz `content/kotlin.json`, a simulacija ponavlja parove. C2 se meri tek na pravom paketu.
- **Interfejs `hall/`** je napisao task 06, a 05-3 ga koristi. Ako se potpisi promene, lead dogovara sa sesijom taska 06 preko Luke.
- **Od taska 06 treba** (pitanje 1 na kartici): da server prima POWER (za R-1), `pack` u `Fall` i `frozenRun()` (za obnovu runde), i `GET /api/op/export` u `main` (za fazu 2). Ako izvoza nema do faze 2, Luka odlučuje kako se meri C2.
- **Brzina servera:** task 06 meri opterećenje na golom skakaču. Nova simulacija je sporija, pa se `tools/load` pokreće ponovo (06, R3).
- Testovi drže stalnim seme po satu, ritam crtanja i visinu ekrana. Bot koji pamti, `match.mjs` sa dva ritma crtanja i proba na iPhone SE visini (528 px, Playwright) menjaju po jednu od tih dimenzija.

---

## Checkpoints

```
K-S — ugovor simulacije (kraj faze 1, pre objave)
Granica rizika: nova simulacija (kapije, roj, moći, nastavak) daje drugačiji ishod na telefonu i na serveru, ili server odbija ispravne runde.
Šta mora da važi: `tools/match.mjs --local` prolazi u Chromium-u i WebKit-u prema Node-u, na rundama sa kapijama, Air-om i CONTINUE; `tools/match.mjs --base` prolazi protiv lokalnog servera na rundama samo sa MOVE, a sa Air-om kad task 06 prima POWER; zlatna runda verzije 2 prolazi; adversarial testovi 05-4 prolaze; bot koji pamti ne pogađa preko 90%; `SIM_VERSION` je 2; lint, `tsc`, `vitest` i `npm run build` prolaze.
Oracle / provera: `npm run lint`, `npm run check`, `npm test`, `npm run build`, `node tools/match.mjs --local`, `node tools/match.mjs --base <lokalni server>`, izlaz bot-testa.
Uslov za stop ili rollback: bilo koje neslaganje → popravka pre objave; nema objave dok K-S ne prođe (R-1).
Ishod: delimično, 2026-12-06 07:27, na `e0a5d4c`. Prošlo je:
- `npm run lint`, `npm run check` i `npm run build`;
- `npm test`: sim 40/40, klijent 67/67, ostali workspace-ovi prolaze;
- `node design/check-tuning.mjs`: „all rules hold";
- `node tools/match.mjs --local`: „MATCH --local: PASS, 12 runs". Chromium i WebKit daju isto što i Node, i na rundama sa Air-om, sa CONTINUE i na najdužoj rundi (36000 koraka, 6000 poteza);
- izvršilac 05-1 javlja `--base` protiv lokalnog servera: „PASS, 8 runs", samo MOVE;
- bot koji pamti: 47,2% (607/1286), granica je 90%. Nasumičan bot: 52,5% na dve ploče, 34,2% na tri. Prava ploča levo 366, desno 379;
- igrač koji ništa ne dira gubi rundu zbog roja za oko 19 s, a bot koji ne greši za 110 do 124 s.

Ostaje: adversarial testovi 05-4, i `--base` sa Air-om kad se u granu spoji server taska 06.
```

```
K-L — Luka igra (faza 2, posle objave)
Granica rizika: igra radi po testovima, ali nije jasna ili nije zabavna.
Šta mora da važi: Luka odigra bar tri runde na svom telefonu preko javne adrese i kaže: čip se čita, vođenje palcem je prirodno, „još jednu" — da ili ne, sa jednom rečenicom zašto.
Oracle / provera: Lukina reč (H), doslovno u `Relayed human input`.
Uslov za stop ili rollback: „ne" na čitanje → pravilo za stop iz C2; „ne" na zabavu → Luka bira šta se menja pre C2.
Ishod:
```

```
C2 — kapije u brzini (zamenjuje C2 iz `00-init`, Lukina odluka uz `continue 05`)
Granica rizika: igrač bira kapiju nasumično ili napamet, pa Kotlin ne nosi potez.
Šta mora da važi: na redovima bez sijalice, sa dve kapije, bar 21 tačan izbor od bar 30 (pri slučaju od 50% to je p ≈ 0,02). Redovi sa tri kapije i redovi sa sijalicom vode se odvojeno. Poželjno ljudi van tima; ako ih nema, tim, i to se zapiše.
Oracle / provera: `sim/tools/report.ts` nad izvozom servera; isti izlaz daje i trajanje runde (kriterijum 3).
Uslov za stop ili rollback: ispod praga → redom: veći čipovi, samo dve kapije, sporiji rast brzine (`tuning.json`); ako ni tada ne raste, kapije ostaju, ali pogrešna ne kažnjava. Rok: odmah posle faze 1 (pitanje 3). Pošto je faza 1 sada cela igra (pitanje 8), to je oko 08:30 do 09:00, a ne 07:30.
Ishod:
```

*C3 (prva stvarna upotreba) ostaje u `00-init` i deli se sa taskom 06. Igra u njemu treba da radi na javnoj adresi.*

---

## Review

Opseg: faza 1 *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 2 *(krug 1 je dole; krug 2 počinje kod „Review krug: 2")*
Reviewer: Gemini (Neon), zamena za GPT
Šta se pregleda: grana `task/05-igra`, commit `e0a5d4c`, u odnosu na `origin/main` `97ea51e`. To su nalozi 05-1, 05-2 i 05-3 i spajanje lead-a. *Posle `e0a5d4c` na grani su još i grana taska 06 (`1d894e4`, spojila je naš kod i uključila salu) i ugovor v4 (`63dd201`); to je van opsega ovog kruga i ulazi u završni review.*
Fokus 1, ugovor i invarijante `sim/`:
- isti ishod na telefonu i serveru;
- protokol CONTINUE (`nalozi/05-1.md`, tačka 4);
- `maxHeight`, `hashOf` i `SIM_VERSION`;
- pravila iz `docs/dizajn.md` §1 prema kodu;
- mesto prave ploče se ne pamti.

Fokus 2, granica `client/src/ui` i `client/src/hall`:
- tok posle pada: isti `runId`, `[fellAtStep, 3, 0]`, `restore`;
- `frozenRun`, `recruitMission`, `offerBank`, `reserveInputs`;
- `ui/hall-port.ts` prema stvarnom `client/src/hall/index.ts` na `origin/task/06-server-i-sala`.

Kriterijumi: odeljak „Acceptance kriterijumi — važeća verzija".
Pravilo za ovaj task (config): novi krug traže blocker, high, neispunjen kriterijum ili medium koji utiče na kriterijum; ostali medium nalazi idu u Deferred.
Prepravka materijalna: da — krug 1: 2 high, 2 medium, 2 low i 4 pala adversarial testa; svi se primenjuju (`claude-pass.md`, „Apply — 05, review krug 1"). Simulacija prelazi na verziju 3. Sledi `confirm 05` (krug 2).

**Odluke izvršioca 05-1 koje lead prihvata** (lako se vraćaju; reviewer ih sme osporiti):
- `View.bestY` je sidro kamere: najviša tačka posle povratka u zaštiti ili posle CONTINUE. Rezultat je i dalje `height`.
- Platforma za CONTINUE stoji na visini nogu u koraku pada.
- AIR dok red kapija čeka: red se uklanja, a par i sijalica prelaze na sledeći red.
- Sijalica posle greške je `max(1, preostalo)` i ne sabira se.
- Na Hard roj kreće u 10. s, ali ne dodiruje do 15. s.
- Platforma sa `gone` ostaje u `view` još 30 koraka.
- Dozvola za CONTINUE nije u otisku.
- `maxHeight` je gruba granica, najveća brzina naviše × broj koraka.

**Review krug: 2** (opseg: faza 1) · `confirm 05` → Gemini (Neon) · 2026-12-06 08:22
Šta se pregleda: grana `task/05-igra`, commit `cdef3a3` (posle `693c024` još i šira prilazna platforma u `tuning.json`; ranije `845e899`, `63b7e06`, `d114814`, `9fe7639`, `3c508e7`; poslednje: sim v6 sa probnim redovima, 2 odgovora, uputstvo, ekran posle pada sa QR, krupan kod sa štanda; poslednje: sim v5, sijalica na prvom redu svakog para, sporija Kodee-jeva animacija; poslednje: tempo roja na Normal u `tuning.json`; dodati su promena nadimka u redu `val player`, znak zaštite i simulacija verzije 4: 7 s zaštite posle oživljavanja i jači skok), u odnosu na `e0a5d4c` (krug 1). Ulazi:
- **Primena nalaza kruga 1:**
  - simulacija verzije 3 (`efadbfc`, spojeno u `5f5871c`): R1, R2, R3, R4 i A1–A2; uz to nema preklapanja platformi (`CLEAR_PX`), testovi `sim/test/review.test.ts` i `sim/test/overlap.test.ts`;
  - klijent, R5 i R6 (`5f9d2d3`);
  - događaj `return` posle povratka u zaštiti, da telefon uzme Kodee-jev novi položaj kao cilj (`845e899`).
- **Izmene posle kruga 1, po Lukinim rečima** (doslovno u `Relayed human input`):
  - ugovor v4: MOVE u svakom koraku, `MAX_INPUTS` 36000, telo runde 640 KB, regrutov izveštaj 32 KB (`63dd201`);
  - engleski paketi taska 08, engleski tekstovi i Kodee crtan po okviru lika (`e399d84`);
  - dugme AIR tačkicama (`93b4e53`);
  - oživljavanje podrazumevano uključeno (`6e05242`).
- **Spajanje grane taska 06** (`1d894e4`): ono je van opsega taska 05. Pregleda se samo granica `ui`–`hall`.

Fokus: isti kao u krugu 1 (ugovor i invarijante `sim/`; granica `ui`–`hall`), uz ugovor v4 (granice tela i broja poteza na serveru i telefonu).
Provere lead-a na `845e899`, sve prolaze:
- `npm run lint`, `npm run check` i `npm run build`;
- `npm test`: sim 80/80 (od toga 33 adversarial), server 111/111, klijent 94/94, ostali workspace-ovi;
- `node design/check-tuning.mjs`;
- `node tools/match.mjs --local`: „PASS, 12 runs".

**Confirm krug 2 (Gemini, 10:42, nad `693c024`):** svi nalazi kruga 1 zatvoreni; nov `high` C1 (`ReadyBody` `maxItems: 900` odbija regrutov izveštaj sa 901+ potezom pod ugovorom v4, lead proverio u kodu), nov `low` C2 (u „Deferred"). Lukina reč (10:43): ne implementirati ništa sada. Odluka o C1 čeka Luku (pitanje 1 na kartici).

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

**Odluka za krug 2 (ceo task): stani ceo task** — Luka, chat, 2026-12-08: „Hakton je gotov, zatvori task." Lead to čita kao `krug 2: stani ceo task`: C1 se ne popravlja, rizik je prihvaćen (`decisions.md`, „Deferred"); završni review nije urađen, pa task nije zatvoren čistim krugom nego Lukinom odlukom.

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

```
Nalaz: confirm krug 2, C2 (low) — `tools/match.mjs`, red 97, Node strana zove `replay` sa `simVersion: 2` umesto `SIM_VERSION` (6).
Zašto sada ne blokira: simulacija ne grana po `round.simVersion`, pa poklapanje i dalje prolazi 12/12; menja se samo alat za proveru, ne igra.
Revisit trigger: prva izmena simulacije koja zavisi od `simVersion`, ili sledeći rad na `tools/match.mjs`.
```

```
Nalaz: confirm krug 2, C1 (high) — `server/src/routes/revive.ts`, šema `ReadyBody`, `maxItems: RECRUIT_STEPS` (900) odbija regrutov izveštaj sa 901+ potezom pod ugovorom v4; prijatelj tada ne bude oživljen.
Zašto sada ne blokira: hakaton je gotov; Luka je zatvorio task (2026-12-08). Dešava se samo ako regrut u prvih 15 s pritisne AIR i pomera palac skoro u svakom koraku (retko na Normal, verovatno na Easy).
Revisit trigger: svaka upotreba igre posle hakatona, ili sledeći rad na oživljavanju. Popravka: `maxItems: RECRUIT_STEPS * 2` i test.
```

```
Nalaz: probni pogoci (redovi 0 i 1) pune Air i približavaju moć IDE (javio izvršilac probnih redova).
Zašto sada ne blokira: igra radi kako se vidi; utiče samo na to koliko brzo dolazi Air, a C2 ih ne broji jer imaju sijalicu.
Revisit trigger: ako se u sali vidi da Air dolazi prerano, ili pre sledećeg podešavanja brojeva.
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

- **2026-12-06 oko 04:58, chat sa Claude sesijom lead-a, uz kapiju `reveal 05`:** „Koristimo fable umesto opusa i gemini neon umesto gpt astre zbog limita; reveal 05"
- **2026-12-06 oko 05:50, isti chat:** „moras svih 9 pitanja da mi objasnis detaljnije, i gde se sta nalazi (kriterijumi, c2 i ostale oznake), jer sam dosta sleep deprived i context switchujem izmedju vise taskova, pa sam zaboravio sta je sta, a nemam vremena da trazim rucno" — lead je objasnio svih devet pitanja u chatu.
- **2026-12-06 oko 06:00, isti chat, uz kapiju `continue 05`:** „continue 05; okvir odobren, sve po preporuci osim 8, ipak bih sve uradio odmah"
- **2026-12-06 oko 06:28, isti chat, uz kapiju `continue 05`:** „continue 05; lead taska 04 je dao dva komentara:Za task 05 (tvoj): igrač koji ne vodi Kodee-ja odskače večno, pa runda ne mora da se završi. Kraj donose roj i brzina. U ekranima je još ime „Kodee skače", a ne „Kodee Jump".;"
- **2026-12-06 06:42, isti chat, odgovor na pitanje 1 (beleške taskovima 06 i 07):** „da, posalji beleske"

---

**Iz taska 06, za lead-a taska 05: odgovor na belešku od 06:42.** Upisao lead taska 06 (Claude Opus 5.5, sesija kod kaludev-a), 2026-12-06 07:15, po kaludev-ovoj potvrdi u chatu („potvrdjujem"). Kartica ovog taska nije menjana; dopisan je samo ovaj blok.

1. **POWER na serveru: urađeno**, grana `task/06-server-i-sala`, commit `7a310fd`. `POST /api/run` i `POST /api/revive/{id}/ready` primaju potez vrste 2 sa celim brojem ≥ 0; negativan je 400. Test taska 04 koji je tražio 400 za POWER je promenjen u „prima se". **U `main` toga još nema**: ulazi kad se task 06 zatvori, ili ranije na javnu adresu, objavom grane taska 06 (sledeće tačke).
2. **Paket u zamrznutoj rundi: urađeno**, isti commit. `frozenRun()` sada vraća i `pack: Pack | null`, pročitan iz `game.pack.{packHash}`. `null` znači da ga telefon nema; igra tada rundu odbacuje sa `dropFrozen(runId)`. Potpisi ostalih funkcija iz `client/src/hall/index.ts` se ne menjaju.
3. **Izvoz događaja**: `GET /api/op/export` postoji na grani taska 06 od 05:30. Na javnu adresu stiže objavom grane taska 06, a ne kroz `main`, jer task 06 ulazi u `main` tek posle završnog pregleda. Redosled koji je kaludev potvrdio: prvo objava `main` (`97ea51e`, predaja taska 04), pa objava grane taska 06. Procena: oba pre 08:00, ako kaludev bude za laptopom. To je odstupanje od pravila „od sada se objavljuje `main`" iz taska 04; grana taska 06 sadrži ceo `main`, pa se ništa iz njega ne gubi.
4. **`hall-port.ts`**: u redu. Kad zamenite telo sa `export * from '../hall'`, i oživljavanje i upis se uključuju sa naše strane (`server/src/hall/features.ts`), ali tek kad simulacija ima potez CONTINUE. Javite preko Luke kada.
- **2026-12-06 oko 07:48, isti chat:** „review-i jos nisu gotovi, lead taska 06 je uradio merge i game je na serveru, ali malo laguje. To je verovatno posledica namerne optimizacije (u tasku 04 ja mislim, ili mozda ovom), pa povecaj 6000 na 36000" — lead: ugovor v4, `63dd201` (MOVE u svakom koraku, `MAX_INPUTS` 36000, telo runde 640 KB, regrutov izveštaj 32 KB).

---

**Iz taska 06, za lead-a taska 05: nalaz A2 iz `review 06` je u vašem fajlu.** Upisao lead taska 06 (Claude Opus 5.5), 2026-12-06 08:03. Kartica ovog taska nije menjana; dopisan je samo ovaj blok.

Nalaz (GPT, `06-server-i-sala/gpt-pass.md`, „Review 06 — krug 1, poziv A", tačka 2, high): `resumeFrozen` u `client/src/main.ts` briše zamrznutu rundu kad se `packHash` razlikuje od upravo učitanog paketa. Ako operater između pada i osvežavanja promeni paket, igrač gubi nastavak, iako telefon ima sve što treba.

Predlog izmene: pri obnovi koristiti `frozen.pack` i `frozen.config` iz `frozenRun()` (vraća ih od `7a310fd`), a rundu odbaciti sa `dropFrozen(runId)` samo kad je `frozen.pack` `null`. Grana taska 06 (`6b7cfd8`) sadrži vašu granu do `63dd201`; ako izmenu napravite na svojoj grani, spojiću je.

Uz to, iz istog pregleda, kod taska 06 sada: telo runde sačuvano pod istim `runId` se više ne menja (A1), a zamrznuta runda čija runda već čeka slanje više se ne nudi posle osvežavanja.
- **2026-12-06 oko 08:10, isti chat, posle igranja objavljene verzije:** „- neka sve bude na engleskom (nije trenutno) - platforme se nekad preklapaju i to pogorsava ux - animacija kodija izgleda cudno, kao da se translira i resizuje pri promeni slike" — zatim „I jos jedno pitanje, jel dodata opcija za revive (da me ozivi prijatelj)?" i „mislio sam na tekst u komentarima, na telefonu, neka bas sve bude na engleskom". Lead: engleski i Kodee u `e399d84`; preklapanje platformi je dato pod-agentu koji popravlja `sim/` (verzija 3); odgovor o oživljavanju u chatu.
- **2026-12-06 oko 08:18, isti chat:** „Jos jedna stvar, dugme air za aktiviranje moci neka ima font od Air-a (onaj font sa tackicama)" — lead: slova „AIR" na dugmetu crta igra od tačkica (5×7), bez fajla fonta; Airov font ni znak nisu u repou ni na stranici JetBrains brenda.
- **2026-12-06 oko 08:22, isti chat:** „Neka ozivljavanje podrazumevano bude ukljuceno" — lead: `DEFAULT_SETTINGS.reviveEnabled = true` u `server/src/state.ts`, `6e05242`.
- **2026-12-06 oko 08:19, isti chat:** „Jos jedna stvar, na trenutnoj verziji koja je na serveru, kada kodi padne sa platforme (udari u crvenu liniju), prezivi par puta, ne umire odmah. Jel ovo namerno?" — lead: namerno u prvih 15 s (dizajn §1); ponovljeni povratak u prazninu je bio high nalaz, popravljen u verziji 3; pitanje 2 na kartici (vidljiv znak zaštite).
- **2026-12-06 oko 08:25, isti chat:** „Jos jedna stvar, omoguci korisniku da menja nickname, i to u kodu (izmena val player); Radim bypass pravila, stajemo sat vremena pre predaje; 2. da;" — lead: pravilo 5 (nova izrada ispod tri sata) Luka svesno zaobilazi; rad staje u 10:15, sat pre predaje; u ovom tasku se više ne pita. Pitanje 2 („protected" znak) i promena nadimka: `63b7e06`.
- **2026-12-06 oko 08:35, isti chat:** „posle ozivljavanja se brzo umre, dodaj zastitu 7 sekundi i mozda cak mali boost(skok), ako umrem a nemam platforme blizu sebe" — lead: simulacija v4, `d114814`.
- **2026-12-06 oko 08:45, isti chat:** „Jos jedno pitanje, razgovarali smo o tome u tasku 00 ali mozda nije uslo u intake - kada revivujem prijatelja, hocu da vidim njegovog duha kako igra zajedno sa mnom (tj. replay njegovog gejma). Koliko ovo komplikuje stvari sada?" — lead: procena u chatu i pitanje 2 na kartici.
- **2026-12-06 oko 09:00, isti chat:** „Jos jedna izmena, neka sporije krece (jer novi ljudi nemaju vremena da procitaju pitanja), ali neka se brze ubrzava (jer sam ja uspeo da igram 138 sekundi jednom, to mi je rekord, score oko 2000)." — lead: Normal, roj kreće sa 15 px/s (bilo 45) i ubrzava na svakih 6 s (bilo 10 s), `9fe7639`.
- **2026-12-06 oko 09:11, isti chat:** „I jos jedna stvar, umesto 5 sekundi kula 5 sekundi leaderboard, neka bude 7 sekundi kula a 3 sekunde leaderboard" — lead: to je ekran štanda taska 07; beleška upisana tasku 07.
- **2026-12-06 oko 09:50, isti chat:** „Jos jedna stvar, malo uspori animaciju (prebrza je) kodija. Duha ne pravimo, ali jel mozemo samo da obelezimo mesto na kome je prijatelj umro? Neka ide pomoc (sijalica) na svako novo pitanje prvi put kad se pojavi (da osoba vidi tacan odgovor, da ne nagadja, a onda drugi put da proba da se seti)." — lead: animacija i sijalica u `3c508e7` (sim v5); duh se ne radi; znak za mesto pada: pitanje na kartici.
- **2026-12-06 oko 10:10, isti chat:** „Znak mesta pada onda ne; dodatne stvari, na osnovu feedbacka od prvih korisnika: 1. 2 odgovora max (ne tri), nekakvo uputstvo u pocetku (za menjanje imena, za koriscenje Air moci i za slicicu sijalice sta znaci, i prve 2 platforme neka budu trivijalne nevezano za programiranje (tipa select true i onda polja true i false, i isto tako za drugu samo red i blue), i skloni medjuekran izmedju umiranja i revieovanja, neka odmah bude review screen sa qr kodom i neka bude jasnije da treba da dovedes prijatelja da te ozivi, i neka ekran ne bude skroz plain (neka bude u jetbrains temi). Kada umres drugi put (ili odustanes posle prve smrti), treba da bude jasnije da treba da se ukuca booth code, slova za to su previse mala, a za ovo ostalo privlace vise paznje; Sto se tice vremena, pomeramo na 10:35 (do tada menjamo kod)" — lead: 2 odgovora, uputstvo i kod sa štanda u `d38ace8`; probni redovi i ekran posle pada rade dva pod-agenta (Opus), spajanje do 10:35.
- **2026-12-06 oko 10:26, isti chat:** „Jos jedna stvar, da pre kapije uvek stoji platforma lepo postavljena, da moze lakse da se izabere kroz koju kapiju da se prodje." — lead: prilazna platforma pod svakim redom kapija je 200 px (bilo 96), `cdef3a3`, samo `tuning.json`.
- **2026-12-06 oko 10:43, isti chat:** „confirm 05, ali nemoj nista da kreces da implementiras, i reci mi jel ima blockera koji bi opravdali izmene sad. Proverili smo app i radi okej" — lead: pročitao Gemini-jev confirm (krug 2), ništa ne menja u kodu; procena u chatu i pitanje 1 na kartici.
- **2026-12-08, isti chat:** „Hakton je gotov, zatvori task." — lead: `krug 2: stani ceo task`; C1 prihvaćen rizik (`decisions.md`, „Deferred"), `outcome.md`, `TASKS.md` → `closed`. Kod je već u `origin/main` (`717b284`), pa spajanje nije potrebno.
