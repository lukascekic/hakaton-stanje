## Za Luku — 2026-12-05 22:57 (task vodi Jana)

Stanje: `čeka odobrenje grafa` — task još nije počeo.
Od poslednjeg puta: Napravljen u `continue 00`.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren i task 01 zatvoren: `continue 04` → Claude (Opus).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 04-ipad-i-operater

**Tip:** software
**Status:** čeka odobrenje grafa
**Oznaka:** *(upisuje `continue 04`)* — očekivani okidač: zavisnost od korisnika (operater koji igru nije pravio)
**Lead:** Claude (Opus) · **Reviewer:** GPT (Sol)
**Sealed:** ne — ugovor je zaključan u tasku 01, izgled ekrana je opisan u tasku 00, a do roka je oko 13 h
**Graf:** 00-init
**Radi:** sam
**Vodi:** Jana
**Otvoren:** 2026-12-05 22:57
**Dira:** `tablet/`, `operator/`
**Zavisi od:** 01 (zatvoren) · podatke daje server iz 03; dok ne stignu, radi nad primerima iz `docs/ugovor.md`
**Sesija za slanje:** kandidat — operater koji igru nije pravio izvodi start, promenu paketa i reset
**Next step:** čeka odobrenje grafa i zatvaranje taska 01; zatim `continue 04` → Claude (Opus).

### Aktivirani elementi

*Popunjava `continue 04`. Deliverable je softver, pa plan i nezavisan `challenge` ostaju aktivirani.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

### Cilj

Ekran za iPad koji se čita sa tri metra i pokazuje da sala igra, i panel kojim čovek sa štanda, koji nije programer, pokreće i vodi igru. iPad posle starta niko ne dira.

### Acceptance kriterijumi

1. Ekran za iPad, ležeći, od 1024×768 naviše: kula sa malim Kodee-jem za svakog ko trenutno igra, na njegovoj visini; linija rekorda sata; tabela sata (prvih 10, samo upisani); tabela regruta (prvih 5); kod od tri sličice sa odbrojavanjem; QR za ulaz.
2. Čita se sa 3 m: član koji ekran nije pravio sa te udaljenosti pročita ime i visinu prvog na tabeli i kod od tri sličice.
3. Novi upis se pojavi na tabeli za najviše 3 s, tako da se vidi da je stigao.
4. Ekran se sam oporavlja: kad server nestane pa se vrati, nastavlja bez dodira. Ekran se ne gasi (Wake Lock gde postoji; gde ne postoji, piše na panelu šta operater treba da podesi).
5. Panel operatera, na jednoj adresi i uz ključ: start, reset sata, izbor paketa, prekidači za oživljavanje i obavezan upis, statistika (igrači, runde, regruti, upisi po satu).
6. Član koji panel nije pravio izvede po spisku start, promenu paketa i reset, bez pomoći, za manje od 2 minuta. Vreme se upisuje na karticu.
7. Posle starta ništa na iPad-u ne traži dodir.
8. Ekran radi u WebKit-u (Playwright WebKit, dok ne stigne pravi uređaj).

### Non-goals

Kodee koji prati prolaznike (seče se prvi) · zvuk · nadvlačenje strana · izmene servera (to je task 03).

### Provera (oracle)

Slika ekrana u rezoluciji iPad-a · proba čitanja sa 3 m (kriterijum 2) · štoperica za kriterijum 6 · gašenje i podizanje servera dok je ekran otvoren (kriterijum 4).

### Faze

1. Ekran za iPad nad primerima iz ugovora, pa nad pravim serverom.
2. Panel operatera, pa proba sa članom koji ga nije pravio.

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
| Ugovor iz taska 01 (`docs/ugovor.md`), posebno `GET /api/tablet` i `/api/op/*` | referenced but unavailable — nastaje u 01 |
| Na štandu je jedan iPad; na hakatonu ga zamenjuje laptop sa istim ekranom | user assertion (organizatori i Luka, 2026-12-05) |
| Wake Lock u Safari-ju na iPad-u | nivo 3 (DR-8: od iPadOS 18.4, u PWA); nije provereno na uređaju |
| Čovek sa štanda nije programer; pokretanje mora da bude jednostavno | user assertion (organizatori) |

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
