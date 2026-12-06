## Za Luku — 2026-12-06 05:35 (task vodi Luka)

**Do roka (11:15, pomeren ranije): 5 h 40 min.** Rok taska ostaje 11:00, po tvojoj reči. Manje od tri sata ostaje od 08:15, a manje od dva od 09:15.

**Odlučio lead (lako se vraća; razlozi su u framing diff-u u `claude-pass.md`):**
- Ekran štanda je MacBook, jer iPad-a nema (odluka taska 02). Moj sealed pass je to promašio, a Gemini je bio u pravu.
- Probe idu ranije: do 06:30 svako izveze jednu sesiju; čim se objave 04 i 06, a najkasnije u 08:30, proba celog puta na javnoj adresi; u 09:00 suva proba na zamrznutom commit-u.
- Gasi se samo kontejner `hakaton-game`, jer server deli Caddy sa AutoServisX-om.
- Govorimo srpski, a UI ostaje na engleskom.

Stanje: `reveal` je gotov. Oznaka je Deep, jer oba pass-a imenuju ista dva okidača. Čeka tvoje odobrenje okvira.
Od poslednjeg puta: stigla su oba sealed pass-a (Claude Opus i Gemini). Tvoja poruka iz 05:17 je upisana: forma, rok 11:15, Opus i Gemini umesto Fable-a i GPT-a.
Pitanja (doslovno): oba modela, ispod kartice. Ovde ih je osam, kratko i sa preporukom. Dovoljan odgovor je „sve po preporuci", uz izuzetke.
1. **Okvir:** odobravaš li Deep, u suženom obliku? To znači: falsifier ide u istom pozivu sa `challenge 09`; bezbednost je jedan zaseban Gemini pregled, samo nad onim što objavljujemo (pet logova i istorija oba repoa); i ti odobravaš pre nego što repo postane javan i pre slanja forme. *Preporuka: da.*
2. **Repo stanja u predaji (tvoje pitanje):** *preporuka:* dva odvojena javna repoa, bez spajanja. U formu ide repo koda. Njegov README dobija odeljak sa linkom na `hakaton-stanje`, i oba repoa dobijaju tag `predaja`. Git ima „nested repo" (submodule), ali on ne daje ništa više od linka i taga. Pre objave: sken tajni nad celom istorijom oba repoa, i potvrda Jane i kaludev-a da njihove reči i imena smeju da budu javni. Detalji su ispod, u „Predaja dva repoa".
3. **Organizator, jednom porukom:** kada žiri kreće među stolove, koliko traje krug pred svima, i da li forma ima mesto za drugi link? *Preporuka: pitaj sada.*
4. **Pozajmljeni iPhone: od koga?** *Preporuka:* dogovori se sada, a proba je čim 04 bude objavljen. Uz to, svako od troje do 06:30 popiše svoje Air sesije i izveze jednu.
5. **Uloge.** *Preporuka:* ti govoriš i vodiš Air. kaludev gasi server, drži telefone i mrežu, i ima hotspot kao rezervu. Jana vodi ekran štanda i panel operatera. Na pitanje o delu odgovara onaj ko ga je pravio.
6. **Gasimo li javni server, samo `hakaton-game`, kao poslednji segment pre Air-a?** *Preporuka: da.*
7. **Ako paket „agenti i Air" bude isečen:** operater menja težinu i ime događaja i radi reset, a kriterijum 2 se za taj deo sužava tvojom odlukom. *Preporuka: da.*
8. **Rok 11:15 u ostalim taskovima:** da dopišem belešku na kraj `Relayed human input` otvorenih taskova 04 do 08? Kartice ne diram. *Preporuka: da*, jer agenti broje „manje od tri sata" od roka.
Odluke: Deep (1) · repo stanja u predaji (2).
Posle tvog odgovora: `continue 09` piše plan po fazama sa checkpoint-ima i kostur `demo-tok.md`. Zatim `challenge 09` → Gemini, sa falsifier-om.
Sledeća kapija: tvoj odgovor u `luka.md` ili ovde u chatu, pa `continue 09` → Claude (Opus).

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

## Pitanja oba modela (doslovno, iz sealed pass-ova)

*Stanje posle tvoje poruke iz 05:17 je u zagradi. Na kartici iznad su spojena u osam.*

- `[Claude]` 1. Da li `demo-tok.md` pokriva i obilazak stolova (prvi krug, kapija za finale) ili samo nastup pred svima? **Preporuka:** oba, iz istog kostura; verzija za sto je kraća i žiri u njoj odmah igra. *(Lead je usvojio kao odluku; pitanje 3 na kartici traži trajanje krugova.)*
- `[Claude]` 2. Ko govori, ko gasi server, a ko radi deo sa operaterom? **Preporuka:** govori Luka, sa svog laptopa. Server gasi kaludev, jer su server i alat njegovi. iPad za deo sa operaterom dajemo članu žirija, a ako neće, radi Jana. Na pitanje o nekom delu odgovara onaj ko ga je pravio. *(Kartica 5; iPad je MacBook.)*
- `[Claude]` 3. Gasimo li javni server, na kome žiri igra, ili lokalnu kopiju? **Preporuka:** javni, kao poslednji segment pre Air-a, sa `restarts` +1 i istom tabelom pre i posle. *(Kartica 6.)*
- `[Claude]` 4. Ako paket „agenti i Air" bude isečen, šta pokazuje segment „operater menja paket"? **Preporuka:** operater menja težinu i ime događaja i radi reset, a kriterijum 2 se za taj deo sužava tvojom odlukom. *(Kartica 7.)*
- `[Claude]` 5. Da li odmah, jednom porukom, pitaš organizatora: kako se predaje rad, kako se šalju sesije, kako se potvrđuje prijem, i kada žiri kreće među stolove? **Preporuka:** da, sada. Od vremena dolaska žirija zavisi da li proba i snimci mogu da idu i posle 12:00, ili sve mora pre roka. *(Delimično odgovoreno: forma, 11:15. Ostatak je kartica 3.)*
- `[Claude]` 6. Da li pozajmljeni iPhone proba igru čim je 04 objavi, a ne tek na generalnoj probi? **Preporuka:** da. Greška koja se pojavi samo na iOS-u, a otkrije se posle 09:00, više ne može da se popravi. *(Kartica 4.)*
- `[Gemini]` 1. **Organizator (odmah u fazi 1):** Možeš li odmah da pitaš organizatora: (a) kako se predaje rad i potvrđuje prijem, (b) u kom formatu/kanalu šaljemo 5 Air sesija, i (c) na kom jeziku je demo i koliko tačno traju krug 1 (sto) i krug 2 (pred svima)? **Preporuka:** Pitaj odmah; dok odgovor ne stigne, spremamo tok kao jezgro od 5 min + opcioni blok do 9 min na engleskom (jer su UI i sadržaj na engleskom), pa prilagođavamo jezik čim organizator potvrdi. *(a i b delimično odgovoreni: forma. c je kartica 3; za jezik lead je odlučio da govorimo srpski.)*
- `[Gemini]` 2. **Opseg okidača „nepovratno i tajne/bezbednost":** Da li za task 09 želiš pun Deep opseg po mapi (zaseban falsifier poziv + zaseban bezbednosni review + rollout gate), ili suženu varijantu radi vremena (~7 h do roka, po ugledu na odluku za task 06): falsifier u istom pozivu sa `challenge 09`, a bezbednost kroz obaveznu proveru tajni u svih 5 sesija i proveru bezbedne komande za restart samo `hakaton-game` + rollout gate pre slanja/predaje? **Preporuka:** Sužena varijanta + obavezan rollout gate pre slanja 5 sesija i predaje, jer pokriva sve stvarne rizike bez gubljenja vremena. *(Kartica 1.)*
- `[Gemini]` 3. **Uređaji i mreža (bez iPad-a):** Koja je tačna postavka uređaja za oba kruga i imamo li mobilni hotspot spreman ako Wi-Fi u sali zakaže? **Preporuka:** Lukin laptop = Air IDE + operater panel (i glavni izlaz na projektor u krugu 2); MacBook/drugi laptop = ekran štanda (`tablet/`); dva naša napunjena telefona uvek spremna (regrut + rezerva) + testiran mobilni hotspot kao rezerva. *(Kartica 5; postavku uređaja lead upisuje u plan po ovoj preporuci.)*
- `[Gemini]` 4. **Podela uloga za demo i Q&A:** Kako delimo vođenje demoa i odgovore na pitanja žirija? **Preporuka:** Luka vodi priču i Air walkthrough, kaludev pokreće bezbedan server-kill i pokriva mrežu/telefone, Jana vodi ekran štanda i panel operatera; u Q&A svako odgovara za svoje taskove. *(Kartica 5.)*
- `[Gemini]` 5. **Rezerva za kriterijum 2 ako kasni drugi paket („agenti i Air"):** Ako do 09:00 paket „agenti i Air" bude isečen po redu sečenja iz `00-init`, čime želiš da dokažemo „operater menja paket" u kriterijumu 2? **Preporuka:** Ako task 08 stigne bar mali drugi paket (3–4 proverena para) bez ugrožavanja Kotlina, pokazujemo promenu paketa; inače menjamo taj korak na promenu konfiguracije (težina + ime događaja + nagrada) i upisujemo izmenu kriterijuma na karticu po pravilu R5. *(Kartica 7.)*
- `[Gemini]` 6. **Inventar Air sesija i pozajmljeni iPhone:** Može li svako (ti, Jana, kaludev) u narednih 20 minuta da popiše koje stvarne Air sesije iz taskova 00–08 ima na svom laptopu (i odmah sačuva 1–2 slike ključnog trenutka pregleda/usmeravanja za `prezentacija/air/`), i znamo li od koga u sali pozajmljujemo iPhone za kriterijum 8? **Preporuka:** Odmah napraviti kratki spisak stvarnih Air sesija po laptopu (pre nego što se sesije zatvore) i unapred dogovoriti 3 minuta pozajmice iPhone-a u sali čim 04/05 budu na `hakaton.autoservisx.rs`. *(Kartica 4.)*

## Predaja dva repoa — predlog lead-a (`reveal 09`)

*Lukino pitanje iz 05:17: kako predati `hakaton-stanje`. Oba repoa su sada privatna i oba su na nalogu `lukascekic` (`gh repo view`, 05:25).*

| Način | Šta žiri vidi | Cena i rizik | Ocena |
|---|---|---|---|
| **Dva javna repoa, link u README-u, tag `predaja` na oba** | Repo koda sa stvarnom istorijom; jedan klik do kartica, pregleda i odluka | README je u korenu repoa koda, a koren pripada tasku 04. Izmena ide na kraju, posle zatvaranja taska 04. | **Preporuka** |
| Git submodule (to je „nested repo" u git-u) | Folder `hakaton-stanje @ <commit>` na GitHub-u, koji vodi na drugi repo | Repo stanja i dalje mora da bude javan. `.gitmodules` ulazi u `main` dok tri člana rade na njemu. Clone bez `--recurse-submodules` daje prazan folder. Daje isto što i link i tag. | Ne |
| Novi repo samo za predaju, sa oba spojena | Repo u kome nismo radili | Istorija se ili spaja veštački ili gubi. Organizator kaže da kod sigurno gleda, pa je pravi repo jači dokaz. Košta vremena. | Ne |
| GitHub organizacija sa oba repoa | Jedan link do oba | Repo se prenosi i adresa se menja. GitHub preusmerava staru adresu, ali to je promena na tri računara i u skriptama za objavu, u 5 ujutru. | Ne sada |

**Ako forma traži baš link na nalog**, a ne na repo: oba javna repoa se vide na profilu, pa ih zakačimo (pin).

**Šta postaje javno u repou stanja** (`git ls-files`): kartice, pass fajlovi i `luka.md` svih taskova, reči Jane i kaludev-a, `research/`, `workflow.md` i `workflow-experiments.md` (tvoj workflow), dva kaludev-ova fajla sa idejama, i imena i imejl adrese autora commit-a (Luka 150 commit-a, kaludev 59, Jana 11). Zato je uslov za objavu: sken tajni nad celom istorijom (ne samo nad poslednjom verzijom) i potvrda Jane i kaludev-a. Ako neko ne pristane, alternativa je samo repo koda, a „kako smo radili" pokazuju logovi sesija.

**Zašto se isplati:** usmeravanje agenata se u logu sesije vodene kapijama slabo vidi. Kartice, nalazi pregleda i tvoje odluke u repou stanja pokazuju upravo ono što merilo Air (15%) traži: „review and steer rather than accept everything".

---

# Task: 09-demo

**Tip:** other
**Status:** reveal — čeka Lukino odobrenje okvira
**Oznaka:** Deep. Okidači: (1) slab oracle, kasni signal i jaka zavisnost od korisnika (žiri, organizator) — oba pass-a · (2) nepovratno i tajne (predaja, slanje pet logova, javni repoi) — oba pass-a · (3) sveže spoljno znanje (izvoz Air sesija, način predaje) — Gemini. Kanonski dokument je verzija 0.4.0, ista kao bootstrap.
**Lead:** Claude (Opus) · **Reviewer:** Gemini (Neon)
**Zamena:** Claude Opus umesto Fable-a i Gemini umesto GPT-a — sealed i dalje. Razlog: tokeni. Rekao Luka, 2026-12-06 05:17.
**Autor plana:** Claude (Opus) · **Autor isporuke:** Claude (Opus) · **Challenge i review:** Gemini (Neon)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `<state>/prezentacija/`
**Zavisi od:** ničega za skupljanje; proba demoa traži 05, 06 i 07
**Sesija za slanje:** ne — ovaj task bira pet sesija iz ostalih
**Next step:** Luka odgovara na kartici (okvir Deep i pitanja 1 do 8). Zatim `continue 09` → Claude (Opus): plan po fazama sa checkpoint-ima i kostur `demo-tok.md`. Posle toga `challenge 09` → Gemini (Neon), sa falsifier-om.

### Aktivirani elementi

*Upisao `reveal 09`, 2026-12-06 05:35, iz okidača koje imenuju oba sealed pass-a.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez rešenja, oba modela | Deep | da (Claude Opus, Gemini) |
| Luka odobrava okvir | Deep | ne — kartica, pitanje 1 |
| `recommend` | — | n/a — uslov nije aktiviran: nijedan pass ne imenuje „više razumnih alternativa" |
| Ciljana provera: svako izveze jednu Air sesiju, polja forme | sveže spoljno znanje (Gemini) | ne — K1 |
| Zapis odluka | rok 11:15 i predaja kroz formu (spoljni uslov), objava repoa (nepovratno) | delimično — rok i forma su u `decisions.md` |
| Plan po fazama, pa `challenge` drugog modela | događaj: deliverable ima više faza | ne |
| Falsifier | nepovratno, tajne | ne — `isti poziv` ili `zaseban poziv`: čeka pitanje 1 |
| Bezbednosni pregled u zasebnom pozivu: pet logova, istorija oba repoa, komanda za gašenje | tajne, nepovratno | ne |
| Rollout kapija: Luka odobrava pre objave repoa i pre slanja forme | nepovratno, tajne | ne — K4 |
| Checkpoint-i sa pet polja: K1 izvoz sesija (06:30) · K2 proba puta na javnoj adresi (najkasnije 08:30, sa Lukom) · K3 suva proba na zamrznutom commit-u (09:00) · K4 rollout (najkasnije 10:45) | slab oracle; zavisnost od korisnika | ne |
| „Prva stvarna upotreba": generalna proba naglas, sa štopericom i ljudima koji stvarno govore | kasni signal; događaj: uputstvo za ljude | ne — kriterijum 6 |
| Teach-back · provera migracije · unakrsno ispitivanje | — | n/a — uslov nije aktiviran |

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

*Dopuna posle sealed pass-ova (lead, `reveal 09`):*

| Ulaz | Status |
|---|---|
| Predaja ide kroz Google formu i ima dve stavke: (1) link na javan GitHub, (2) logovi Air sesija, najviše pet. Kako se potvrđuje prijem: `unknown` | user assertion (organizator, preko Luke, 2026-12-06 05:17) |
| Radni rok je 11:15, pomeren ranije sa 12:00. Rokovi taskova se ne menjaju i ništa se ne seče; ako bude tesno, odlučuje se u 08:00 | user assertion (organizator) i H (Luka), 2026-12-06 05:17 |
| iPad-a nema; ekran štanda je u demou na MacBook-u | verified locally (`decisions.md`, odluka taska 02) |
| Igra je iza Caddy-ja koji služi i produkcioni AutoServisX; podaci su u volumenu `hakaton-data` | verified locally (`decisions.md`, odluka taska 03) |
| UI i paketi su na engleskom | verified locally (`decisions.md`, odluka taska 08) |
| Oba repoa (`hakaton-jetbrains-2026`, `hakaton-stanje`) su privatna, na nalogu `lukascekic` | verified locally (`gh repo view`, 2026-12-06 05:25) |
| `GET /api/op/state` vraća `server.restarts` i `server.startedSecAgo` | verified locally (`docs/ugovor.md` na `origin/main`) |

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

**2026-12-06 oko 05:17, chat (Claude Code, uz kapiju `reveal 09`):**

> reveal 09; koristim opus i gemini umesto fable i gpt zbog tokena; predaja se vrsi kroz google formu, dve stvari se predaju: 1. link ka public github nalogu, 2. logovi air sesija, max 5 logova, ROK JE 11:15 (pomereno ranije), ali ne menjamo vremena taskova i ne secemo nista jos jer ide okej za sad, pa ako budemo tanki sa vremenom do 8 videcemo sta cemo; Otvoreno pitanje: kako da predamo hakaton-stanje repo? kao dodatni link, ili da oba foldera budu u jednom repou (da budu nested repoi), a jedini cilj tog repoa da bude predaja (da u readme stoji da su bili odvojeni i onda spojeni samo zbog predaje), ili postoji neka github opcija koja ovo resava bolje a ne znam za nju
