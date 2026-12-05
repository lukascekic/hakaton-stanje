## Za Luku — 2026-12-05 22:57 (task vodi Luka)

Stanje: `čeka odobrenje grafa` — task još nije počeo.
Od poslednjeg puta: Napravljen u `continue 00`.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`): `continue 01` → Claude (Fable).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 01-najtanji-put

**Tip:** software
**Status:** čeka odobrenje grafa
**Oznaka:** *(upisuje `continue 01`)* — očekivani okidač: ugovor koji koriste ostali taskovi (fokus review-a: ugovor i invarijante)
**Lead:** Claude (Fable) · **Reviewer:** GPT (Astra)
**Sealed:** ne — okvir i polazni ugovor su u grafu (`00-init/task.md`, „Odluka i graf"), a do roka je oko 13 h
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 22:57
**Dira:** ceo repo `hakaton` (kostur): `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `content/`, `deploy/`, `docs/ugovor.md`, `nalozi/`, koren (README, podešavanja)
**Zavisi od:** odobrenog grafa · **Blokira:** 02, 03, 04, 05
**Sesija za slanje:** kandidat — lead-ova sesija: plan, challenge, tri naloga uporedo, spajanje. Sesije naloga A, B i C se ne šalju.
**Next step:** čeka odobrenje grafa; zatim `continue 01` → Claude (Fable).

### Aktivirani elementi

*Popunjava `continue 01`. Deliverable je softver, pa plan i nezavisan `challenge` ostaju aktivirani.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

### Cilj

Jedan put koji radi od početka do kraja, na javnoj adresi: telefon otvori igru, odigra rundu golog skakača, runda stigne na server, server je sam ponovi i sačuva, a stranica za iPad je prikaže. Uz to: zaključan ugovor u `docs/ugovor.md` i kostur repoa, da 02, 03, 04 i 05 mogu da krenu uporedo.

### Acceptance kriterijumi

1. Na javnoj HTTPS adresi (kaludev-ov server) telefon otvori igru i odigra rundu, bez instalacije i bez naloga. Goli skakač: pravougaonici, platforme iz semena, vođenje palcem, pad je kraj.
2. Server ponovi rundu iz semena i zapisa poteza i dobije istu visinu kao telefon. Test: 20 snimljenih rundi, 20 poklapanja.
3. Posle `kill -9` procesa servera i ponovnog pokretanja, rezultat je i dalje na stranici za iPad.
4. `docs/ugovor.md` zaključava: stack, pravila determinizma, zapis runde, API, format paketa i vlasništvo foldera. Polazni oblik je u `00-init/task.md`, „Polazni ugovor".
5. Isti kod se pokreće lokalno jednom komandom; komanda piše u README.
6. Checkpoint C1 iz `00-init/task.md`: troje nas je odigralo sa svojih telefona, i dvoje ljudi iz drugih timova krene da igra za manje od 5 s. Ishod je upisan.

### Non-goals

Kapije, roj, moći, izgled, kraj runde sa sadržajem, oživljavanje, upis, tabela po satu, rad bez mreže, panel operatera (samo kostur stranice).

### Provera (oracle)

Test poklapanja `sim`-a (kriterijum 2) · skripta gašenja i restarta (kriterijum 3) · ručna proba sa tri telefona i dva stranca (kriterijum 6).

### Faze

1. Lead piše `docs/ugovor.md` i tri naloga u `nalozi/`. Stack je ključna tehnička odluka: donosi je plan, a ne nalog.
2. Uporedo, na grani taska, svako u svojim folderima: **A (Luka)** `sim/` i `client/`; **B (kaludev)** `server/` i `deploy/`, i HTTPS na serveru; **C (Jana)** `tablet/` i `operator/`, kostur koji čita `/api/tablet`.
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
| kaludev ima server sa javnom adresom i pristup preko ssh | user assertion (Luka, 2026-12-05) |
| HTTPS na tom serveru: domen i sertifikat | unknown — prvi korak naloga B |
| Stack nije ograničenje; IDE-ovi su IntelliJ IDEA i WebStorm | user assertion (`00-init/luka.md`) |
| TypeScript svuda, `sim/` deljen između telefona i servera | predlog lead-a taska 00; odlučuje plan ovog taska |
| Jana i kaludev imaju kloniran repo stanja i oba modela u Air-u | unknown |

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
