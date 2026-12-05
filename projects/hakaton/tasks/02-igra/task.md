## Za Luku — 2026-12-05 22:57 (task vodi Luka)

Stanje: `čeka odobrenje grafa` — task još nije počeo.
Od poslednjeg puta: Napravljen u `continue 00`.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren i task 01 zatvoren: `continue 02` → Claude (Fable).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 02-igra

**Tip:** software
**Status:** čeka odobrenje grafa
**Oznaka:** *(upisuje `continue 02`)* — očekivani okidač: slab oracle i zavisnost od korisnika (zabavno je ili nije)
**Lead:** Claude (Fable) · **Reviewer:** GPT (Astra)
**Sealed:** ne — okvir je odlučen u tasku 00 (kapije, roj, moći, kraj runde), a do roka je oko 13 h
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 22:57
**Dira:** `sim/`, `client/src/game/`, `client/src/ui/`
**Zavisi od:** 01 (zatvoren) · sadržaj stiže iz 05; do tada nacrt parova iz `00-init/task.md`
**Sesija za slanje:** kandidat — pregled i usmeravanje agenta na osećaju igre, i poređenje tri agenta (kriterijum 9)
**Next step:** čeka odobrenje grafa i zatvaranje taska 01; zatim `continue 02` → Claude (Fable).

### Aktivirani elementi

*Popunjava `continue 02`. Deliverable je softver, pa plan i nezavisan `challenge` ostaju aktivirani.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

### Cilj

Igra koju čovek posle pada odmah pokrene ponovo, i u kojoj se Kotlin i Air vide u samom potezu. Razrada je u `00-init/task.md`, odeljak „Skakač sa kapijama i sloj „igra se u sali"".

### Acceptance kriterijumi

1. Prvi potez je moguć u roku od 2 s od učitavanja. Posle pada nova runda kreće jednim dodirom, za manje od 1 s.
2. Kapije: problem je najavljen 2 do 3 s unapred (sličica i najviše dve reči). Prvo dve kapije, kasnije tri. Prava kapija izbaci uvis i na pola sekunde pokaže ispravljen kod. Pogrešna približi roj i na pola sekunde pokaže pravo rešenje. Pri prvom susretu sa parom, iznad prave kapije je sijalica.
3. Brzina raste. Srednja runda članova tima traje 40 do 90 s, mereno na 15 rundi.
4. Moći: IDE vraća sijalicu za sledeće tri kapije. Air: tri agenta uporedo zidaju stepenice 5 s, a jedna stepenica je „izmišljena" i propada.
5. Kraj runde: visina, brojevi po činovima (ručno, sa IDE-om, sa Air-om), par koji te je najviše mučio, i pitanje za čoveka sa štanda. Dugmad: ponovo, oživi, upiši (poslednja dva otvaraju ekrane taska 03).
6. Sve što menja ishod je u `sim/` i determinističko. Test poklapanja iz taska 01 prolazi i sa kapijama, rojem i moćima.
7. Igra drži 60 sličica u sekundi na telefonima tima, i radi u WebKit-u (Playwright WebKit, dok ne stigne pozajmljen iPhone).
8. Osećaj: prvih pet stavki sa liste iz DR-9 (odziv na dodir i brz restart, easing, praštanje unosa, bljesak i skupljanje pri doskoku, kratko zamrzavanje pri velikom udarcu).
9. Poređenje: prikaz kapija prave tri agenta, svaki svoju varijantu, nad istim `sim`-om. Tim ih odigra na telefonu i bira jednu. Šta je izabrano i zašto piše na kartici.
10. Checkpoint C2 iz `00-init/task.md`: ljudi van tima do trećeg susreta sa parom biraju pravu kapiju. Ishod je upisan.

### Non-goals

Zvuk kao uslov · „duh" rivala i izazov · vođenje naginjanjem telefona · tresenje · drugi paket sadržaja (stiže iz 05 kao podatak, bez izmene koda).

### Provera (oracle)

Test poklapanja `sim`-a · merenje trajanja 15 rundi · brojač sličica u sekundi · Playwright WebKit · C2 sa ljudima van tima. Da li je zabavno, sudi tim posle igranja; to nije izvršna provera.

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
| Ugovor iz taska 01 (`docs/ugovor.md`) | referenced but unavailable — nastaje u 01 |
| Nacrt deset Kotlin parova | iz znanja lead-a taska 00; nije proveren u IDE-u (proverava 05) |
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
