## Za Luku — 2026-12-06 05:50 (task vodi Luka)

**Do roka (11:15): 5 h 25 min.** Žiri kreće posle predaje, pa proba naglas može i posle 11:15.

**Odlučio lead (lako se vraća; detalji su u planu):**
- Redosled demoa: igra, pa oživljavanje, pa operater, pa gašenje servera, pa Air, pa reset na kraju. Reset briše tabelu, a gašenju servera treba puna tabela.
- Za sto (prvi krug) ide kraća verzija istog toka, od 3 do 4 minuta.
- Postavka uređaja je po Gemini-jevoj preporuci: tvoj laptop drži Air i panel operatera, MacBook je ekran štanda, a dva telefona tima su regrut i rezerva.
- Sken tajni radi postojeća skripta `deploy/scan-secrets.mjs` (iz taska 03). Ona čita istoriju oba repoa i logove sesija.

Stanje: plan je gotov i čeka `challenge` (Gemini, sa falsifier-om u istom pozivu).
Od poslednjeg puta: odobrio si okvir (1) i predaju dva javna repoa (2). Kriterijum 8 je promenjen: proba ide na Mac-u, a ne na iPhone-u. Uloge su odložene (Deferred).
**Može odmah, ne čeka challenge:** (a) svako od troje do 06:30 popiše svoje Air sesije i izveze jednu; (b) pitaj Janu i kaludev-a da li njihove reči, imena i imejl adrese iz commit-a smeju da budu javni u repou stanja.
Pitanja (doslovno):
6. *(Ponovo, jasnije.)* U demou gasimo naš server, da žiri vidi da se igra vrati bez gubitka. `hakaton-game` je ime kontejnera na kaludev-ovom serveru u kome radi samo naša igra; na istom računaru radi i njegov AutoServisX, pa gasimo samo naš kontejner. „Pre Air-a" znači da je gašenje poslednji deo igre u demou, a odmah posle njega ide deo o Air-u, koji ne zavisi od servera, pa se demo završi i ako se server ne vrati. **Može ovako?** *Preporuka: da.*
7. *(Ponovo, jasnije.)* Kriterijum 2 traži trenutak „operater menja paket": na panelu se prebaci sa paketa Kotlin na drugi paket, „agenti i Air". Taj drugi paket je četvrti na listi za sečenje. Ako bude isečen, nema na šta da se prebaci. **Da li tada operater umesto toga menja težinu i ime događaja, a „menja paket" otpada iz kriterijuma?** *Preporuka: da.*
Odluke: nema novih (1 i 2 su upisani u `decisions.md`).
Posle tvog odgovora: 6 i 7 idu u tok, a ne blokiraju challenge.
Sledeća kapija: `challenge 09` → Gemini (Neon), jednim redom: „Read .workflow/prompts/challenge.md and execute it for task 09." Zatim `continue 09` → Claude (Opus): nalazi challenge-a, pa faza 1.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

## Pitanja oba modela (doslovno, iz sealed pass-ova)

*Stanje posle tvoje poruke iz 05:17 je u zagradi. Na kartici `reveal 09` bila su spojena u osam; Lukini odgovori na tih osam (05:37) su doslovno u `Relayed human input`: 1 i 2 po preporuci · 3 pita kad dođu, žiri kreće posle predaje · 4 bez pozajmice, proba na Mac-u · 5 Deferred · 6 i 7 nejasno, ponovo na kartici · 8 ne dopisuje se.*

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
**Status:** challenge — plan čeka Gemini
**Oznaka:** Deep. Okidači: (1) slab oracle, kasni signal i jaka zavisnost od korisnika (žiri, organizator) — oba pass-a · (2) nepovratno i tajne (predaja, slanje pet logova, javni repoi) — oba pass-a · (3) sveže spoljno znanje (izvoz Air sesija, način predaje) — Gemini. Kanonski dokument je verzija 0.4.0, ista kao bootstrap.
**Lead:** Claude (Opus) · **Reviewer:** Gemini (Neon)
**Zamena:** Claude Opus umesto Fable-a i Gemini umesto GPT-a — sealed i dalje. Razlog: tokeni. Rekao Luka, 2026-12-06 05:17.
**Autor plana:** Claude (Opus) · **Autor isporuke:** Claude (Opus) · **Challenge i review:** Gemini (Neon)
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** svi
**Vodi:** Luka
**Otvoren:** 2026-12-05 23:38
**Dira:** `<state>/prezentacija/` · pri predaji još: odeljak u `README.md` repoa koda (posle zatvaranja taska 04, na grani `task/09-demo`) i vidljivost oba repoa
**Zavisi od:** ničega za skupljanje; proba demoa traži 05, 06 i 07
**Sesija za slanje:** ne — ovaj task bira pet sesija iz ostalih
**Next step:** `challenge 09` → Gemini (Neon), sa falsifier-om u istom pozivu. Zatim `continue 09` → Claude (Opus): nalazi challenge-a, pa faza 1 plana. Uporedo, bez čekanja: K1 (članovi izvoze po jednu sesiju) i Lukino pitanje Jani i kaludev-u o javnom repou stanja.

### Aktivirani elementi

*Upisao `reveal 09`, 2026-12-06 05:35, iz okidača koje imenuju oba sealed pass-a.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez rešenja, oba modela | Deep | da (Claude Opus, Gemini) |
| Luka odobrava okvir | Deep | da — 05:37, „po preporuci: 1, 2" (Deep, u suženom obliku) |
| `recommend` | — | n/a — uslov nije aktiviran: nijedan pass ne imenuje „više razumnih alternativa" |
| Ciljana provera: svako izveze jednu Air sesiju, polja forme | sveže spoljno znanje (Gemini) | ne — K1 |
| Zapis odluka | rok 11:15 i predaja kroz formu (spoljni uslov), objava repoa (nepovratno), suženje okidača | da — dva zapisa u `decisions.md`, 05:30 i 05:50 |
| Plan po fazama | događaj: deliverable ima više faza | da — `continue 09`, 05:50 |
| `challenge` plana, drugi model | događaj: deliverable ima više faza | ne — `challenge 09` → Gemini |
| Falsifier | nepovratno, tajne | ne — `isti poziv`, sa `challenge 09` (Lukina odluka, 05:37) |
| Bezbednosni pregled u zasebnom pozivu: pet logova, istorija oba repoa, komanda za gašenje | tajne, nepovratno | ne |
| Rollout kapija: Luka odobrava pre objave repoa i pre slanja forme | nepovratno, tajne | ne — K4 |
| Checkpoint-i sa pet polja: K1 izvoz sesija (06:30) · K2 proba puta na javnoj adresi (najkasnije 08:30, sa Lukom) · K3 suva proba na zamrznutom commit-u (09:00) · K4 rollout (najkasnije 10:45) | slab oracle; zavisnost od korisnika | ne |
| „Prva stvarna upotreba": generalna proba naglas, sa štopericom i ljudima koji stvarno govore | kasni signal; događaj: uputstvo za ljude | ne — K5, posle 11:15 |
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

*Autor plana: Claude (Opus), `continue 09`, 2026-12-06 05:50. Tip je `other`, pa po §12: izrada je deliverable (fajlovi u `prezentacija/` i predaja); test je nezavisna provera da uz svako merilo stoji dokaz; adversarial je falsifier (šta curi, koji segment pada); rollout je objava repoa i slanje forme.*

### Izmene kriterijuma po Lukinim odgovorima (05:37)

- **Kriterijum 8:** iPhone ne pozajmljujemo. Igra se odigra bar jednom u Safari-ju na MacBook Air-u ili na Mac mini-ju, i ishod se upisuje. Prioritet je da igra radi na MacBook-u sa kog je demo. **Prihvaćen rizik:** iPhone člana žirija nije proveren; rezerva je telefon tima (segment 2).
- **Kriterijumi 3 i 7:** predaja i slanje sesija idu kroz Google formu. Potvrda prijema je ekran ili mejl potvrde forme, sačuvan kao slika. Kako forma potvrđuje prijem, vidi se pri slanju.
- **Kriterijumi 5 i 9:** „ekran za iPad" je ekran štanda na MacBook-u.
- **Kriterijum 6:** proba naglas sme posle 11:15, jer žiri kreće posle predaje (Luka).
- **Kriterijum 1:** „ko govori" se upisuje kad tim podeli uloge. Luka je to odložio „kad sve ostalo uradimo" (vidi `Deferred`).

### Postavka uređaja

Usvojena je Gemini-jeva preporuka iz sealed pass-a (pitanje 3). Uloge ljudi su odložene.

- **Lukin laptop:** Air (za walkthrough) i panel operatera.
- **MacBook:** ekran štanda (`tablet/`), sa QR kodom za ulaz.
- **Dva telefona tima:** jedan je regrut za oživljavanje, drugi je rezerva za člana žirija čiji telefon ne otvori igru.
- **Mreža:** hotspot sa telefona kao rezerva, probano jednom na K2.

### Kostur toka (u fazi 1 postaje `demo-tok.md`)

| # | Segment | ~s | Merilo | Šta se vidi | Dokaz, a ne tvrdnja | Pripremljeno | Ako ne radi | Zavisi od |
|---|---|---|---|---|---|---|---|---|
| 1 | Problem štanda | 20 | 6, 5 | Jedna rečenica: igra sa prošlog štanda ne radi, a ljudi prolaze | — | — | — | — |
| 2 | Član žirija skenira QR sa ekrana štanda i igra | 90 | 2, 5 | Prvi potez bez objašnjenja; Kotlin kapije; njegov Kodee na kuli | Štoperica od skeniranja do prvog poteza; njegov nadimak na ekranu štanda | MacBook otvoren na ekranu štanda | Telefon tima; snimak runde | 04, 05, 07, 08 |
| 3 | Pad i oživljavanje | 30 | 2 | Drugi telefon skenira QR sa ekrana igrača koji je pao, i taj igrač nastavlja | „… te je oživeo" i ista visina | Drugi telefon je već u igri | Snimak sa K3, ili sečenje po R5 | 05 (potez „nastavi" u `sim/`), 06 |
| 4 | Operater | 30 | 4 | Netehnička osoba na panelu menja paket (ili težinu i ime događaja, pitanje 7) i vidi igrače i rezultate | Promena se vidi na ekranu štanda i u sledećoj rundi | Panel je otvoren | Snimak | 07; drugi paket iz 08 |
| 5 | Gašenje i restart usred runde | 60 | 1 | Gasi se samo kontejner `hakaton-game`; telefon igra dalje; server se vraća | Na panelu `restarts` poraste za jedan, a `startedSecAgo` je blizu nule; tabela je ista pre i posle; runda iz vremena gašenja stigne na tabelu | Igra je na telefonu učitana pre gašenja | Snimak sa K3, uz tvrdnju suženu na ono što je izmereno | 06; komanda iz taska 03 |
| 6 | Kako smo koristili Air | 75 | 3 | Stvarna sesija na Lukinom laptopu: zahtev, izmena, nalaz pregleda koji smo uhvatili, provera; plus jedna sesija u kojoj se porede dva modela | Sama sesija; link na repo stanja sa karticama | Sesija je otvorena unapred | Slike u `prezentacija/air/` | K1 |
| 7 | Kraj i reset | 30 | 6, 4 | Jedna rečenica; izmeren broj (na primer iz `tools/load`); operater jednim dodirom resetuje za sledeći dan | Broj je sa verzije koja se pokazuje | — | Bez broja, ako nije izmeren | 06 (`tools/load`) |

- **Trajanje:** oko 5 min 35 s (335 s), pa do 10 minuta ostaje oko 4 minuta za kašnjenje.
- **Redosled:** reset počinje nov događaj i briše tabelu (ugovor, `POST /api/op/reset`), a segmentu 5 treba puna tabela. Zato je reset poslednji. Segment 5 ide pre Air-a, jer Air ne zavisi od servera: ako se server ne vrati, demo se svejedno završi.
- **Verzija za sto (prvi krug):** segmenti 2, 3 i 5, a 6 kad ga žiri traži. Oko 3 do 4 minuta.
- **Offline bonus:** segment „režim aviona usred runde" ulazi samo ako ga task 06 isporuči i ako prođe na K2. U kriterijumu 2 ga nema.

### Faze

**Faza 1 — sada do 08:00**

1. `prezentacija/demo-tok.md`: kostur iz tabele, sa poljima `commit`, `proveren` i `ishod` za svaki segment. Radi lead.
2. `prezentacija/sesije.md`: kandidati 00, 01, 02, 05, 06 i 08, i 04 i 07 ako imaju šta da pokažu. Uz svakog: na kom je laptopu, pravilo izbora (a)–(f) iz framing diff-a i šta žiri u njemu vidi. Lead piše, a članovi dopisuju laptop i izvoz.
3. **K1:** svako od troje izveze jednu Air sesiju. Slike ključnih trenutaka iz sačuvane istorije idu u `prezentacija/air/`, svaka sa jednom rečenicom. Rade članovi.
4. Spisak „šta je rađeno u Air-u, a šta drugim alatom" (pravilo 4), iz kartica. Lead ga pravi, članovi potvrđuju.
5. Prvi sken tajni: `node deploy/scan-secrets.mjs --repo <repo stanja> <folder sesija>` nad istorijom oba repoa i nad sesijama na Lukinom laptopu. Skripta je iz taska 03 i nikad ne ispisuje pronađenu vrednost. Istorija do sada se više ne menja, pa se na kraju skenira samo ono što je dodato posle.
6. Luka pita Janu i kaludev-a da li njihove reči, imena i imejl adrese iz commit-a smeju da budu javni.

**Faza 2 — 08:00 do 10:00**

1. U 08:00 Luka odlučuje o sečenju (njegova reč iz 05:17).
2. **K2, sa Lukom:** proba celog puta na javnoj adresi, čim se objave 04 i 06, a najkasnije u 08:30.
3. Izbor pet sesija u `sesije.md` i izvoz onih koje su zatvorene.
4. **K3, u 09:00:** suva proba na zamrznutom objavljenom commit-u, uz snimke rezerve.
5. Bezbednosni pregled, Gemini, zaseban poziv: izvezeni logovi, rezultat skena istorije i komanda za gašenje.

**Faza 3 — 10:00 do 11:15 (predaja), pa do dolaska žirija**

1. Poslednje sesije se izvoze i skeniraju.
2. Odeljak u `README.md` repoa koda, sa linkom na repo stanja. Koren repoa pripada tasku 04, pa izmena ide posle njegovog zatvaranja, na grani `task/09-demo`, i u `main` ulazi po pravilima repoa.
3. **K4, rollout, najkasnije u 10:45:** Luka odobrava; oba repoa postaju javna; oba dobijaju tag `predaja`.
4. Forma je poslata do 11:00, a potvrda je sačuvana kao slika i upisana (kriterijumi 3 i 7).
5. Posle 11:15, pre dolaska žirija: podela uloga (`Deferred`), **K5** (proba naglas sa štopericom, kriterijum 6), i odgovori na pitanja 2, 3, 7 i 11 iz `pitanja-ziri.md`.

*Račun za fazu 3 do 11:15 (procena, nije mereno):* poslednje sesije sa skenom oko 15 minuta, README oko 10, rollout oko 10, forma oko 5. Ukupno oko 40 od 75 minuta. Ostatak je rezerva, jer proba naglas prelazi posle predaje.

### Rizici koji ostaju otvoreni

- **Oživljavanje zavisi od taska 05.** Treba mu potez „nastavi" u `sim/`, a task 06 ga do tada drži ugašenim (`TASKS.md`, 05:35).
- **Drugi paket je četvrti na listi za sečenje.** To je pitanje 7.
- **iPhone člana žirija nije proveren.** Rizik je prihvaćen (kriterijum 8).
- **Oporavak iza Cloudflare-a nije izmeren.** Meri se na K2.
- **Oblik loga koji forma prima** vidi se tek na K1.
- **Kada žiri dolazi posle 11:15, ne znamo.** Ako dođe brzo, K5 je kratak; K3 je tada jedina proba celog toka.

### Rollout i rollback

- **Objava repoa:** repo može da se vrati na privatno, ali ono što je u međuvremenu kopirano ostaje. To je jednosmerno, pa sken ide pre objave i Luka odobrava (K4).
- **Forma:** da li može da se izmeni posle slanja, proverava se na samoj formi. Ako ne može, šalje se jednom, posle K4.
- **Gašenje servera:** gasi se samo `hakaton-game`. Ako se ne vrati za vreme izmereno na K2, uvećano za rezervu, kaludev ga podiže komandom iz taska 03, a demo prelazi na segment 6.

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

```
K1 — Izvoz sesija (do 06:30)
Granica rizika: Air sesije postoje i mogu da se predaju.
Šta mora da važi: svako od troje je izvezao bar jednu sesiju u obliku koji forma prima; spisak sesija po laptopu je u `sesije.md`.
Oracle / provera: izvezen fajl postoji i otvara se; polje forme ga prima (fajl ili link, proveriti na formi).
Uslov za stop ili rollback: neko ne može da izveze → odmah Luki; sesije sa tog laptopa ne ulaze u pet dok se to ne reši.
Ishod:
```

```
K2 — Put na javnoj adresi, sa Lukom (čim se objave 04 i 06, najkasnije 08:30)
Granica rizika: prvi put kad ceo put radi na objavljenoj verziji.
Šta mora da važi: segmenti 2 do 5 prođu jednom na javnoj adresi; izmeren je oporavak posle gašenja `hakaton-game`; runda je odigrana u Safari-ju na Mac-u (kriterijum 8); hotspot je proban.
Oracle / provera: štoperica; `GET /api/op/state` pre i posle gašenja; ekran štanda.
Uslov za stop ili rollback: segment ne radi → vlasnik taska odmah dobija nalaz; ako popravka ne stigne do 09:00, Luka bira snimak ili sečenje.
Ishod:
```

```
K3 — Suva proba na zamrznutom commit-u (09:00)
Granica rizika: posle ovoga nema nove izrade.
Šta mora da važi: svaki segment ima ishod i commit u `demo-tok.md`; QR otvara taj commit (kriterijum 9); snimak cele runde i oživljavanja i slika ekrana štanda su na Lukinom laptopu (kriterijum 5).
Oracle / provera: commit iz `deploy/status` je isti kao u toku; snimci postoje i puštaju se.
Uslov za stop ili rollback: segment čiji ishod nije `radi` ide na rezervu ili se seče Lukinom odlukom.
Ishod:
```

```
K4 — Rollout (najkasnije 10:45)
Granica rizika: objava repoa i slanje forme su jednosmerni.
Šta mora da važi: sken tajni nad istorijom oba repoa i nad pet logova nema nalaz (izlazni kod 0); Gemini-jev bezbednosni pregled nema otvoren nalaz; Jana i kaludev su pristali; Luka je odobrio.
Oracle / provera: izlaz `deploy/scan-secrets.mjs`; nalaz pregleda; Lukina reč na kartici.
Uslov za stop ili rollback: log sa nalazom se menja drugim; ako je nalaz u repou stanja ili neko ne pristane, repo stanja ostaje privatan i predaje se samo repo koda.
Ishod:
```

```
K5 — Proba naglas, prva stvarna upotreba (posle 11:15, pre žirija)
Granica rizika: ljudi koji stvarno govore izvode tok doslovno.
Šta mora da važi: ceo tok je jednom izgovoren; trajanje je do 10 minuta, a cilj je oko 6.
Oracle / provera: štoperica; trajanje upisano na kartici.
Uslov za stop ili rollback: duže od 10 minuta → seče se po pravilu 8; segment koji niko ne može doslovno da izvede → tekst se prepravlja.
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
Nalaz: Uloge u demou (ko govori, ko gasi server, ko vodi panel i ekran štanda) i ko odgovara na koja pitanja. Kriterijum 1 traži „ko govori".
Zašto sada ne blokira: Luka, 05:37: „dogovoricemo se sami kasnije, deffered kad sve ostalo uradimo". Kostur toka ima mesto za uloge, a nijedan segment ne zavisi od toga ko ga izvodi.
Revisit trigger: posle K4 (predaja), pre K5.
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

**2026-12-06 oko 05:37, chat (Claude Code, uz kapiju `continue 09`), odgovori na pitanja 1–8 sa kartice `reveal 09`:**

> po preporuci: 1, 2, 
> 3. organizatori nisu tu, pitacu kad dodju (ne znam kada), svakako ce ziri krenuti nakon predaje
> 4. ne pozajmljujemo, mozemo da testiramo na macbook air ili na mom mac mini m6, ali svakako je prioritet samo da radi za demo (a demo je na macbooku). 
> 5. dogovoricemo se sami kasnije, deffered kad sve ostalo uradimo
> 6. ne razumem pitanje, sta znaci pre Air-a, sta je hakaton-game?
> 7. ni ovo ne razumem, pojasni
> 8. ne dopisuj, reci cu im ja kad bude potrebe

**2026-12-06 oko 05:17, chat (Claude Code, uz kapiju `reveal 09`):**

> reveal 09; koristim opus i gemini umesto fable i gpt zbog tokena; predaja se vrsi kroz google formu, dve stvari se predaju: 1. link ka public github nalogu, 2. logovi air sesija, max 5 logova, ROK JE 11:15 (pomereno ranije), ali ne menjamo vremena taskova i ne secemo nista jos jer ide okej za sad, pa ako budemo tanki sa vremenom do 8 videcemo sta cemo; Otvoreno pitanje: kako da predamo hakaton-stanje repo? kao dodatni link, ili da oba foldera budu u jednom repou (da budu nested repoi), a jedini cilj tog repoa da bude predaja (da u readme stoji da su bili odvojeni i onda spojeni samo zbog predaje), ili postoji neka github opcija koja ovo resava bolje a ne znam za nju
