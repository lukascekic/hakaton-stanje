## Za Luku — 2026-12-06 07:20 (task vodi Jana; Claude sesiju drži Luka)

**Do roka (11:15): 3 h 55 min.** Obe faze su prihvaćene. Ostaje samo završni korak, i on čeka da igra taska 05 učita paket.

**Odlučio lead (lako se vraća; razlozi u `claude-pass.md`):**
- oba sitna nalaza iz review-a faze 2 su primenjena odmah (`check-pack.mjs`, `501b227`).

*Ranije:* paket Kotlin ima 8 parova, a paket „Agents and Air" 6 · izvor za Air je samo zvanična dokumentacija · tekstovi su na engleskom.

Stanje: oba paketa su gotova i prihvaćena, na grani `task/08-sadrzaj` (`501b227`). U `main` ulaze tek posle završnog review-a. Task 05 može odmah da uzme `content/kotlin.json` i `content/air.json` sa grane.
Od poslednjeg puta: Gemini je sam otvorio svih šest stranica dokumentacije i potvrdio svih 18 citata. Protivprimera nema, nalaza koji blokiraju nema. Checkpoint 3 je prošao.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: `continue 08` → Claude (Opus), šalje Luka, **kad igra taska 05 (grana `task/05-igra`) može da učita paket iz `content/`**. Tada lead proverava kriterijum 5 i sprema završni review za Gemini. Do tada za task 08 nema posla.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 08-sadrzaj

**Tip:** other
**Status:** faze 1 i 2 prihvaćene; završni korak čeka igru taska 05
**Oznaka:** Deep. Okidače imenuju oba sealed pass-a: (1) Jana ne bi mogla da vidi da je odgovor pogrešan (tačnost Kotlin tvrdnji pred ljudima iz JetBrains-a) · (2) slab oracle (čitljivost u brzini) · (3) više razumnih alternativa (koji parovi) · (4) sveže spoljno znanje (Air, faza 2)
**Lead:** Claude (Opus) · **Reviewer:** Gemini (Neon)
**Zamena:** Gemini za GPT — sealed, challenge i review. Razlog: GPT je blizu limita tokena, pa Jana šalje kapije Gemini-ju. Rekao Luka, 2026-12-06 03:14.
**Autor plana:** Claude (Opus) · **Autor isporuke:** Claude (Opus) · **Challenge i review:** Gemini (Neon)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** Jana
**Otvoren:** 2026-12-05 23:38
**Dira:** `content/`
**Zavisi od:** 01 (format paketa) i 02 (ograničenja prikaza) · nacrt parova je u `00-init/task.md`, odeljak „Odgovori na 22–24 i Lukina ideja o Kotlinu"
**Sesija za slanje:** kandidat — agent proverava svaki Kotlin par u IntelliJ IDEA
**Next step:** `continue 08` → Claude (Opus), kad igra taska 05 može da učita paket: provera kriterijuma 5 (checkpoint 2), pa `Opseg: završni` i `review 08` → Gemini.
**Kod:** grana `task/08-sadrzaj`, commit `501b227` (worktree lead-a: `hakaton-wt/08-sadrzaj`).

### Aktivirani elementi

*Upisao `reveal 08` (2026-12-06 04:45), iz okidača koje imenuju oba sealed pass-a. Kanonski dokument je verzija 0.4.0, ista kao bootstrap.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass, solution-light | Deep | da: Claude i Gemini |
| Odobrenje okvira | Deep | da — Jana, 2026-12-06 05:00 (A: da; B: da) |
| Teach-back pri izboru parova. U planu, uz svaki par dva do tri reda: zašto pravi čip rešava, zašto svaka zamka ne rešava, i gde tvrdnja prestaje da važi. Posle faze 1 reviewer daje 5 do 10 redova objašnjenja (§8.2) | okidač 1 (oba) | da: faza 1 i faza 2 — objašnjenja su u planu, a reviewer je dao po šest redova za Janu (`gemini-pass.md`, 06:41 i 07:15) |
| Nezavisan izvor koji nije model: kotlinc za Kotlin (prevođenje i pokretanje), zvanična dokumentacija za Air | okidač 1 (oba) | Kotlin: da — 35/35 kod lead-a (kotlinc 2.4.10, 06:24) i kod Gemini-ja na Janinom računaru (kotlinc 2.4.0, 06:41), isti otisak `99df2471912e0f54`. Air: zvanična dokumentacija, `content/air/IZVORI.md` (07:05) |
| Nezavisne preporuke (`recommend`) | okidač 3 (oba) | **odbijeno** — Jana, 2026-12-06 04:25, odgovor 5. Umesto toga Gemini traži protivprimere za svaku zamku, u challenge-u i u review-u. Zapis je u `decisions.md` |
| Sinteza lead-a, unakrsno ispitivanje | `recommend` | n/a — `recommend` nije rađen |
| Ciljana provera zvanične dokumentacije, za svaku tvrdnju o Air-u, sa adresom i datumom | okidač 4 (oba) | da — `content/air/IZVORI.md` (07:05): 6 parova, doslovni citati sa stranica pomoći „Air in IDEs". Gemini je nezavisno otvorio svih šest stranica i potvrdio svih 18 citata (review faze 2, 07:15) |
| Checkpoint sa pet polja posle faze 1, sa Janom | okidač 2 (oba) | da — prošao (06:50); objašnjenje za Janu je na kartici i u `gemini-pass.md` |
| Checkpoint „prvo pravo korišćenje": task 05 učita paket i runda se odigra. Tada se gleda i čitljivost, po Janinom odgovoru 2 | okidač 2 (oba) | ne (posle taska 05). Signal za probu: da li se čip `Copy` čita kao „kopija repoa (worktree)" (Gemini, review faze 2) |
| Plan | događaj: isporuka ima dve faze | da — `continue 08`, 2026-12-06 05:20 |
| `challenge` plana, sa traženjem protivprimera za svaku zamku iz tabele parova | događaj: dve faze; Jana, odgovor 5 | da — Gemini, 06:06 (`CHALLENGE_READY 08`). Svih 6 nalaza je primenjeno, nijedan nije osporen (`claude-pass.md`, 06:20) |
| Autor isporuke nije autor adversarial provere: Claude piše fajlove, Gemini traži protivprimere i ponovo pokreće proveru na Janinom računaru | događaj: jak oracle (prevođenje i pokretanje); Jana, odgovor 4 | da za fazu 1: Claude je napisao fajlove; Gemini je tražio protivprimere i ponovo pokrenuo proveru na Janinom računaru (06:41) |
| Odluke u `decisions.md` | Jana je odbila `recommend`; jezik paketa važi i za druge taskove | da, 2026-12-06 04:45 |
| Falsifier | — | n/a — uslov nije aktiviran (nema okidača za novac, bezbednost, nepovratnost, lične podatke, migraciju ili istovremenost) |
| Pregled sa fokusom na ugovor | — | n/a — ugovor se ne menja, samo se koristi; granice paketa proverava skripta |
| Rollout gate | — | n/a — uslov nije aktiviran |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

### Odluke lead-a (reveal 08)

*Tehničke, lako se vraćaju (pravilo dana 6). Prenete su na vrh kartice.*

- **Počinjemo odmah, po ugovoru i nacrtu dizajna** (Gemini, pitanje 2). Granice paketa su u `docs/ugovor.md`, odeljak 9 (`main`, `0b82a61`). Verzija 2 ugovora na grani taska 04 odeljak 9 ne menja. Kad se task 02 zatvori, proveravamo samo imena sličica i dužine.
- **Fazu 1 zatvara provera paketa prema granicama ugovora; kriterijum 5 proverava završni review** (Gemini, pitanje 3; Claude, odluka 7). Task 04 pravi šemu `Pack` u `contract/` (grana `task/04-najtanji-put`). Kad uđe u `main`, provera je koristi, uz naša dodatna pravila: dve reči u nazivu, ime sličice sa spiska, tekst sa ekrana doslovno u fajlu.
- **Kotlin ima tačno 8 parova, svaki sa svojom sličicom.** Sličica je 9, a `robot` pripada agentima. Ponavljanje sličice u paketu ne biramo, jer runda koristi 4 para. Za više od 8 parova treba nova sličica od taska 02.
- **Čipovi paketa „agenti i Air" su reči do 6 znakova, bez sličice uz čip** (Gemini, pitanje 5). Tako faza 2 ne čeka da task 05 nacrta sličice.
- **`content/kotlin.json` iz taska 04 je samo primer iz ugovora.** Task 08 ga zamenjuje, a fajl pripada tasku 08.

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Paketi sadržaja koji su tačni pred ljudima iz JetBrains-a i čitaju se za jednu sekundu. Prvo paket Kotlin, zatim paket „agenti i Air".

### Acceptance kriterijumi

1. Paket Kotlin ima najmanje 8 parova. Svaki par: neprijatelj, pravi čip, dve zamke sa razlogom zašto su pogrešne, ispravljen primer, i pitanje za čoveka sa štanda. Dužine poštuju ograničenja iz taska 02.
2. Svaki par ima dva Kotlin fajla u `content/kotlin/proof/`: „pre", koji pokazuje problem, i „posle", koji ga rešava. Skripta ih prevodi i pokreće, a ishod upisuje u `content/kotlin/proof/REZULTAT.md`. Par bez prolaza ne ulazi u paket.
3. Zamka `!!` protiv `null` je potvrđena pokretanjem: baca NullPointerException.
4. Nigde ne piše da Java nešto ne ume. Neprijatelj je bug.
5. Paket Kotlin je predat tasku 05 u formatu iz ugovora, i igra ga učita bez izmene koda.
6. Paket „agenti i Air" ima najmanje 5 parova, sa sličicama. Uz svaku tvrdnju o Air-u stoji izvor: zvanična dokumentacija ili postavka. Tvrdnja bez izvora ne ulazi.
7. Drugi model proverava svaki par: da li je tačan, i da li se neprijatelj i čipovi čitaju za jednu sekundu.

**Izmene posle sealed pass-ova** (Jana, 2026-12-06 04:25, prenosi Luka u chatu; doslovno u „Relayed human input"):

- **Kriterijum 2 se proširuje** (odgovor 3): i svaka zamka ima svoj fajl, sa ishodom koji se očekuje. Tvrdnja tipa „kompajler to hvata" ima fajl koji ne sme da se prevede.
- **Kriterijum 7 sada glasi** (odgovor 2): drugi model proverava tačnost svakog para i granice iz ugovora. Stvarnu čitljivost u igri proverava task 05.
- **Jezik** (odgovor 1): tekstovi u paketima su na engleskom, `lang: "en"`.

### Non-goals

Paket IDE (širina, ako ostane vremena) · prevod na srpski (UI je na engleskom) · izmene koda igre.

### Provera (oracle)

Skripta koja prevodi i pokreće fajlove „pre" i „posle" (kriterijumi 2 i 3) · učitavanje paketa u igri (kriterijum 5) · pregled drugog modela (kriterijum 7).

### Faze

1. Paket Kotlin: izbor parova, fajlovi za proveru, paket u formatu iz ugovora. Najkasnije 05:30.
2. Paket „agenti i Air".

### Ograničenja

**Pravila dana** — doslovno iz `00-init/task.md`:

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: ~~nedelja, 2026-12-06 12:00~~ **nedelja, 2026-12-06 11:15**, predaja kroz Google formu (`decisions.md`, 2026-12-06 05:17; ispravio lead taska 08 u `continue 08`, po Gemini-jevom nalazu C5) · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

### Noseći ulazi

| Ulaz | Status |
|---|---|
| Nacrt deset Kotlin parova | iz znanja lead-a taska 00; nijedan nije proveren u IDE-u |
| Format paketa | referenced but unavailable — odlučuje task 01 |
| Koliko reči i znakova staje na neprijatelja i čip | referenced but unavailable — odlučuje task 02 |
| Šta Air nudi | verified externally (zvanična dokumentacija, provera lead-a taska 00, 2026-12-05; `00-init/claude-pass.md`) |
| Spisak agenata u Air-u | iz postavke (Codex, Gemini, GitHub Copilot, Claude, Junie); u dokumentaciji nije potvrđen |
| Jana ima IntelliJ IDEA sa Kotlinom | unknown |

*Stanje ulaza posle sealed pass-ova (reveal, 04:45):*

| Ulaz | Status |
|---|---|
| Format paketa | verified locally: `docs/ugovor.md`, odeljak 9 (`main`, `0b82a61`); ugovor verzija 2 na grani taska 04 ga ne menja |
| Ograničenja prikaza | verified locally: `docs/dizajn.md`, odeljci 3 i 9 (`origin/main`, `e9f4f8b`; task 02 je zatvoren). Imena sličica i granice su iste kao u nacrtu `830c69a` (provera lead-a, 06:15; Gemini isto, nalaz C5) |
| Node i kotlinc na Janinom računaru | verified locally (Gemini, challenge, 06:06): Node v26.13.0, kotlinc 2.4.0 uz IntelliJ IDEA 2026.2.3, JBR 25.0.4, biblioteka korutina u `kotlinc/lib` |
| Kompajler kod lead-a | verified locally: kotlinc 2.4.10 uz IntelliJ IDEA 2026.3.1, JDK Temurin 25.0.4, oko 4,4 s po fajlu (`claude-pass.md`) |
| Jana ima IntelliJ IDEA | user assertion (Jana, 04:25) i verified locally na njenom računaru (Gemini pass: IntelliJ IDEA 2026.2.3, `kotlinc.bat` uz njega, nije u `PATH`-u) |

---

## Okvir za odobrenje (A)

*Spojen iz oba sealed pass-a i Janinih odgovora. Odobrava Jana.*

**Cilj:** paket Kotlin od 8 parova, u kome svaka tvrdnja sa ekrana ima zapisan dokaz pokretanjem. Zatim paket „agenti i Air" od bar 5 parova, u kome svaka tvrdnja ima zvaničan izvor.

**Kriterijum uspeha:** za svaki par, čovek koji zna Kotlin ne može da nađe kratak primer u kome je zamka ispravno rešenje za neprijatelja kako piše na ekranu, ili u kome pravi čip ne rešava problem. Paket prolazi proveru granica iz ugovora. Proveru vrše skripta (prevođenje i pokretanje) i Gemini (protivprimeri, i ponovno pokretanje na Janinom računaru).

**Faze:**

1. Paket Kotlin. Plan sa tabelom parova i objašnjenjima → `challenge` (Gemini) → fajlovi i skripta → review faze 1 (Gemini) → checkpoint sa Janom. Procena: gotovo oko 07:10 (pitanje B).
2. Paket „agenti i Air", sa izvorom za svaku tvrdnju. Posle faze 1; seče se po redu sečenja iz taska 00.
3. Završni review: oba paketa, i učitavanje paketa Kotlin u igri taska 05 (kriterijum 5).

**Non-goals:** kao u intake-u. Uz to, čitljivost u brzini se ovde ne meri (Jana, odgovor 2).

**Glavni rizik:** zamka koja je u nekom kontekstu ispravna, ili naziv od 12 znakova koji ne sužava problem dovoljno. Proverava se fajlom za svaku zamku i traženjem protivprimera.

---

## Pitanja iz sealed pass-ova

*Doslovno, sa izvorom i ishodom.*

| # | Pitanje (doslovno) | Ishod |
|---|---|---|
| C1 | [Claude] Na kom su jeziku tekstovi u paketu (`label`, `why`, `fixed`, `ask`)? **Preporuka: engleski, `lang: "en"`,** jer je UI na engleskom i ekran onda ne meša jezike. | Jana: „tekst je na engleskom" |
| C2 | [Claude] Kriterijum 7 traži da se neprijatelj i čipovi čitaju „za jednu sekundu". Lukina odluka od 02:00 je da se čitanje u brzini meri u tasku 05, a ne ovde. Da li kriterijum 7 postaje „drugi model proverava tačnost i granice iz ugovora; čitljivost u brzini proverava task 05"? **Preporuka: da.** | Jana: „stvarnu citljivost u igrici neka proverava task 05, a drugi model proverava tacnost i granice iz ugovora" |
| C3 | [Claude] Da li i svaka zamka dobija fajl za proveru, a ne samo „pre" i „posle"? **Preporuka: da.** Inače 15 od 16 tvrdnji o zamkama ostaje bez dokaza, a cena je oko 2 do 3 minuta prevođenja. | Jana: „radi po preporuci" |
| C4 | [Claude] Da li Jana ima IntelliJ IDEA ili kotlinc na svom računaru, da Gemini u review-u sam ponovo pokrene skriptu? **Preporuka: ako ima, Gemini pokreće skriptu.** Ako nema, Gemini proverava fajlove i `REZULTAT.md`, a skriptu ponovo pokreće Luka i ceo ispis šalje Jani. To će pisati na kartici kao slabija nezavisnost. | Jana: „ima IntelliJ idea, pokrenuce gemini review" |
| C5 | [Claude] Da li se umesto posebnog `recommend` za izbor parova u review stavlja zadatak „nađi protivprimer za svaku zamku"? **Preporuka: da,** jer to štedi oko 20 do 30 minuta do 05:30, a izbor ionako odlučuje dokaz. | Jana: „radi po preporuci". Lead dodaje i protivprimere u `challenge` plana, pre izrade fajlova |
| G1 | [Gemini] Na kom jeziku pišemo `why`, `ask` i `lang` u paketima (`ugovor.md` ima primer na srpskom, dok je UI na engleskom)? Preporuka: engleski (`"lang": "en"`), da ekran na kraju runde ne meša jezike. | Duplikat C1; odgovoreno |
| G2 | [Gemini] Krećemo li sa izborom Kotlin parova i proof fajlovima odmah prema zaključanom `docs/ugovor.md` i nacrtu `docs/dizajn.md` (odeljci 3 i 9), ili čekamo zatvaranje taska 02? Preporuka: krenuti odmah po nacrtu (granica Faze 1 je 05:30), pa posle zatvaranja taska 02 samo proveriti da li su se promenila imena ikona ili granice dužine. | Odlučio lead po preporuci („Odluke lead-a") |
| G3 | [Gemini] Ako task 05 još ne postoji do 05:30, da li Fazu 1 proveravamo automatskim JSON validatorom prema ugovoru i dizajnu, a kriterijum 5 (stvarno učitavanje u igri) potvrđujemo čim task 04/05 bude spreman? Preporuka: da, kako Faza 1 ne bi stajala zbog taska 05. | Odlučio lead po preporuci („Odluke lead-a") |
| G4 | [Gemini] Da li radimo pun `recommend 08` na oba modela za izbor parova, ili zbog granice Faze 1 (05:30) idemo direktno na nacrt parova + obaveznu proveru u `kotlinc`-u i strogi review drugog modela? Preporuka: za Kotlin direktno u izradu plana i proof-a uz strogi review (ušteda ~30 min), a listu parova potvrditi kratkom probom čitljivosti od 5 min sa Lukom ili kaludev-om. | Prvi deo je odgovoren Janinim odgovorom na C5. Proba čitljivosti se ne radi u ovom tasku, po Janinom odgovoru na C2 |
| G5 | [Gemini] Da li u Fazi 2 („agenti i Air") čipove pišemo isključivo kao reči do 6 znakova (rade odmah u igri bez novih ikona), ili se oslanjamo na čip-sličice iz nacrta `docs/dizajn.md` koje task 05 tek treba da nacrta? Preporuka: čiste reči do 6 znakova, da Faza 2 ne zavisi od crtanja novih ikona u tasku 05. | Odlučio lead po preporuci („Odluke lead-a") |

---

## Plan

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

*Faze: posle svake faze checkpoint. Ako reviewer ne može da pregleda celinu u jednom pozivu, review ide po fazi (`Opseg: faza N`) — ta faza i njeni ugovori sa već prihvaćenim fazama. Završni review (`Opseg: završni`) pokriva ugovore između svih faza i završni acceptance, i samo on zatvara task.*

*Autor: Claude (Opus), `continue 08`, 2026-12-06 05:20. Okvir je odobrila Jana (A, B). Plan proverava Gemini u `challenge 08`.*

**Izmene posle challenge-a** (`continue 08`, 06:20; nalazi C1 do C6 iz `gemini-pass.md`, odgovori u `claude-pass.md`). Tabele i objašnjenja niže su već ispravljeni:

- **C1:** par 4 je sada `twins-differ` („twins differ"), sa zamkama `==` i `===`. `toSet` je ispao, jer jeste rešenje za duplikate.
- **C2:** `run.mjs` pokreće kompajler direktno preko Jave, bez `kotlinc.bat`, a program pokreće sa `-cp` koji uključuje i biblioteku korutina.
- **C3, C4, C6:** `why` je precizniji za `for`, `sleep`, `while` i `open`. Par 8 se dokazuje redosledom ispisa umesto merenjem vremena. Par 6 je svojstvo klase u svih pet fajlova, a par 3 koristi `when` izraz.
- **C5:** rok je 11:15 (pravilo 5). Dizajn je u `main`, i granice su iste.
- **Ispravka lead-a:** `val` i `var` se razlikuju samo poslednjim znakom. Plan je od 05:20 tvrdio da takvih parova nema; ima ih jedan (par 6). Dizajn dozvoljava dva, a `check-pack.mjs` ih broji.

### Zadatak za `challenge 08` (Jana, odgovor 5)

Uz proveru da li plan pokriva kriterijume (lens 1), Gemini za **svaku zamku iz tabele ispod** pokuša da napiše najviše pet linija Kotlina u kojima ta zamka rešava neprijatelja kako piše na ekranu. Isto pokuša i za slučaj u kome pravi čip ne rešava problem.

**Pravilo za protivprimer.** Protivprimer važi samo ako je baš taj čip ono što rešava problem. Kod protivprimera se od koda neprijatelja razlikuje samo za čip, u njegovoj prirodnoj sintaksi. Na primer, `.let { … }` sa `try`/`finally` nije protivprimer za `.let`, jer zatvara `finally`, a ne `let`. Tako i `for` nad kopijom liste (`xs.toList()`) nije protivprimer za `for`, jer problem rešava kopija. Svaki protivprimer koji važi je nalaz. Par se tada preformuliše ili ispada.

Falsifier se ne radi (n/a, tabela aktiviranih elemenata).

### Faza 1: paket Kotlin

**Pravila izbora** (iz odobrenog okvira):

- Neprijatelj je bug koji se vidi: izuzetak, pogrešan ispis ili greška pri prevođenju.
- Svaka tvrdnja sa ekrana ima fajl koji je dokazuje.
- Nijedan tekst ne pominje Javu.
- Svaki par ima tačno dve zamke. Nijedna zamka nije ispravno rešenje u drugom kontekstu: `enum`, `as?`, `?:`, `when` i `async` namerno nisu zamke.
- Granice su iz ugovora: naziv ima najviše dve reči i 12 znakova, čip najviše 6 znakova, `why` do 80, `fixed` do 24, `ask` do 60.
- Svaka sličica se koristi jednom. `robot` ostaje za agente.

**Parovi** (8; `lang: "en"`):

| # | `id` | Sličica | Neprijatelj (`label`) | Pravi čip | Zamka 1 | Zamka 2 | `fixed` |
|---|---|---|---|---|---|---|---|
| 1 | `null-user` | `ghost` | null user | `?.` | `!!` | `as` | `user?.name` |
| 2 | `bad-cast` | `mask` | bad cast | `is` | `as` | `!!` | `if (a is Cat) a.meow()` |
| 3 | `missed-case` | `maze` | missed case | `sealed` | `else` | `open` | `sealed interface Shape` |
| 4 | `twins-differ` | `clone` | twins differ | `data` | `==` | `===` | `data class P(val x: Int)` |
| 5 | `leaked-file` | `leak` | leaked file | `.use` | `.let` | `.apply` | `reader.use { it.read() }` |
| 6 | `reassigned` | `lock` | reassigned | `val` | `var` | `final` | `val limit = 3` |
| 7 | `loop-removal` | `bomb` | loop removal | `filter` | `for` | `map` | `xs.filter { it > 0 }` |
| 8 | `stuck-thread` | `clock` | stuck thread | `delay` | `sleep` | `while` | `launch { delay(300) }` |

**Razlozi za zamke (`why`) i pitanja (`ask`):**

| # | `why`, zamka 1 | `why`, zamka 2 | `ask` |
|---|---|---|---|
| 1 | Throws NullPointerException when user is null. | Casting null to User throws NullPointerException. | When is !! still the right call? |
| 2 | Throws ClassCastException when it isn't a Cat. | !! only checks for null; Animal still has no meow(). | When would you use as? instead of is? |
| 3 | else swallows new subtypes; the compiler can't warn. | An open class can gain subclasses, so a when expression needs else. | sealed or enum: which would you pick here? |
| 4 | == calls equals(), which a plain class inherits as identity. | === compares references; two separate objects never match. | What else does a data class generate? |
| 5 | let only runs the block; nothing closes the reader. | apply returns the reader open; nothing closes it. | Does use close the reader if read() throws? |
| 6 | var allows the mistaken reassignment. | In Kotlin, final stops overriding, not reassignment. | Can a val list still change? |
| 7 | Removing inside a for-in loop throws ConcurrentModificationException. | map transforms every item; it never removes one. | How would you remove items in place? |
| 8 | Thread.sleep blocks the thread; coroutines sharing it wait. | A busy loop holds the thread; coroutines sharing it wait. | Why doesn't marking a function suspend help? |

Sve dužine proverava `check-pack.mjs`, i sve staju u granice. Najduži su: `why` 69 znakova (par 7), `fixed` 24 (parovi 4 i 5), `ask` 44 (par 8). Jedan par ima zamku koja se od pravog čipa razlikuje samo poslednjim znakom: par 6 (`val` i `var`). Dizajn takvih dozvoljava najviše dva para.

**Objašnjenja (teach-back): zašto pravi čip rešava, zašto zamke ne rešavaju, i gde tvrdnja prestaje da važi.**

1. **null user.** `?.` vraća `null` umesto da pozove `name` nad `null`, pa nema pada. `!!` i `as User` nad `null` bacaju NullPointerException. *Granica:* `?.` ne daje ime, nego `null`; šta dalje sa `null` (`?:`, `return`) je posebna odluka.
2. **bad cast.** Posle `a is Cat` kompajler zna da je `a` mačka (smart cast), pa je `meow()` dozvoljen. Kad je `a` pas, grana se preskače. `as Cat` nad psom baca ClassCastException. `!!` proverava samo `null` i ne menja tip, pa se `meow()` ne prevodi. *Granica:* smart cast radi samo nad vrednošću koja ne može da se promeni između provere i upotrebe (`val`, lokalna promenljiva). `is` ne vidi generički tip u vreme izvršavanja (Gemini, challenge): za `x: Any`, `x is List<Int>` se ne prevodi („erased type"), a `x is List<*>` radi.
3. **missed case.** `when` bez `else` nad `sealed` tipom mora da pokrije svaki podtip. Kad se doda `Triangle`, kompajler javlja grešku dok se grana ne doda. `else` pokrije novi podtip pogrešnim ishodom, bez upozorenja. Nad `open` klasom kompajler ne zna sve podtipove, pa `when` izraz traži `else` („Add an 'else' branch"). *Granica:* provera važi samo za `when` bez `else`; `enum` daje istu proveru. Nad `open` klasom `when` **naredba** (čiji se rezultat ne koristi) prevodi se i bez `else`, i tiho preskoči podtip (Gemini, C6); zato svi fajlovi para koriste `when` izraz.
4. **twins differ.** `data` pravi `equals` i `hashCode` od svojstava iz konstruktora, pa su `P(1)` i `P(1)` jednaki. Obična klasa nasleđuje poređenje po identitetu. Zato `==`, koji zove `equals()`, vidi dva različita objekta. `===` uvek poredi reference, pa dva posebno napravljena objekta nikad nisu ista, ni uz `data`. *Granica:* u obzir ulaze samo svojstva iz primarnog konstruktora. Svojstvo koje je niz (`IntArray`) poredi se po identitetu i u `data` klasi (Gemini, C1). `data` ne briše duplikate iz liste, nego ih samo čini jednakim; brišu ih `distinct()` i `toSet()`.
5. **leaked file.** `use` zatvara resurs i kad blok baci izuzetak. `let` i `apply` samo izvrše blok i ništa ne zatvaraju. *Granica:* `use` postoji samo za `Closeable` i `AutoCloseable`. Lenja sekvenca vraćena iz `use` (npr. `lineSequence()`) čita se tek posle zatvaranja, pa pada (Gemini, challenge).
6. **reassigned.** Nova dodela `val` vrednosti se ne prevodi. `var` je dozvoljava. `final` u Kotlinu zabranjuje nadjačavanje, a ne novu dodelu, pa `final var` i dalje može da se promeni. *Granica:* `val` zabranjuje novu dodelu, ali ne čini objekat nepromenljivim. `val` lista tipa `MutableList` može da se menja; to je i pitanje za štand.
7. **loop removal.** `filter` pravi novu listu, a ne menja listu kroz koju prolazi. Brisanje iz `ArrayList` usred `for (x in xs)` petlje baca ConcurrentModificationException. `map` menja svaku stavku i nikad ne briše. *Granica:* `filter` ne menja originalnu listu. Za brisanje u mestu služe `removeAll { }` i `retainAll { }`. Izuzetak zavisi od mesta obrisane stavke, pa su podaci izabrani tako da se izuzetak sigurno javi. Obrnuta petlja po indeksu (`for (i in xs.lastIndex downTo 0)` sa `removeAt(i)`) i `MutableIterator.remove()` brišu bez izuzetka (Gemini, C3); zato `why` govori samo o `for-in` petlji.
8. **stuck thread.** `delay` suspenduje korutinu i oslobađa nit, pa druga korutina na istoj niti radi dok prva čeka: ispis je `second-ran,first-done`. `Thread.sleep` i petlja koja čeka drže nit, pa druga korutina krene tek kad prva završi: `first-done,second-ran`. Redosled je deterministički na `runBlocking`, pa provera ne meri vreme (Gemini, C4). *Granica:* tvrdnja važi za korutine koje dele nit (`runBlocking`). Na dispečeru sa više niti i `sleep` bi išao uporedo. `delay` rešava čekanje, a ne posao koji blokira (I/O, račun); za to služi `withContext(Dispatchers.IO)` ili `Dispatchers.Default`. Zato se `suspend` ne nudi kao zamka, nego je pitanje za štand: oznaka `suspend` ne čini poziv koji blokira neblokirajućim.

**Već probano kompajlerom** (proba lead-a pri pisanju plana, kotlinc 2.4.10; ovo nije provera taska): `null as User` baca `java.lang.NullPointerException: null cannot be cast to non-null type User` · `final var` u klasi se prevodi, a nova dodela radi (ispis `30`) · `when` nad `sealed` bez grane za `Triangle` daje grešku „'when' expression must be exhaustive. Add the 'is Triangle' branch or an 'else' branch." · `a!!.meow()` nad `Animal` daje grešku „unresolved reference 'meow'". Kompajler u toj poruci sam predlaže `else`. Zato `why` za `else` kaže šta `else` sakriva, a ne da ne može da se prevede.

**Provera u izradi** (`run.mjs`, kotlinc 2.4.10, 06:24): svih 35 fajlova daje očekivan ishod. Poruke koje fajlovi `nocompile.kt` i zamke očekuju su doslovne: „Only safe (?.) or non-null asserted (!!.) calls are allowed…" (par 1), „Unresolved reference 'meow'" (par 2), „Add the 'is Triangle' branch" za `sealed` i „Add an 'else' branch" za `open` (par 3), „'val' cannot be reassigned" (par 6).

**Fajlovi i skripta** (grana `task/08-sadrzaj`, od svežeg `origin/main`):

```
content/
  kotlin.json              paket, format iz ugovora (odeljak 9), krajevi redova LF
  check-pack.mjs           provera paketa (vidi niže)
  proof-hash.mjs           otisak fajlova za proveru; koriste ga run.mjs i check-pack.mjs
  .gitattributes           LF u svakom checkout-u, i kod Jane
  kotlin/proof/
    expect.json            za svaki fajl: šta se očekuje
    run.mjs                prevodi, pokreće, poredi, piše REZULTAT.md
    REZULTAT.md            ishod poslednjeg pokretanja lead-a
    <id>/before.kt  after.kt  trap-1.kt  trap-2.kt  [nocompile.kt]
```

- **Fajlovi.** Svaki par ima „pre", „posle" i po jedan fajl za svaku zamku (Jana, odgovor 3). Zamka koja je ista kao „pre" ipak ima svoj fajl. `nocompile.kt` imaju parovi 1, 3 i 6, čija je tvrdnja „kompajler to hvata". Ukupno je 35 fajlova, oko 1 minut po pokretanju (četiri u isto vreme).
- **Šta se očekuje** (`expect.json`): `throws` (klasa izuzetka u ispisu greške) · `stdout` (tačan ispis) · `compileError` (deo poruke kompajlera, bez obzira na velika slova). `throws` i `stdout` mogu zajedno. Merenja vremena nema (C4).
- **`run.mjs`** (Node, bez zavisnosti):
  - Kompajler traži redom: promenljiva `KOTLIN_HOME`, pa Kotlin uz IntelliJ u `%LOCALAPPDATA%\Programs\` i `C:\Program Files\JetBrains\` (i `/Applications` na Mac-u). Javu traži redom: `JAVA_HOME`, pa `jbr` iz IntelliJ-a, pa `java` u `PATH`-u.
  - Kompajler pokreće direktno preko Jave (`kotlin-preloader.jar` i `kotlin-compiler.jar`, kao što radi `kotlinc.bat`), pa mu ne trebaju `kotlinc.bat`, `JAVA_HOME` ni `PATH` (C2, prvi deo). Program pokreće sa `java -cp <folder>;kotlin-stdlib.jar;kotlinx-coroutines-core-jvm.jar <Klasa>Kt` (C2, drugi deo).
  - Svaki fajl prevodi posebno, u privremeni folder van repoa, po četiri u isto vreme, i pokreće ga sa granicom od 10 s. Ceo krug traje oko 1 minut.
  - Upisuje `REZULTAT.md`: vreme, verzije kotlinc-a i Jave, otisak fajlova za proveru, i za svaki fajl očekivano, dobijeno i prolaz. Sa `--out <fajl>` piše na drugo mesto (za review, da ne menja repo), a sa `--only <par>` proverava samo jedan par.
  - Par prolazi samo ako prolaze svi njegovi fajlovi. Fajl koji postoji, a nije u `expect.json`, pada, i obrnuto. Izlazni kod je 1 ako bilo šta padne.
- **`check-pack.mjs <paket>`** proverava:
  - granice iz ugovora i dizajna: `formatVersion`, `packId` jednak imenu fajla, oblik i jedinstvenost `id`-ja, dve reči i 12 znakova u nazivu, čip do 6 znakova bez razmaka na krajevima, 1 ili 2 zamke, dužine `why`, `fixed` i `ask`, sličicu sa spiska, broj parova, bar 4 para sa dve zamke, najviše 2 para sa zamkom koja se razlikuje samo poslednjim znakom;
  - za paket Kotlin još i ovo: bar 8 parova; svaki par ima sva četiri fajla (`before`, `after`, `trap-1`, `trap-2`) u `expect.json` i na disku; svaki fajl i svaki par imaju PASS u `REZULTAT.md`; otisak u `REZULTAT.md` je isti kao otisak fajlova sada; `fixed` i pravi čip se doslovno nalaze u `after.kt`, a svaka zamka u svom fajlu;
  - za svaki paket: nema reči `java` ni u jednom obliku slova (`/\bjava\b/i`, C6), nema CRLF ni BOM, nema polja kojih nema u ugovoru.

  Šema `Pack` iz `contract/` je u `main`-u od zatvaranja taska 04 (`97ea51e`). Paket proverava test ugovora (`npm test -w contract`, „the pack in content/ is a valid pack"), i prolazi (06:28). `check-pack.mjs` zato ne uvozi šemu, nego proverava ono čega u njoj nema: dve reči u nazivu, sličice sa spiska, broj parova, zamke na poslednjem znaku, dokaz.
- **Review ne prepisuje rezultate lead-a.** Gemini pokreće `run.mjs` na Janinom računaru (Jana, odgovor 4). Ispis i verzije kompajlera upisuje u `gemini-pass.md`, a ne u repo. Ako se ishodi na dva kompajlera razlikuju, par ne ulazi dok se razlika ne objasni.

**Redosled izrade, faza 1:**

1. Grana; `expect.json`, `run.mjs` i 35 fajlova; pokretanje i `REZULTAT.md`; commit. — **urađeno**, `fc7a425`, 35/35.
2. `kotlin.json` i `check-pack.mjs`; provera; commit; grana ide na GitHub. — **urađeno**, `3306379`, `check-pack.mjs` prolazi. Zatim je spojen `main` sa zatvorenim taskom 04 (`1c4f6fc`): u sukobu oko `content/kotlin.json` zadržan je paket taska 08, po planu („Spajanje"). Svih 105 testova prolazi; grana je na GitHub-u.
3. Stop: `review 08`, `Opseg: faza 1` → Gemini. Fokus: tačnost (protivprimeri po pravilu iznad) i granice iz ugovora, uz ponovno pokretanje na Janinom računaru.
4. Posle čistog review-a: checkpoint 1 sa Janom; reviewer daje 5 do 10 redova objašnjenja (§8.2).

**Ako par ne prođe:** ispada. Rezerva su dva para, i svaki uzima sličicu para koji je ispao:
- „swapped args" → imenovani argumenti (čip `w = 3`), zamke `val` i `data`;
- „shared edit" → `copy`, zamke `.apply` i `.also`.

Rezerva prolazi istu proveru. Ako ostane manje od 8 parova, pita se Jana.

**Spajanje.** Na grani taska 04 postoji `content/kotlin.json` kao primer iz ugovora. Pri spajanju dve verzije istog fajla zadržava se verzija taska 08, jer `content/` pripada tasku 08. Paket se piše sa krajevima redova LF; task 04 to zahteva u `.gitattributes`, da otisak paketa bude isti.

### Faza 2: paket „agenti i Air" (okvirno)

- **Parovi.** Bar 5 parova, iz tabele grešaka agenata u `00-init/task.md` (odeljak „2. Air kao osnova…"). Čipovi su reči do 6 znakova (odluka lead-a). Sličice neprijatelja su sa spiska; `robot` je slobodan.
- **Izvori.** Za svaku tvrdnju o Air-u ciljana provera zvanične dokumentacije. Adresa i datum čitanja idu u `content/air/IZVORI.md`. Tvrdnja bez izvora ne ulazi.
- **Provera.** `check-pack.mjs` važi i za ovaj paket.
- **Redosled.** Tabela parova i izvori se pišu posle checkpoint-a 1. Faza ima svoj review (`Opseg: faza 2`). Ako vreme ne stigne, faza se seče po redu sečenja iz taska 00. Ako bude tesno, o sečenju se odlučuje u 08:00 (`decisions.md`, 05:17).

**Izrada faze 2** (`continue 08`, 2026-12-06 07:05; grana `task/08-sadrzaj`, `0e1f772`). Paket je `content/air.json` (`packId: air`, naslov „Agents and Air"); izvori su u `content/air/IZVORI.md`.

| # | `id` | Sličica | Neprijatelj | Pravi čip | Zamka 1 | Zamka 2 | `fixed` | Tvrdnja o Air-u (izvor u `IZVORI.md`) |
|---|---|---|---|---|---|---|---|---|
| 1 | `claims-done` | `mask` | claims done | `Review` | `Commit` | `Rerun` | Review diff, then commit | izmene se pregledaju kao diff pre commit-a |
| 2 | `lost-edits` | `clone` | lost edits | `Copy` | `Merge` | `Save` | New session in worktree | sesija može da radi u svojoj kopiji repoa (worktree) |
| 3 | `acts-unasked` | `robot` | acts unasked | `Ask` | `Full` | `Watch` | Agent asks before acting | agent traži dozvolu, zavisno od režima; korisnik bira šta sme bez pitanja |
| 4 | `self-review` | `ghost` | self review | `Other` | `Again` | `Skip` | Another agent reviews it | Air radi sa više različitih agenata |
| 5 | `both-waiting` | `clock` | both waiting | `Status` | `Wait` | `Kill` | Check the session list | lista sesija pokazuje da li sesija radi ili čeka tvoj odgovor |
| 6 | `wrong-line` | `bomb` | wrong line | `Note` | `Redo` | `Accept` | Attach line comments | beleška uz liniju ide agentu, koji odgovara ili menja kod |

Tekstovi `why` i `ask` su u paketu. Dužine proverava `check-pack.mjs`: najduži `why` ima 69 znakova (par 2), a najduže pitanje 50 (par 6). Nijedna zamka se od pravog čipa ne razlikuje samo poslednjim znakom. Šest parova je jedan više od kriterijuma: ako review obori jedan, paket i dalje ima 5.

**Izbor.** Parovi su iz tabele grešaka agenata u `00-init` (pet redova) i iz dokumentacije (beleška uz liniju). Pravi čip je ono što dokumentacija pokazuje. Zamke su potezi koji deluju razumno, a ne pomažu protiv neprijatelja kako piše na ekranu. Ton je onaj iz `00-init`: greše agenti, a Air pomaže da ih pregledaš i usmeriš. Namerno nisu zamke `Prompt` (uputstvo agentima da rade odvojeno ponekad uspe), `Revert` (dokumentacija dozvoljava vraćanje svake izmene posebno) ni `Split` (podela po fajlovima je takođe rešenje).

**Objašnjenja (teach-back).**

1. **claims done.** „Gotovo, testovi prolaze" je tvrdnja agenta. Diff u kartici Code Review pokazuje šta se stvarno promenilo. `Commit` čuva neproverene izmene, a `Rerun` daje novu tvrdnju, ne proveru. *Granica:* pregled pokazuje izmene, a ne da li su testovi pokrenuti. Pokretanje provere je sledeći korak, i na njega navodi pitanje za štand.
2. **lost edits.** Dva agenta u istom folderu prepisuju jedan drugome fajlove. Sesija u svom worktree-ju je posebna kopija i ne dira tvoj checkout. `Merge` dolazi posle i radi samo kad izmene postoje u odvojenim kopijama, a `Save` ne sprečava drugog agenta da prepiše fajl. *Granica:* worktree sprečava prepisivanje, a ne sukob: dva agenta koja menjaju iste linije i dalje dobijaju sukob pri spajanju, samo vidljiv. Worktree se bira pri pokretanju sesije; podrazumevano je `Local`.
3. **acts unasked.** U režimu koji pita, agent traži dozvolu pre akcije, a korisnik bira šta sme bez pitanja. `Full` znači manje pitanja, a `Watch` je posmatranje posle akcije. *Granica:* da li agent pita zavisi od njegovog režima („Depending on its mode"). Imena režima su na stranici samo na slici, pa ih paket ne navodi.
4. **self review.** Model koji pregleda svoj rad deli sopstvene slepe tačke; drugi agent (Codex, Junie, Claude Agent…) gleda nezavisno. `Again` ponavlja istu slepu tačku, a `Skip` pušta ono što je prvi propustio. *Granica:* drugi agent nije automatski u pravu, i dva agenta mogu da pogreše isto. Zato u našem workflow-u oba prvo rade nezavisno (sealed). Air sam ne poredi dva agenta.
5. **both waiting.** Lista sesija pokazuje da li sesija još radi ili čeka tvoj odgovor. `Wait` ne pomaže, jer agent čeka tebe, a `Kill` baca rad kome je trebao samo odgovor. *Granica:* status kaže da sesija čeka, ali ne i šta pita; to se vidi u samoj sesiji.
6. **wrong line.** Beleška uz liniju, pa „Finish & Attach Comments": agent odgovara ili menja kod, a ostatak izmene ostaje. `Redo` rizikuje delove koji su bili dobri, a `Accept` zadržava grešku. *Granica:* agent može i samo da odgovori na belešku, bez izmene koda („answers your notes or updates the code"), pa se izmena pregleda ponovo.

**Izvori.** Dokumentacija je pročitana 2026-12-06 oko 07:05, preko WebFetch-a, za lead-a. Stranice su „Air in IDEs" na `jetbrains.com/help/air-ides/`, sa datumima od 19. novembra do 3. decembra 2026. Tri objave na blogu su vratile 403 i nisu korišćene. Dokumentacija ne imenuje Gemini CLI ni GitHub Copilot, pa ih paket ne pominje. `check-pack.mjs` sada traži za paket `air` odeljak `## <id>` sa bar jednom adresom u `IZVORI.md`.

**Provera.** `check-pack.mjs` prolazi za oba paketa. Paket prolazi i šemu `Pack` iz `contract/` (proba lead-a, jer test ugovora čita samo `kotlin.json`). Svih 105 testova u repou prolazi.

### Završno

Završni review pokriva oba paketa i kriterijum 5: igra taska 05 učitava `content/kotlin.json` bez izmene koda. Uz to ide i checkpoint 2.

### Otvoreni rizici

1. Protivprimer za neku zamku (glavni rizik). Proveravaju ga `challenge` i review.
2. ~~Par 8 meri vreme~~ — zatvoren (C4): par 8 proverava redosled ispisa.
3. Kompajler kod Jane je druge verzije: 2.4.0, a kod lead-a 2.4.10. To se beleži, a razlika u ishodu zadržava par.
4. ~~Promene u tasku 02~~ — zatvoren: task 02 je u `main` (`e9f4f8b`), imena sličica i granice su iste.
5. ~~Node na Janinom računaru~~ — zatvoren (C2): Node v26.13.0.
6. Kompajler u poruci za `sealed` sam predlaže `else`. Pravilo „`else` sakriva buduće slučajeve" je tvrdnja o dobroj praksi, a ne o kompajleru. Gemini proverava da li je `why` za `else` tačan.

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

```
Granica rizika:
Šta mora da važi:
Oracle / provera:
Uslov za stop ili rollback:
Ishod:
```

**Checkpoint 1: paket Kotlin, posle faze 1, sa Janom**

```
Granica rizika: paket Kotlin ide tasku 05 i pred ljude iz JetBrains-a.
Šta mora da važi: svih 35 fajlova daje očekivan ishod i kod lead-a (kotlinc 2.4.10) i kod Gemini-ja (Janin računar, kotlinc 2.4.0); check-pack.mjs prolazi; Gemini nije našao protivprimer po pravilu iz plana; nigde se ne pominje Java.
Oracle / provera: run.mjs i REZULTAT.md (obe verzije kompajlera), check-pack.mjs, review faze 1.
Uslov za stop ili rollback: par koji ne prođe ispada. Ako ostane manje od 8 parova, ulazi rezerva; ako ni ona ne prođe, pita se Jana.
Ishod: prošao (06:50). 35/35 na oba kompajlera, isti otisak 99df2471912e0f54; check-pack.mjs prolazi; Gemini nije našao protivprimer (review faze 1, 0 blocker/high/medium); reč „Java" ne postoji u paketu. Rezerva nije bila potrebna.
```

**Checkpoint 2: prvo pravo korišćenje, posle taska 05**

```
Granica rizika: paket u igri.
Šta mora da važi: igra taska 05 učitava content/kotlin.json bez izmene koda; odigra se runda sa 4 para, i sa tri kapije za par koji ima dve zamke.
Oracle / provera: učitavanje u igri (lokalno ili na javnoj adresi); čitljivost posmatra task 05 (Jana, odgovor 2).
Uslov za stop ili rollback: ako igra odbije paket, popravlja se paket, a ne kod igre. Ako je greška u igri, ide tasku 05.
Ishod: —
```

**Checkpoint 3: paket „agenti i Air", posle faze 2**

```
Granica rizika: tvrdnje o Air-u pred ljudima iz JetBrains-a.
Šta mora da važi: bar 5 parova; svaka tvrdnja ima adresu zvanične dokumentacije i datum čitanja; check-pack.mjs prolazi.
Oracle / provera: content/air/IZVORI.md, review faze 2.
Uslov za stop ili rollback: tvrdnja bez izvora ispada; ako ostane manje od 5 parova, pita se Jana.
Ishod: prošao (07:20). 6 parova (bar 5); za svaku tvrdnju adresa, doslovan citat i datum stranice u content/air/IZVORI.md; Gemini je nezavisno potvrdio svih 18 citata; check-pack.mjs prolazi; protivprimera nema (review faze 2, 0 blocker/high/medium).
```

---

## Review

Opseg: faza 2 *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 1
Fokus:
1. **Izvori, nezavisno.** Za svaki par u `content/air.json` pročitati sam adrese iz `content/air/IZVORI.md` i potvrditi: (a) citat postoji doslovno, (b) podržava tvrdnju sa ekrana (čip, `fixed`, `ask`). Ako Jana ima Air (ili Air u IntelliJ-u), proveriti da li se to tako vidi i tamo. Tvrdnja bez izvora je nalaz.
2. **Protivprimeri.** Za svaku zamku: kratak realan slučaj u kome baš taj potez sam rešava neprijatelja kako piše na ekranu (naziv do 12 znakova). Isto za slučaj u kome pravi čip ne rešava problem. Posebno `Merge` (par 2), `Watch` (par 3), `Again` (par 4) i `Wait` (par 5).
3. **Granice i provera.** `node content/check-pack.mjs content/kotlin.json content/air.json` na grani `task/08-sadrzaj`, commit `0e1f772`. Izmene u `check-pack.mjs` posle faze 1 (`31dcc04`: L1 i L2; `0e1f772`: provera izvora) niko još nije pregledao, pa su u ovom opsegu.
4. **Ton.** Greše agenti, a ne Air; nijedan tekst se ne ruga proizvodu (`00-init`, odeljak „2. Air kao osnova").

Van opsega: paket Kotlin, koji je prihvaćen u fazi 1 (osim izmena u `check-pack.mjs`), i učitavanje u igri (kriterijum 5, završni review).
Prepravka materijalna: ne. Krug 1: 0 blocker, 0 high, 0 medium, 2 low. Oba low su primenjena u `check-pack.mjs` (`501b227`); paketi se nisu menjali (`claude-pass.md`, „Apply 08 — review faze 2").

**Faza 2: prihvaćena (krug 1)** — 2026-12-06 07:20.

### Faza 1 (završen opseg)

*Opseg faza 1, završen.*
Krug: 1
Fokus faze 1:
1. **Tačnost, protivprimeri.** Za svaku zamku i svaki pravi čip u `content/kotlin.json`, protivprimer po pravilu iz plana („Pravilo za protivprimer"). Posebno par 4, koji je posle C1 nov: `twins differ`, `data`, zamke `==` i `===`.
2. **Ponovno pokretanje na Janinom računaru.** Grana `task/08-sadrzaj`, commit `1c4f6fc`. Iz korena repoa pokrenuti `node content/kotlin/proof/run.mjs --out <privremeni fajl van repoa>` (ne menja `REZULTAT.md` u repou), pa `node content/check-pack.mjs content/kotlin.json`. U `gemini-pass.md` upisati verziju kotlinc-a i Jave, zbir i svaki fajl koji se razlikuje od `REZULTAT.md` lead-a.
3. **Da li fajl dokazuje tvrdnju sa ekrana.** Za svaki `why`: da li fajl zamke pokazuje baš to što `why` kaže, i da li se kod zamke od koda neprijatelja razlikuje samo za čip.
4. **Granice iz ugovora i dizajna.** `docs/ugovor.md`, odeljak 9; `docs/dizajn.md`, odeljci 3 i 9. Da li `check-pack.mjs` proverava ono što tvrdi.

Van opsega: paket „agenti i Air" (faza 2) i učitavanje u igri (kriterijum 5, završni review). Čitljivost u igri meri task 05.
Prepravka materijalna (faza 1): ne. Krug 1: 0 blocker, 0 high, 0 medium, 2 low. Oba low su primenjena u `check-pack.mjs` (`31dcc04`), a dokaz se nije menjao (`claude-pass.md`, „Apply 08").

**Faza 1: prihvaćena (krug 1)** — 2026-12-06 06:50.

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

**2026-12-06 03:14 — Luka, terminal (Claude Code), uz kapiju `sealed 08`:**

> sealed 08; Jana nema pristup claude max planu pa ja saljem kapije a ona odgovara na pitanja i salje ih meni pa ti prosledjujem, i ona salje kapije gemini-ju (gpt je blizu limita tokena)

**2026-12-06 04:25 — Jana, prenosi Luka u terminalu (Claude Code), uz kapiju `reveal 08`.** Odgovori na pitanja 1 do 5 iz Claude-ovog sealed pass-a, koja je Luka dobio u chatu u 03:20 (u ovom fajlu C1 do C5):

> 1. tekst je na engleskom
> 2. stvarnu citljivost u igrici neka proverava task 05, a drugi model proverava tacnost i granice iz ugovora
> 3. radi po preporuci
> 4. ima IntelliJ idea, pokrenuce gemini review
> 5. radi po preporuci

**2026-12-06 05:00 — Jana, prenosi Luka u terminalu (Claude Code), uz kapiju `continue 08`.** Odgovori na pitanja A i B sa kartice od 04:45:

> janini odgovori: a: da, odobravam predlozeni okvir rada, b: da, prihvatam pomeranje roka faze 1 na novu procenu. nastavi s pripremom plana i challenga kako je predvidjeno;
