## Za Luku — 2026-12-06 10:25 (task vodi Luka)

**Do roka (11:15): 50 min.** Forma treba da ode do 11:00.

**Odlučio lead (lako se vraća):**
- Za Gemini se šalje `transcript_full.jsonl`, pun zapis sa izlazima alata. Ako je žiri za Gemini rekao drugi fajl, uzmi taj.
- Pet fajlova je u `C:\Users\Luka\predaja-logovi\`, van oba repoa. Sesija lead-a taska 05 još raste, pa se taj fajl kopira ponovo neposredno pre slanja.

Stanje: README je u `main`, commit `1ce76db` (10:19). Razlika prema dotadašnjem `main`-u je samo README. Sken (10:20): u pet logova i u repou stanja nema nalaza. U repou koda ima 14 nalaza, i nijedan nije tajna: `nalozi/06-1.md` je `dev-operator-key`, pa je pitanje za kaludev-a zatvoreno; dva alata prave ključ u hodu, a test ima probne reči. Detalji su na K4.
Od poslednjeg puta: tvoj izbor 00 Claude · 01 Claude · 01 GPT, a dva mesta ostaju za jedan task. README nosi naziv Kodee Jump. Oba repoa su i dalje privatna, a taga `predaja` nema.
Pitanja (doslovno):
1. **Preostala dva mesta: task 05 — Claude lead (`282da60e`, 10,5 MB) i Gemini `review 05` (07:34, 0,45 MB)?** *Preporuka:* da. To je rad na samoj igri, a Gemini je u prvom krugu našao 2 high, 2 medium, 2 low i 4 pala adversarial testa, i sve je primenjeno. Žiri tako vidi da drugi agent stvarno proverava. *Alternativa:* Gemini `DIRECT nalog 05-4` (07:33), u kome Gemini piše provere za kod koji nije pisao.
2. **Gemini bezbednosni pregled (uslov 5 na K4) — preskačemo?** *Preporuka:* da, kao prihvaćen rizik. Skripta i ručna provera po obliku su urađene i ništa nisu našle. Gemini ne stiže da za 20 minuta pročita 33 MB logova. *Alternativa:* `review 09`, sa fokusom samo na nalaze skena i README, uz rok od 10 minuta.
3. **kaludev, uslov 3 na K4:** neka sada pusti 4. komandu iz `sesije.md` nad oba repoa (`git log --all -p`). Logove ne skenira: svih pet je sa tvog laptopa, koji nema `.env` sa servera, a `HAKATON_SSH=` i `#t=` se u njima ne javljaju. *Preporuka:* da, odmah. Upozori ga i da task 10 ne sme da commit-uje Google tajnu klijenta: kad repo postane javan, i grana taska 10 je javna od prvog push-a.
Odluke: (1) pet sesija · (2) bezbednosni pregled · (3) kaludev-ova provera repoa.
Posle tvog odgovora i kaludev-ove potvrde: `continue 09` uz reč „objavi" → lead oba repoa čini javnim, stavlja tag `predaja` na `main` oba repoa, ponovo kopira i skenira fajl taska 05 i upisuje sve u `sesije.md`. Zatim ti šalješ formu: link na repo koda i pet fajlova. Sliku potvrde ostavi ovde. Probe (K2a, K2b, K3), uloge i proba naglas (K5) idu posle 11:15.
Sledeća kapija: `continue 09` → Claude (Opus), odmah posle odgovora.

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
**Status:** izrada, K4 (predaja) u toku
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
**Next step:** Luka odgovara na tri pitanja sa kartice od 10:25 (dva mesta za 05, bezbednosni pregled, kaludev-ova provera repoa). Zatim `continue 09` uz „objavi" → Claude (Opus): oba repoa postaju javna, tag `predaja`, ponovni sken fajla taska 05, a Luka šalje formu do 11:00. README je u `main`, `1ce76db` (Luka, 10:18: „posalji granu odmah na main"). Posle 11:15: probe K2a, K2b i K3, uloge (Deferred) i K5.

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
| `challenge` plana, drugi model | događaj: deliverable ima više faza | da — Gemini, 06:16; svih 7 nalaza primenjeno (`claude-pass.md`, „Continue — 09") |
| Falsifier | nepovratno, tajne | da — `isti poziv`, sa `challenge 09`; sva 4 načina pucanja pokrivena |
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

*(Napomena lead-a, `continue 09`: radni rok je pomeren na 11:15. Vidi `Noseći ulazi` i `decisions.md`. Gornji tekst je doslovan prepis i nije menjan.)*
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
- **Kriterijum 2 (Luka, oko 06:20, pitanja 6 i 7 po preporuci):** gasi se samo kontejner `hakaton-game`, kao poslednji deo igre pre Air-a. Ako paket „agenti i Air" bude isečen, stavku „operater menja paket" zamenjuje promena težine i imena događaja.
- **Kriterijum 2, finale (Luka, oko 06:20):** u nastupu pred svima igra i publika, da se vide tabela i kula. Uslov (Luka, 07:09): samo izmeren `tools/load`.
- **Kriterijum 4 otpada (Luka, 07:09):** „ovo nam ne treba, ne trazi se (traze se samo sesije)". Slike iz Air sesija se ne skupljaju, a `prezentacija/air/` je obrisan.
- **Kriterijumi 3 i 7, forma (Luka, 07:09):** forma traži link na jedan repo i prima do 5 fajlova sa logovima sesija, bilo kog oblika. Sve sesije su u Air-u, kroz terminale. Forma prima najviše 100 MB po fajlu (Luka, 07:19). Jedna sesija je jedan agent, pa je sesija taska 04 tri fajla.

### Postavka uređaja

Usvojena je Gemini-jeva preporuka iz sealed pass-a (pitanje 3). Uloge ljudi su odložene.

- **Lukin laptop:** Air (za walkthrough) i panel operatera.
- **MacBook:** ekran štanda (`tablet/`), sa QR kodom za ulaz.
- **Dva telefona tima:** jedan je regrut za oživljavanje, drugi je rezerva za člana žirija čiji telefon ne otvori igru.
- **Mreža:** hotspot sa telefona kao rezerva, probano jednom na K2a.

### Kostur toka

*Posle challenge-a (06:27) tok živi u `prezentacija/demo-tok.md`: segmenti, dokaz po merilu, šta je pripremljeno, rezerva i polja za commit i ishod. Ovde su samo odluke koje ga oblikuju.*

- **Tri verzije, jedan kostur.** *Za stolom* (prvi krug, oko 4 minuta): član žirija igra, oživljavanje, gašenje, i **obavezno Air, 30 do 45 s** (challenge 6). *Pred svima, bez publike* (finale, oko 6 minuta): svih sedam segmenata. *Pred svima, sa publikom* (finale, Lukina ideja iz 06:20): publika skenira QR i igra od početka, a kula i tabela se pune dok traju ostali segmenti.
- **Redosled:** igra → oživljavanje → operater → gašenje → Air → reset. Reset počinje nov događaj i briše tabelu (`POST /api/op/reset`), a gašenju treba puna tabela. Gašenje ide pre Air-a, jer Air ne zavisi od servera.
- **`bankRequired: false` za demo** (odluka lead-a, challenge 3). Pripremljeno je unapred i to piše u toku. Ako upis postoji i prođe K2b, član žirija ga za stolom pokaže jednom.
- **Regrut je nov identitet** (challenge 1). Za stolom je to drugi član žirija, a na bini neko iz publike. Rezerva je telefon tima sa obrisanim identitetom (podaci sajta), proveren na K2b. Segment traje 45 s, jer regrut mora da preživi 15 s.
- **Gašenje** (challenge 2): `ssh <server> "docker exec hakaton-game sh -c 'kill -9 $(pidof node)'"` (`deploy/kill-test.mjs:65`), ili `tools/crash` iz taska 06 ako prođe K2b. Nikad `docker stop` ni `docker kill`, jer ga Docker tada ne podiže sam. Između dva gašenja mora da prođe bar 12 s.
- **Verzija sa publikom ulazi ako je ispunjen jedan uslov (Luka, 07:09):** `tools/load` je izmeren na verziji koja se pokazuje, sa bar onoliko igrača koliko očekujemo u publici. Veliki ekran i QR koji se čita iz sale su poželjni, ali nisu uslov. Ako uslov nije ispunjen, igra samo član žirija.
- **Offline bonus:** segment „režim aviona usred runde" ulazi samo ako ga task 06 isporuči i ako prođe K2b.

### Faze

**Faza 1 — sada do 08:00**

1. `prezentacija/demo-tok.md`: lead. *(Urađeno 06:30.)*
2. `prezentacija/sesije.md`: kandidati, pravilo izbora i šta žiri u kojoj sesiji vidi. Uz svaku sesiju-kandidata ide broj i citat poruka u kojima čovek usmerava agenta. Lead piše, a članovi dopisuju laptop i izvoz. *(Kostur je urađen u 06:30.)*
3. ~~`prezentacija/air/opis.md`~~ — otpada; kriterijum 4 je ukinut (Luka, 07:09).
4. Spisak „šta je rađeno u Air-u, a šta drugim alatom" (pravilo 4) je u `sesije.md`. *(Urađeno 07:15, po Lukinoj reči: sve je u Air-u, kroz terminale; za deep research treba potvrda.)*
5. **K1:** *(prošao u 07:09, vidi ishod.)*
6. **Sken tajni, prvi krug.** Svako na svom laptopu pokreće `node deploy/scan-secrets.mjs --repo <repo stanja> <folder sa sesijama>`, plus dopunsku pretragu za `HAKATON_SSH`, IP adresu servera, `X-Display-Key` i `#k=`. Skripta ne ispisuje pronađene vrednosti. Istorija do sada se više ne menja, pa se kasnije skenira samo ono što je dodato posle. *(Lukin laptop je urađen u 06:28. Ishod je u „Sken tajni — ishodi".)*
7. Luka traži saglasnost od Jane i kaludev-a, po spisku u K4. *(Pristali su; Luka, 07:09.)*

**Faza 2 — 08:00 do 10:00**

1. U 08:00 Luka odlučuje o sečenju.
2. **K2a:** proba kad su 04 i 06 objavljeni. **K2b:** ceo put, posle spajanja 05, 07 i 08, najkasnije u 08:45.
3. Čim se 04 zatvori: odeljak u `README.md` repoa koda, sa linkom na repo stanja, na grani `task/09-demo`, a u `main` ulazi po pravilima repoa (koren pripada tasku 04). *(Urađeno 07:14: grana `task/09-demo`, commit `7bea328`, worktree `hakaton-wt/09-demo`. U `main` ulazi na K4; Luka, 07:19: „da, spajas".)*
4. Izbor pet sesija i izvoz onih koje su zatvorene. *(Dva načina su u `sesije.md`. Preporuka A: 04 (3 fajla) · 05 · 00. Bira Luka.)*
5. **K3, u 09:00:** suva proba na zamrznutom commit-u, uz snimke rezerve.
6. `review 09`, `Opseg: faza 2` → Gemini: da li za svako merilo u `demo-tok.md` stoji dokaz, a ne tvrdnja; `sesije.md`. Oko 09:15 do 09:40.

**Faza 3 — 10:00 do 11:15 (predaja), pa do dolaska žirija**

1. Poslednje sesije se izvoze i skeniraju, svaka na svom laptopu.
2. **Bezbednosni pregled** (Gemini, zaseban poziv), od 10:15 do 10:35: pet konačnih logova, rezultati skena, README i komanda za gašenje.
3. **K4, rollout, najkasnije u 10:45:** Luka odobrava; oba repoa postaju javna; tag `predaja` na oba; pin na profilu.
4. Forma je poslata do 11:00, a potvrda je sačuvana kao slika (kriterijumi 3 i 7).
5. Posle 11:15: podela uloga (`Deferred`), K5, i pitanja 2, 3, 7 i 11 iz `pitanja-ziri.md`. Zatim `review 09`, `Opseg: završni` → Gemini.

*Račun za vreme do 11:15 (procena, nije mereno):* poslednje sesije sa skenom oko 15 min, bezbednosni pregled oko 20, rollout oko 10, forma oko 5. Ukupno oko 50 od 75 minuta. README je prebačen u fazu 2.

### Rizici koji ostaju otvoreni

- **Oživljavanje zavisi od taska 05.** Treba mu potez „nastavi" u `sim/`, a task 06 ga do tada drži ugašenim.
- **Drugi paket je četvrti na listi za sečenje.** Ako ga isečemo, operater menja težinu i ime događaja (Luka, 06:20).
- **iPhone člana žirija nije proveren.** Rizik je prihvaćen (kriterijum 8).
- **Oporavak iza Cloudflare-a nije izmeren.** Meri se na K2a.
- **Kada žiri dolazi posle 11:15, ne znamo.** Ako dođe brzo, K3 je jedina proba celog toka.
- **Verzija sa publikom** zavisi od izmerenog opterećenja (`tools/load`).

### Rollout i rollback

- **Objava repoa je jednosmerna.** Repo može da se vrati na privatno, ali kopije koje su u međuvremenu napravljene ostaju. Zato sken i saglasnost idu pre objave, a Luka odobrava (K4).
- **Forma:** na K1 se vidi da li može da se izmeni posle slanja. Ako ne može, šalje se jednom, posle K4.
- **Gašenje servera:** ako se server ne vrati za vreme izmereno na K2a, uvećano za rezervu, kaludev ga podiže sa `ssh <server> docker start hakaton-game`, a demo prelazi na Air.
- **Posle događaja:** kaludev menja `OPERATOR_KEY` i `EVENT_SECRET`, ili gasi sve po `deploy/teardown.md` (falsifier 1). Ide u `outcome.md` kao preporuka.

### Sken tajni — ishodi

**Prvi krug, Lukin laptop, 2026-12-06 06:28.** `deploy/scan-secrets.mjs` sa `origin/main`, pokrenut iz privremenog worktree-a (posle toga obrisan). Pročitano: repo koda (190 fajlova i 90 commit-a, sve grane) · `hakaton-stanje` (133 fajla i 249 commit-a) · 44 fajla u `~/.claude/projects/C--Users-Luka-hakaton`.
- **Izlazni kod 1, pet pogodaka, svi u repou koda, na grani `origin/task/06-server-i-sala`:**
  - `88201d6` (`tools/rollback.mjs`) i `2f5c38b` (`tools/crash.mjs`), po dva pogotka: u oba posle `OPERATOR_KEY:` stoji identifikator `operatorKey`, a posle `EVENT_SECRET:` stoji `randomBytes`. To su imena u kodu, ne vrednosti, pa je lažna uzbuna.
  - `78257bd` (`nalozi/06-1.md`), jedan pogodak: vrednost od tri reči sa crticama, uz `localhost`. Liči na probni ključ, ali **kaludev mora da potvrdi da to nije pravi `OPERATOR_KEY` sa servera.** Vrednosti nisu ispisane ni ovde ni u terminalu.
- **Repo stanja i sesije na ovom laptopu:** nema pogodaka.
- **Samoprovera skripte:** pada na stavci „prazan folder sesija vraća 5", jer vrati 1. Ostale stavke prolaze. Dok kaludev to ne pogleda, izlazni kod 0 važi samo uz dopunsku pretragu iz K4.
- **Nije skenirano:** sesije na Janinom i kaludev-ovom laptopu; logovi Gemini-ja i Codex-a, koji nisu u `~/.claude`.
- **Dopuna (07:14):** u `README.md` repoa koda (`main`) piše da je razvojni ključ `dev-operator-key`. To je verovatno vrednost iz `nalozi/06-1.md`, dakle probni ključ. Potvrdu i dalje daje kaludev. Beleška mu je dopisana na kraj `06-server-i-sala/task.md` u 07:10, na Lukin zahtev.

**Drugi krug, Lukin laptop, 2026-12-06 10:20.** Skripta je puštena iz `hakaton-wt/09-demo` na `1ce76db`, što je tada bio `main`. Pročitano: repo koda (282 fajla i 164 commit-a, sve grane) · `hakaton-stanje` (137 fajlova i 356 commit-a) · pet logova u `C:\Users\Luka\predaja-logovi\`.
- **Izlazni kod 1, 14 nalaza, svi u repou koda. Nijedan nije tajna:**
  - `nalozi/06-1.md:60`: vrednost je tačno `dev-operator-key`, razvojni ključ iz README-a. Provereno poređenjem, bez ispisa. **Pitanje za kaludev-a je zatvoreno.**
  - `tools/crash.mjs:38` i `tools/rollback.mjs:36`: `OPERATOR_KEY: operatorKey` i `EVENT_SECRET: randomBytes(32)`, ključevi se prave u hodu. Isto važi za `88201d6` i `2f5c38b` u istoriji.
  - `server/test/player.api.test.ts:160`: test za `readEnv` sa dve vrednosti napisane rečima i crticama (oblik `aa-aaaaaa-999999999` i `aaaaa-aaaaaa-aaaa-aa-aaaa-aaaaaa-999`), dakle probne vrednosti. Isti test je u `5c1612a` i `78257bd`. Konačnu potvrdu daje kaludev-ova provera na K4 (3).
- **Pet logova i repo stanja:** bez nalaza.
- **Slepe tačke ostaju:** skripta zna samo imena iz `.env.example` i preskače binarne fajlove. Grana taska 10 još nije na GitHub-u, pa nije skenirana.

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

```
K1 — Izvoz sesija i polja forme (rok je bio 06:30)
Granica rizika: Air sesije postoje i mogu da se predaju; forma prima to što imamo.
Šta mora da važi: svako od troje je izvezao bar jednu sesiju; u `sesije.md` je spisak sesija po laptopu; za formu je zapisano: tip svakog polja, dozvoljeni oblik i veličina fajla, da li traži link na profil ili na repo, i da li šalje potvrdu i dozvoljava izmenu.
Oracle / provera: izvezen fajl postoji i otvara se; Luka je otvorio formu i prepisao polja u `sesije.md`.
Uslov za stop ili rollback: neko ne može da izveze → odmah Luki; sesije sa tog laptopa ne ulaze u pet dok se to ne reši.
Ishod: prošao, 07:09, po Lukinoj reči (H). Sve sesije su u Air-u, kroz terminale, a žiri je rekao kako se čuva log. Forma traži link na repo i prima do 5 fajlova bilo kog oblika. Najviše 100 MB po fajlu (07:19). Otvoreno: da li forma šalje potvrdu i da li dozvoljava izmenu.
```

```
K2a — Objavljeni 04 i 06, sa Lukom
Granica rizika: osnovni put i gašenje na pravoj javnoj adresi.
Šta mora da važi: runda telefonom prolazi; gašenje doslovnom komandom iz `demo-tok.md` daje `restarts` +1 i `startedSecAgo` blizu nule, a tabela je ista; izmereno je vreme oporavka; `node deploy/check-existing.mjs` ne pokazuje restart tuđih servisa; runda u Safari-ju na Mac-u (kriterijum 8); hotspot je proban. Ako je task 04 već izmerio `kill -9` na serveru, ovde se preuzima njegov broj, a ne meri se ponovo.
Oracle / provera: štoperica; `GET /api/op/state` pre i posle; ekran štanda.
Uslov za stop ili rollback: server se ne vrati sam → segment gašenja ide na snimak, a nalaz ide kaludev-u.
Ishod:
```

```
K2b — Ceo put, posle spajanja 05, 07 i 08 (najkasnije 08:45)
Granica rizika: svi segmenti na jednoj objavljenoj verziji.
Šta mora da važi: segmenti 2 do 5 prođu jednom, sa `bankRequired: false`; dva uzastopna oživljavanja na istom telefonu tima, uz brisanje identiteta između njih; promena paketa ili težine se vidi na ekranu štanda.
Oracle / provera: štoperica; ekran štanda; panel.
Uslov za stop ili rollback: segment ne radi → vlasnik taska odmah dobija nalaz; ako popravka ne stigne do 09:00, Luka bira snimak ili sečenje (po odluci iz 08:00).
Ishod:
```

```
K3 — Suva proba na zamrznutom commit-u (09:00)
Granica rizika: posle ovoga nema nove izrade.
Šta mora da važi: svaki segment ima ishod i commit u `demo-tok.md`; QR otvara taj commit (kriterijum 9); snimak cele runde i oživljavanja i slika ekrana štanda su na Lukinom laptopu (kriterijum 5).
Oracle / provera: `GET https://hakaton.autoservisx.rs/healthz` daje `commit` isti kao u toku (uz `node deploy/status.mjs` kod kaludev-a); snimci postoje i puštaju se.
Uslov za stop ili rollback: segment čiji ishod nije `radi` ide na rezervu ili se seče Lukinom odlukom.
Ishod:
```

```
K4 — Rollout (najkasnije 10:45)
Granica rizika: objava repoa i slanje forme su jednosmerni.
Šta mora da važi: (1) `scan-secrets.mjs` daje izlazni kod 0 na sva tri laptopa, nad istorijom oba repoa i nad pet logova; (2) dopunska pretraga (`HAKATON_SSH`, IP servera, `X-Display-Key`, `#k=`) nema pogodak; (3) kaludev je kod sebe proverio da nijedna stvarna vrednost iz `/srv/hakaton/.env` nije u logovima ni u repoima, a da vrednost nigde nije upisao; (4) ~~slike~~ otpadaju sa kriterijumom 4; (5) Gemini-jev bezbednosni pregled nema otvoren nalaz; (6) Jana i kaludev su pristali na spisak: imejl adrese iz commit-a u oba repoa, tekst kartica i `luka.md`, putanje i imena AutoServisX-a u `deploy/` i `decisions.md`, i `workflow.md` *(pristali, Luka 07:09)*; (7) svaki od pet logova staje u veličinu koju forma prima; (8) Luka je odobrio, i README grana je ušla u `main`.
Oracle / provera: izlazi skripte i pretrage; nalaz pregleda; reč Jane i kaludev-a, i Lukina, na kartici.
Uslov za stop ili rollback: log sa nalazom se menja drugim; ako je nalaz u repou stanja ili neko ne pristane, repo stanja ostaje privatan i predaje se samo repo koda.
Ishod (u toku, 10:25): (1) Lukin laptop, 10:20: izlazni kod 1, a svih 14 nalaza su u repou koda i nijedan nije tajna (odeljak „Sken tajni — ishodi", drugi krug). Pet logova i repo stanja su bez nalaza. Svih pet logova je sa Lukinog laptopa, pa sken drugih laptopa nije potreban. (2) `HAKATON_SSH=` i `#t=` se ne javljaju nigde. `X-Display-Key` je ime zaglavlja u razgovoru, u tri loga. `#k=` je 17 puta prazan, a 20 puta nosi primer od 8 znakova iz `docs/ugovor.md` i `design/ekrani-stand.html`, koji su već u repou. IP servera nije proveren, jer ga Lukin laptop nema; pokriva ga (3). (3) otvoreno — kaludev, nad oba repoa. (5) otvoreno — pitanje 2 na kartici. (6) pristali. (7) prolazi; najveći fajl ima 12 MB. (8) README je u `main`, `1ce76db`, 10:19, po Lukinoj reči od 10:18. Lukino odobrenje za objavu repoa još nije dato.
```

```
K5 — Proba naglas, prva stvarna upotreba (posle 11:15, pre žirija)
Granica rizika: ljudi koji stvarno govore izvode tok doslovno.
Šta mora da važi: ceo tok je jednom izgovoren; trajanje je do 10 minuta, a cilj je oko 6; vežban je prelaz na telefon tima za najviše 5 s.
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

**2026-12-06 10:18, chat (Claude Code, kapija):**

> continue 09, posalji granu odmah na main

**2026-12-06, između 07:25 i 10:18, chat (Claude Code, bez kapije):**

> Readme fajl, promeni Kodee Skace u Kodee Jump

*(Urađeno: naslov README-a, `8dcc41a`. „Kodee skače naviše" u trećem redu je glagol, pa je ostalo.)*

**2026-12-06, pre 08:00, chat (Claude Code, bez kapije), odgovor na pitanje 1 sa kartice od 07:25:**

> Moja ideja je da obavezno ide task 00 claude, task 01 claude i gpt (ovde se donose odluke vezane za arhitekturu i pokazuje se rad agenata zajedno) i ostaju nam jos dve sesije, tu moze jedan task.

**2026-12-06 oko 07:19, chat (Claude Code, uz kapiju `continue 09`), odgovori na pitanja 1 i 2 sa kartice od 07:18:**

> 1. da, spajas; 2. 100mb po fajlu; sto se tice sesija, jedna sesija je samo za jednog agenta, pa zato sesija 04 zapravo ima 3 fajla, tj. trosimo 3 od 5 mogucih sesija; continue 09

**2026-12-06 oko 07:09, chat (Claude Code, uz kapiju `continue 09`), odgovori na stavke 1–5 sa kartice od 06:30:**

> continue 09; 1. sve sesije su u air-u (kroz terminale, sto je dozvoljeno i ziri nam je rekao kako cuvamo logove sesija); 2. trazi link na repo, a za sesije prima do 5 fajlova (nije ogranicena ekstenzija); 3. napisi to u task.md taska 06, da vidi leader; 4. pristaju; 5. ovo nam ne treba, ne trazi se (traze se samo sesije); sto se tice publike u finalu, jedini kriterijum je taj tests/load, ostalo nam ne treba (bina, veliki ekran), ako bude bilo okej, ali nije kriterijum za tu stavku;

**2026-12-06 oko 06:20, chat (Claude Code, uz kapiju `continue 09`), odgovor na pitanja 6 i 7:**

> continue 09; prihvatam preporuke za 6 i 7, a za tok demoa, sto ne bismo pustili i publiku da igra, taman da se vidi leaderboard i kula. To ako prodjemo u finale, kada budemo radili pred svima.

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
