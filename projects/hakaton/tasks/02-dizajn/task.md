## Za Luku — 2026-12-06 00:37 (task vodi Jana; Claude sesiju drži Luka)

**Do roka: 11 h 23 min.** Granica ovog taska je 02:00. Po računu se probija: ono što čekaju 08 i 05 stiže oko 02:45, a ceo task oko 04:30 (odluka B).
**Odlučio lead:** brojevi u fajlu sa podešavanjima su celi, u px skice od 360 i u ms; pretvaranje u korake simulacije radi `sim/`, a potvrđuje task 01. To je odgovor na pitanje 8.

Stanje: `revealed` — oba sealed pass-a su gotova: Claude i Gemini, koji menja GPT. U okviru se slažu. Oznaka je Deep. Čekam odobrenje okvira i odgovore.
Od poslednjeg puta: Napisan je framing diff (`claude-pass.md`). · Upisani su okidači, aktivirani elementi i zamena modela.

Pitanja (doslovno):

1. [Claude] Da li do 02:00 isporučujemo samo ono što blokira 08 i 05 (prikaz kapija sa izborom, ograničenja sadržaja, brojevi i fajl), a ekrane, ime i osećaj odmah posle? Preporuka: da.
2. [Claude] Ima li noćas u sali ljudi van tima za probu čitanja? Preporuka: ako nema, probu sada radi tim, a sa strancima se ponavlja ujutru; do tada ograničenja za task 08 držimo strožim.
3. [Claude] Šta su organizatori tačno dozvolili za Kodee-ja: samo zvanične slike bez izmena, ili i naše crteže? Preporuka: zvanične slike, koje se pomeraju i naginju kao celina.
4. [Claude] Koja je dijagonala iPad-a na štandu? Preporuka: ako ne znamo, računam sa 9,7 inča i najkrupnijim slovima.
5. [Claude] Sme li ime igre da sadrži „Kodee", „Kotlin" ili „JetBrains"? Preporuka: ime bez tih reči, a Kodee i logo su na ekranu.
6. **[Gemini] Upravljanje jednim palcem:** Da li igrač vodi Kodee-ja relativnim prevlačenjem palca u donjoj zoni ekrana ili dodirom leve/desne polovine ekrana? *Preporuka:* relativno prevlačenje u donjoj traci ispod linije roja — daje preciznije ciljanje između 3 kapije bez zaklanjanja platformi i bez traženja dozvola za senzore.
7. **[Gemini] Sredstva za Kodee-ja i logo:** Da li već imamo zvanične SVG/PNG fajlove za Kodee-ja i JetBrains logo, ili dizajn treba da predvidi čiste geometrijske SVG siluete koje se lako crtaju u Canvas-u/HTML-u? *Preporuka:* ako zvanični fajlovi nisu već spremni, predvideti geometrijski SVG izgled sa jasnim slotom za zamenu zvaničnim fajlom ako stigne, da 02 i 05 ne čekaju.
8. **[Gemini] Jedinice u fajlu podešavanja (veza sa taskom 01):** Da li `02-dizajn` zadaje JSON podešavanja u logičkim/relativnim jedinicama i milisekundama (npr. širina polja `1000`, trajanja u `ms`) koje 01/05 čitaju direktno, ili čekamo da 01 prvo zada tačnu šemu za `sim/`? *Preporuka:* odmah zadati JSON sa celim brojevima u logičkim jedinicama (širina `1000`, vreme u `ms`) da 02 ne čeka 01, uz belešku da 01 samo potvrdi putanju fajla i konverziju u tikove od 1/60 s.
9. **[Gemini] Raspored iPad-a (1024×768) sa 3 m:** Da li svih pet elemenata (kula, tabela sata, tabela regruta, kod od 3 sličice, QR) moraju biti vidljivi istovremeno, ili kula + QR + kod stoje stalno dok se tabela sata i tabela regruta smenjuju svakih ~10 s? *Preporuka:* kula (levo), QR i krupni kod od 3 sličice (desno gore) stalno na ekranu radi čitljivosti sa 3 m, a dve tabele se smenjuju ili staju kompaktno desno dole — uz predviđen izgled kad su regruti/upis isključeni.
10. **[Gemini] Pravac za ime igre:** Da li ime igre treba da naglasi Kodee-ja/akciju skakanja (da radi i za paket Kotlin i za paket „agenti i Air"), ili konkretno Kotlin/Air? *Preporuka:* kratko akciono ime na engleskom (2–3 reči, lako za „Have you tried …?") vezano za Kodee-ja ili penjanje kroz kod, a JetBrains/Air u kratkom podnaslovu, da ime ostane tačno za sve pakete.
11. **[Gemini] Opseg `recommend 02` zbog granice 02:00:** S obzirom na to da je granica taska 02 u 02:00 (~1 h 45 min), da li `recommend 02` sužavamo samo na najrizičnije odluke (varijante prikaza kapija, upravljanje palcem, iPad raspored i predlozi imena), dok ostala pitanja i skice odmah razrađuje lead u `continue 02`? *Preporuka:* da — suženi `recommend 02` daje nezavisna rešenja tamo gde je najveći rizik, a čuva vreme da 05, 07 i 08 krenu na vreme.

Kako da odgovoriš brzo: podatak traže samo 2, 3, 4 i 7. Pitanja 6 i 9 ne moraš da odlučuješ sada; predlažem da idu u `recommend 02`, gde ih oba modela razrade nezavisno. Pitanje 8 sam odlučio, gore. Sa 11 se slažem. Za ostalo može „sve po preporuci".

Odluke:

- **A. Okvir.** Glavni čvor je prikaz kapija zajedno sa upravljanjem palcem. Proverava se na pravom telefonu, na mirnoj slici i u pokretu. Ograničenja sadržaja izlaze iz slučaja sa tri kapije: po računu 5 do 6 znakova po čipu. Brojevi su polazne vrednosti u jednom fajlu. iPad ima dva sloja: šta se vidi sa 3 m, a šta izbliza. Panel operatera dobija i ime događaja, težinu i nagrade; traži ih postavka, a intake ih nema. Preporuka: odobri.
- **B. Faze i vreme.** (1) Prikaz, proba, izbor, ograničenja za 08 i brojevi za 05: oko 02:45. (2) Ekrani: oko 03:40. (3) Ime, osećaj i završni review: oko 04:30. Uz to predlažem da `sealed 05` krene na prihvaćenu fazu 1, a `sealed 07` na prihvaćene ekrane, umesto da čekaju zatvaranje taska. To menja graf, pa odlučuje Luka. Preporuka: da.
- **C. Elementi.** Aktivirano je sve iz tabele niže. Opcije: (1) sve redom · (2) sve, a `challenge 02` plana teče kod Gemini-ja dok ja crtam varijante, pa ne produžava · (3) odbijaš neki element. Preporuka: 2.

Za demo (pravilo 4): framing diff u `claude-pass.md`, deo „Odluke koje je video samo drugi model". Gemini je video upravljanje palcem, koje sam ja propustio. To je stvaran primer poređenja dva agenta; ako ova sesija teče u Air-u, sačuvaj sliku.

Posle tvog odgovora: upisujem odgovore i stajem za `recommend 02` na oba modela. Obim: prikaz kapija sa upravljanjem palcem, raspored iPad-a, predlozi imena.
Sledeća kapija: `continue 02` → Claude (Fable); šalje Luka, sa odgovorima u istoj poruci. Janine odgovore prenosi Luka, ili ih Jana upiše u `luka.md` i pošalje u repo stanja.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 02-dizajn

**Tip:** research/decision
**Status:** revealed
**Oznaka:** Deep — okidači: slab oracle, kasni signal i zavisnost od korisnika: čitljivost za jednu sekundu, brojevi koji se mere tek igranjem, utisak tima (oba pass-a) · više razumnih alternativa: prikaz kapija, upravljanje palcem, raspored iPad-a, ime (oba) · veliki domet: po dokumentu grade 05, 06, 07 i 08, a fajl sa podešavanjima i ograničenja sadržaja su ugovori (Claude; Gemini isto traži kao proveru za tri potrošača) · spoljno znanje: pravila za Kodee-ja i logo, zauzetost imena (Claude). `decisions.md` nema Lukino odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** Gemini (Neon)
**Zamena:** Gemini za GPT — sealed i sve dalje kapije drugog modela, Lukina reč uz `reveal 02` (doslovno u `Relayed human input`), 2026-12-06
**Sesije:** Claude sesiju drži Luka i on šalje kapije lead-u. Jana šalje kapije Gemini-ju sa svog računara.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Jana
**Otvoren:** 2026-12-05 23:38
**Dira:** `docs/dizajn.md` i `design/` u repou `hakaton`
**Zavisi od:** odobrenog grafa · **Blokira:** 05 i 07; ograničenja prikaza za 08
**Sesija za slanje:** kandidat — varijante prikaza kapija, poređenje i izbor
**Next step:** odobrenje okvira i odgovori na pitanja sa kartice; zatim `continue 02` → Claude (Fable): upis odgovora, pa `recommend 02` → Claude (Fable) i Gemini (Neon).

### Aktivirani elementi

*Upisao `reveal 02`, 2026-12-06 00:37, iz okidača koje imenuju sealed pass-ovi. Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-06, Claude i Gemini |
| Odobrenje okvira (odluka A na kartici) | Deep, uvek | |
| `recommend 02`: nezavisne preporuke oba modela, pa sinteza lead-a. Obim: prikaz kapija sa upravljanjem palcem; raspored iPad-a; predlozi imena | okidač: više razumnih alternativa (oba pass-a) | |
| Unakrsno ispitivanje, samo o tački neslaganja | događaj: materijalno neslaganje u sintezi | uslovno; zna se posle sinteze |
| Ciljana provera zvaničnog izvora, sa datumom: pravila za Kodee-ja i logo; da li je ime zauzeto | okidač: spoljno znanje (Claude); kriterijum 7 | |
| Plan sa fazama, pa `challenge 02` → Gemini | događaj: deliverable ima više faza; važi ako se odobri odluka B | |
| Checkpoint-i sa pet polja | okidač: slab oracle (oba pass-a) | |
| Rani prototip: stranica za probu čitanja, na telefonu u ruci, mirno i u pokretu; skica iPad-a sa 3 m | okidač: slab oracle i zavisnost od korisnika (oba); kriterijum 4 | |
| Checkpoint „prva stvarna upotreba": prva igriva verzija u tasku 05; proba sa ljudima van tima kad ih bude | okidač: kasni signal (oba) | |
| Pregled sa fokusom na ugovore: fajl sa podešavanjima i ograničenja sadržaja. Kapija puštanja: taskovi 05, 07 i 08 se oslanjaju na fazu tek posle čistog pregleda te faze | okidač: veliki domet (Claude) | |
| Provera da potrošači mogu doslovno da rade po dokumentu: 05, 07 i 08 | događaj: deliverable je uputstvo za ljude i taskove (Gemini) | |
| Zapis u `decisions.md` za odluku koja se skupo vraća | odluka ispunjava kriterijum za zapis | |

*Falsifier: n/a — uslov nije aktiviran (nema novca, nepovratnosti, bezbednosti, ličnih podataka, migracije ni istovremenih zahteva).*

*Nije aktivirano:* deep research. Gemini ga izričito ne predlaže, a otvoreno pitanje je empirijsko i rešava ga proba na telefonu. · teach-back.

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

**Luka, chat uz kapiju `reveal 02`, 2026-12-06 oko 00:31:**

> Problem je sto Jana ipak nema pristup claude max planu, pa sam ja preuzeo claude sesiju, a ona izvrsava gemini (antigravity) kapije sa svog racunara. reveal 02 (btw koristi se gemini neon umesto gpt astra)
