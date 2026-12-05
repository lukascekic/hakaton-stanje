## Za Luku — 2026-12-05 23:38 (task vodi Jana)

Stanje: `intake` — graf je odobren (2026-12-05 23:58); task kreće kad su ispunjene zavisnosti iz reda „Zavisi od".
Od poslednjeg puta: Napravljen u `continue 00`, graf verzija 2.
Pitanja (doslovno): nema.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`): `sealed 02` → Claude (Fable) i GPT (Astra).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 02-dizajn

**Tip:** research/decision
**Status:** intake
**Oznaka:** *(upisuje `reveal 02`)* — očekivani okidači: slab oracle i zavisnost od korisnika (čita li se u brzini, dopada li se) · više razumnih alternativa (prikaz kapija)
**Lead:** Claude (Fable) · **Reviewer:** GPT (Astra)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Jana
**Otvoren:** 2026-12-05 23:38
**Dira:** `docs/dizajn.md` i `design/` u repou `hakaton`
**Zavisi od:** odobrenog grafa · **Blokira:** 05 i 07; ograničenja prikaza za 08
**Sesija za slanje:** kandidat — varijante prikaza kapija, poređenje i izbor
**Next step:** graf je odobren; `sealed 02` → oba modela, kad su ispunjene zavisnosti.

### Aktivirani elementi

*Popunjava `reveal 02`, iz okidača koje imenuju sealed pass-ovi.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Dizajn igre zapisan pre izrade: pravila sa brojevima, kako se problem i rešenje vide u brzini, kako igra izgleda, i svi ekrani. Lukino ključno pitanje je prikaz: fokus je na brzini, pa problem i rešenja moraju da se pročitaju za jednu sekundu.

### Pitanja koja task zatvara

1. **Pravila sa brojevima:** skok, razmak platformi, rast brzine, koliko često dolaze kapije, životi, bodovanje, kada se otključavaju moći IDE i Air i koliko traju. Cilj: srednja runda od 40 do 90 s, a početnik preživi prvih 15 s.
2. **Prikaz problema i rešenja:** kako izgleda najava neprijatelja, kako kapije i čipovi, kako pogodak i promašaj. Najmanje dve varijante.
3. **Izgled:** boje, font (predlog: JetBrains Mono), Kodee, platforme, roj, sličice neprijatelja. Boja nikad nije jedini nosilac značenja; uz nju ide oblik.
4. **Ekrani telefona:** ulaz, igra, kraj runde, oživljavanje (QR), upis (tri sličice).
5. **Ekran za iPad:** kula, tabela sata, tabela regruta, kod za upis, QR. Čita se sa 3 m.
6. **Panel operatera:** start, reset sata, izbor paketa, prekidači, statistika.
7. **Ime igre.**
8. **Osećaj:** koje stavke sa liste iz DR-9 ulaze, i kojim redom.

### Acceptance kriterijumi

1. `docs/dizajn.md` pokriva svih osam pitanja.
2. Brojevi iz pitanja 1 zapisani su i kao fajl sa podešavanjima koji task 05 čita, a ne samo kao tekst.
3. Za prikaz kapija postoje najmanje dve varijante, kao slike u stvarnoj veličini telefona (`design/`). Tim bira jednu, i razlog je zapisan.
4. Proba čitanja: slika kapije se pokaže jednu sekundu, pa gledalac kaže šta je problem i koju bi kapiju izabrao. Poželjno sa tri osobe van tima; ako ih nema, sa članovima koji varijantu nisu crtali. Ishod je upisan za svaku varijantu.
5. Svaki ekran iz pitanja 4, 5 i 6 ima skicu u stvarnoj veličini: telefon 360×640, iPad 1024×768.
6. Ograničenja za sadržaj su zapisana: koliko reči i znakova staje na neprijatelja, na čip i u ispravljen primer. Njih koristi task 08.
7. Ništa nije preuzeto iz postojeće igre: ime, lik, izgled i nivoi su naši. Kodee i logo se koriste onako kako su organizatori dozvolili.
8. Sve troje je videlo izabranu varijantu i ime, i niko se ne protivi.

### Non-goals

Kod igre · tehničke odluke (task 01) · tekst parova (task 08) · zvuk.

### Provera (oracle)

Proba čitanja u jednoj sekundi (kriterijum 4) · review drugog modela: može li task 05 da napravi igru samo iz `docs/dizajn.md`, i šta mu fali. Da li je lepo i zabavno, sudi tim; to nije izvršna provera.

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
| Razrada igre: kapije, roj, moći, kraj runde, sloj za salu | `00-init/task.md`, odeljak „Skakač sa kapijama i sloj „igra se u sali""; predlog lead-a taska 00, nivo 5 |
| Lista stavki za osećaj; 20 do 25% vremena izrade na osećaj | DR-9, odeljak 5 (nivo 3) |
| Ljude privlači ponašanje koje se vidi; rezultat koji traži tumačenje vodi razgovoru | DR-6 (nivo 3) |
| Logo i Kodee su dozvoljeni i poželjni | user assertion (organizatori, preko Luke) |
| UI je na engleskom | user assertion (Luka, `00-init`) |
| Nacrt deset Kotlin parova | iz znanja lead-a taska 00; nije proveren |
| Da li se kapija čita za jednu sekundu | unknown — meri kriterijum 4 |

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
