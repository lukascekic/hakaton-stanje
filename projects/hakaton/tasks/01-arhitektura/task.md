## Za Luku — 2026-12-06 01:22 (task vodi Luka)

**Do roka: 10 h 38 min.** Granica ovog taska je 02:00; uz dva pregleda bez zastoja task se završava oko 02:00 do 02:15.

**Odlučio Luka: stack je TypeScript** („Biram typescript", 00:50, chat). Za task 03 to znači Node u Docker kontejneru.

**Odlučio lead (lako se vraća):**

- Prema tasku 03: jedan proces, jedan HTTP port, jedan folder podataka, podešavanje kroz promenljive okruženja, TLS ostaje proxy-ju, Docker kontejner koji se sam vraća posle pada.
- Čuvanje stanja: jedna SQLite tabela događaja u koju se samo dodaje.
- Runda sa starom verzijom simulacije, od pre reseta ili zakasnela se ne odbija: potvrđuje se, ali ne ulazi na tabelu. Ovo je izmena posle falsifier-a; ranije se odbijala.
- Rezervni režim provere: dok traje, na tabeli su svi rezultati, uz oznaku da tabela nije proverena. Tu odstupam od GPT-ove preporuke; razlog je u `claude-pass.md`.

Stanje: `review` — falsifier je obrađen, oba dokumenta su spremna za pregled.
Od poslednjeg puta: GPT-ov falsifier je dao šest nalaza. Svi su primenjeni, šesti uz jednu izmenu (`claude-pass.md`, „Odgovor na falsifier — 01"). · Najkrupnije: runda se posle objave više ne gubi; svaka komanda ima svoj ključ na telefonu; granice poteza i veličine zahteva su usklađene. · Grana `task/01-arhitektura`, commit `387b262`.

Pitanja (doslovno):

10. [GPT] **Odluka za Luku:** da li je „jednom po sačuvanom profilu browsera“ prihvatljiva zamena za „jednom po uređaju“? Preporučujem užu tvrdnju. Njeno prihvatanje još nije zabeleženo.

Slažem se sa preporukom. Browser ne može da dokaže koji je uređaj, pa jača garancija nije izvodljiva bez prepoznavanja uređaja. Dokumenti već nose užu tvrdnju. Odgovor ne zadržava pregled.

Odluke: nema drugih.

**Treba od tebe, uporedo sa pregledom (kriterijum 6):** pošalji Jani i kaludev-u ugovor: `https://github.com/lukascekic/hakaton-jetbrains-2026/blob/task/01-arhitektura/docs/ugovor.md`. Tabela na vrhu kaže šta ko čita. Svako potvrđuje jednom rečenicom da po njemu može da radi svoj deo; odgovore mi prenesi doslovno.

Za demo (pravilo 4): tri stvarna primera poređenja dva agenta, sva u `claude-pass.md`. Framing diff, deo „Odluke koje je video samo GPT". Sinteza, gde lead menja stav jer je GPT izvršio probu. Odgovor na falsifier, nalaz 5: GPT je izmerio da granice koje je lead napisao ne staju jedna u drugu. Ako ova sesija teče u Air-u, sačuvaj slike.

Posle tvog odgovora: upisujem odgovor na pitanje 10 i potvrde članova u `apply 01`.
Sledeća kapija: `review 01, poziv A` → GPT (Astra), pa `review 01, poziv B` → GPT (Astra), jedan za drugim; šta koji čita piše u odeljku „Review". Zatim `apply 01` → Claude (Fable). Deep research ne blokira: `research/dr-10-prompt.md` → GPT deep research.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 01-arhitektura

**Tip:** research/decision
**Status:** review
**Oznaka:** Deep — okidači: više razumnih alternativa (stack sa proverom rezultata, čuvanje stanja; oba pass-a) · istovremeni zahtevi i stanje koje mora da preživi restart (oba) · ugovor koji koriste svi taskovi izrade, veliki domet (oba) · sveže spoljno znanje o Safari-ju na iPhone-u i iPad-u (oba) · bezbednost: pravila poverenja za javni unos rezultata i oživljavanje, ključ operatera (GPT; Claude u uskom obliku) · slab oracle i kasni signal: nemamo iPhone ni iPad (Claude; GPT traži prvi prolaz na uređaju). `decisions.md` nema Lukino odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** GPT (Astra)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `docs/arhitektura.md` i `docs/ugovor.md` u repou `hakaton`; `<state>/decisions.md`
**Zavisi od:** odobrenog grafa · **Blokira:** 04, i format paketa za 08
**Sesija za slanje:** kandidat — dva nezavisna pogleda na arhitekturu, pa poređenje i odluka
**Next step:** falsifier je obrađen (`387b262`). `review 01, poziv A`, pa `review 01, poziv B` → GPT (Astra); opseg i fokusi su u odeljku „Review". Zatim `apply 01` → Claude (Fable). Otvoreno: Lukin odgovor na pitanje 10 i potvrde Jane i kaludev-a (kriterijum 6). Stack je TypeScript (Lukina odluka, 00:50).

### Aktivirani elementi

*Upisao `reveal 01`, 2026-12-06 00:15, iz okidača koje imenuju sealed pass-ovi. Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-06, oba pass-a |
| Luka odobrava okvir | Deep, uvek | da — 2026-12-06 00:38, chat uz `continue 01` (`Relayed human input`) |
| `recommend 01`: nezavisne preporuke oba modela, pa sinteza lead-a. Obim: provera rezultata zajedno sa stack-om; čuvanje stanja | okidač: više razumnih alternativa (oba pass-a) | da — 2026-12-06 00:54; sinteza u `claude-pass.md` |
| Unakrsno ispitivanje, samo o tački neslaganja | događaj: materijalno neslaganje u sintezi | n/a — uslov nije aktiviran: lead je promenio stav o čuvanju stanja, pa materijalnog neslaganja nema (sinteza, tačke 1 i 2) |
| Ciljana provera zvanične dokumentacije, sa datumom stranice: service worker, Wake Lock i čuvanje podataka u Safari-ju na iPhone-u i iPad-u; ugrađeni SQLite, ako se bira | okidač: sveže spoljno znanje (oba pass-a); kriterijum 4 | da — 2026-12-06; tabela sa datumima u `docs/arhitektura.md`. `node:sqlite`: „release candidate" u Node-u 24 |
| Falsifier u zasebnom pozivu, `falsify 01` → GPT. Predmet: nacrt `docs/arhitektura.md`, jer je on plan za taskove 04 do 08. Teče dok lead piše ugovor (Lukina odluka B, opcija 2) | okidači: bezbednost (GPT; Claude u uskom obliku) i istovremeni zahtevi (oba) | da — 2026-12-06 01:15; šest nalaza, svi primenjeni, šesti uz izmenu; `claude-pass.md`, „Odgovor na falsifier — 01"; commit koda `387b262` |
| Pregled sa fokusom na ugovor i invarijante, uz probu „lažni server i lažni klijent samo iz ugovora" | okidač: ugovor u upotrebi, veliki domet (oba pass-a); kriterijum 2 | |
| Pregled sa fokusom na bezbednost i ispravnost podataka, u zasebnom pozivu | okidači: istovremeni zahtevi (oba), bezbednost (GPT) | |
| Kapija puštanja: ugovor se zaključava i javlja taskovima izrade tek posle čistog završnog pregleda | okidači: ugovor u upotrebi, istovremeni zahtevi, bezbednost | |
| Checkpoint-i sa pet polja · checkpoint „prva stvarna upotreba" u Safari-ju na Lukinom Mac mini-ju · test jednakosti simulacije kao prvi korak taska 04. Proba na pozajmljenom iPhone-u otpada Lukinom rečju (2026-12-06 00:38): iPhone i iPad nemamo | okidač: slab oracle i kasni signal (Claude; GPT traži prvi prolaz na uređaju) | |
| Deep research DR-10: šta se na telefonima lomi, a proba na računaru ne pokaže. Ne blokira | Lukina odluka D (2026-12-06 00:38); pravilo 7 | prompt napisan: `research/dr-10-prompt.md`; izveštaj se čeka |
| Provera da čitalac može doslovno da radi po ugovoru: kriterijum 2 (drugi model) i kriterijum 6 (Jana i kaludev) | događaj: deliverable je uputstvo za ljude | |
| Zapis u `decisions.md` za svaku odluku koja se skupo vraća | odluka ispunjava kriterijum za zapis; kriterijum 5 | da — 2026-12-06 01:07, četiri zapisa, označena kao nacrt. Ako falsifier ili pregled promene odluku, dopisuje se nov zapis |

*Falsifier: `zaseban poziv` (okidač bezbednost).*

*Nije aktivirano:* plan i `challenge` — deliverable su dva dokumenta koja se prave direktno, pa uslov „softver ili više faza" ne važi.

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

**Predmet falsifier-a (`falsify 01`).** Ovaj task nema plan: deliverable su dva dokumenta. Falsifier čita nacrt arhitekture, jer je on plan za taskove 04 do 08.

- Fajl: `docs/arhitektura.md`, repo `hakaton`, grana `task/01-arhitektura`, commit `a88d27a`. Prema `972851e` dodata je jedna rečenica o opisu runde u odeljku 2.
- Na Lukinom laptopu: `C:\Users\Luka\hakaton-wt\01-arhitektura\docs\arhitektura.md`.
- Sa drugog računara: `git fetch origin`, pa `git show origin/task/01-arhitektura:docs/arhitektura.md`.
- `docs/ugovor.md` je napisan na istoj grani. Nije predmet falsifier-a; čita ga pregled.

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

Opseg: završni
Review krug: 1
Fokus: dva fokusa u dva zasebna poziva, jedan za drugim. Oba pišu u `gpt-pass.md`, pa ne idu uporedo. Lukina poruka imenuje poziv.
Prepravka materijalna: n/a — prvi krug

**Šta se čita.** Repo `hakaton`, grana `task/01-arhitektura`, commit `387b262`: `docs/ugovor.md` i `docs/arhitektura.md`. Na Lukinom laptopu: `C:\Users\Luka\hakaton-wt\01-arhitektura\docs\`. Sa drugog računara: `git fetch origin`, pa `git show origin/task/01-arhitektura:docs/ugovor.md`. Uz to `task.md`: acceptance kriterijumi, `Deferred`, `Relayed human input`. Odgovor lead-a na falsifier je u `claude-pass.md`, „Odgovor na falsifier — 01".

**Poziv A — ugovor i invarijante.** Zaglavlje u pass fajlu: `## Review 01 — krug 1, poziv A`.

1. Proba iz kriterijuma 2. Samo iz `docs/ugovor.md`, bez arhitekture, skiciraj lažni server i lažnog klijenta. Zapiši svako mesto gde ti nešto fali ili si morao da pretpostaviš. Kriterijum traži da ta lista bude prazna.
2. Invarijante I1 do I10 iz arhitekture protiv ugovora: postoji li putanja, odgovor ili redosled koji neku od njih krši.
3. Kriterijumi 1, 3, 4 i 5 iz intake-a.

**Poziv B — bezbednost i ispravnost podataka.** Zaglavlje: `## Review 01 — krug 1, poziv B`.

1. Prelazi stanja i dozvole: odeljak 6 ugovora, tabela „Šta se kada troši".
2. Istovremeni zahtevi, ponovljena isporuka i restart: odeljak 3 arhitekture, odeljak 1 ugovora.
3. Zloupotreba, ključevi i nadimak: odeljak 8 arhitekture; odeljci 7 i 8 ugovora.
4. Odstupanje lead-a od preporuke u nalazu 6 falsifier-a: da li pravilo za tabelu u rezervnom režimu drži.

**Nije predmet pregleda:** kod, jer ga ovaj task nema · pravila igre i izgled (task 02) · podešavanje servera (task 03). Kriterijum 6, potvrda Jane i kaludev-a, ide uporedo i van pregleda.

Svaki poziv završava redom `REVIEW_READY 01 krug 1`.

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

**Nalaz:** Nadimak je slobodan tekst na javnom ekranu; uvredljivo ime niko ne zaustavlja.
**Zašto sada ne blokira:** Lukina odluka, 2026-12-06 00:38: slobodan tekst ostaje, a provera jezičkim modelom se radi samo ako ostane dosta vremena. Ograničenje dužine i prikaz isključivo kao tekst ulaze u arhitekturu odmah.
**Revisit trigger:** taskovi 05, 06 i 07 su zatvoreni, a do roka je ostalo više od dva sata.

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

### 2026-12-06 oko 00:38 — chat (sesija lead-a), uz kapiju `continue 01`

Odgovori na pitanja 1 do 8 i odluke A do D sa kartice od 00:15. Verzija zahteva: `cfce362`. Doslovno:

> continue 01;
>
> 1. citamo ih podjednako brzo, prioritet je vise poena za technical execution
> 2. biramo kotlin osim ako typescript nije bolja tehnicka odluka. daj mi argumente protiv kotlina, ja naginjem ka njemu zbog zirija
> 3. linux je na serveru, docker i node su instalirani, ima i neki docker container koji je proxu za ssh tj. letsencrypt. link servera je autoservisx.rs
> 4. ne ogranicavamo se na taj nacin niti gubimo vreme na takve odluke
> 5. neka ide slobodan tekst, a deffered task (ako ostane dosta vremena) moze da bude llm koji proverava jel offensive ime i blokira takvo
> 6. Na demou nemamo ipad, ne znamo modele koji ce biti na standu, nije vazno. Iphone ne pozajmljujemo, svakako radimo demo bez iphona i ipad-a, a i razumna je pretpostavka da ce raditi u safariju. Jel mozemo da testiramo na mom mac mini m6?
> 7. moze
> 8. moze, prihvatamo mogucnost da ista osoba koristi dva uredjaja, ali garantujemo da ne moze dva puta sa istog uredjaja
>
> Odluke
> A, B i D prihvatam, a za C treba da odlucimo jel kotlin ili typescript, kad mi odgovoris na pitanje

Kako je lead to pročitao: B je prihvaćeno po preporuci sa kartice, to jest opcija 2. Odgovor na pitanje iz tačke 2 i na pitanje o Mac mini-ju je u `claude-pass.md`, odeljak „Posle Lukinih odgovora".

### 2026-12-06 oko 00:50 — chat (sesija lead-a), uz kapiju `recommend 01`

Odluka C sa kartice od 00:42. Verzija zahteva: `4a2d38d`. Doslovno:

> Biram typescript; reccomend 01
