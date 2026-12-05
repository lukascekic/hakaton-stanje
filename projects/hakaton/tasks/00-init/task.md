## Za Luku — 2026-12-05 23:55

**Do roka:** 12 h 4 min (nedelja, 2026-12-06 12:00).

**Odlučio sam (lako se vraća):** Od osam nalaza primenio sam pet koji bi zaustavili rad, i jedan usput; dva su odložena. · Rokove nisam preračunavao, po tvojoj reči. · Prepravku ne vodim kao materijalnu, pa nema novog kruga pregleda.

Stanje: `review` — pregled je obrađen; čeka se samo tvoje odobrenje grafa.

Od poslednjeg puta: GPT nije našao nijedan blocker. · Ispravljeno: `content/` pripada samo tasku 08 · probe sa strancima su poželjne, a ne uslov · kad se nešto iseče, kriterijumi koji to traže otpadaju tvojom odlukom · kaludev objavljuje `main` na javnu adresu posle svakog spajanja · task 01 prvo odlučuje stack i odmah ga javlja tasku 03.

Pitanja (doslovno):
31. [Lead] Odobravaš li graf (verzija 2, sa dopunama posle pregleda)? → Preporuka: da. Odgovori „odobravam graf", pa `apply 00`.

Odluke:
- **Dizajn vodi Jana** (pitanje 30): tako stoji u grafu, i odobrenje grafa to potvrđuje. Ako hoćeš drugačije, reci uz odobrenje.
- **Pitanje 29** ostaje: Jana i kaludev treba da imaju kloniran repo stanja i oba modela u Air-u pre `sealed 02` i `sealed 03`.
- **iPhone** (ostaje od 18:30): pozajmi jedan na deset minuta čim prva verzija proradi.

Posle tvog odgovora: `apply 00` (lead): upisujem odobrenje, taskovi 01–09 prelaze u `intake`, i task 00 se zatvara. Zatim `sealed 01`, `sealed 02`, `sealed 03` i `sealed 09`, svaki na oba modela.

Sledeća kapija: `apply 00` → Claude (Fable), posle tvog odobrenja.

*(Piše samo lead.)*

---

# Task: 00-init

**Tip:** research/decision
**Status:** review
**Oznaka:** Deep — okidači: više razumnih alternativa · slab oracle, kasni signal i zavisnost od korisnika · sveže spoljno znanje (Air). Navode ih sva tri sealed pass-a; `decisions.md` nema Lukino odbijanje.
**Lead:** Claude · **Reviewer:** GPT
**Gemini:** dodatni sealed pass radi ideja, po Lukinoj reči (2026-12-05, `Relayed human input`). Nije zamena za GPT: GPT pass ima sentinel.
**Vodi:** Luka · **Radi:** svi
**Sealed:** da
**Graf:** n/a *(ovo je task grafa)*
**Otvoren:** 2026-12-05 11:56
**Dira:** `<state>/tasks/`, `<state>/TASKS.md`, `<state>/decisions.md`, `<state>/research/`
**Next step:** Luka odobrava graf (pitanje 31). Zatim `apply 00` → Claude (Fable): upis odobrenja, taskovi 01–09 u `intake`, zatvaranje taska 00. Zatim `sealed 01`, `sealed 02`, `sealed 03` i `sealed 09`.

### Aktivirani elementi

*Iz mape okidač → element i događaj → element. Element koji nije ovde nije aktiviran — u `outcome.md` se beleži kao `n/a — uslov nije aktiviran`.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-05 |
| Luka odobrava okvir | Deep, uvek | da, 2026-12-05, `luka.md` |
| `recommend 00`: nezavisne preporuke oba modela, pa sinteza lead-a | okidač: više razumnih alternativa (sva tri pass-a) | da, 2026-12-05; sinteza u `claude-pass.md` |
| Ciljana provera zvanične dokumentacije za Air | okidač: sveže spoljno znanje (Claude; Gemini u blažem obliku) | da, 2026-12-05; nalaz u `claude-pass.md` |
| `recommend 00`, krug 2: Claude, GPT i Gemini boduju sve ideje po zajedničkim merilima, pa sinteza lead-a | Lukina reč iz chata, 2026-12-05 oko 17:40 (`Relayed human input`); novi odgovori organizatora menjaju okvir | da, 2026-12-05; sinteza u `claude-pass.md` |
| Checkpoint-i sa pet polja · rani prototip ili provera sa Lukom · checkpoint „prva stvarna upotreba" | okidač: slab oracle, kasni signal, zavisnost od korisnika (sva tri pass-a) | da, 2026-12-05; četiri checkpoint-a u odeljku „Checkpoints" |
| Provera da član može doslovno da izvrši svoj deo grafa | događaj: deliverable je plan za osobu (GPT) | delimično: prolaz lead-a je u odeljku „Odluka i graf"; zatvaraju ga `review 00` i potvrda članova |
| Zapis u `decisions.md`: pravila dana i izbor ideje | odluka ispunjava kriterijum za zapis; pravila dana po intake-u | da, 2026-12-05 |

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

### Dopuna braindumpa 2 — tekst sa prezentacije organizatora

*(Luka, 2026-12-05 oko 12:50, chat; njegova poruka je doslovno pod `Relayed human input`. Tekst je kopiran sa prezentacije koju su organizatori držali, iz fajla `deo-iz-prezentacije.txt` u korenu stanja. Ispod je ceo, doslovno. Status: `user assertion`. Ušao je posle sealed pass-ova, a pre odobrenja okvira; oba modela ga čitaju na `recommend 00`.)*

```text
Opis izazova
BoothBait — igra za štand

Ciljevi za publiku i tim na štandu
● Igre za grupu — Telefoni služe kao kontroleri, a svi prate igru
na zajedničkom ekranu. Lako je uključiti se, a zabavno je i
gledati.
● Brza smena igrača — Kratki potezi privlače publiku. Cilj je da
studenti pitaju „Čekaj, jesi li probao onu JetBrains igru?“
● Lako upravljanje — Pokretanje jednim klikom, lak reset,
jednostavna podešavanja i statistika uživo za tim bez
tehničkog iskustva.

Napravi igru uz JetBrains Air

Pokreni agente za programiranje paralelno u IDE-u Codex, Gemini, Copilot, Claude, Junie Lite ili agente preko ACP-a) i napravi igru

za štand.

Scenario i izazov

● 24 sata za pripremu — Studentski hakaton sa 500
učesnika. Imaš sto, plišane Kodee igračke i nalepnice.
Prošlogodišnja igra ne radi.
● Privuci pažnju za 5 sekundi — Igra je jasna s 10 metara, a
runde od 5 minuta mogu da se igraju tokom celog 24
časovnog događaja.
● Uključi JetBrains alate — Prikaži IntelliJ IDEA, PyCharm ili
WebStorm kroz refaktorisanje, inspekcije koda i prečice.

Ideje za početak
BoothBait

Van ekrana

Hibridna ili fizička igra koja se
odvija i van ekrana.

● Potraga za QR kodovima po
prostoru hakatona

● Upravljanje kamerom,
pokretima ili gestovima

● Rekviziti na štandu povezani sa
softverom

Hibridne i fizičke igre

Alati za programere za 5 godina

Dinamična igra o alatima za
programere iz 2031.

● Igrači smišljaju alate, glasaju ili
se klade na njih

● Najluđe prognoze idu na
zajednički ekran

● Na štandu se skupljaju ideje
stotina studenata

Budućnost programerskih alata

Tvoja ideja

Bilo koja ideja koja rešava
stvaran problem tima na štandu.

● Privuci prolaznike za najviše 5
sekundi

● Započni spontan razgovor o
JetBrains-u

● Zabeleži koga je tim upoznao
tokom dana

Slobodna tema za štand

1. Tehnička realizacija 25% — Čista arhitektura. Radi uz
   mnogo igrača, slab Wi-Fi i posle restarta. Bonus za rad bez
   interneta.

2. Igrivost i želja za novom rundom 25% — Odmah je jasno
   kako se igra, zabavno je gledati i igrači žele još jednu rundu.

3. Upotreba JetBrains Air-a 15% — Agenti obavljaju

konkretan posao, a tim ih usmerava i pregleda rezultate.
Bonus za rad s više agenata.

4. Upravljanje igrom 15% — Pokretanje jednim klikom, lak
   reset, podešavanje događaja, težine i nagrada, uz osnovnu
   statistiku.

5. Igra za štand i JetBrains alati 10% — Kratke runde,

ravnomerna smena igrača i prirodna primena JetBrains alata
u igri.

6. Prezentacija i demo uživo 10% — Jasan koncept, uverljiv

prikaz igre na štandu i demo koji radi uživo.
```

*Šta je novo u odnosu na postavku (beleška lead-a):* prvi cilj na slajdu su grupne igre sa telefonima kao kontrolerima i zajedničkim ekranom · „runde od 5 minuta mogu da se igraju tokom celog 24 časovnog događaja" · agenti se pokreću paralelno u IDE-u · novi primeri uz ideje: rekviziti na štandu povezani sa softverom, najluđe prognoze na zajedničkom ekranu, beleženje koga je tim upoznao tokom dana.

### Ideje članova (unete na `reveal 00`)

*(Po Lukinoj odluci od 2026-12-05 ideje članova ulaze tek posle sealed pass-a. Prolaze isti izbor kao i predlozi modela. Oba modela ih čitaju na `recommend 00`.)*

- **kaludev:** fajl `<state>/research/ideje-clanova-kaludev.md`, 175 redova. Vraćen je doslovno iz istorije stanja (`1017c12^`, tamo se zvao `Ideje za JetBrains booth igru.md`). Sastavio ga je web Claude iz beleški istraživanja: 26 ideja ocenjenih po šest kriterijuma, i preporuka „Shortcut Hero: Kodee's Throne", ritmička igra od 45 s u kojoj igrač na tastaturi hvata IntelliJ prečice, pobednik drži „tron", a publika se telefonom kladi na ishod. Status: nivo 3, neprovereno. Ocene su procena autora, a fajl sam navodi šta nije potvrdio: prečice u browseru, telefone na hotspot-u bez interneta, kvote za Air.
- **kaludev, isti fajl u korenu stanja:** `Ideje za JetBrains booth igru - kaludev.md` ima isti sadržaj kao `research/ideje-clanova-kaludev.md`; dovoljno je pročitati jedan.
- **kaludev, drugi fajl:** `Tri igre za BoothBait poređenje i preporuka - kaludev.md` u korenu stanja, 288 redova. Poredi tri igre na istoj osnovi (server na laptopu, telefoni publike, tron, klađenje, admin panel) i preporučuje „Kodee Says sa tronom i klađenjem". „Spot the AI Suggestion" ulazi kao kategorija tvrdnji, a „Shortcut Hero" ostaje rezerva ako bude velikog ekrana. Status: neprovereno; fajl sam kaže da ništa nije mereno.
- **Jana:** fajl `<state>/research/ideje-clanova-jana.md`, 126 redova. Predlog „Patchfall": arkada nalik Tetrisu u kojoj igrač usmerava padajuće kartice koda u odgovarajuće tipove, odbacuje loš predlog i drži bug-meter na nuli. Status: neprovereno; ocena 84,5 je procena autora.
- **Luka:** u `luka.md`, odeljak „Nase ideje"; čita se tamo, doslovno. Ukratko: „Junie Says" (kao Simon Says, odgovara se pozom, publika se kladi na pobednika) · „Spot the AI suggestion" · padajući predmeti od kojih se loši biraju, a dobri puštaju · Tetris sa Kotlin tipovima · Rust kao stack. Uz komentar da treba dobar hook: prvih par reči i ono što se vidi na prvi pogled.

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

## Okvir — šta menjaju Lukini odgovori i tekst sa prezentacije

*(Lead, 2026-12-05 12:50. Odgovori su u `luka.md`. Okvir iznad i dalje čeka izričito odobrenje: pitanje 14 na kartici.)*

- **Proba na hodniku pre izrade otpada.** Odgovor 4: „necemo to da radimo". Provera 1 iz okvira se briše. Izbor ideje tada počiva na preporukama modela, na sudu tima i na deep research-u, pa deep research ide odmah, paralelno sa `recommend 00`. Provere 2 i 3, na verziji koja radi, ostaju u predlogu dok Luka ne kaže drugačije (pitanje 15).
- **Stack nije ograničenje** (odgovor 1). IDE-ovi su IntelliJ IDEA i WebStorm, pa se JetBrains sadržaj igre bira iz ta dva.
- **Oprema** (odgovori 2 i 3): mreža je dobra, 3 telefona, 3 laptopa, bez dodatnog hardvera. Na projektor se ne računa.
- **Pretpostavke umesto odgovora organizatora,** jer pitanja sada ne mogu da se postave: sudi se na bini, a žiri nije poznat · u walkthrough-u se najverovatnije pokazuju sačuvane Air sesije, uz repo stanja · oprema za demo postoji. Za trajanje prezentacije pitanje je poslato i odgovor se čeka.
- **Air** (odgovor 6): sve se radi u Air sesijama; Luka bi sesije pokazao kasnije, ako budu pitali, uz repo stanja. Napomena lead-a: po postavci se projekat bez Air walkthrough-a u demou ne boduje, pa sačuvane sesije moraju da budu u samom demou. Sesije sa Janinog i kaludev-ovog laptopa na Lukin stižu samo kao slike.
- **Tekst sa prezentacije** pomera težinu ka grupnoj igri sa telefonima kao kontrolerima. To je prvi cilj na slajdu, a „runde od 5 minuta" na jednoj stanici daju oko 11 igrača na sat (framing diff, tačka 3). Lead zato povlači raniju preporuku uz pitanje 10 i ostavlja izbor za `recommend 00`. Cilj i dokazi iz okvira se ne menjaju, pa novi sealed pass nije potreban.

---

## Odgovori organizatora i šta menjaju

*(Preneo Luka, 2026-12-05 oko 13:08; doslovna poruka je pod `Relayed human input`. Status: `user assertion`. Brojevi se odnose na listu „Pitanja za organizatora i mentore" ispod.)*

**Šta je odgovoreno:**

- **Pitanje 1, kako se sudi: delimično.** Postoje dva kruga. U prvom žiri dolazi za sto, gleda rešenje i bira 10 timova za finale. Drugi krug je prezentacija pred svima. Ovo zamenjuje Lukinu raniju pretpostavku „bina". Ostaje `unknown`: da li članovi žirija sami igraju, koliko se zadržavaju za stolom, ko je u žiriju i koliko timova učestvuje.
- **Pitanje 2, trajanje: delimično.** Vreme nije poznato i nema tvrdog limita sa tajmerom. Radna pretpostavka je 5 minuta, umesto ranijih 3. Šta mora da se vidi u Air walkthrough-u, i u kom krugu, i dalje je `unknown`.
- **Pitanje 9, jezik prezentacije:** najverovatnije srpski.
- **Publika:** studenti iz tech oblasti.

**Šta nije odgovoreno:** 3 (oprema za demo) · 4 (šta znači „offline") · 5 („5 minutes to play"; tekst sa prezentacije kaže „runde od 5 minuta") · 6 (gleda li žiri kod) · 7 (kontakt podaci) · 8 (logotipi, Kodee, broj plišanaca) · iz 9 način predaje i potvrda prijema.

**Šta se menja u okviru:**

- **Prvi krug je kapija.** Ako ne uđemo među 10, prezentacije nema. Zato je prvi dokaz „igra za stolom": član žirija priđe, razume šta se radi i odigra bez objašnjenja, na našoj opremi (laptop i telefoni; na projektor se ne računa). Zajednička pretpostavka 1 iz framing diff-a, „žiri sudi po kratkom demou i ne igra sam", za prvi krug pada.
- **Dva nastupa umesto jednog:** kratak prikaz za stolom, u razgovoru sa žirijem, i prezentacija od oko 5 minuta na srpskom. Račun za 5 minuta: 300 s = problem do 20 s + igra koja radi do 90. sekunde + otpornost (gašenje procesa, rad bez mreže) 60 s + operater 30 s + Air 60 s + kraj 30 s, uz 30 s rezerve.
- **Air walkthrough treba da bude spreman za oba kruga,** dok se ne sazna u kom se traži: sačuvane sesije moraju da budu pri ruci već za stolom.
- **Proba sa ljudima van tima** (pitanje 15 na kartici) postaje proba prvog kruga: žiri za stolom je upravo stranac koji igra bez objašnjenja.
- Deep research promptovi DR-1–DR-4 ostaju isti.

---

## Okvir je odobren

*(Luka, `luka.md`, 2026-12-05 oko 14:10: „Odobravam, uz komentare". Verzija zahteva: `0e12d8a`. Lead, 14:17.)*

**Izmene okvira po Lukinim komentarima:**

- Runda u demou nije vezana za 60 s; može do 90 ili 120 s. (Dokaz 1.)
- „Bar 5 ljudi van tima je odigralo" je poželjno, a ne uslov, jer je tada verovatno kasno za velike prepravke. Provere 2 i 3 ostaju kao poželjne. (Dokaz 3.)
- Sve Air sesije se čuvaju; sve se radi preko terminala. (Dokaz 5.)
- Štoperica za prezentaciju je okvirna, a ne tvrd limit. (Dokaz 6.)

**Ostali odgovori:**

- 7 i 8: uloge se dele kasnije i to ne blokira. Plana sna nema, i precizan raspored po satima se ne pravi.
- 9, 12, 13 i 15: po preporuci. UI je na engleskom · ostaje samo nadimak · oznaka je Deep · provere na verziji koja radi ostaju, kao poželjne.
- 10: telefoni nisu prioritet; ideja bez telefona je ravnopravna.
- 11: nema roka za izbor ideje. Luka: ideja je najbitniji deo, a implementacija posle ide brzo. „Vremenski okvir" iz predloga zato ne važi; ostaje pravilo 5, provera vremena na svakoj kapiji.
- Ideje su u `luka.md`, uz komentar da treba dobar hook.

**Ulazi za `recommend 00`** (oba modela čitaju sve):

1. `task.md`, ceo, i `luka.md`. Novi ulazi posle sealed pass-a su „Dopuna braindumpa 2" i „Odgovori organizatora i šta menjaju".
2. Ideje članova: odeljak „Ideje članova" u intake-u, četiri izvora.
3. Deep research izveštaji u `<state>/research/`: `dr-1-izvestaj.md` (mehanike grupnih igara sa telefonima) · `dr-2-izvestaj.md` (telefoni, mreža i restart) · `dr-3-izvestaj.md` (JetBrains sadržaj) · `dr-4-izvestaj.md` (obaranje favorita „Shortcut Hero"). Nivo 3; niko ih još nije proveravao.
4. Po `recommend.md`, tuđu preporuku ne čitaš pre svog `RECOMMEND_READY 00`.

---

## Tri ideje za izbor i cilj štanda (`continue 00`)

*(Zamenjeno 2026-12-05 17:51. Novi odgovori organizatora menjaju okvir: vidi „Novi odgovori organizatora i šta menjaju" i „Drugi krug: poređenje svih ideja". Pitanja 16 i 17 su povučena.)*

*(Lead, 2026-12-05 15:29. Cela sinteza, sa slaganjem, neslaganjem i dokazom koji nedostaje, je u `claude-pass.md`, odeljak „Sinteza preporuka — 00". Ovde je ono od čega zavisi Lukin izbor.)*

**Lukin predlog (`luka.md`, verzija zahteva `6cc2322`):** poći od toga čemu štand služi, pa napraviti rešenje koje tome direktno doprinosi. Lead ga prihvata kao merilo izbora. U okvir ulaze dve izmene:

- **Novo merilo izbora:** ideja mora da kaže koji problem štanda rešava.
- **Novi dokaz 7:** igra se završava jednim korakom dalje (studentska licenca, praksa ili razgovor), a operater vidi brojke štanda: igrače, završene runde, koje su funkcije videli, i koliko ih je otvorilo sledeći korak. Bez ličnih podataka.
- Demo je bez slajdova, pa priča mora da bude u proizvodu: ekran koji mami je uvod, a ekran sa brojkama zaključak.

**Ideja 1 — „Don't Ship That!" za ekipu** (preporuka lead-a; spoj GPT-ovog poteza, IDE akcija iz Claude i Gemini predloga, i Lukinog cilja)

- *Problem štanda:* student ima editor i AI, i ne vidi zašto bi mu trebao IDE. Štand ima pet sekundi da mu to pokaže, i treba da zna koliko ih je to videlo.
- *Jedan tok:* Traka nosi ka produkciji izmene koje je napisao agent. Prvo ručno: jedna je očigledno pogrešna, ekran kaže „Wrong one? Hit STOP!", i jedan taster ili jedno dugme na telefonu zaustavlja traku. Traka ubrzava, pa ručno više ne stižeš. Tada se uključuje IDE: inspekcija sama oboji sumnjivu izmenu, a ekipa bira popravku i vidi kako ona menja kod. Na kraju su rezultat ekipe, tri poteza koja si koristio, i jedan korak dalje. Operater vidi brojke.
- *Dokaz:* A za poruku (postavka: agenti uz alate IDE-a prave manje pogrešnih koraka) i za grupu sa telefonima (slajd organizatora). 3 za jedan potez sa vidljivim ishodom, za akcije sa vidljivom promenom i za grupu umesto jedne stanice (DR-1, DR-3, DR-4). 5 za sam spoj; niko ga nije igrao.
- *Najveći rizik:* pogrešna izmena mora da se vidi bez čitanja koda.

**Ideja 2 — Kodee Says / Junie Says** (kaludev, Luka; druga opcija kod sva tri modela)

- *Problem štanda:* student ne zna šta alati umeju, ni kako je raditi u JetBrains-u.
- *Jedan tok:* tvrdnja, odgovor pozom i dodirom, otkrivanje sa jednim redom objašnjenja; poslednji koji ostane pobeđuje.
- *Dokaz:* 3 i 5. Jedina ideja koja prirodno nosi i sadržaj o praksi i poslu. Sva tri modela navode istu slabost: bez poza je to kviz sa čitanjem, a žiri za stolom verovatno neće čučati.

**Ideja 3 — Arkada na jednom laptopu** (GPT-ov izvorni predlog; ili Janin „Patchfall" sa IDE akcijama kao kolonama)

- *Problem štanda:* isti kao u ideji 1.
- *Jedan tok:* priđi, pritisni SPACE, promaši, ponovi sa uslovom, vidi isto u IntelliJ IDEA.
- *Dokaz:* A za samu funkciju (dokumentacija IDE-a). Najmanji obim i nikakav rizik mreže. Protiv nje su prvi cilj organizatora (A) i nalaz da studenti prilaze u grupama (3).

**Kako se ideje 1 i 3 odnose:** prvi deo ideje 1, to jest laptop, jedan taster i traka, jeste ideja 3. Telefoni se dodaju kao još mesta u istoj rundi čim proba mreže prođe. Ako proba padne, ostaje ideja 3 i ništa nije bačeno.

**Pitanja za ljude iz JetBrains-a** (Luka ih pita; odgovor menja „korak dalje" i priču, a ne igru):

1. Kad štand na studentskom događaju prođe dobro, po čemu to znate? Koji broj gledate sutradan?
2. Šta želite da student uradi u nedelju dana posle štanda: instalira IDE sa studentskom licencom, proba Junie ili Air, ili se prijavi za praksu?
3. Šta vam na štandu najviše fali: da ljudi priđu, da razgovor krene, ili da posle znate s kim ste pričali?

**Air — nalaz ciljane provere dokumentacije** (nivo 2; detalji u `claude-pass.md`): pregled izmena u Air-u („Review Code") nije dostupan za sesije u terminalu, a samo jedna sesija može da bude u pregledu u isto vreme. Ugrađenog poređenja dva agenta nema. Sesije se ne prenose same između računara; „Copy Session Info" kopira ceo zapis razgovora.

---

## Novi odgovori organizatora i šta menjaju

*(Lead, 2026-12-05 17:51. Izvor: `luka.md`, verzija zahteva `9b36faf`, odeljci „Odgovori na pitanja", „Nove informacije nakon razgovora sa organizatorima" i „Moja razmisljanja i komentari". Status: `user assertion`. To je reč naručioca, pa tamo gde tumači postavku ima nivo A. Brojevi su iz liste „Pitanja za organizatora i mentore".)*

**Šta je odgovoreno:**

- **3, oprema:** na štandu je obično samo jedan iPad. Veliki ekran, miš, tastatura i laptop nisu opcija.
- **Čemu igra služi (novo):** da privuče pažnju, da bi ljudi sa štanda mogli da razgovaraju. Prednost je ako je igra dobar povod za razgovor. Ciljeve štanda postižu kasnije, u razgovoru.
- **Red (novo):** ne žele red ispred štanda. Zato više ljudi igra odjednom: skeniraju QR na iPad-u i igraju na svom telefonu. Mogu da se takmiče, a na iPad-u je tabela.
- **Poznata igra (novo):** može se prilagoditi popularna igra, sa temom JetBrains-a.
- **Air (novo):** svrha hakatona je promocija Air-a. Promocija u igri nije uslov ni izričit bonus, ali se može gledati blagonaklono.
- **2, demo:** traje 5 do 10 minuta, sa pitanjima na kraju. Nema prezentacije ni slajdova. Air sesije gledaju oni i verovatno pitaju posle demoa; to nije deo demoa.
- **4, offline:** bonus znači rad bez interneta.
- **6, kod i pokretanje:** kod sigurno gledaju. Pokretanje treba da bude što jednostavnije, da ga izvedu netehnički ljudi sa štanda.
- **7, kontakt podaci:** svejedno; ne trošiti vreme na to.
- **8, logotipi i Kodee:** dozvoljeni i poželjni.

**Šta nije odgovoreno:** 5 („5 minutes to play") · iz 8 broj plišanaca · iz 9 predaja i potvrda prijema · pitanje 18 sa kartice (da li su Air sesije u terminalu).

**Šta se menja u okviru:**

1. **Igra se dodirom, na telefonu igrača.** iPad je zajednički ekran: QR, tabela, živ prikaz. Dokaz 1 („igra za stolom") sada glasi: član žirija skenira QR i povuče prvi potez na svom telefonu za manje od 15 s, bez objašnjenja.
2. **Cilj igre je pažnja, pa razgovor.** Lukin predlog „poći od cilja štanda" zato dobija drugi oblik, i Luka to sam kaže u `luka.md`: igra ne postiže cilj štanda, nego otvara razgovor. Dokaz 7 se svodi na jedno: igrač posle runde ima pitanje ili temu za čoveka sa štanda. Kontakt podaci i „korak dalje" ka licenci ili praksi ispadaju iz obima. Brojke za operatera ostaju, jer ih traži postavka: igrači i rezultati.
3. **Bez reda.** Ovo rešava prvo materijalno neslaganje iz sinteze u korist telefona (nivo A). GPT-ov oblik „jedan laptop, jedan taster" otpada; njegov potez ostaje kao mehanika. Otpada i redosled „prvo laptop, pa telefoni" iz ideje 1.
4. **Iz daljine se ne vidi ekran, nego ljudi.** iPad se ne vidi sa deset metara. Prolaznika zato zaustavljaju ljudi koji igraju, zvuk i ono što se dešava oko stola. Ovo je zaključak lead-a (nivo 5); proverava ga DR-6.
5. **Telefon odvaja igrača od štanda.** Ko igra na svom telefonu može da ode, i tada razgovora nema. Igra mora da ga vrati do iPad-a ili do čoveka sa štanda. I ovo je zaključak lead-a (nivo 5), za DR-6.
6. **Air walkthrough držimo spreman.** Postavka (A) kaže da se projekat bez Air walkthrough-a u demou ne boduje, a organizatori sada kažu da sesije gledaju posle. Na početku demoa pitamo žiri kada ga žele.
7. **Poznat tip igre je u redu; kopija određene igre nije.** To je ograda lead-a iz sinteze. Važi i za nove predloge koji nose ime postojeće igre: uzima se mehanika, a ime, likovi, izgled i nivoi su naši.

**Novo otvoreno pitanje: gde je server.** Ako je na štandu samo iPad, a igra se na telefonima, server ne može da bude laptop na stolu. Radna pretpostavka lead-a, laka za promenu:

- Server je na internetu, pod HTTPS-om. Čovek sa štanda otvara jednu adresu na iPad-u.
- Isti kod se pokreće i lokalno na laptopu. Tako u demou pokazujemo gašenje procesa i restart bez gubitka.
- Bez interneta igra radi u smanjenom obliku, na samom uređaju. Šta je tu tačno moguće proverava DR-8.
- Proba mreže iz DR-2 (telefoni do laptopa) više nije prvi korak. Zamenjuje je proba telefona do javnog servera, u prvom tasku izrade.
- HTTPS vraća ono što je DR-2 isključio: senzore pokreta i kameru telefona.

---

## Drugi krug: poređenje svih ideja (`recommend 00`, krug 2)

*(Lead, 2026-12-05 17:51, po Lukinoj reči iz chata; doslovno pod `Relayed human input`. Boduju Claude, GPT i Gemini, svaki za sebe. Odlučuje tim.)*

**Ulazi** (svaki model čita sve): `task.md`, ceo · `luka.md`, ceo · izveštaji u `<state>/research/`: `dr-1` do `dr-4`, i `dr-6` do `dr-8` ako su stigli · fajlovi članova iz odeljka „Ideje članova" · preporuke prvog kruga i sinteza u pass fajlovima. Tuđu „Preporuku 2" ne čitaš pre svog `RECOMMEND_READY 00`.

**Sito** (nivo A, reč organizatora). Ideja se boduje samo ako prolazi sva tri uslova:

- **S1 Dodir.** Igra se samo dodirom, na telefonu igrača; na štandu je jedan iPad. Bez tastature, miša, velikog ekrana i dodatnog hardvera.
- **S2 Bez reda.** Više ljudi igra odjednom i ulazi u bilo kom trenutku. Radi i kad je igrač sam.
- **S3 Bez voditelja.** Igra teče sama. Čovek sa štanda je ne vodi, ne presuđuje, i ne pregleda šta su igrači napisali ili nacrtali.

**Merila.** Ocena od 1 do 5 po merilu. Zbir = Σ (ocena × težina) / 5, najviše 100.

| # | Merilo | Težina | Ocena 5 znači |
|---|---|---|---|
| M1 | Zaustavlja, i jasna je za 5 s | 20 | Prolaznik sa tri metra vidi da se nešto dešava. Od skeniranja do prvog poteza prođe manje od 15 s, bez uputstva. |
| M2 | Bez reda | 15 | Igra 1 do 30 ljudi odjednom, ulazi se u bilo kom trenutku. Zabavno je i samom igraču i grupi od 2 do 5. |
| M3 | „Još jednu" | 15 | Igrač sam traži revanš, vraća se da proveri tabelu, dovodi druga. |
| M4 | Povod za razgovor | 15 | Igrač posle runde ima pitanje ili temu za čoveka sa štanda, a čovek sa štanda lak ulaz u razgovor. |
| M5 | JetBrains i Air u mehanici | 10 | Potez u igri jeste ono što alat radi; tema nije samo izgled. |
| M6 | Tehnički utisak | 10 | Žiriju ima šta da se pokaže: mnogo igrača, loša mreža, restart bez gubitka. Koristi ono u čemu je tim jak. |
| M7 | Sigurnost izrade | 10 | Sadržaj, grafika, balans i proba na pravim telefonima staju u vreme koje imamo. Ocena 1 znači veliki rizik. |
| M8 | Operater i demo | 5 | Pokreće se jednim dodirom i teče sama. U demou od 5 do 10 minuta žiri igra na svojim telefonima. |

*Veza sa kriterijumima žirija:* M1–M3 su Gameplay & Replayability (25%) · M4–M5 su Booth Fit (10%) i cilj koji su organizatori izrekli · M6–M7 su Technical Execution (25%) · M8 je Operator Experience (15%) i Live Demo (10%). Use of Air (15%) zavisi od načina rada, a ne od ideje, pa se ovde ne boduje. Merila i težine je postavio lead; Luka ih menja pre kapije.

**Lista ideja koje se boduju.** Svaka se ocenjuje u obliku koji prolazi sito: telefon igrača, iPad kao zajednički ekran.

*A — Znanje o kodu i alatima (odgovor je potez)*

- **A1 Bug Dash.** Trka: tačan odgovor su dva koraka napred, pogrešan korak nazad. Pitanja sa dve opcije o kodu (dobar ili loš isečak, linija sa bagom). Uživo, ko prvi stigne, ili na vreme, sa tabelom celog dana. [kaludev, Luka]
- **A2 Kodee Says / IDE Myth Beat.** Tvrdnja o JetBrains alatu, odgovor „tačno ili netačno" u ritmu; ko pogreši ispada. Poze iz izvornog oblika ne prolaze S1; pokret telefona je moguć samo uz HTTPS. [Luka, kaludev, Jana]
- **A3 Dva isečka, jedan izbor.** Spot the AI Suggestion, Fix or Flop, Clean Code Face-off: koji od dva predloga je ispravan ili bolji. [Luka, kaludev, Jana]
- **A4 Nađi liniju.** Refactor Rush, Breakpoint Blitz: dodirni liniju sa bagom, ili mesto gde je vrednost pošla naopako. [kaludev, Jana]
- **A5 Pogodi reč iz Kotlina.** Ključna reč, funkcija ili komanda, sa povratnom informacijom po slovima. [Luka]

*B — Refleks i arkada*

- **B1 Don't Ship That!** Traka nosi izmene ka produkciji; dodirom zaustavljaš pogrešnu. Zatim zadaš pravilo i traka staje sama (conditional breakpoint). [GPT]
- **B2 Padajući objekti.** Diraj loše, pusti dobre. [Luka]
- **B3 Patchfall / Typefall.** Usmeri padajuće pločice u pravu kolonu (tip ili popravka) i odbaci lošu; ili spajaj bug sa rešenjem i iste tipove. [Jana, Luka, Gemini]
- **B4 Refactor Raid / Refactor Crew.** Grupa u talasima bira IDE akciju za kod na ekranu i zajedno obara Bug Boss-a. [Gemini, Claude; kaludev „Midnight Boss"]
- **B5 Kodee Runner.** Beskrajno trčanje; Kodee beži od Bug Monster-a. [kaludev]
- **B6 KodeeClicker.** Igra kliktanja sa pojačanjima: pojačanja su AI agenti, Air pojačava sve agente, kursori su IDE-jevi. [Luka]

*C — Arena i borba*

- **C1 Loptice sa moćima.** Loptice se same bore u areni. Moći su funkcije IDE-a ili agenti, a Air je boss. Igrač bira kada koristi moć. Varijanta: igrač samo gleda, a pitanja pre starta daju pojačanje. [Luka]
- **C2 Choose your fighter.** Junie ili Air protiv drugih AI agenata. [Luka] *Napomena lead-a (A, postavka): Air pokreće Codex, Gemini, Copilot, Claude i Junie-ja. U Air-u su ti agenti tvoj tim, a ne protivnik.*
- **C3 Borba u realnom vremenu.** Dva igrača, jedinice sa JetBrains temom, trake i kule. Lukin primer za „overkill". [Luka]
- **C4 Business Card Battle.** Karte nastale iz kratkog kviza bore se jedan na jedan. [kaludev]

*D — Priča, istraživanje, klađenje*

- **D1 Dan u JetBrains-u.** Biraj svoju avanturu: sastanci, push, razgovor sa menadžerom. Runda 2 do 4 minuta, poeni i tabela. [Luka]
- **D2 Planete.** Kodee je sunce, planete su IDE-jevi: „nađi tu funkciju na planeti koja pokreće Rust". [Luka]
- **D3 Klađenje i berza 2031.** Hype or Flop, Tool Stock Market, Wheel of Kodee: žetoni na tvrdnje o alatima budućnosti ili na ishod. [kaludev]
- **D4 QR lov „Lost Kodees".** QR nalepnice po sali, poeni za skeniranje, nova tura na nekoliko sati. [kaludev]

**Slojevi koji idu uz bilo koju igru** (ne boduju se; uz svojih pet najboljih model kaže koje bi dodao):

- **X1** tabela na iPad-u, dnevna ili po satu, sa nagradom za prva tri · **X2** tron: pobednik ostaje dok ga neko ne svrgne · **X3** publika se kladi na ishod · **X4** nasumično pojačanje · **X5** pitanja pre starta daju pojačanje · **X6** zakazan događaj za sve · **X7** Air u igri (boss, najjače pojačanje ili drugo) · **X8** neprijatelji su greške koje Kotlin rešava, a oružja su funkcionalnosti koje ih rešavaju (Luka, 2026-12-05 oko 21:22).

**Ne prolaze sito** (model sme da vrati ideju u izmenjenom obliku, uz obrazloženje):

- S1, tastatura ili IDE na štandu: Shortcut Hero i „Kodee's Throne" · Kotlin Golf Live · Debug Relay · Live Merge Conflict.
- S1, kamera sa velikim ekranom ili hardver: Kodee Says i Junie Says sa pozama · Gesture Refactor · Pair Programming Body Game · Bug Beat: Dance-to-Debug · Physical Code Claw · Human Debugger · Tower of Undo.
- S3, voditelj ili pregled sadržaja: Quiplash 2031 · Invent-a-Tool Gacha · 2031 Tool Sketch-off · Plushie Photo Quest.
- Van teme i slab spektakl, po oceni autora: Badge Bingo · Emoji/Object Hunt.

**Šta svaki model piše,** u svom pass fajlu, pod `## Preporuka 2 — 00`:

1. **Nove ideje:** najviše tri, od toga bar jedna kao odgovor na Lukino pitanje o „overkill-u". Oznake `N-Claude-1`, `N-GPT-1`, `N-Gemini-1` i dalje. Spoj dve ideje sa liste je nova ideja. Za svaku: ime, jedna rečenica, i prvih deset sekundi (šta je na iPad-u, šta na telefonu, koji je prvi dodir).
2. **Tabela bodova:** jedan red za svaku ideju sa liste i za svaku svoju novu. Kolone tačno ovim redom: `ID · Ideja · M1 · M2 · M3 · M4 · M5 · M6 · M7 · M8 · Zbir · Obrazloženje` (najviše 20 reči).
3. **Pet najboljih:** za svaku najveći rizik, najjeftinija proba koja bi je oborila, i slojevi X koje bi dodao.
4. **Lukino pitanje:** šta je najveći „overkill" koji ostaje prost za igrača, i šta se u njemu seče prvo ako ponestane vremena.
5. **Sporno:** ideja koju je sito odbacilo, a model misli da prolazi; merilo ili težina koju bi promenio.
6. Po `recommend.md`: dokaz sa nivoom, pretpostavke, confidence, i šta bi promenilo preporuku.

Fajl se završava sa `RECOMMEND_READY 00`.

**Posle kruga:** `continue 00` → lead spaja tri tabele u jednu (prosek i raspon po ideji), izdvaja ideje oko kojih se modeli razilaze, i daje listu za izbor. Ako nova ideja jednog modela uđe među pet najboljih, druga dva je boduju pre izbora. Odlučuje tim.

---

## Spojena tabela i lista za izbor (`continue 00`, posle drugog kruga)

*(Lead, 2026-12-05 18:43. Cela sinteza, sa slaganjem, neslaganjem i dokazom koji nedostaje, je u `claude-pass.md`, odeljak „Sinteza preporuka 2 — 00". Ovde je ono od čega zavisi izbor tima.)*

**19 ideja sa liste, tri modela.** Sortirano po proseku. GPT u proseku daje oko 10 bodova više od druga dva modela, pa redosled govori više od samog broja.

| ID | Ideja | Claude | GPT | Gemini | Prosek | Raspon |
|---|---|---|---|---|---|---|
| B1 | Don't Ship That! | 77 | 89 | 83 | 83,0 | 77–89 |
| B3 | Patchfall / Typefall | 73 | 84 | 81 | 79,3 | 73–84 |
| B4 | Refactor Raid / Refactor Crew | 72 | 85 | 80 | 79,0 | 72–85 |
| A1 | Bug Dash | 72 | 78 | 66 | 72,0 | 66–78 |
| A4 | Nađi liniju | 65 | 81 | 65 | 70,3 | 65–81 |
| B2 | Padajući objekti | 67 | 74 | 70 | 70,3 | 67–74 |
| C1 | Loptice sa moćima | 59 | 80 | 70 | 69,7 | 59–80 |
| B5 | Kodee Runner | 70 | 72 | 66 | 69,3 | 66–72 |
| A3 | Dva isečka, jedan izbor | 61 | 71 | 67 | 66,3 | 61–71 |
| B6 | KodeeClicker | 67 | 72 | 57 | 65,3 | 57–72 |
| A2 | Kodee Says / IDE Myth Beat | 69 | 72 | 53 | 64,7 | 53–72 |
| D2 | Planete | 58 | 72 | 63 | 64,3 | 58–72 |
| D3 | Klađenje i berza 2031 | 66 | 65 | 60 | 63,7 | 60–66 |
| A5 | Pogodi reč iz Kotlina | 63 | 64 | 60 | 62,3 | 60–64 |
| D1 | Dan u JetBrains-u | 61 | 64 | 56 | 60,3 | 56–64 |
| C2 | Choose your fighter | 57 | 65 | 50 | 57,3 | 50–65 |
| C4 | Business Card Battle | 49 | 67 | 54 | 56,7 | 49–67 |
| C3 | Borba u realnom vremenu | 50 | 66 | 47 | 54,3 | 47–66 |
| D4 | QR lov „Lost Kodees" | 50 | 58 | 42 | 50,0 | 42–58 |

**Nove ideje.** Svaku je bodovao samo njen autor. Tuđe je bodovao i lead, ali ne naslepo. Autor svoju ideju ocenjuje za 7 do 17 bodova više nego lead.

| ID | Ideja | Autor | Ocena autora | Ocena Claude-a |
|---|---|---|---|---|
| N-Gemini-1 | Air Swarm: Production Meltdown — kartice levo ili desno, IDE i Air moći, zajednički boss na iPad-u | Gemini | 93 | 81 |
| N-GPT-1 | Bring Back the Bridge — vrati stariju verziju jednog dela mosta i spasi kolonu Kodee-ja (Local History) | GPT | 88 | 76 |
| N-Gemini-3 | Merge or Revert! — kartice sa kodom, „X-Ray" kao inspekcija; na kraju profil i kod koji te je prevario | Gemini | 87 | 78 |
| N-Claude-1 | Friday Deploy — 60 s mikro-zadataka: ručno, pa IDE, pa Air | Claude | 84 | — |
| N-Gemini-2 | Air Clash: Async Agent Arena — izaberi tri agenta; bitka protiv sačuvanog tima | Gemini | 81 | 64 |
| N-GPT-2 | Keep Both! — spoji korisne delove dve uporedne izmene da Kodee prođe | GPT | 79 | 72 |
| N-Claude-3 | Booth Split — dilema minuta, ceo štand glasa | Claude | 75 | — |
| N-Claude-2 | Incident! — ekipa viče naredbe jedni drugima | Claude | 66 | — |

**Gde se modeli slažu:**

- Prva tri mesta sa liste su ista kod sva tri: B1, pa B3 i B4.
- Tri glavna predloga (N-Claude-1, B1, N-Gemini-1) su ista igra sa tri lica: jedan prst, 45 do 60 s, pregledaš ono što ide ka produkciji, moć IDE-a se otključa u rundi, Air su agenti uporedo, server sam proveri rezultat, na kraju pitanje za čoveka sa štanda.
- Niko ne predlaže igru u realnom vremenu. Ako borba, onda protiv sačuvanog protivnika.

**Gde se razilaze:** jedan potez do kraja (GPT, Gemini) ili mnogo mikro-zadataka (Claude) · pogrešna izmena kao sličica bez koda (GPT), kao kartica sa kodom (Gemini), ili kao reči koje se dodiruju (Claude) · C1: 59, 80 i 70. Prva dva rešava proba, ne nova rasprava.

**Lista za izbor:**

- **A — „Pregled pre produkcije".** To je B1 i sve oko njega: N-Gemini-1, N-Gemini-3, treći čin N-Claude-1. Igrač jednim prstom pregleda izmene koje idu ka produkciji i zaustavlja pogrešnu. Zatim dobija više agenata uporedo (Air), pa inspekcije IDE-a koje same obeleže sumnjivo. B1 ima prosek 83,0 i prvo mesto kod sva tri modela.
- **B — „Bring Back the Bridge"** (N-GPT-1). Bez koda: kolona Kodee-ja, most, i vraćanje starije verzije jednog dela (Local History). Najlepše za gledanje na iPad-u. Rizik su crtanje nivoa i grafika; Air-a u igri nema. Autor 88, Claude 76.
- **C — „Patchfall" sa zajedničkim boss-om** (B3 i B4). Po DR-7 najsigurniji tip igre. Slabija veza sa alatom i slabiji povod za razgovor. Proseci 79,3 i 79,0.
- **D — Asinhrona arena** (N-Gemini-2, C1). Za tim koji hoće borbu: biraš tri agenta i boriš se protiv sačuvanog tima. Najveći rizik i najslabiji povod za razgovor. Autor 81, Claude 64; C1 ima prosek 69,7.

**Preporuka lead-a: A,** ovim redom izrade:

1. **Jezgro:** jedan potez, 60 s, isto seme, i kraj sa „evo šta te je prevarilo". To je najtanji put.
2. **Poruka:** više agenata uporedo (Air), pa inspekcije IDE-a.
3. **Otpornost:** server ponovo odigra rundu; tabela po satu; zajednički trenutak na iPad-u.
4. **Širina, tu ide „overkill":** još vrsta zadataka, „duh" rivala, botovi, pojačanje od čoveka sa štanda.

**Lice igre** ne treba birati sada. Prvi task grafa pravi tri gola prototipa prvih dvadeset sekundi, uporedo, u tri sesije agenata: sličice bez koda, kartice sa kodom, reči koje se dodiruju. Tim ih odigra na svojim telefonima i bira. Ostali taskovi (server, ekran za iPad, panel operatera) ne zavise od lica i kreću u isto vreme.

---

## Reč tima posle liste, pet Air sesija i DR-9 (chat bez kapije, 2026-12-05 21:13)

**Šta je tim rekao (H, Lukina reč iz chata, doslovno u `Relayed human input`):**

- Izbor još nije pao. Predlozi sa liste se timu ne sviđaju mnogo.
- Od dosad pomenutih najbolje deluje „Air Swarm" (N-Gemini-1). To je jedno od tri lica opcije A: kartice koje prevlačiš levo ili desno, moći IDE-a i Air-a, zajednički boss na iPad-u.
- Tim je smislio još dve svoje ideje. Upisaće ih kad ih razradi.
- Traži se deep research o igrama koje su osvojile nagradu za igru godine, a uklapaju se u naša ograničenja.

**Šta lead iz toga čita (zaključak lead-a, nije dokaz):** „Ne sviđaju nam se mnogo" je vrednosni sud tima i ima prednost nad bodovima modela. Tri glavna predloga su iz iste porodice: pregledaš i odlučuješ. Zato DR-9 polazi od mehanika koje su žiri i igrači već ocenili kao izuzetne, pa tek onda traži temu. Pitanja 20 do 22 ostaju otvorena dok ne stignu DR-9 i dve nove ideje.

**DR-9.** Nijedan od sedam dosadašnjih izveštaja ne pominje nagrade ni nagrađene igre (pretraga po „Game of the Year", „BAFTA", „Apple Design Award", „IGF", „Ludum Dare", „js13k": nula pogodaka). DR-7 je pokrio tipove igara, ne konkretne nagrađene igre. Zato je DR-9 nov, a ne ponavljanje. Pita i za pobednike game jam-ova, jer su te igre napravljene za 48 do 72 sata. Pita i gde je granica između pozajmljene mehanike i kopije igre: mi uzimamo mehaniku, a ime, likove i izgled ne.

**Novo od organizatora (A, prenosi Luka):** šalju se logovi Air sesija. Tim je slanje probao i radi. Šalje se samo pet logova, to jest pet sesija.

**Šta to menja u grafu:**

1. Merilo „Use of JetBrains Air" (15%) žiri ocenjuje na najviše pet sesija. Sve što hoćemo da vide mora da stane u tih pet: pregled i usmeravanje agenta, više agenata na istom zadatku i poređenje rezultata.
2. Graf dobija kolonu „sesija za slanje". Pet sesija se bira unapred, a ne na kraju.
3. Sesija za slanje je jedna duga sesija po toku posla, a ne mnogo kratkih. Počinje čitanjem kartice taska, ima bar jedan krug pregleda, i završava se proverom koja prolazi.
4. Sitne ispravke i sporedni poslovi idu u sesije koje se ne šalju.
5. Ne zna se: da li tim bira kojih pet ili se šalje poslednjih pet; da li je pet ukupno ili po računaru; da li su tri agenta na istom zadatku jedna sesija ili tri. To je pitanje 23. Do odgovora važi najstroža pretpostavka: pet ukupno, svaki agent je zasebna sesija.

**Radni predlog pet sesija** (menja se kad stignu izbor ideje i odgovor na 23):

| # | Sesija | Šta žiri u njoj vidi |
|---|---|---|
| 1 | Lead-ova sesija taska 00 (ova) | Tri modela nezavisno boduju iste ideje, lead spaja tabele, Luka usmerava kroz kapije |
| 2 | Poređenje: isti zadatak rade tri agenta, a jedna sesija čita sva tri rezultata i bira | Više agenata uporedo i poređenje rezultata |
| 3 | Jezgro igre | Pregled i ispravke po nalazima reviewer-a |
| 4 | Server: rezultati i restart bez gubitka stanja | Proba gašenja servera usred runde |
| 5 | Ekran za iPad i panel operatera | Start jednim dodirom i reset |

**Šta može da krene pre izbora ideje (predlog, pitanje 24):** sve ideje koje prolaze sito S1–S3 traže isto oko igre. Igrač uđe preko QR koda i upiše nadimak. Runda se šalje serveru kao seme i niz poteza. Server čuva stanje i preživljava restart. iPad prikazuje zajednički ekran, a operater ima start, reset, podešavanja i statistiku. Sve je na javnoj adresi pod HTTPS i isti kod radi lokalno. Ti taskovi ne zavise od toga koja igra se bira.

---

## Odgovori na 22–24 i Lukina ideja o Kotlinu (chat bez kapije, 2026-12-05 21:26)

**Odgovori (Lukina reč iz chata, doslovno u `Relayed human input`):**

- **Pitanje 23 (A, pravilo organizatora kako ga prenosi Luka):** tim sam bira kojih pet sesija šalje. Pet je ukupno za tim. Svaki rad agenta je posebna sesija, i kad agenti rade uporedo na istom tasku.
- **Pitanje 22 (H):** ideje tima boduje samo lead, istim merilima. Ocena nije slepa, i to će pisati uz nju.
- **Rok za izbor ideje (H):** 23:00.
- **Pitanje 24:** Luka pita koliko vremena to stvarno štedi. Odgovor je ispod. Pitanje ostaje otvoreno, u užem obliku.

**Šta odgovor na 23 menja:** radni predlog pet sesija ostaje. Kod poređenja se šalje sesija koja čita sva tri rezultata i bira, a ne tri sesije agenata koji su radili. U svakom tasku grafa pisaće da li je njegova sesija „za slanje".

**Pitanje 24: koliko se štedi (procena lead-a, nije mereno).**

- Bez ranog početka: izbor u 23:00, graf oko 30 minuta, pregled grafa oko 20, odobrenje oko 10. Izrada kreće oko ponoći.
- Rani početak ne skraćuje izradu same igre, jer igra čeka izbor. Skraćuje ono oko igre: javnu adresu pod HTTPS-om, ulaz preko QR koda, čuvanje rezultata i restart.
- Ušteda je oko 1,5 do 2 sata. Prva runda odigrana na telefonu preko javne adrese stiže oko 01:30 umesto oko 03:00.
- Cena: neko od vas pokrene jednu sesiju i pogleda je dva ili tri puta. Posle izbora moguća je prepravka od 20 do 30 minuta, ako igra traži drugačiji oblik rezultata.
- **Uži predlog:** umesto dela grafa, jedna proba javne adrese, kao `DIRECT`, u zasebnoj sesiji koja se ne šalje. Proba pravi najmanji server pod HTTPS-om. Telefon otvori stranicu preko QR koda i server upiše jedan broj. Proces se ugasi i podigne, a broj je i dalje tu. Izmeri se i kašnjenje sa Wi-Fi mreže u sali i sa mobilnih podataka. To je prvi dokaz nivoa 1 u ovom tasku, i odgovor na pitanje „gde je server", otvoreno od 17:40.

**Lukina ideja (H, iz chata): neprijatelji su greške koje Kotlin rešava, a oružja su funkcionalnosti koje ih rešavaju.** U katalogu dobija oznaku **X8**, jer je sloj sadržaja i može da uđe u više igara.

*Ocena lead-a (zaključak, nije dokaz):*

- **Jako:** znanje je u samom potezu. Ko zna šta rešava `?.`, brži je; ko ne zna, nauči iz promašaja. To je ono što DR-7 traži: tema je mehanika, a ne ukras. Svaki par neprijatelj–oružje je gotovo pitanje za čoveka sa štanda. Kodee je maskota Kotlina, pa je junak već tu.
- **Pretpostavka:** studenti znaju Javu sa fakulteta, pa neprijatelja prepoznaju. Nije provereno.
- **Slabo 1, Air:** u ideji ga nema. Mora da uđe kao moć, inače promovišemo Kotlin na hakatonu čija je svrha Air.
- **Slabo 2, čitanje:** igrač koji ne zna Kotlin ne zna koje oružje da izabere. Potrebna je pomoć koja ne kvari igru onome ko zna.
- **Slabo 3, tačnost:** žiri su ljudi iz JetBrains-a. Svaki par mora da bude tačan i proveren u IDE-u. Java danas ima `record`, `sealed` i pattern matching, pa na ekranu ne treba da piše „Java ovo ne ume". Neprijatelj je bug, a ne Java.

*Gde ulazi:*

| Domaćin | Kako | Ocena |
|---|---|---|
| Neprijatelji koji silaze niz ekran (B2, B3; opcija C) | Bug silazi ka produkciji; dodirneš čip oružja koje ga rešava | Najprirodnije. Po DR-7 to je najsigurniji tip igre |
| „Air Swarm" (opcija A) | Okvir ostaje: 60 s, moći, zajednički boss na iPad-u. Potez se menja: umesto levo ili desno biraš jedno od tri do četiri oružja | Dobro, ali to više nije prevlačenje kartice |
| Loptice sa moćima (C1), borac po izboru (C2) | Tri oružja biraš pre borbe, pa gledaš | Može; najteže za izradu i najmanje se igra |
| KodeeClicker (B6), „Dan u JetBrains-u" (D1) | — | Slabo se uklapa |

*Predlog prikaza na telefonu:*

- **Polje (gornje dve trećine):** bugovi silaze ka liniji „production". Bug je zaobljena značka: jedna sličica i najviše dve reči, na primer duh i `null`. Vrstu nose i boja i oblik, pa onaj ko igra drugi put čita oblik, a ne tekst.
- **Oružja (donja trećina, pod palcem):** tri do četiri velika čipa. Na čipu je sama Kotlin sintaksa u fontu JetBrains Mono: `?.`, `data`, `is`, `when`. Tipografija je grafika, pa crtanje nije potrebno.
- **Pogodak:** značka se na pola sekunde pretvori u ispravljen kod (`user?.name`), pa pukne u bodove. To je cela lekcija.
- **Pomoć bez tutorijala:** kad se vrsta buga pojavi prvi put, iznad nje je sijalica koja pokazuje pravo oružje. Posle toga sijalice nema.
- **IDE kao moć:** sijalica se vraća na deset sekundi. To je inspekcija sa brzom ispravkom, onako kako je IDE stvarno nudi.
- **Air kao moć:** tri agenta preuzmu tri trake i pucaju uporedo. Ponekad izaberu pogrešno oružje, a ti ih dodirom ispraviš. To je „review and steer" u tri sekunde.
- **Kraj runde:** „Ručno 6 · sa IDE-om 11 · sa Air-om 19", pa „Najviše te je mučila zaboravljena grana → `sealed` i `when`", i jedno pitanje za čoveka sa štanda.
- **iPad:** zajednički boss kome svi skidaju snagu, i red „štand najviše gubi od: …".

*Nacrt parova (iz znanja lead-a; nijedan još nije proveren u IDE-u):*

| Neprijatelj | Sličica i reč | Oružje | Čip |
|---|---|---|---|
| NullPointerException | duh, `null` | nullable tipovi i safe call | `?.` |
| Šablonski kod: get/set, `equals`, `hashCode`, `toString` | naduvena gomila linija | data klasa | `data` |
| ClassCastException i ručni cast | maska | smart cast | `is` |
| Zaboravljena grana | otvorena vrata | `sealed` i iscrpan `when` | `when` |
| Ugnežđeni callback-ovi, blokirana nit | čvor | korutine | `suspend` |
| Slučajno izmenjena promenljiva | želatin koji menja boju | referenca koja se ne menja | `val` |
| Nezatvoren fajl ili konekcija | slavina koja kaplje | `use { }` | `.use` |
| Pomoćne klase tipa `StringUtils` | kutija sa alatom | extension funkcije | `fun T.f()` |
| Konstruktor u deset verzija | lestvice | podrazumevani i imenovani argumenti | `x = 1` |
| `==` koji poredi reference | blizanci | strukturna jednakost | `==` |

Jedna runda koristi tri do četiri para. Skup parova se menja po satu, pa ima razloga da se igra ponovo.

**Šta još nije poznato:** da li igrač koji ne zna Kotlin pogodi prvog buga u prvih pet sekundi. To rešava proba na telefonu, ne rasprava.

---

## DR-9, tri Lukina pravca i izbor mehanike (chat bez kapije, 2026-12-05 21:47)

**DR-9 (nivo 3, `research/dr-9-izvestaj.md`).** Pročitao sam odeljke 1 do 6 i početak sedmog. Listu proba na kraju i spisak izvora nisam. Nagrade dodeljene posle juna 2026. ne mogu sam da proverim; izbor ne zavisi od njih, nego od toga koja mehanika staje u naša ograničenja.

- **Tri najjače mehanike:** (1) razbijanje blokova lopticama koje se odbijaju, uz brzo biranje moći; (2) vizuelni pregled po pravilima koja se pooštravaju; (3) usmeravanje redova na mapi. Slede: (4) roj neprijatelja i automatsko pucanje, (5) raspoređivanje sa ograničenjima, (6) borba u tri trake protiv sačuvanog protivnika, (7) izmicanje u krug, (8) igra u tri faze.
- **Naše porodice:** kartice levo ili desno — promeniti: bez rečenica, vizuelni pregled sa novim pravilom na 15 s. · Padanje i hvatanje — promeniti: samo padanje liči na reklamnu igricu. · Loptice koje se same bore — promeniti: palac mora stalno da radi, inače je to čuvar ekrana. · Clicker i priča sa grananjem — izbaciti. · Reč — promeniti. · Borba u trakama — zadržati, strogo uprošćeno.
- **iPad:** vuče jače kad svaka runda vidljivo menja zajedničku stvar (monolit koji puca) nego kad je samo tabela.
- **Osećaj:** kopije bez osećaja propadaju. Oko 20 do 25% vremena izrade treba da ode na odziv na dodir, usporenja i povratnu sliku.
- **Kopiranje:** mehanika je slobodna; ime, izgled, likovi i kod nisu.

**Šta DR-9 menja:**

- „Air Swarm" kao kartice sa tekstom je najslabiji deo sopstvenog predloga. Njegov okvir (60 s, moći, zajednički boss) ostaje dobar.
- Predlog lead-a od 21:26 (bug silazi, dodirneš čip) spada u porodicu „padanje" i nosi isti rizik. Povlačim ga kao prvu preporuku.
- Ideja tima C1 (loptice sa moćima) je, kad joj se doda nišanjenje, prva na listi DR-9. Tu se slažu ukus tima (H) i istraživanje (3).
- Pitanje 21 je povučeno: ako se gradi A, lice je vizuelni pregled bez rečenica.

### 1. Isti princip za druge proizvode: paketi sadržaja

Jedna igra, više paketa. Paket je tabela: neprijatelj, sličica, oružje, čip, ispravljen primer, pitanje za čoveka sa štanda. Operater bira paket u podešavanjima.

| Paket | Neprijatelji | Oružja |
|---|---|---|
| Kotlin | bugovi i muke iz koda | funkcionalnosti jezika (nacrt deset parova je u prethodnom odeljku) |
| IDE | dupliran kod, dugačka metoda, „radilo je juče" | refaktorisanje, inspekcije sa brzom ispravkom, Local History, debugger |
| Agenti i Air | greške agenata (tabela ispod) | ono što Air daje da ih pregledaš i usmeriš |

*Koje probleme Air rešava (nivo 2: zvanična dokumentacija, provera lead-a od danas; i postavka):*

| Problem | Šta Air daje |
|---|---|
| Jedan agent radi, a ti čekaš | Više sesija agenata uporedo |
| Agent tvrdi da je gotovo, a nije | Pregled izmena: diff, beleške uz linije, agent ispravlja |
| Ne znaš šta koji agent radi i koliko košta | Lista sesija sa stanjem, statistikom izmena i cenom |
| Agenti menjaju iste fajlove | Sesije po projektu i worktree-u |
| Jedan model, jedna slepa tačka | Više različitih agenata; po postavci Codex, Gemini, GitHub Copilot, Claude i Junie |

Nije potvrđeno iz dokumentacije: spisak agenata, i da li Air sam poredi rezultate dva agenta (ugrađenog poređenja nema; poredi se ručno).

„Igra je teška, a Air pomaže" je luk od tri čina: ručno, sa IDE-om, sa Air-om. Kraj runde pokazuje brojeve za svaki čin.

### 2. Air kao osnova, a sadržaj iz workflow-a v0.4

*Ocena lead-a (zaključak, nije dokaz):*

- **Jako:** greške agenata su neprijatelj koji ova publika najlakše prepoznaje, i najbliži su svrsi hakatona. Pretpostavka: studenti koriste agente za kod. U demou ista priča ide dvaput: neprijatelji u igri su greške koje smo večeras sami imali, a oružja su ono čime smo ih rešili. To vezuje igru i Air walkthrough.
- **Granica:** štand je JetBrains-ov. Oružje nosi ime prakse ili funkcije Air-a, a ne naš žargon. „Sealed pass" i „kapija" ostaju za demo.
- **Ton:** agenti greše, a Air ti daje da ih pregledaš i usmeriš. Ne smejemo se Air-u.

| Greška agenta | Oružje (praksa) | U Air-u |
|---|---|---|
| Kaže „gotovo" i „testovi prolaze", a ništa nije pokrenuo | Provera koja se stvarno pokrene | Pregled izmena |
| Dva modela se slože, a oba greše | Nezavisno drugo mišljenje | Isti zadatak dva agenta |
| Radi više nego što je traženo, ili krene bez pitanja | Čeka odobrenje pre sledećeg koraka | Usmeravanje u sesiji |
| Zaboravi šta je dogovoreno | Zapisan zadatak i plan | Plan u pregledu sesije |
| Dva agenta menjaju isti fajl | Podela po fajlovima | Worktree po sesiji |

### 3. Potpuno drugačiji smer: pretpostavke koje smo podrazumevali

| Pretpostavka | Obrt | Ocena |
|---|---|---|
| Igra počinje na štandu, preko QR koda | Igra se svuda u sali, a rezultat se upisuje samo na štandu. Na iPad-u je kod od tri sličice koji se menja svakog minuta | Uzeti. Jeftino. Po DR-6 QR skenira oko 0,30% ljudi; ovo dovodi ljude sa razlogom i pravi trenutak sa čovekom sa štanda |
| Svako igra za sebe | Biraš stranu jednim dodirom (tabovi ili razmaci, svetla ili tamna tema), a iPad pokazuje nadvlačenje | Uzeti. Jeftino. Strana je povod za razgovor |
| Igra se tiho, palcem | Najjača moć se puni tresenjem telefona | Probati. Po DR-6 privlači ponašanje koje se vidi. Rizik: iOS traži dozvolu za senzor |
| iPad je tabla | iPad gleda prolaznike: Kodee ih prati očima (kamera, obrada na uređaju, ništa se ne snima) | Ako ostane vremena. Radi i kad niko ne igra |
| iPad niko ne dira | Jedan igra na iPad-u pred svima, a ostali mu sa telefona pomažu ili smetaju | Ne sada. Dva interfejsa, protivno uputstvu organizatora, slabo kad je igrač sam |
| Igra čovek | Igra tvoj agent: zadaš mu jedno pravilo i on se bori ceo dan | Ne. Prvih pet sekundi je čitanje; najveći rizik izrade |

Nijedan obrt nije druga igra. Svi pogađaju prva tri metra pred štandom, a tu je naš plan najslabiji: ko igra na telefonu, izgleda kao svi ostali u sali.

### Mehanika za princip „neprijatelj i oružje"

Dva domaćina, bodovana merilima drugog kruga. Boduje samo lead, po Lukinoj odluci. Ocene nisu slepe, a lead je oba oblikovao.

| | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | Zbir |
|---|---|---|---|---|---|---|---|---|---|
| **H1** bug silazi, dodirneš čip oružja | 3 | 5 | 3 | 5 | 5 | 3 | 4 | 4 | 79 |
| **H2** loptice koje se odbijaju, i izbor jednog od tri oružja | 4 | 5 | 4 | 3 | 4 | 4 | 3 | 4 | 78 |

Zbirovi su isti; razlika je u tome gde je koja jaka. H1 je jača kao povod za razgovor i u temi. H2 je jača u „još jednu" i u utisku. **Preporuka lead-a: H2,** jer je Luka rekao da je prvo zarazna igra, a zatim JetBrains elementi, i jer „Gameplay & Replayability" nosi 25%.

*H2 u jednoj rundi od 60 do 90 s:*

- Blokovi-bugovi silaze niz „editor". Palcem nišaniš mlaz loptica, koje se odbijaju.
- Na oko 15 s biraš jedno od tri oružja, jednim dodirom. Igra tada stoji najviše tri sekunde. Iznad izbora se vidi koja vrsta bugova stiže. Pravo oružje protiv prave vrste pravi trostruku štetu.
- IDE kao moć: sijalica označi najbolji izbor. Prvi put je besplatna.
- Air kao moć: mlaz se deli na tri agenta koji gađaju uporedo. Ponekad ostave žuti blok, „izmišljeno", i njega čistiš ti.
- Kraj: brojevi po činovima, bug koji te je najviše mučio, i pitanje za čoveka sa štanda.
- iPad: zajednički monolit koji puca kad u njega stigne šteta iz svake runde.
- Znanje ne zaključava igru: ko izabere pogrešno oružje, slabiji je, ali igra dalje.
- Granica: uzimamo mehaniku žanra. Ime, likovi, izgled i kombinacije moći su naši (DR-9, odeljak 6).

**Šta nije poznato:** da li runda od 60 do 90 s stigne da pokaže rast moći, i da li se nišani lako palcem na malom ekranu. Oba rešava proba prvog prototipa na telefonu.

---

## Skakač sa kapijama i sloj „igra se u sali" (chat bez kapije, 2026-12-05 22:33)

**Šta je Luka rekao (H, doslovno u `Relayed human input`):** ideja mu se sviđa. Igra u kojoj skačeš naviše, sa istim slojem preko, čini mu se boljom od loptica, jer traži i veštinu: brzina raste, pa znanje nije dovoljno. Predlaže posebne blokove sa pitanjem, ili protivnika koji te juri. Ključno pitanje: kako prikazati probleme i rešenja kad je sve u brzini. Traži razradu sloja za igru u sali, na primer: za dodatni život nađeš nekoga da skenira QR kod sa tvog ekrana i sam krene da igra.

**Ocena lead-a (zaključak, nije dokaz):** slažem se. Skakač ima viši plafon veštine, prostiju fiziku od loptica i najjači razlog za „još jednu": padneš, i odmah kreneš ponovo. DR-9 istu porodicu (beskrajna arkada u kojoj brzina raste) ocenjuje kao jasnu za pet sekundi i bez čitanja. Uzimamo mehaniku žanra; ime, lik, izgled i nivoi su naši.

**H3, skakač sa kapijama, istim merilima** (boduje samo lead; nije slepo; lead ga je oblikovao):

| | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | Zbir |
|---|---|---|---|---|---|---|---|---|---|
| **H3** skakač naviše sa kapijama | 4 | 5 | 5 | 3 | 4 | 4 | 4 | 4 | 83 |

M3 je najoptimističnija ocena: oslanja se na DR-7 i DR-9, a ne na probu. Sloj za salu nije uračunat; on diže M1 i M4.

### Kako se problem i rešenje vide u brzini

**Odgovor je mesto na koje skočiš, a ne dugme i ne pitanje.** Pitanje koje iskoči zaustavlja igru i traži čitanje. Kapija ne traži ni jedno ni drugo: igrač radi isto što i inače, pomera palac levo ili desno.

1. **Jedan problem odjednom, najavljen unapred.** Dve do tri sekunde pre kapija, pri vrhu ekrana stoji neprijatelj: sličica i najviše dve reči, na primer duh i `null`.
2. **Rešenja su kapije:** dve široke platforme jedna pored druge, kasnije tri. Na svakoj je jedan čip, krupno, u fontu JetBrains Mono: `?.` ili `!!`.
3. **Prava kapija** te izbaci visoko, kroz neprijatelja. On se na pola sekunde pretvori u ispravljen kod (`user?.name`).
4. **Pogrešna kapija** nije kraj: nema skoka uvis, a roj bugova koji se penje odozdo priđe bliže. Na neprijatelju na pola sekunde zasvetli pravo rešenje.
5. **Isti parovi se ponavljaju.** Jedna runda koristi tri do četiri para. Prvi put je iznad prave kapije sijalica; posle je nema. Kako brzina raste, vreme za čitanje pada sa oko 3 s na oko 1 s, pa pobeđuje onaj ko par prepozna, a ne onaj ko ga čita.
6. **Zamke su prava šala.** Protiv `null` stoje `?.` i `!!`. Ko izabere `!!`, dobije NullPointerException. To je tačno, i dobar je povod za razgovor.

Lukina dva predloga ulaze ovako: „poseban blok sa pitanjem" postaje kapija, a „neko te juri" postaje roj koji se penje i prilazi posle svake greške. Rezultat je visina, pa traži i veštinu i znanje. Ko samo dobro skače, ide sporije; ko samo zna, pada između kapija.

*Moći:* IDE — sijalica se vraća za sledeće tri kapije. Air — tri agenta uporedo zidaju stepenice iznad tebe pet sekundi; jedna stepenica je žuta, „izmišljena", i propada.

*iPad:* jedna visoka kula. Na njoj je mali Kodee za svakog ko trenutno igra, na njegovoj visini, i linija rekorda sata. Čita se sa tri metra.

*Rizik prikaza:* čipovi Kotlina su kratki simboli i čitaju se brzo. Paket „agenti i Air" traži sličice, jer su mu pojmovi reči. Koji paket se brže čita pokazuje proba na telefonu.

### Sloj „igra se u sali"

**1. Oživljavanje regrutom.**

- Padneš. Ekran: „Pao si na liniji 842. Nastavljaš odavde ako neko skenira ovaj kod i odigra svoju prvu rundu." Ispod je veliki QR.
- Runda je zamrznuta, ne izgubljena. Kod važi deset minuta, pa imaš vremena da nekoga nađeš.
- Novi igrač skenira kod, i igra mu se otvara odmah, bez forme. Nadimak dobija sam (na primer „Kodee-4821") i menja ga kasnije.
- Kad novi igrač odigra bar 15 sekundi, na tvom ekranu piše „Kodee-4821 te je oživeo", ide odbrojavanje 3-2-1, i nastavljaš sa iste visine.
- Ograničenja: jedno oživljavanje po rundi. Svaki novi uređaj može da oživi samo jednog igrača, jednom.
- Regrut na kraju svoje runde dobija isti ekran, pa i on traži nekoga. Tako se igra širi po sali.
- Na iPad-u je i druga tabela: ko je doveo najviše novih igrača.

**2. Upis rezultata na štandu.**

- Rezultat je „neupisan" dok igrač ne unese kod sa iPad-a: tri sličice koje se menjaju svakog minuta. Unosi ih dodirom, na svom telefonu. Skeniranje nije potrebno, pa radi u svakom browseru.
- Kad upiše, rezultat doleti na tabelu na iPad-u, sa nadimkom. Čovek sa štanda tada vidi ko je došao i šta ga je mučilo. To je trenutak za razgovor.
- Upis donosi još jedan život za sledeću rundu. To je razlog da se dođe ponovo.
- Tabela se zatvara na pun sat, pa neupisan rezultat propada.

**3. Izazov.** Posle runde: „Izazovi nekoga". Drugi igrač skenira kod i igra isto seme protiv tvog „duha".

**Kako radi, tehnički.** Sve ide običnim HTTP zahtevima. Ekran za oživljavanje pita server na dve sekunde, i to samo dok je otvoren. Zamrznuta runda se čuva i na telefonu i na serveru, pa preživljava restart. Bez mreže osnovna igra radi; oživljavanje i upis čekaju mrežu.

**Zloupotreba.** Igrač može sam sebe da oživi iz drugog browsera. Ublažava se ovako: regrut mora stvarno da igra 15 sekundi, uređaj se broji jednom, a ime regruta se vidi javno. Ostatak se prihvata; to je igra za štand.

**Operater:** uključuje i isključuje oživljavanje i obavezan upis. Vidi koliko je igrača, koliko je regruta i koliko je upisa po satu.

**Zašto to služi cilju.** Po DR-6 ljudi prilaze ljudima, a QR na plakatu skenira oko 0,30% prolaznika. Ovde ti kod pokazuje čovek koji sedi pored tebe. Upis vodi igrača do štanda sa razlogom. U demou se sve vidi za trideset sekundi: jedan član žirija padne, drugi skenira, prvi nastavi.

**Cena (procena, nije mereno):** oživljavanje oko dva sata rada agenta, upis oko jedan sat. Oba idu posle jezgra igre, kao zasebni taskovi.

**Šta nije poznato:** da li će ljudi stvarno tražiti nekoga da ih oživi, i koliko prosečno traje runda. Prvo rešava proba u sali čim sloj proradi, a drugo prvi prototip.

---

## Odluka i graf (`continue 00`, 2026-12-05 22:57; graf verzija 2, 23:38)

*Lukin odgovor uz kapiju (doslovno u `Relayed human input`): 20 — da · 26 — po preporuci · 27 — da · 24 i 25 — kaludev ima server sa javnom adresom, pristup preko ssh; proba nije neophodna odmah. Verzija zahteva: `d6933ab`.*

*Verzija 2 grafa, po Lukinoj reči iz chata oko 23:05 (doslovno u `Relayed human input`): taskovi iz verzije 1 mu se ne sviđaju; vremena ima i kvalitet se ne žrtvuje, jer „Technical Execution" nosi 25%; koristi se sealed pass, može i Deep; tempo se proverava u 02:00. Prvi task bira arhitekturu i tehničke odluke, drugi je dizajn, treći podešavanje servera. Verzija 1 je u istoriji repoa stanja, commit `cf8ab6f`; njenih šest foldera je zamenjeno.*

### Šta gradimo

- **Igra:** skakač naviše. Kodee skače sa platforme na platformu, igrač ga palcem vodi levo i desno, brzina raste, pad je kraj runde. Rezultat je visina.
- **Sadržaj:** princip „neprijatelj i oružje". Problem je najavljen pri vrhu ekrana, a rešenja su kapije: platforme sa čipom. Prava kapija izbaci uvis, pogrešna približi roj bugova koji se penje odozdo.
- **Paketi:** Kotlin ide prvi. Air je moć u igri od prvog dana. Paket „agenti i Air" je drugi.
- **Sloj za salu:** oživljavanje regrutom, pa upis rezultata na štandu kodom od tri sličice.
- **iPad:** kula sa Kodee-jem za svakog ko igra, tabela sata, tabela regruta, kod za upis, QR za ulaz.
- **Server:** kaludev-ov server sa javnom adresom. Isti kod se pokreće i lokalno.
- **Granica:** uzimamo mehaniku žanra. Ime, lik, izgled i nivoi su naši.

Razrada je u odeljcima „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike". Zapis odluke je u `decisions.md`.

### Graf, verzija 2

**Prvi talas: odluke.** Tri taska uporedo, svaki član vodi jedan.

| # | Task | Tip | Vodi | Radi | Dira | Najkasnije do |
|---|---|---|---|---|---|---|
| 01 | `01-arhitektura`: stack, arhitektura, ugovor, i čime dokazujemo „Technical Execution" | research/decision | Luka | svi | `docs/arhitektura.md`, `docs/ugovor.md`, `decisions.md` | 02:00 |
| 02 | `02-dizajn`: pravila igre sa brojevima, prikaz problema i rešenja, izgled, ekrani, ime | research/decision | Jana | svi | `docs/dizajn.md`, `design/` | 02:00 |
| 03 | `03-server`: HTTPS, pokretanje procesa, slanje verzije jednom komandom, na kaludev-ovom serveru | software | kaludev | sam | `deploy/`, sam server | 02:00 |

**Drugi talas: izrada.**

| # | Task | Tip | Vodi | Radi | Dira | Zavisi od | Najkasnije do |
|---|---|---|---|---|---|---|---|
| 04 | `04-najtanji-put`: goli skakač od telefona do iPad-a, na javnoj adresi | software | Luka | svi | kostur repoa: `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `nalozi/` | 01, 03 | 04:00 |
| 05 | `05-igra`: kapije, roj, brzina, moći, kraj runde, osećaj | software | Luka | svi | `sim/`, `client/src/game/`, `client/src/ui/` | 04, 02 | 08:30 |
| 06 | `06-server-i-sala`: tabela sata, restart, loša mreža; oživljavanje i upis | software | kaludev | sam | `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js` | 04 | 08:30 |
| 07 | `07-ipad-i-operater`: ekran za iPad i panel operatera | software | Jana | sam | `tablet/`, `operator/` | 04, 02 | 08:00 |
| 08 | `08-sadrzaj`: paket Kotlin, proveren prevođenjem; paket „agenti i Air" | other | Jana | sam | `content/` | 01 (format), 02 (ograničenja prikaza) | 05:30 (Kotlin) |
| 09 | `09-demo`: tok demoa, pet sesija za slanje, rezerva, predaja | other | Luka | svi | `<state>/prezentacija/` | — (skuplja od početka) | 11:00 |

- **Sealed pass:** svaki task ga ima. To je Lukina odluka, i pokriva i Deep kad okidač okine.
- **Zašto ovako:** odluke koje se skupo vraćaju donose se jednom, uz dva nezavisna pogleda, pre ijedne linije koda. Posle toga taskovi izrade rade uporedo po ugovoru, bez dogovaranja.
- **Najtanji put ostaje prvi task izrade** (pravilo 2 i intake): 04 spaja arhitekturu i server u jedan put koji radi, pre dubine.
- **Bez praznog hoda:** sealed pass i `reveal` taskova 05, 06 i 07 rade se dok traje izrada u tasku 04, čim su 01 i 02 zatvoreni. Izrada im kreće kad se 04 zatvori. Task 08 ne čeka task 04.
- **Ko vodi:** po podešavanju projekta zajedničke taskove vodi Luka. Predlog je da dizajn (02) vodi Jana, da Luka ne vodi dva taska uporedo. To je pitanje 30 na kartici.
- **Cena, pošteno:** sealed pass i `reveal` uzimaju oko 30 do 45 minuta po tasku (procena, nije mereno). Izrada dubine tada ima oko četiri i po sata, od 04:00 do 08:30. Zato je red sečenja važan, i zato postoji provera tempa u 02:00.
- Vremena „najkasnije do" važe ako je graf odobren do 00:30. Nisu raspored po satima, nego granice posle kojih se seče.

### Dopune posle pregleda (review krug 1, 23:55)

- **Stack ide prvi (R1):** task 01 prvo odlučuje stack i odmah ga javlja tasku 03. Druga faza taska 03 kreće tada; ne čeka kraj taska 01.
- **Pravi server za task 07 (R1):** kriterijumi taska 07 koji traže pravi server proveravaju se kad task 06 isporuči putanje. Do tada važe nad primerima iz ugovora.
- **`content/` (R2):** pripada samo tasku 08. Task 08 ne čeka task 04.
- **Probe sa ljudima (R3):** probe sa ljudima van tima su poželjne, a ne uslov; to je Lukina odluka od 14:10. Kad stranaca nema, radi se proba tima, uz zapis ko je igrao, šta se videlo i šta još treba potvrditi sa novim igračem. Broj dostupnih ljudi ne zadržava zatvaranje taska.
- **Sečenje (R5):** kad se nešto iseče po redu sečenja, kriterijumi koji to traže otpadaju Lukinom odlukom, koju lead tog taska upiše na karticu. Demo tada pokazuje ono što je ostalo.
- **Objava (R7):** kaludev objavljuje `main` na javnu adresu posle svakog spajanja, komandom iz taska 03. Task 09 pre generalne probe proveri da QR u sali otvara commit koji se pokazuje.

### Polazna tačka za task 01 (nije odluka)

Ovo je predlog lead-a taska 00. Odluku donosi task 01, posle sealed pass-ova.

- **Stack:** TypeScript svuda. `sim/` je čist TypeScript koji dele telefon i server, pa server može sam da ponovi rundu. Telefon: Canvas 2D, bez okvira. Server: Node.js, HTTP i JSON, bez WebSocket-a. Luka je rekao da stack nije ograničenje.
- **Determinizam:** korak od 1/60 s, celi brojevi, generator slučajnih brojeva sa semenom.
- **Zapis runde:** seme, paket, sat, igrač, zapis poteza po koraku, i visina koju tvrdi telefon. Server ponovi rundu i čuva svoju visinu.
- **API:** `POST /api/player` · `GET /api/round` · `POST /api/run` · `POST /api/pos` · `POST /api/revive`, `GET /api/revive/:token`, `POST /api/revive/:token/redeem` · `POST /api/bank` · `GET /api/tablet` · `/api/op/*` uz ključ operatera.
- **Paket:** JSON sa parovima. Par: neprijatelj (sličica, najviše dve reči), pravi čip, zamke sa razlogom, ispravljen primer, pitanje za čoveka sa štanda.
- **Vlasništvo foldera:** kao u koloni „Dira". Ko mora da menja tuđi folder ili ugovor, prvo pita Luku.

### Pet sesija za slanje

Svaki rad agenta je zasebna sesija, a šalje se pet ukupno. Kandidati su sesije lead-a: 00 (tri modela boduju iste ideje, lead spaja) · 01 (dva nezavisna pogleda na arhitekturu, pa poređenje) · 02 (varijante prikaza, izbor) · 05 (pregled i usmeravanje na osećaju igre) · 06 (gašenje servera usred slanja) · 08 (agent proverava Kotlin u IDE-u). Konačnih pet bira task 09.

Sesija taska 03 se ne šalje, jer radi sa pristupom serveru. Sesije po nalozima u tasku 04 se ne šalju. Sesija-kandidat počinje čitanjem kartice, ima bar jedan krug pregleda i završava se proverom koja prolazi.

### Šta se seče, ovim redom

Kodee koji gleda prolaznike · tresenje telefona · izazov i „duh" · paket „agenti i Air" · tabela regruta · upis na štandu · oživljavanje. **Ne seče se:** jasan prvi potez, kapije sa Kotlin parovima, Air kao moć, restart bez gubitka, start jednim dodirom.

### Provera da član može doslovno da izvrši svoj deo (prolaz lead-a)

| Član | Redom | Šta mu treba, i gde to piše |
|---|---|---|
| Luka | `sealed 01`; zatim `sealed 04`, pa `sealed 05`; `sealed 09` od početka | Kartice 01, 04, 05 i 09. Naloge u tasku 04 piše lead tog taska, u `nalozi/` u repou |
| Jana | `sealed 02`; zatim `sealed 07` i `sealed 08`; u tasku 04 nalog za `tablet/` i `operator/` | Kartice 02, 07 i 08. Za 08 treba IntelliJ IDEA sa Kotlinom |
| kaludev | `sealed 03`; zatim `sealed 06`; u tasku 04 nalog za `server/` | Kartice 03 i 06. Domen i sertifikat za HTTPS su `unknown`; to je prvi korak taska 03 |

Svaki task ima: ko vodi, kome ide prva kapija, od čega zavisi, kriterijume sa proverom koja se može izvesti, i pravila dana. Kapija `sealed` ide na oba modela; svaki piše u svoj pass fajl i ne otvara tuđi. Ne mogu da proverim: da li Jana i kaludev imaju kloniran repo stanja i oba modela u Air-u. Ovaj prolaz je lead-ov; nezavisno ga proverava `review 00`, a potvrđuju članovi.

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

## Deep research — pripremljeni promptovi

*(Po Lukinoj reči od 2026-12-05 oko 12:43, deep research ide paralelno sa `recommend 00`. Promptovi su pisani po meta-promptu v2.1. Svaki fajl se kopira ceo. Izveštaj se čuva u `<state>/research/` pod imenom iz poslednje kolone; lead ih čita na `continue 00`.)*

| # | Tema | Mod | Kome | Prompt | Izveštaj |
|---|---|---|---|---|---|
| DR-1 | Mehanike grupnih igara sa telefonima kao kontrolerima: šta radi kod publike koja prilazi, a šta propada | SYNTHESIS | GPT | `research/dr-1-prompt.md` | `research/dr-1-izvestaj.md` |
| DR-2 | Telefoni na serveru sa laptopa: loša mreža, rad bez interneta, restart | SYNTHESIS | GPT | `research/dr-2-prompt.md` | `research/dr-2-izvestaj.md` |
| DR-3 | Banka JetBrains sadržaja „čekaj, to ume?" za IntelliJ IDEA i WebStorm | SYNTHESIS | GPT ili Gemini | `research/dr-3-prompt.md` | `research/dr-3-izvestaj.md` |
| DR-4 | Obaranje favorita iz kaludev-ovog fajla („Shortcut Hero: Kodee's Throne") | DISCONFIRM | Gemini | `research/dr-4-prompt.md` | `research/dr-4-izvestaj.md` |
| DR-5 | Čemu služi štand na studentskom događaju, šta se meri, i koji „korak dalje" radi | SYNTHESIS | — | `research/dr-5-prompt.md` | povučen 2026-12-05: organizatori su odgovorili sami |
| DR-6 | Šta zaustavlja prolaznika kod štanda sa jednim tabletom, i šta igru čini povodom za razgovor | SYNTHESIS | GPT | `research/dr-6-prompt.md` | `research/dr-6-izvestaj.md` |
| DR-7 | Tipovi kratkih igara na telefonu za mnogo igrača odjednom, i šta tera na „još jednu" | SYNTHESIS | Gemini | `research/dr-7-prompt.md` | `research/dr-7-izvestaj.md` |
| DR-8 | iPad kao jedini uređaj štanda: server, mreža, restart i rad bez interneta | SYNTHESIS | GPT | `research/dr-8-prompt.md` | `research/dr-8-izvestaj.md` |
| DR-9 | Nagrađene igre čija mehanika staje u 60 s, jedan prst i browser telefona; šta je u njima nagrađeno i šta se od toga može pozajmiti | SYNTHESIS | Gemini (može uporedo i GPT) | `research/dr-9-prompt.md` | `research/dr-9-izvestaj.md` |

- DR-9 je dodat 2026-12-05 oko 21:15, po Lukinoj reči iz chata. Ne ponavlja DR-7: DR-7 je pitao o tipovima igara, a DR-9 pita o konkretnim nagrađenim igrama i o pobednicima game jam-ova. Hrani izbor ideje.
- DR-6, DR-7 i DR-8 su dodati 2026-12-05 posle novih odgovora organizatora. DR-6 i DR-7 hrane drugi krug preporuka; DR-8 hrani ocenu rizika i izradu. Ne ponavljaju DR-1 i DR-2: DR-1 je pitao o grupnim igrama sa velikim zajedničkim ekranom, a DR-2 o serveru na laptopu, i obe pretpostavke su pale.
- DR-1 i DR-4 hrane izbor ideje i treba da stignu pre 15:00. DR-2 i DR-3 hrane izradu i ne blokiraju izbor.
- Nijedna tema nema dva prompta u istom modu. Kaludev-ov fajl je raniji SYNTHESIS o izboru koncepta, pa njegov favorit dobija DISCONFIRM. DR-1 pita uže: obrasce unutar jednog formata.
- Air ostaje ciljana provera zvanične dokumentacije (aktiviran element); radi je lead na `continue 00`.
- Odnos prema temama R1–R6 iznad: R1 → DR-1 i DR-4 · R2 → DR-3 · R3 → DR-2 · R4 → provera dokumentacije · R5 nije poslat · R6 ostaje za izabranu ideju, ako se razlikuje od favorita.

---

## Plan

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

*Faze: posle svake faze checkpoint. Ako reviewer ne može da pregleda celinu u jednom pozivu, review ide po fazi (`Opseg: faza N`) — ta faza i njeni ugovori sa već prihvaćenim fazama. Završni review (`Opseg: završni`) pokriva ugovore između svih faza i završni acceptance, i samo on zatvara task.*

---

## Checkpoints

*Aktivirano: slab oracle, kasni signal, zavisnost od korisnika. Četiri checkpoint-a: C0 je Lukina provera tempa, C1 je rani prototip, C3 je „prva stvarna upotreba". Ishod upisuje lead taska u kom checkpoint pada, i prenosi ga ovde.*

```
C0 — provera tempa (02:00; Lukina reč iz chata oko 23:05)
Granica rizika: sealed pass na svakom tasku pojede vreme za izradu.
Šta mora da važi: taskovi 01, 02 i 03 su zatvoreni ili su u završnom review-u.
Oracle / provera: kartice taskova 01, 02 i 03 u 02:00 (kartice, a ne indeks, jer indeks može da kasni).
Uslov za stop ili rollback: ako nisu, Luka odlučuje da li taskovi izrade prelaze na brži pristup (`Sealed: ne`). Odluku upisuje lead u `decisions.md`.
Ishod:
```

```
C1 — rani prototip (kraj taska 04, najkasnije 04:00)
Granica rizika: gradimo dubinu na igri koja se ne razume ili se loše vodi palcem.
Šta mora da važi: troje nas je odigralo golog skakača, svako na svom telefonu, preko javne adrese. Poželjno, a ne uslov: dvoje ljudi iz drugih timova, bez ijedne naše reči, krene da igra za manje od 5 s. Ako stranaca nema, važi proba tima, uz zapis ko je igrao, šta se videlo i šta još treba potvrditi sa novim igračem.
Oracle / provera: štoperica od otvaranja stranice do prvog namernog poteza; pitanje posle runde: „Šta se ovde radi?"
Uslov za stop ili rollback: ako se igra ne razume za 5 s, ili se vođenje palcem pokaže loše: prvo se popravlja vođenje, pa tek onda task 05. Ako se ne popravi za sat vremena, tim bira između ovoga i loptica (opcija 2 iz pitanja 20).
Ishod:
```

```
C2 — kapije u brzini (task 05, najkasnije 06:30)
Granica rizika: igrač ne stiže da pročita problem i čipove, pa bira nasumično.
Šta mora da važi: na susretima bez pomoći (drugi i treći susret sa istim parom) igrači biraju pravu kapiju bar u polovini slučajeva. Srednja runda traje 40 do 90 s. Poželjno je da igraju ljudi van tima; ako ih nema, igra tim, i to se zapiše.
Oracle / provera: igra beleži izbor na svakoj kapiji; prvi susret, koji ima pomoć, prikazuje se odvojeno. Prva, jeftina provera je u tasku 02: slika kapije prikazana jednu sekundu.
Uslov za stop ili rollback: ako je udeo pravih bez pomoći ispod polovine: veći čipovi, samo dve kapije, sporiji rast brzine, i to tim redom. Ako ni tada ne raste: kapije ostaju, ali pogrešna ne kažnjava.
Ishod:
```

```
C3 — prva stvarna upotreba (08:00 do 09:00)
Granica rizika: sloj za salu niko ne koristi, ili server ne izdrži salu.
Šta mora da važi: oživljavanje skeniranjem i upis rezultata su izvedeni od kraja do kraja na javnoj adresi; poželjno sa strancima, a ako ih nema, u timu. Server je preživeo jedno namerno gašenje dok se igra.
Oracle / provera: statistika na panelu operatera (regruti, upisi), i zapis o gašenju i restartu.
Uslov za stop ili rollback: ako oživljavanje ne radi pouzdano do 09:00, isključuje se prekidačem na panelu i u demou se ne tvrdi; kriterijumi koji ga traže tada otpadaju Lukinom odlukom. O novoj izradi posle 09:00 odlučuje Luka, po pravilu 5.
Ishod:
```

---

## Review

Odobrenje grafa:

Opseg: završni
Review krug: 1
Fokus: izvršivost grafa. Može li svaki član doslovno da izvrši svoj deo: zavisnosti, `Dira:` bez preklapanja kod uporednih taskova, kriterijumi sa proverom koja se može izvesti, granice u vremenu. I da li graf pokriva svih šest merila iz postavke i pet sesija za slanje.
Prepravka materijalna: ne — izmene su uske i idu po predlozima reviewera; podela na taskove, redosled, ko vodi i odluke nisu menjani.

Krug 1 (GPT, `REVIEW_READY 00 krug 1`): primenjeno R1 (primopredaje), R2, R3, R4, R5 i R7; odloženo R6, R8 i deo R1 o rokovima. Ništa nije osporeno. Detalji su u `claude-pass.md`, „Apply 00 — review krug 1".

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz: R6 (GPT, krug 1) — završna proba ne meri vreme od skeniranja do prvog poteza, dobrovoljni revanš, ni temu koju igrač pomene posle runde.
Zašto sada ne blokira: ne menja podelu rada ni redosled; to je dopuna merenja u probi.
Revisit trigger: `reveal 09`, i C3 kad sloj za salu proradi.
```

```
Nalaz: R8 (GPT, krug 1) — kriterijum 06.2 („izmenjeni potezi se odbijaju") može da prejudicira odluku taska 01 o tome šta server proverava.
Zašto sada ne blokira: kriterijum se već poziva na odluku taska 01; tačan primer zavisi od te odluke.
Revisit trigger: `reveal 06`, kad je task 01 zatvoren.
```

```
Nalaz: R1, deo o rokovima (GPT, krug 1) — rokovi za 03 i 07 poklapaju se sa rokovima njihovih ulaza.
Zašto sada ne blokira: Lukina reč uz `apply 00`: procene vremena se ne doteruju. Primopredaje iz R1 su upisane u graf.
Revisit trigger: C0 u 02:00.
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

- **2026-12-05 12:15, chat (Claude Code sesija lead-a), uz kapiju `reveal 00`:** „reveal 00; btw dao sa i geminiju da uradi sealed, cisto zbog ideje"
- **2026-12-05 oko 12:43, chat (ista sesija), bez kapije:** „upisao sam odgovore, ali moj predlog je da pokrenemo neke deep research-e za koje smo sigurni, dok agenti rade recommend, kako bi to sve radili paralelno. nisam jos pustio recommend gate"
- **2026-12-05 oko 12:50, chat (ista sesija), bez kapije:** „btw, dodat je kopiran tekst sa prezentacije koju su drzali, nalazi se u golderu hakaton-stanje, deo-iz-prezentacije.txt, mozda da malo vise kontkesta o zadatku"
- **2026-12-05 oko 13:08, chat (ista sesija), bez kapije:**
  > Organizatori su nam dali sledece dodatne informacije (izvuci odgovore na postojeca pitanja iz toga, pa mi reci sta je ostalo jos na sta treba da odgovorim)
  > 1. ciljna grupa (publika) su studenti (tech oblast)
  > 2. postoje dva kruga, u prvom krugu ziri dolazi kod nas i gleda nasa resenja i odlucuje ko ide u finale (prolazi 10 timova), a drugi krug je onda prezentacija pred svima. prezentovanje je najverovatnije na srpskom (to su rekli organizatori), vreme prezentacije nije poznato, ali nema hard limit (sa tajmerom), idemo sa pretpostavkom da ce da nam dozvole da produzimo malo ako zatreba. razumna pretpostavka je 5 minuta.
- **2026-12-05 oko 14:14, chat (ista sesija), bez kapije:** „Napisao sam odgovore i ideje u moj fajl, a pored toga su ostali clanovi dodali njihove u research folder (dva fajla) i u root folder hakaton-stanje. Jel mogu sad da pokrenem recommend?"
- **2026-12-05 oko 15:22, chat (ista sesija), uz kapiju `continue 00`:** „continue 00; pogledaj i moj fajl opet"
- **2026-12-05 oko 17:40, chat (ista sesija), bez kapije:**
  > Dodao sam nove informacije na osnovu razgovora sa organizatorima, kao i sve nase ideje koje imamo. Dodao sam i jedno pitanje (ono za overkill, pitanje nije jel overkill dobar pristup, vec sta bismo mogli da napravimo a da je overkill). Mozemo da pokrenemo jos neki deep research ako ima potrebe, i nakon toga treba da se uporede sve ideje ili da se boduju po necemu, to mogu da urade svi agenti (gpt, gemini i ti), pa cemo na osnovu toga svega mi da odlucimo. U obzir dolaze i vase ideje (ideje agenata), stare i nove koje smislite. Implementacija je najlaksi deo i moze da bude gotova za par sati, planiramo da radimo paralelno i da ne spavamo, plus nema prezentacije (samo demo), tako da nam je prioritet da izaberemo dobru ideju i ne bih zurio previse sa time.
- **2026-12-05 oko 18:20, chat (ista sesija), uz kapiju `recommend 00`:**
  > pitanje 18 - jesu u terminalu, ne koritimo review code, to nije vazno
  > pitanje 19 - nemamo ipad, koristicemo laptop (da bude isti ekran kao sto bi bio na ipadu), iphone nemamo.
  > recommend 00
- **2026-12-05 oko 18:37, chat (ista sesija), uz kapiju `continue 00`:** „continue 00"
- **2026-12-05 oko 21:05, chat (ista sesija), bez kapije:**
  > Nismo jos odlucili, ali nam se ne svidjaju toliko predlozi. Od dosad pomenutih nam najbolje deluje air swarm. Pored toga smo smislili jos dve nase ideje, ali dok ih razradimo napisi deep research na temu igrica koje su osvojile game of the year award a da se uklapaju u ove constrainte koje mi imamo, ako neki od deep researcha ne pokriva vec to pitanje. Nakon toga cemo da napisemo ove nase dodatne ideje. Druga stvar, organizatori su rekli da se salju air session logovi, i to smo uspeli da uradimo, ali se salje samo 5 logova (tj. za 5 sesija). Treba imati to u vidu kada budemo delili posao na taskove.
- **2026-12-05 oko 21:22, chat (ista sesija), bez kapije:**
  > 1. biramo mi, pet je ukupno, svaki rad agenta je posebna sesija (i kad rade paralelno/zajedno na tasku); za pitanje 24, koliko nam to realno vremena uzima kad izaberemo ideju, tj. koliko vremena stedimo? nase ideje bodujes samo ti; rok neka bude do 23:00;
  > Pored ovoga, imam ideju koja moze da se koristi u vecem broju aplikacija, a to je da neprijatelji (koje napadamo) budu tipovi gresaka koje kotlin resava (u odnosu na javu), a oruzje koje korisnik bira da budu funkcionalnosti kojima ih resava. Tako bismo lepo upakovali jetbrains temu, a otvorilo bi i diskusiju i pitanja vezana za kotlin. Samo mi treba nacin da prikazemo te stvari na ekranu da bude jednostavno i da lepo izgleda. Sta mislis o pristupu i jel moze da se ubaci u neku od postojecih ideja?
- **2026-12-05 oko 21:40, chat (ista sesija), bez kapije:**
  > Na pitanja 24 i 25 odgovaram u sledecem promptu; Pre toga, tri stvari: 1. ovaj pristup sa problemima koje alat/proizvod resava i nacinima kako to radi mozemo da iskoristimo i za druge proizvode, tipa jetbrains air (koje probleme on resava uopste?), tipa korisnik igra igricu koja je teska a air funckionalnosti onda pomazu; 2. nastavak na 1, sta ako je air baseline, problemi ono sto moj workflow v0.4 resava, a resenja nacini na koje to resava? Pa npr. moze da bude da je korisnik air, tako nesto. 3. out of the box thinking resenje, gadjamo glavne implicitne pretpostavke, cak i smernice (krajnji cilj je privlacenje paznje i conversation starter a od uredjaja imaju ipad, sta ako razmisljamo u potpuno drugacijem smeru nego do sada?); Btw report je dodat, dr-9-izvestaj.md
  > I jos jedna stvar, jel moze samo da se uzme oprobana mehanika i doda se ovaj prinicp sa kotlinom, i kakva igrica (tj. mehanika kakve igrice) nam najbolje odgovara tu, da zadovoljava kriterijume i ogranicenja koje imamo? Da idemo na to da igra bude zarazna, a pritom da ima elemente jetbrainsa?
- **2026-12-05 oko 22:20, chat (ista sesija), bez kapije:**
  > Svidja mi se ideja, i ovaj tvoj predlog je neka varijacija na onu igricu koja cesto izlazi kao reklama, gde korisnik puca neke minione/zombije i onda dobije jace oruzije i puca ih vise. Drugi primer slicne ideje je nesto kao doodle jump, sa istim slojem preko. Mislim da je doodle jump cak i bolji jer ima veci skill ceiling, ova prva igrica mi deluje kao nesto gde bi vecina uzela max poena ako znaju odgovore, a za doodle jump pored znanja zahteva malo i skill jer se brzina povecava vremenom. Mogu npr. neki blokovi za skakanje da budu posebni, pa kad korisnik skoci na njih dobije pitanje vezano za one probleme i resenja i ako odgovori tacno baci ga visoko gore, ili mozemo na drugi nacin da ubacimo te probleme i resenja, npr, neko ga juri i gadja necim, a on bira resenje protiv njega kao moc. Kljucno pitanje ovde je kako da problemi i resenja budu dobro predstavljeni, jer je fokus na brzini. Pored svega ovoga, razradi mi ovaj sloj za igru koja se igra u sali (kako bi islo u konkrentnom slucaju, npr. za dodatni zivot/nastavak igre moras da nadjes nekog da skenira qr kod na tvom ekranu i krene sam da igra, i to ti daje dodatni zivot).
- **2026-12-05 oko 22:45, chat (ista sesija), uz kapiju `continue 00`:** „20 - da; 26 - slazem se sa preporukom; 27 - da; 24 i 25 - Kaludev ima server sa javnom adresom, pristupa mu preko ssh, vec hostuje neke stvari na njemu, mislim da proba nije neophodna odmah; continue 00"
- **2026-12-05 oko 23:05, chat (ista sesija), bez kapije:**
  > Ne svidjaju mi se taskovi. Prva stvar, imamo dovoljno vremena, ne bih zrtvovao potencijalni kvalitet zbog toga, pogotovo jer se dobija 25% poena za technical execution. Koristimo sealed pass, mozemo i deep, tek smo na pola vremena, a ako bas do 02:00 ne budemo bili dobri sa vremenom razmislicemo o brzem pristupu. Zar ne bi bilo bolje da jedan(prvi) task bira arhitekturu i tehnicke projektne odluke, drugi moze dizajn deo ili nesto vezano za to, treci moze konfiguraciju servera i ostalo.
- **2026-12-05 oko 23:50, chat (ista sesija), uz kapiju `apply 00`:** „apply 00; adresiraj samo blockere, nemamo vremena da se bavimo sitniciama, procenom vremena i rizika, agenti uvek precene koliko im vremena treba da urade nesto."
