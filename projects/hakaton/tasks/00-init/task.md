## Za Luku — 2026-12-05 12:24

**Do roka:** 23 h 35 min (nedelja, 2026-12-06 12:00).

**Odlučio sam (lako se vraća):** Gemini pass uzimam kao dodatni izvor ideja, po tvojoj reči, a ne kao zamenu za GPT. · Kaludev-ov fajl je vraćen u `research/ideje-clanova-kaludev.md` i ulazi u `recommend 00`. · Svoju preporuku za pitanje 8 menjam na GPT-ovu: prezenter i „oko žirija" su dve osobe. · Moje pitanje o stack-u i GPT-ovo o uređajima za probu uklonjena su kao duplikati pitanja 1, 2 i 4. Razlozi su u `claude-pass.md`, odeljak „Framing diff".

Stanje: `revealed` — sva tri sealed pass-a su pročitana, framing diff je u `claude-pass.md`. Oznaka je **Deep**. Čekam da odobriš okvir i odgovoriš na pitanja.

Od poslednjeg puta: Tri pass-a se slažu u glavnom: jedna igra, najtanji put prvo, proba na ljudima van tima pre paralelne izrade, i za svaki kriterijum dokaz koji se vidi u demou. · Jedino pravo neslaganje su pitanja 7–9: jedna osoba ili dve. · Niže u fajlu su okvir za odobrenje, spojena pitanja za organizatora (9) i spojene teme za deep research (6).

Pitanja (doslovno): *za 1–6 treba par reči; za 7–13 dovoljno je „po preporuci", ili broj i šta menjaš.*
1. [Gemini] Koji stack (jezici/okviri) sva trojica najbrže i najsigurnije pišete, i koje JetBrains IDE-ove već imate instalirane i koristite? → Preporuka: stack koji bar dvoje odlično zna.
2. [Claude] Koju opremu imamo za izradu i demo: drugi ekran ili projektor, koliko telefona, kakva je mreža u sali? → Preporuka: dok ne znamo, računamo samo na Lukin laptop i telefone preko sopstvenog hotspot-a.
3. [Gemini] Imate li na licu mesta dodatni hardver (eksterni monitor, web kameru, gamepad/klikere, mobilni hotspot) ili računamo isključivo na jedan laptop? → Preporuka: osnovni put radi na jednom laptopu; sve ostalo je nadogradnja.
4. [Claude] Pristaješ li na probu na hodniku pre izrade (30 minuta jednog člana), i ima li oko vas ljudi van tima koje smemo da zaustavimo? → Preporuka: da.
5. [Lead] Ima li još ideja članova osim kaludev-ovog fajla (Jana, ti)? Po jedna rečenica; ulaze u `recommend 00`.
6. [Claude] Teku li ova i GPT sesija u Air-u? Ako da, sačuvaj sliku sada: dva agenta, isti zadatak, nezavisno, pa poređenje na `reveal 00`. To je dokaz za „comparison of their results" (pravilo 4).
7. [GPT] Ko vodi demo, a ko će prvi odgledati tri minuta kao član žirija? → GPT predlaže dve osobe, i da prezenter već pri prvom stvarnom zadatku sačuva trag rada u Air-u.
8. [Claude] Ko gleda kao žiri i prezentuje, i spavate li u smenama? → Preporuka: dve osobe (izmenjeno, vidi gore); san 3–4 h po osobi između 02:00 i 08:00.
9. [Gemini] Na kom jeziku pravimo UI igre i prezentaciju (engleski ili srpski), i ko od vas troje preuzima ulogu prezentera i „očiju žirija"? → Preporuka: UI na engleskom; jezik prezentacije pitamo organizatora.
10. [Gemini] Da li je za vas prihvatljiv koncept koji potpuno radi offline na jednom računaru (bez telefona publike) ako procenimo da Wi-Fi/hotspot nosi prevelik rizik, ili vam je „telefoni kao kontroleri" prioritet? → Preporuka: jezgro radi na jednom uređaju bez mreže; telefoni samo ako hotspot prođe ranu probu.
11. [Claude] Važi li da se ideja zaključava najkasnije u 15:00, a ako odgovori i istraživanje do tada ne stignu, bira se po pravilima dana? → Preporuka: da.
12. [Claude] Isključujemo li prikupljanje ličnih podataka igrača, to jest ostaje samo nadimak? → Preporuka: da; u suprotnom se aktivira okidač „lični podaci".
13. [Claude] Prihvataš li Deep za 00 sa tri elementa navedena gore? → Oznaka je sada Deep po pravilu, a elementi su u tabeli niže. Preporuka: da. Odbijanje se upisuje u `decisions.md`.

Odluke:
- **Okvir** (odeljak „Okvir — predlog za odobrenje"): odobri ili ispravi. Od toga zavisi `recommend 00`.
- **Deep research:** preporuka je da sada ne čekamo nijednu temu. Kaludev-ov fajl već pokriva formate igara za štand i Air (nivo 3, neprovereno), a dve stvari koje sam označava kao nepotvrđene brže rešava proba od 15 minuta nego istraživanje. Kad ideja bude izabrana, Gemini dobija nalog da je obori (pravilo 7). Ako hoćeš drugačije, izaberi teme iz liste niže.
- **Organizator:** prva tri pitanja iz liste niže menjaju izbor. Pitaj ih dok modeli rade `recommend 00`.

Posle tvog odgovora: `recommend 00` (oba modela, paralelno) → `continue 00` (lead): sinteza, najviše tri ideje sa problemom, tokom i dokazom, proba na hodniku za dve najbolje, izbor do 15:00, pa graf.

Sledeća kapija: upiši odgovore u `luka.md` ovog taska, pa pošalji `recommend 00` → Claude (Fable) **i** GPT (Astra), paralelno. Ako odgovaraš u chatu, odgovori prvo meni, da prenesem doslovno u `task.md` pre nego što GPT krene.

*(Piše samo lead.)*

---

# Task: 00-init

**Tip:** research/decision
**Status:** revealed
**Oznaka:** Deep — okidači: više razumnih alternativa · slab oracle, kasni signal i zavisnost od korisnika · sveže spoljno znanje (Air). Navode ih sva tri sealed pass-a; `decisions.md` nema Lukino odbijanje.
**Lead:** Claude · **Reviewer:** GPT
**Gemini:** dodatni sealed pass radi ideja, po Lukinoj reči (2026-12-05, `Relayed human input`). Nije zamena za GPT: GPT pass ima sentinel.
**Vodi:** Luka · **Radi:** svi
**Sealed:** da
**Graf:** n/a *(ovo je task grafa)*
**Otvoren:** 2026-12-05 11:56
**Dira:** `<state>/tasks/`, `<state>/TASKS.md`, `<state>/decisions.md`, `<state>/research/`
**Next step:** Luka odobrava okvir i odgovara na pitanja sa kartice. Zatim `recommend 00` → Claude (Fable) i GPT (Astra), paralelno. Kad oba pass-a imaju `RECOMMEND_READY 00`: `continue 00` → Claude (Fable).

### Aktivirani elementi

*Iz mape okidač → element i događaj → element. Element koji nije ovde nije aktiviran — u `outcome.md` se beleži kao `n/a — uslov nije aktiviran`.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-05 |
| Luka odobrava okvir | Deep, uvek | |
| `recommend 00`: nezavisne preporuke oba modela, pa sinteza lead-a | okidač: više razumnih alternativa (sva tri pass-a) | |
| Ciljana provera zvanične dokumentacije za Air | okidač: sveže spoljno znanje (Claude; Gemini u blažem obliku) | |
| Checkpoint-i sa pet polja · rani prototip ili provera sa Lukom · checkpoint „prva stvarna upotreba" | okidač: slab oracle, kasni signal, zavisnost od korisnika (sva tri pass-a) | |
| Provera da član može doslovno da izvrši svoj deo grafa | događaj: deliverable je plan za osobu (GPT) | |
| Zapis u `decisions.md`: pravila dana i izbor ideje | odluka ispunjava kriterijum za zapis; pravila dana po intake-u | |

*Nije aktivirano: falsifier, security fokus i rollout gate (nema okidača) · plan i `challenge` (deliverable je graf, nije softver; `review 00` ga pokriva) · unakrsno ispitivanje (tek ako sinteza nađe materijalno neslaganje) · `confirm` (tek posle materijalne prepravke).*

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Strukturisano ili sirovi braindump — oba modela ga dobijaju neizmenjenog. Nepoznato = `unknown`.*

### Braindump

*(preneto iz chata, 2026-12-05 11:55 — doslovno, od sledećeg reda do oznake „kraj braindumpa")*


## Postavka

BoothBait: Build the Booth Game Nobody Can Walk Past
You are a JetBrains employee. In 24 hours by morning you have to set up a booth at a 500-person student hackathon. You have a table, some kodee plushies, a box of stickers and a few hours to make students walk over, play, laugh, and leave knowing something new about JetBrains. Your problem: the booth game you brought last time is broken. For this challenge, we want you to build a booth game that fixes that.

Build with JetBrains Air:

Build your game using JetBrains Air in your JetBrains IDE. Air lets you run AI coding agents side by side, track and review their work in one place, and steer them with the IDE’s own intelligence behind them:

Bring the agent you already use: Codex, Gemini, GitHub Copilot, Claude and Junie work out of the box, and others connect via ACP.
No agent or subscription? Try Junie Lite for free.
Agents work with the IDE’s deterministic tools, so they take fewer wrong turns and use fewer tokens.
Know the brand you're representing. Pick at least one JetBrains product your game will weave in naturally:

IntelliJ IDEA, PyCharm, WebStorm and the other IDEs: refactorings, inspections, shortcuts, the things that make people say "wait, it can do that?"

Study crowd games, not just quizzes: party games where phones are controllers and a shared screen is the stage, arcade cabinets, conference booth classics. Notice what makes strangers stop, watch and want a turn.

The final project can be a web or mobile application, desktop app, plugin or AI agent. It’s your choice.



Description

Picture a conference hall: hundreds of people, thousands of tote bags, and roughly five seconds to catch someone's eye. The trick is a game that makes sense from ten meters away, takes anywhere from 5 minutes to play up to a full 24-hour event runtime, and gets people saying "wait, did you try the JetBrains thing?". Unlike a traditional game jam project, this game must be built for live audience engagement, high throughput, and effortless operator setup rather than extended standalone play.

Some ideas to start with (even though we encourage you to build your idea):

Track 1 — Out of the Screen: a hybrid or physical game. A QR scavenger   hunt across the venue, a camera or gesture game…
Track 2 — Dev Tools in 5 Years: a game about the future. Players invent, vote on or bet on the developer tools of 2031, and the booth collects the wildest ideas.
Track 3 — Your idea: any booth experience that solves a real problem for the people running it: attracting players, starting conversations, or remembering who they met.
Judging Criteria
Requirement: projects must be built with JetBrains Air. Projects without an Air walkthrough in the demo will not be scored. The criteria below are in order of priority.

1-Technical Execution (25%): Clean architecture, sensible tech choices... Does it survive many players in a row, bad Wi-Fi, crashes and restarts without losing state? Bonus for offline mode.

2- Gameplay & Replayability (25%): Are the rules clear at a glance, and do players want a second round or bring a friend? Fun to watch counts too, a game that draws a small crowd does half the booth's job.

3- Use of JetBrains Air (15%): Using Air is required. This score reflects how well you used it. Did agents do real work on the game, and did you review and steer them rather than accept everything they produced? Extra credit for multi-agent workflows, such as different agents on different parts or a comparison of their results.

4- Operator Experience (15%): Could a non-technical booth team set it up and run it all day? Think one-click start, easy reset, simple configuration (event name, difficulty, prizes), and a basic view of stats like players and scores.

5- Booth Fit & JetBrains Integration (10%): Short rounds, steady throughput, and a natural way to start conversations. JetBrains (tools, languages, developer life) is woven into the game itself.

6- Presentation & Live Demo (10%): A clear concept, a convincing "this is how it works at a booth" story, and a live demo that actually runs.

## Šta su rekli organizator i mentori

Samo ono što su stvarno rekli. Što nije rečeno, ostaje `unknown`.

- Već rečeno, u mejlu od 4. decembra: JetBrains Air je obavezan, i u završnom demou se pokazuje kako je korišćen. Preporučen je WebStorm; može bilo koji JetBrains IDE koji podržava Air.
- Po čemu se ocenjuje, sa kojim težinama, i ko sudi: šest kriterijuma, po postavci poređanih po prioritetu. Ko sudi: `unknown`.
  1. Technical Execution, 25%: čista arhitektura, razuman izbor tehnologije; da li izdrži mnogo igrača zaredom, loš Wi-Fi, padove i restarte bez gubitka stanja. Bonus za offline režim.
  2. Gameplay & Replayability, 25%: pravila jasna na prvi pogled; igrači hoće drugu rundu ili dovode prijatelja. Računa se i da je zabavno za gledanje: igra koja okupi malu gužvu obavlja pola posla štanda.
  3. Use of JetBrains Air, 15%: vidi stavku o Air-u, niže.
  4. Operator Experience, 15%: da li netehnički tim na štandu može da je podigne i vodi ceo dan. Start jednim klikom, lak reset, jednostavna konfiguracija (ime događaja, težina, nagrade), osnovni pregled statistike, na primer igrači i rezultati.
  5. Booth Fit & JetBrains Integration, 10%: kratke runde, stalan protok, prirodan povod za razgovor. JetBrains (alati, jezici, život developera) je utkan u samu igru.
  6. Presentation & Live Demo, 10%: jasan koncept, ubedljiva priča „ovako ovo radi na štandu" i demo uživo koji stvarno radi.
- Mera (skripta, test skup ili metrika) i njen udeo u oceni: nema. Postavka ne navodi skriptu, test skup ni metriku; ocenjuje se po kriterijumima iznad.
- Koliko je važan Air, šta se računa kao dokaz, i sme li planiranje van njega: Air je uslov za ocenu: projekat bez Air walkthrough-a u demou se uopšte ne boduje. Pored toga, upotreba Air-a nosi 15%: da li su agenti radili stvaran posao na igri, i da li smo ih pregledali i usmeravali umesto da prihvatimo sve što naprave. Dodatni bodovi za rad sa više agenata, na primer različiti agenti na različitim delovima, ili poređenje njihovih rezultata. Dokaz je walkthrough u demou; šta tačno mora da se vidi u njemu: `unknown`. Planiranje van Air-a sme.
- Prezentacija, to jest trajanje, jezik, čiji laptop, sme li snimak: nosi 10%, i traži demo uživo koji stvarno radi, sa Air walkthrough-om u njemu. Trajanje: nisu rekli, `unknown`; naša pretpostavka je u odeljku „Tim". Jezik: `unknown`; pitamo ih kad počnemo da pravimo prezentaciju. Prezentuje se sa Lukinog laptopa. Snimak ne sme kao deo demoa; kao rezerva sme, ali prioritet je demo uživo.
- Rok predaje, način predaje i kako se potvrđuje prijem: rok predaje je nedelja, 2026-12-06 u 12:00. Način predaje i potvrda prijema: `unknown`. „In 24 hours by morning" u postavci je deo zamišljene priče o štandu, a ne rok predaje.
- Zadata tehnologija, licence, serveri organizatora: obavezan je JetBrains Air u JetBrains IDE-u. Oblik je slobodan: web ili mobilna aplikacija, desktop aplikacija, plugin ili AI agent. Igra mora prirodno da uključi bar jedan JetBrains proizvod, na primer IntelliJ IDEA, PyCharm, WebStorm ili drugi IDE, kroz refaktorisanja, inspekcije, prečice, „čekaj, to ume?" stvari. U Air-u odmah rade Codex, Gemini, GitHub Copilot, Claude i Junie, ostali agenti preko ACP-a; Junie Lite je besplatan. Organizator ne daje licence ni pristup; koristimo svoje. Organizator ne daje servere ni hosting.
- Šta igra treba da bude, po postavci: razumljiva sa deset metara, jer ima oko pet sekundi da privuče pogled; partija traje od 5 minuta pa do celog 24-časovnog trajanja događaja; pravljena za publiku uživo, veliki protok i lako podizanje za operatera, a ne za dugu samostalnu igru. Postavka savetuje da se prouče igre za gužvu, a ne samo kvizovi: party igre gde su telefoni kontroleri a zajednički ekran pozornica, arkadne mašine, klasike sa konferencijskih štandova.
- Trackovi: tri tracka su data kao ideje za početak, a postavka podstiče sopstvenu ideju. Track 1, Out of the Screen: hibridna ili fizička igra. Track 2, Dev Tools in 5 Years: igra o developerskim alatima 2031. Track 3, Your idea: iskustvo na štandu koje rešava stvaran problem onih koji ga vode. Trackovi se ne boduju odvojeno: ima samo jedan track i jedna nagrada.

## Tim

Troje: Luka, Jana i kaludev. Svako radi na svom laptopu, u Air-u, i svako može da vodi task i da implementira. Ko od nas uz to proverava rezultat onako kako bi ga gledao žiri i drži prezentaciju: `unknown`. Radimo 24 sata, pa prezentujemo.

Naša pretpostavka za prezentaciju: traje 3 minuta, sigurno ne kraće. Ako organizator da više vremena, prilagođavamo se.

Radni rok se upisuje u pravilo 5, niže, da putuje sa pravilima u svaki task.

## Ako je nešto gore `unknown`

Ne pretpostavljaj odgovor. Šta dalje, zavisi od toga šta nedostaje:

- **Nedostaje nešto što menja izbor šta gradimo** (šta nosi bodove, mera, zadata tehnologija): predloži pitanje koje bi dalo odgovor, i uslovne opcije: „ako A, onda X; ako B, onda Y". Izbor zatvara Luka kad odobri okvir. Ako odgovor do tada ne stigne, bira se po pravilima ispod.
- **Nedostaje logistika** (način predaje, potvrda prijema, čiji laptop, jezik): ne čekaj. Pitanje stavi na karticu, a rad teče.

## Pravila dana

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

## Šta tražimo od oba sealed pass-a

Sealed pass ostaje bez razrađenog rešenja, kako traži workflow. Uz ono što on inače sadrži:

- **Pitanja za organizatora i mentore** koja bi promenila šta gradimo. Dok smo na licu mesta, još možemo da ih postavimo.
- **Teme za deep research** koje bi pomogle izboru, svaka u jednoj rečenici; broj nije ograničen. Označi one koje blokiraju. Promptove pišeš tek kad Luka izabere teme.
- **Pravci koje vidiš,** svaki u jednoj rečenici, i šta bi presudilo između njih.

## Šta tražimo kasnije, kad Luka odobri okvir

- **Predlog šta gradimo.** Ako znamo šta nosi najviše bodova: kako do najboljeg rezultata po tome. Ako ne znamo: najviše tri ideje, a za svaku problem, šta se pokazuje u jednom toku i šta je dokaz.
- **Najtanji put od početka do kraja** za izabrani predlog. To je prvi task izrade u grafu.
- **Task za demo i prezentaciju** u grafu od početka. U njega ulazi skupljanje slika Air sesija iz ostalih taskova. Slajdovi, sadržaj i slike su u folderu `prezentacija/` u stanju; u `Dira:` tog taska upiši taj folder. Agent tog taska na kraju svake kapije šalje i fajlove iz `prezentacija/` koje je menjao ili dodao, svaki po imenu, da stignu na ostale laptopove.
- **Pravila dana** u intake-u svakog taska i u `decisions.md`.

*(kraj braindumpa)*

### Dopuna braindumpa

*(preneto iz chata, 2026-12-05 12:00 — doslovno; Luka je poslao ispravku pre početka sealed pass-a. Ima prednost nad stavkom „Trackovi" u braindumpu.)*

> Jos jedna ispravka pre pocetka, organizatori su potvrdili da trackovi iz postavke nisu zapravo trackovi vec samo predozi ideja i ne moraju da se postuju, nije track u smislu da se ideje grupisu po njima.

### Ideje članova (unete na `reveal 00`)

*(Po Lukinoj odluci od 2026-12-05 ideje članova ulaze tek posle sealed pass-a. Prolaze isti izbor kao i predlozi modela. Oba modela ih čitaju na `recommend 00`.)*

- **kaludev:** fajl `<state>/research/ideje-clanova-kaludev.md`, 175 redova. Vraćen je doslovno iz istorije stanja (`1017c12^`, tamo se zvao `Ideje za JetBrains booth igru.md`). Sastavio ga je web Claude iz beleški istraživanja: 26 ideja ocenjenih po šest kriterijuma, i preporuka „Shortcut Hero: Kodee's Throne", ritmička igra od 45 s u kojoj igrač na tastaturi hvata IntelliJ prečice, pobednik drži „tron", a publika se telefonom kladi na ishod. Status: nivo 3, neprovereno. Ocene su procena autora, a fajl sam navodi šta nije potvrdio: prečice u browseru, telefone na hotspot-u bez interneta, kvote za Air.
- **Jana, Luka:** `unknown`; pitanje 5 na kartici.

### Cilj

*(sirovi braindump iznad)*

### Acceptance kriterijumi

*(sirovi braindump iznad)*

### Non-goals

*(sirovi braindump iznad)*

### Ograničenja

*(sirovi braindump iznad — odeljak „Pravila dana")*

### Noseći ulazi

| Ulaz | Status |
|---|---|
| *(sirovi braindump iznad; statusi su u njemu navedeni uz svaku stavku)* | |

---

## Okvir — predlog za odobrenje (`reveal 00`)

*Sastavio lead iz tri sealed pass-a; izvor je uz svaku stavku. Važi tek kad ga Luka odobri.*

**Cilj projekta.** Do nedelje u 12:00 jedna igra za JetBrains štand radi od početka do kraja na Lukinom laptopu, a u demou uživo se za svaki od šest kriterijuma vidi dokaz, uz Air walkthrough stvarnih sesija. [Claude]

**Cilj taska 00.** Izabrati jedan koncept, to jest šta student vidi, uradi i nauči na štandu, i pretvoriti ga u graf po kome Luka, Jana i kaludev mogu odmah da rade. [GPT, Gemini]

**Kriterijum uspeha za 00.** Luka može da odobri graf iz kog svaki član vidi šta prvo radi, od koje odluke ili tuđeg rezultata zavisi, i čime proverava isporuku. Prvi task izrade je najtanji put: od prilaska igrača do kraja igre i predaje mesta sledećem. Task za demo postoji od početka, ima odgovornog člana i folder `prezentacija/`. Za svaki od šest kriterijuma u grafu piše koji je dokaz. [GPT, Gemini]

**Dokazi koje projekat treba da ima do roka** (ulaze u acceptance kriterijume taskova): [Claude; uz 2 i 4 i Gemini]

1. Cela runda uživo za najviše 60 s, bez interneta.
2. Gašenje procesa i prekid mreže usred runde; posle starta igrači i rezultati su tu. Koliki gubitak nedovršene runde je prihvatljiv: `unknown`, odlučuje se uz izbor ideje. [GPT]
3. Bar 5 ljudi van tima je odigralo bez objašnjenja. Zapisani su doslovni odgovori, vreme do prvog samostalnog poteza i ko je tražio drugu rundu. [Claude, GPT]
4. Osoba koja igru nije pravila pokrene je, podesi, resetuje i pročita statistiku, sama.
5. Bar 3 sačuvane stvarne Air sesije: jedna sa odbijenom ili ispravljenom izmenom agenta, jedna sa poređenjem dva agenta. Bar jedna cela sesija je sa Lukinog laptopa.
6. Prezentacija je izgovorena naglas uz štopericu, rezerva postoji, rad je predat i prijem potvrđen.

**Non-goals.** Više od jedne igre ili režima · čist kviz sa ponuđenim odgovorima [Gemini] · nalozi, prijava, udaljeni server i plaćeni spoljni API-ji u toku partije [Claude, Gemini] · duga samostalna igra · bilo šta što igrač mora da instalira [Claude] · doterivanje pre nego što najtanji put radi · ponavljanje Air sesija samo radi demoa [Gemini; pravilo 4] · prikupljanje ličnih podataka: `unknown`, pitanje 12.

**Tri provere, u tri trenutka** (postaju checkpoint-i na `continue 00`):

1. *Pre izrade:* statična slika dve najbolje ideje, 5 ljudi van tima, pet sekundi, bez objašnjenja. Služi za poređenje ideja. [Claude]
2. *Čim najtanji put proradi:* troje do petoro ljudi gleda tuđ potez sa deset metara, bez najave, pa igraju. [GPT]
3. *Na pola puta:* neko ko taj deo nije pisao pokreće igru bez mreže, igra, gasi proces i diže ga ponovo; demo sa Air delom ide uz štopericu. [Gemini]

**Vremenski okvir** (predlog lead-a): ideja zaključana do 15:00 · najtanji put radi do 20:00 · proba sa strancima do 22:00 · zamrzavanje funkcija u 06:00 · od 09:00 samo popravke, proba prezentacije i predaja.

---

## Pitanja za organizatora i mentore (spojeno iz tri pass-a)

*Poređana po tome koliko menjaju šta gradimo. Prva tri pitaj odmah.*

1. **Kako se sudi?** Na bini sa projektorom, ili žiri obilazi stolove i sam igra? Može li publika da se uključi telefonom? Ko je u žiriju: ljudi koji vode štandove, ili inženjeri? [Claude, Gemini] Ako žiri ili publika igraju: pravac sa telefonima dobija. Ako samo gledaju: runda mora lako da se prati sa jednim ili dva igrača.
2. **Koliko traje prezentacija, i šta mora da se vidi u Air walkthrough-u?** Air uživo, ili sačuvane sesije i diff? Ulazi li to u vreme? Koja varijanta Air-a se računa: aplikacija ili Air u IDE-u? [Claude, GPT, Gemini, kaludev] Ako mora uživo: na Lukinom laptopu treba stvarna sesija. Ako su dovoljne slike: skupljamo ih od sada.
3. **Šta dobijamo za demo?** Veliki ekran ili projektor, HDMI, zvuk; smemo li sopstveni hotspot i vezu telefona sa laptopom? [Claude, GPT, Gemini] Ako je veza neizvesna: odlučujući potez se igra na laptopu.
4. **Šta znači „bonus za offline"?** Bez interneta, ili i bez lokalne mreže? [Gemini]
5. **„5 minutes to play":** gornja granica po igraču, ili kratke runde koje se sabiraju u stanje celog događaja? Očekuje li se sloj koji traje ceo dan? [Claude, GPT, Gemini]
6. **Da li žiri gleda kod ili sam pokreće projekat?** [Claude] Ako pokreće: start jednim klikom na čistoj mašini je doslovan kriterijum.
7. **Kontakt podaci igrača:** poželjni ili nepoželjni? [Claude]
8. **Smemo li JetBrains logotipe i Kodee-ja** u igri i prezentaciji? Koliko plišanaca i nalepnica imamo za demo? [Claude, kaludev]
9. *Logistika, ne blokira:* jezik prezentacije; kako i gde se predaje; kako se potvrđuje prijem. [svi]

Mentorima: **(a)** Šta se u praksi kvari kod igara na štandu? **(b)** Na koju funkciju JetBrains alata studenti najčešće kažu „čekaj, to ume?" [Claude]

---

## Teme za deep research (spojeno iz tri pass-a)

*Teme bira Luka; prompt se piše po meta-promptu tek posle izbora. Preporuka lead-a je na kartici: sada ne čekamo nijednu.*

- **R1.** Mehanike kratkih igara za štand koje zaustavljaju prolaznike, i zašto igre na štandu propadaju. [Claude, Gemini: blokira izbor; GPT: ne blokira] Kaludev-ov fajl to delom pokriva (Wasp, PVS-Studio, Jackbox), bez brojki.
- **R2.** Funkcije JetBrains IDE-a koje kod studenata izazivaju „čekaj, to ume?". [Claude, Gemini] Blokira sadržaj, ne mehaniku. Kaludev-ov fajl ima 10 prečica proverenih u zvaničnom keymap-u.
- **R3.** Telefoni kao kontroleri na lošoj mreži ili bez nje, i kada uspore smenu toliko da zajednički uređaj ima veći protok. [Claude, Gemini, GPT] Blokira samo pravac sa telefonima. Brže se rešava probom na pravim telefonima.
- **R4.** Air: obrasci rada više agenata koje možemo da izvedemo i pokažemo za 45–60 s. [Claude, Gemini] Ne blokira; to je aktivirana ciljana provera dokumentacije. Kaludev-ov fajl ima odeljak sa linkovima.
- **R5.** Muke i kvarovi na štandovima koje vode netehnički ljudi. [Claude, Gemini] Ne blokira.
- **R6.** Posle izbora ideje Gemini dobija isti problem sa nalogom da obori ono što se sprema (pravilo 7).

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

Odobrenje grafa:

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

- **2026-12-05 12:15, chat (Claude Code sesija lead-a), uz kapiju `reveal 00`:** „reveal 00; btw dao sa i geminiju da uradi sealed, cisto zbog ideje"
