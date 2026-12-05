## Za Luku — 2026-12-05 23:38 (task vodi kaludev)

Stanje: `intake` — graf je odobren (2026-12-05 23:58); task kreće kad su ispunjene zavisnosti iz reda „Zavisi od".
Od poslednjeg puta: Napravljen u `continue 00`, graf verzija 2.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`): `sealed 03` → Claude (Opus) i GPT (Sol).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 03-server

**Tip:** software
**Status:** intake
**Oznaka:** *(upisuje `reveal 03`)* — očekivani okidači: tajne i bezbednost (pristup serveru, ključevi) · veliki domet greške (na istom serveru već rade druge stvari)
**Lead:** Claude (Opus) · **Reviewer:** GPT (Sol)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** kaludev
**Otvoren:** 2026-12-05 23:38
**Dira:** `deploy/` u repou `hakaton`; sam server (van repoa)
**Zavisi od:** odobrenog grafa; izvršno okruženje se postavlja kad task 01 izabere stack · **Blokira:** 04
**Sesija za slanje:** ne — sesija radi sa pristupom serveru
**Next step:** graf je odobren; `sealed 03` → oba modela, kad su ispunjene zavisnosti.

### Aktivirani elementi

*Popunjava `reveal 03`, iz okidača koje imenuju sealed pass-ovi.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Javna HTTPS adresa na kaludev-ovom serveru, na kojoj naš proces radi, sam se diže posle pada, i na koju se nova verzija šalje jednom komandom. Pri tome ništa što kaludev već hostuje ne strada, i nijedna tajna ne ulazi u repo ni u zapis sesije.

### Acceptance kriterijumi

1. Adresa provere zdravlja odgovara preko HTTPS-a sa telefona, i preko mobilnih podataka i preko Wi-Fi mreže sale. Sertifikat je važeći.
2. Probna aplikacija: telefon upiše jedan broj; proces dobije `kill -9`; sam se podigne za manje od 5 s; broj je i dalje tu.
3. Nova verzija se šalje jednom komandom iz repoa, a prethodna se vraća jednom komandom. Obe su isprobane.
4. Servisi koji su na serveru radili pre ovog taska rade i posle. Postoji spisak i provera pre i posle.
5. Tajne (ključevi, lozinke, ključ operatera) nisu u repou ni u zapisu sesije; provera pretragom. Sesija ovog taska nije među pet koje se šalju.
6. Izmereno je kašnjenje od telefona u sali do servera, preko Wi-Fi mreže i preko mobilnih podataka. Brojevi su na kartici.
7. Podaci igre su na disku van foldera verzije, i kopiraju se u pravilnim razmacima.
8. `deploy/README.md`, najviše jedna strana: kako se diže, gasi, gleda dnevnik i vraća verzija.

### Non-goals

Kod igre · API i ugovor (task 01) · tabela, oživljavanje i upis (task 06).

### Provera (oracle)

Zahtev sa telefona (kriterijum 1) · skripta gašenja (kriterijum 2) · proba slanja i vraćanja verzije (kriterijum 3) · provera servisa pre i posle (kriterijum 4) · pretraga repoa i zapisa (kriterijum 5).

### Faze

1. HTTPS, prosleđivanje do našeg procesa, pokretanje i samopodizanje. Ovo ne zavisi od stack-a i kreće odmah.
2. Izvršno okruženje po odluci taska 01, slanje i vraćanje verzije, podaci i kopije.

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
| kaludev ima server sa javnom adresom, pristupa mu preko ssh, i na njemu već hostuje neke stvari | user assertion (Luka, 2026-12-05) |
| Domen i sertifikat za HTTPS | unknown — prvi korak faze 1 |
| Šta je na serveru već instalirano i šta tamo radi | unknown — zna kaludev |
| Stack | referenced but unavailable — odlučuje task 01 |
| Bez HTTPS-a nema service worker-a, pa ni rada bez mreže | nivo 3 (DR-8); proverava task 01 u zvaničnoj dokumentaciji |
| Šalje se pet Air sesija, i tim bira kojih pet | user assertion (organizatori, preko Luke) |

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
