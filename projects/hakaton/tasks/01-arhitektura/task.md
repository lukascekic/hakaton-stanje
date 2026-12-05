## Za Luku — 2026-12-05 23:38 (task vodi Luka)

Stanje: `intake` — graf je odobren (2026-12-05 23:58); task kreće kad su ispunjene zavisnosti iz reda „Zavisi od".
Od poslednjeg puta: Napravljen u `continue 00`, graf verzija 2.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`): `sealed 01` → Claude (Fable) i GPT (Astra).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 01-arhitektura

**Tip:** research/decision
**Status:** intake
**Oznaka:** *(upisuje `reveal 01`)* — očekivani okidači: više razumnih alternativa (stack, čuvanje stanja, provera rezultata) · ugovor koji koriste svi taskovi izrade · istovremeni zahtevi i stanje koje mora da preživi restart · sveže spoljno znanje (šta browser na iPhone-u i iPad-u ume)
**Lead:** Claude (Fable) · **Reviewer:** GPT (Astra)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `docs/arhitektura.md` i `docs/ugovor.md` u repou `hakaton`; `<state>/decisions.md`
**Zavisi od:** odobrenog grafa · **Blokira:** 04, i format paketa za 08
**Sesija za slanje:** kandidat — dva nezavisna pogleda na arhitekturu, pa poređenje i odluka
**Next step:** graf je odobren; `sealed 01` → oba modela, kad su ispunjene zavisnosti.

### Aktivirani elementi

*Popunjava `reveal 01`, iz okidača koje imenuju sealed pass-ovi.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Tehničke odluke projekta donete jednom, pre koda, i zapisane tako da taskovi izrade rade uporedo bez dogovaranja. Posebno: čime ispunjavamo i dokazujemo „Technical Execution", koji nosi 25%.

### Pitanja koja task zatvara

1. **Stack:** jezik i alati za telefon, server i deljeni kod igre. Stack nije ograničenje; IDE-ovi su IntelliJ IDEA i WebStorm.
2. **Istina o rezultatu:** da li server ponavlja rundu iz semena i zapisa poteza, ili samo proverava da li je rezultat moguć. Šta izbor traži od koda igre.
3. **Stanje i restart:** baza ili dnevnik upisa. Šta tačno preživljava `kill -9`: potvrđene runde, zamrznute runde, kodovi za upis, podešavanja operatera.
4. **Loša mreža i rad bez mreže:** šta radi bez mreže, kako se neposlate runde šalju kasnije, kako se izbegava dupli upis.
5. **Veza sa serverom:** obični zahtevi uz povremeno pitanje, ili stalna veza. DR-7 i DR-8 su protiv stalne veze.
6. **Ugovor:** zapis runde, API, format paketa sadržaja, vlasništvo foldera u repou.
7. **Dokazivanje:** koji testovi, koja skripta opterećenja i koja skripta gašenja; šta od toga ide u demo.
8. **Zloupotreba:** dokle idemo protiv lažnih rezultata i igrača koji sam sebe oživi, i šta svesno prihvatamo.
9. **Pokretanje:** jedna komanda lokalno i na serveru; gde su podešavanja.

Polazna tačka, koja nije odluka, stoji u `00-init/task.md`, odeljak „Polazna tačka za task 01".

### Acceptance kriterijumi

1. `docs/arhitektura.md`: za svako od devet pitanja piše odluka, razlog, odbačene alternative i nivo dokaza.
2. `docs/ugovor.md`: zapis runde, API sa primerom zahteva i odgovora za svaku putanju, format paketa i vlasništvo foldera. Provera: drugi model samo iz ugovora skicira lažni server i lažnog klijenta, i navede šta mu fali. Lista mora da ostane prazna.
3. Za svaki deo merila „Technical Execution" iz postavke (mnogo igrača zaredom, loš Wi-Fi, pad i restart bez gubitka stanja, bonus za rad bez mreže) piše koji mehanizam ga ispunjava i kojom proverom se dokazuje.
4. Tvrdnje o browseru na iPhone-u i iPad-u (service worker, Wake Lock, čuvanje podataka) proverene su u zvaničnoj dokumentaciji, sa datumom stranice.
5. Svaka odluka koja se skupo vraća ima zapis u `decisions.md`.
6. Jana i kaludev su pročitali ugovor i svako je jednom rečenicom potvrdio da po njemu može da radi svoj deo.

### Non-goals

Kod · pravila igre i izgled (task 02) · podešavanje servera (task 03).

### Provera (oracle)

Proba „napiši lažni server i klijenta samo iz ugovora" (kriterijum 2) · review drugog modela sa fokusom na ugovor i invarijante · potvrda članova (kriterijum 6).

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
| Merila i težine | verified locally (`postavka.md`) |
| Stack nije ograničenje; IDE-ovi su IntelliJ IDEA i WebStorm | user assertion (`00-init/luka.md`) |
| Server je kaludev-ov, sa javnom adresom | user assertion (Luka, 2026-12-05) |
| DR-2 i DR-8: mreža, restart, rad bez mreže, iPad | nivo 3; DR-8 je tanak i tvrdnje o verzijama nisu proverene |
| DR-7: bez stalne veze; isto seme, zapis poteza, „duh" | nivo 3 |
| Polazna tačka (TypeScript svuda, deljen `sim/`) | predlog lead-a taska 00, nivo 5 |
| Nemamo iPhone ni iPad; proba ide u Playwright WebKit-u, pa na pozajmljenom iPhone-u | user assertion (Luka) |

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
