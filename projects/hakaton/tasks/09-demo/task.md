## Za Luku — 2026-12-05 23:38 (task vodi Luka)

Stanje: `intake` — graf je odobren (2026-12-05 23:58); task kreće kad su ispunjene zavisnosti iz reda „Zavisi od".
Od poslednjeg puta: Napravljen u `continue 00`, graf verzija 2.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`): `sealed 09` → Claude (Fable) i GPT (Astra).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 09-demo

**Tip:** other
**Status:** intake
**Oznaka:** *(upisuje `reveal 09`)* — očekivani okidači: zavisnost od korisnika (žiri) i kasni signal
**Lead:** Claude (Fable) · **Reviewer:** GPT (Astra)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `<state>/prezentacija/`
**Zavisi od:** ničega za skupljanje; proba demoa traži 05, 06 i 07
**Sesija za slanje:** ne — ovaj task bira pet sesija iz ostalih
**Next step:** graf je odobren; `sealed 09` → oba modela, kad su ispunjene zavisnosti.

### Aktivirani elementi

*Popunjava `reveal 09`, iz okidača koje imenuju sealed pass-ovi.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Demo uživo od 5 do 10 minuta, bez slajdova, u kome se za svako od šest merila vidi dokaz. Uz to: pet Air sesija koje šaljemo, rezerva ako nešto ne radi, i predaja rada.

Agent ovog taska na kraju svake kapije šalje i fajlove iz `prezentacija/` koje je menjao ili dodao, svaki po imenu, da stignu na ostale laptopove.

### Acceptance kriterijumi

1. `prezentacija/demo-tok.md`: tok po minutima. Za svako od šest merila piše šta se pokazuje i šta je dokaz. Piše ko govori, i šta je pripremljeno unapred (pravilo 3).
2. U toku su: član žirija igra na svom telefonu · pad i oživljavanje skeniranjem · gašenje servera usred runde i restart bez gubitka · operater menja paket · Air walkthrough. Postavka kaže da se projekat bez Air walkthrough-a ne boduje.
3. `prezentacija/sesije.md`: pet sesija za slanje, i za svaku šta žiri u njoj vidi (pregled, usmeravanje, više agenata, poređenje rezultata). Sesije su poslate i slanje je potvrđeno.
4. Slike trenutaka iz Air sesija iz ostalih taskova su u `prezentacija/air/`, svaka sa jednom rečenicom šta pokazuje (pravilo 4).
5. Rezerva: snimak ekrana cele runde i oživljavanja, i slika ekrana za iPad, sačuvani na laptopu sa kog se prezentuje.
6. Demo je jednom izgovoren naglas, sa štopericom; trajanje je na kartici.
7. Rad je predat i prijem je potvrđen. Način predaje je `unknown`: pitati organizatora čim task krene.
8. Pozajmljen iPhone: igra je odigrana na njemu bar jednom pre demoa; ishod je upisan.
9. Pre generalne probe: QR u sali otvara commit koji se pokazuje, sa proverenim paketom Kotlin. Na toj verziji je odigrana runda telefonom i rezultat se vidi na ekranu za iPad. Objavu radi kaludev, komandom iz taska 03.

### Non-goals

Slajdovi (organizatori: demo, bez prezentacije) · nova izrada posle 09:00 (pravilo 5).

### Provera (oracle)

Štoperica na probi (kriterijum 6) · potvrda prijema od organizatora (kriterijumi 3 i 7) · drugi model proverava da za svako merilo u toku stoji dokaz, a ne tvrdnja.

### Faze

1. Od početka: skupljanje slika, pitanje o načinu predaje, kostur toka.
2. Od 08:00: tok sa stvarnom igrom, izbor pet sesija.
3. Od 10:00: proba naglas, rezerva, slanje sesija, predaja.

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
| Demo traje 5 do 10 minuta, plus pitanja; bez slajdova | user assertion (organizatori, preko Luke) |
| Dva kruga: žiri obilazi stolove i bira 10 timova, pa prezentacija pred svima | user assertion (organizatori, preko Luke) |
| Šalje se pet Air sesija; tim bira kojih pet; svaki rad agenta je zasebna sesija | user assertion (organizatori, preko Luke, 2026-12-05) |
| Projekat bez Air walkthrough-a u demou se ne boduje | verified locally (`postavka.md`) |
| Način predaje rada i potvrda prijema | unknown |
| Ko prezentuje | unknown — uloge se dele kasnije (Luka, `00-init`) |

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
