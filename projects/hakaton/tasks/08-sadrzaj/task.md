## Za Luku — 2026-12-05 23:38 (task vodi Jana)

Stanje: `intake` — graf je odobren (2026-12-05 23:58); task kreće kad su ispunjene zavisnosti iz reda „Zavisi od".
Od poslednjeg puta: Napravljen u `continue 00`, graf verzija 2.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad su taskovi 01 i 02 zatvoreni (sealed pass može i ranije, čim je graf odobren, jer izbor parova ne zavisi od formata): `sealed 08` → Claude (Opus) i GPT (Sol).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 08-sadrzaj

**Tip:** other
**Status:** intake
**Oznaka:** *(upisuje `reveal 08`)* — očekivani okidači: Luka ne bi mogao da vidi da je odgovor pogrešan (tačnost Kotlin tvrdnji pred ljudima iz JetBrains-a) · više razumnih alternativa (koji parovi)
**Lead:** Claude (Opus) · **Reviewer:** GPT (Sol)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** Jana
**Otvoren:** 2026-12-05 23:38
**Dira:** `content/`
**Zavisi od:** 01 (format paketa) i 02 (ograničenja prikaza) · nacrt parova je u `00-init/task.md`, odeljak „Odgovori na 22–24 i Lukina ideja o Kotlinu"
**Sesija za slanje:** kandidat — agent proverava svaki Kotlin par u IntelliJ IDEA
**Next step:** graf je odobren; `sealed 08` → oba modela, kad su ispunjene zavisnosti.

### Aktivirani elementi

*Popunjava `reveal 08`, iz okidača koje imenuju sealed pass-ovi.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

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
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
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
