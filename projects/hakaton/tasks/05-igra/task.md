## Za Luku — 2026-12-06 05:00 (task vodi Luka)

**Do roka: 7 h.** Okvir čeka tvoje odobrenje. Izrada i dalje čeka da se zatvori task 04, procena je oko 06:05.

Stanje: `reveal` — oba sealed pass-a su gotova (Claude i Gemini). Oznaka je **Deep**.
Od poslednjeg puta: Oba pass-a kažu isto: igra stoji ili pada na tome da li igrač u brzini zaista čita čip. Nalazi koji to menjaju:
- **C2 kakav je sada ne meri ništa.** Igrač koji bira nasumično prolazi ga u 57% slučajeva.
- **Mesto prave kapije se pamti,** jer svi u istom satu igraju isto seme.
- **Vremena za čitanje ima više nego što smo mislili.** U varijanti C igrač ima bar oko 3 s, a ne 1 do 1,5 s.
- **Kostur taska 04 nastavak posle pada (CONTINUE) daje tasku 06,** a folder `sim/` je tvoj. To sam proverio u kodu.

Pitanja (doslovno): devet pitanja; ceo tekst je odmah ispod kartice, u odeljku „Pitanja iz sealed pass-ova". Uz svako je preporuka:
1. [Claude] Kriterijume 1, 2, 5 i 9 prepisujem po dizajnu? — da
2. [Claude] Da li mesto prave kapije da zavisi i od toka runde, da se ne pamti? — da, ako bot-test pokaže da se pamti
3. [Claude] Prag C2 na bar 70% od bar 30 susreta, a rok na kraj faze 1, oko 07:30? — da
4. [Claude] Za koga je runda od 40 do 90 s? — za čoveka koji igra prvi put; tim daje samo gornju granicu
5. [Claude] Sme li deo u `sim/` da krene pre nego što se ceo 04 zatvori? — da
6. [Gemini] Da li umesto starijih kriterijuma važi `docs/dizajn.md`, a C2 meri sve redove bez sijalice? — da
7. [Gemini] Da li nastavak posle pada u `sim/` (CONTINUE) radi task 05, a ne 06? — da
8. [Gemini] Prvo tanak deo koji se igra (kapije i roj, sa nacrtom paketa), pa tek onda moći i osećaj? — da
9. [Gemini] Redosled sečenja: prvo osećaj 5–7, pa kod na platformama, a kapije, sijalica i Air poslednji? — da

Odluke: (A) **Okvir i oznaka Deep**, sa elementima iz tabele „Aktivirani elementi". Preporuka: odobri. (B) **Pitanja 1–9.** Ako se slažeš sa svim preporukama, dovoljan je odgovor „okvir odobren, 1–9 po preporuci".
Posle tvog odgovora: lead u `continue 05` piše plan sa fazama, checkpoint-ima i testovima, pa `challenge 05` ide Gemini-ju. Ako je odgovor na 7 „da", na tvoj zahtev ostavljam belešku tasku 06: CONTINUE u `sim/` piše 05. Pitanje 7 menja i plan taska 06, pa je dobro da kaludev to vidi pre odgovora.
Sledeća kapija: tvoj odgovor u `luka.md` ili u chatu, pa `continue 05` → Claude (Fable).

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
**Status:** reveal — čeka Lukino odobrenje okvira i odgovore 1–9 (od 2026-12-06 05:00)
**Oznaka:** Deep. Okidači: (1) slab oracle, kasni signal i zavisnost od korisnika: čitanje kapija u brzini, zabava i trajanje runde vide se tek kad ljudi igraju (oba pass-a); (2) ugovor u upotrebi i veliki domet: `sim/` (`SIM_VERSION`, `configFor`, `maxHeight`, CONTINUE) koriste server taska 06 i telefoni u sali, a `client/src/ui/` deli ekrane pada i kraja runde sa `client/src/hall/` (oba). `decisions.md` nema Lukino odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** Gemini (Neon)
**Zamena:** Gemini za GPT — sealed i sve dalje kapije drugog modela, zbog limita; Lukina reč uz `reveal 05` (doslovno u `Relayed human input`), 2026-12-06
**Model lead sesije:** Claude Fable od `reveal 05`, po Lukinoj reči. Claude-ov sealed pass pisao je Claude Opus 5.5. Gemini nije autor ni jednog od njih.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `sim/`, `client/src/game/`, `client/src/ui/`
**Zavisi od:** 02 (dizajn) za sealed pass; 04 (najtanji put) za izradu · sadržaj stiže iz 08
**Sesija za slanje:** kandidat — pregled i usmeravanje agenta na osećaju igre
**Next step:** Luka odobrava okvir i odgovara na pitanja 1–9; zatim `continue 05` → Claude (Fable).

### Aktivirani elementi

*Upisao `reveal 05`, iz okidača i događaja koje imenuju sealed pass-ovi. Framing diff je u `claude-pass.md`.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Solution-light sealed pass | Deep | da — Claude i Gemini, 2026-12-06 |
| Luka odobrava okvir | Deep | ne — čeka |
| Checkpoint-i u pet polja: C2 preformulisan; jedan sa Lukom posle faze 1 | slab oracle, kasni signal, zavisnost od korisnika (oba) | ne |
| Rana igriva verzija ili checkpoint sa Lukom | isto (oba) | ne |
| Checkpoint „prva stvarna upotreba" (C3 iz `00-init`, za igru u sali) | isto (oba) | ne |
| Review fokus na ugovor i invarijante: isti ishod u Node-u, Chromium-u i WebKit-u (P5 ponovljen sa kapijama, rojem, Air-om i CONTINUE); `SIM_VERSION`; `configFor`; `height ≤ maxHeight(steps)`; zastoj samo u crtanju; granica `ui` i `hall` | ugovor u upotrebi, veliki domet (oba) | ne |
| Rollout gate: nova verzija simulacije se objavljuje dok sala igra samo uz Lukino odobrenje | ugovor u upotrebi (oba) | ne |
| Plan, pa `challenge` drugog modela (Gemini) | događaj: softver u tri faze (oba) | ne |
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
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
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

## Plan

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

*Faze: posle svake faze checkpoint. Ako reviewer ne može da pregleda celinu u jednom pozivu, review ide po fazi (`Opseg: faza N`) — ta faza i njeni ugovori sa već prihvaćenim fazama. Završni review (`Opseg: završni`) pokriva ugovore između svih faza i završni acceptance, i samo on zatvara task.*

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

---

## Review

Opseg: završni | faza N *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 1
Fokus:
Prepravka materijalna: da | ne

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

- **2026-12-06 oko 04:58, chat sa Claude sesijom lead-a, uz kapiju `reveal 05`:** „Koristimo fable umesto opusa i gemini neon umesto gpt astre zbog limita; reveal 05"
