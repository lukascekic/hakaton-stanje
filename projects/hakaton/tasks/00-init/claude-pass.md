# Claude — 00

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 00

*Fable, 2026-12-05 12:03. Do roka: 23 h 57 min (nedelja, 2026-12-06 12:00). Pročitano: `task.md`, `luka.md` (prazan), bootstrap, `config.md`, `workflow.md` §1.2 i §3.2 (verzija 0.4.0, ista kao bootstrap). `gpt-pass.md` nije otvaran. Pre pass-a ništa nisam istraživao: sve što ispod tvrdim o Air-u i o štandovima je nivo 5 dok se ne proveri.*

### Predlog okvira (intake je braindump)

**Cilj.** Do nedelje u 12:00 imamo jednu igru za JetBrains štand koja radi od početka do kraja na Lukinom laptopu, i demo uživo u kome se za svaki od šest kriterijuma vidi dokaz, redom po težini, uz Air walkthrough stvarnih sesija.

**Kriterijum uspeha** (predlog; svaku stavku možemo sami da proverimo pre roka):

1. Jedna cela runda, od „prolaznik vidi ekran" do „rezultat je na tabeli", prolazi uživo za najviše 60 s, i to bez interneta (bonus iz kriterijuma 1).
2. Usred runde ugasimo proces i prekinemo mrežu; posle ponovnog starta igrači i rezultati su tu. (Technical Execution, 25%)
3. Bar 5 ljudi van tima je odigralo pre zamrzavanja funkcija. Zapisano je koliko njih je pravila razumelo bez objašnjenja, koliko je tražilo drugu rundu i šta kažu da su naučili o JetBrains alatu. Ti brojevi idu u prezentaciju. (Gameplay 25%, Booth Fit 10%)
4. Osoba koja igru nije pravila pokrene je, promeni ime događaja, težinu i nagrade, resetuje je i pročita statistiku, sama, uz uputstvo od jedne strane. (Operator Experience, 15%)
5. Sačuvane su bar 3 stvarne Air sesije (zahtev, izmena, provera). U bar jednoj smo odbili ili ispravili ono što je agent napravio, i bar jedna je poređenje dva agenta na istom zadatku. (Air 15%, i uslov za bodovanje)
6. Prezentacija je jednom izgovorena naglas u zadatom vremenu, rezerva postoji, rad je predat i prijem je potvrđen.

**Non-goals** (predlog): više od jedne igre ili režima · nalozi, prijava i hosting za veliki broj istovremenih igrača · duga samostalna igra · bilo šta što igrač mora da instalira · doterivanje izgleda pre nego što najtanji put radi · prikupljanje ličnih podataka igrača: `unknown`, vidi pitanje L5.

**Ograničenja:** pravila dana (doslovno u `task.md`) · rok nedelja 12:00 · Air je uslov za bodovanje · troje ljudi, svako na svom laptopu · bez servera i licenci organizatora · demo uživo sa Lukinog laptopa. `unknown`, zna samo tim: šta ko od vas troje zna (stack), koja oprema postoji (drugi ekran, telefoni), ko gleda kao žiri i prezentuje, ko kad spava.

### Šta sledi iz postavke (izračunato)

- **Težine.** Technical + Gameplay = 50%; Air + Operator = 30%; Booth Fit + prezentacija = 20%. Bez Air walkthrough-a zbir je 0. Na oko 60 čovek-sati (3 × ~20) to je reda veličine: 15 h otpornost, 15 h igra, 9 h operater, 9 h Air, 6 h JetBrains sadržaj, 6 h prezentacija. Air je uglavnom način rada, pa stvarno košta 2–3 h beleženja, a ostatak ide igri. Prezentacija zaslužuje oko 6 h, a ne poslednji sat.
- **Demo.** Uz našu pretpostavku od 3 minuta: 180 s = problem do 20 s, rešenje koje radi do 90. sekunde, Air 45–60 s, oko 30 s za operatera i dokaze. Runda koju pokazujemo mora da stane u oko 60 s, i kad runda na štandu traje duže.
- **Protok.** Protok na sat = igrača po rundi × 3600 / (trajanje runde + smena, u sekundama). Jedan igrač, 90 s + 30 s smene: 30 igrača na sat. Osam igrača po rundi: 240 na sat. Taj broj ide u priču „ovako radi na štandu".
- **Žiri ne vidi štand, vidi demo.** „Izdrži ceo dan", „netehnički tim" i „mnogo igrača zaredom" niko neće posmatrati; ocenjuje se ono što pokažemo. Zato svaki kriterijum treba jedan trenutak u demou koji se vidi. To određuje acceptance kriterijume taskova izrade od početka, a ne na kraju.
- **Publika iz postavke je oko nas.** Postavka opisuje studentski hakaton, a ljudi oko nas su ti igrači. Proba na njima je jedini izvor o „zabavno" i „jasno na prvi pogled" koji nismo mi ni modeli.

### Sealed pass

**Odluke koje vidim:**

1. **Šta gradimo** (ideja i mehanika). Vrednosni sud sa slabim oracle-om: odlučuje tim, posle `recommend` oba modela i probe na ljudima. Treba joj rok; predlažem najkasnije 15:00.
2. **Oblik i gde živi stanje:** jedna stanica na štandu · zajednički ekran i telefoni · fizičko-hibridno; stanje na laptopu operatera ili na hostingu. Od toga zavise offline i otpornost, i skupo se vraća posle prvih 4–6 sati.
3. **Stack.** Po pravilu 2 prednost ima ono što tim zna; to je `unknown` (pitanje L1).
4. **Koji JetBrains proizvod i koji sadržaj** ulaze u sam potez igre, a ne u kviz pitanje nalepljeno sa strane.
5. **Šta je dokaz po kriterijumu u demou** (kriterijum uspeha iznad). Odlučuje se sada, jer postaje acceptance kriterijum taskova.
6. **Podela rada** na troje tako da se `Dira:` ne preklapa, sa jednim ugovorom (stanje i poruke) dogovorenim pre paralelnog rada; i koliko ceremonije nosi koji task (`Sealed: da/ne`).
7. **Vremenski plan:** kad radi najtanji put, kad je prva proba sa strancima, kad se zamrzavaju funkcije, ko kad spava.
8. **Uloge:** ko gleda kao žiri i ko prezentuje.
9. **Lični podaci igrača:** da ili ne.

**Najvažnija pretpostavka:** Da li je mehanika strancu jasna za pet sekundi i da li ga vuče na drugu rundu možemo da saznamo pre izrade, jeftinom probom na ljudima oko nas. Rasprava nas troje i dva modela to ne može da utvrdi. Otpornost, operater i Air su inženjerski posao koji kontrolišemo; ovo nije, a od toga zavisi 25% direktno (Gameplay) i još 20% posredno (Booth Fit, prezentacija).

**Najverovatniji način na koji ovo pukne:** Ideju izaberemo raspravom (nivo 5), gradimo petnaestak sati, a prvi stranac je zaigra tek pred kraj. Tada se pokaže da pravila traže objašnjenje ili da niko ne traži drugu rundu, a vremena za promenu mehanike više nema. Drugo po verovatnoći: put koji pokazujemo zavisi od mreže u sali i stane uživo.

**Jedan test ili provera koji bi to razlikovao:** Proba na hodniku, pre nego što krene izrada. Za najviše dve ideje iz užeg izbora po jedna statična slika ekrana, na papiru ili na laptopu. Pokažemo je pet sekundi petorici ljudi van tima i pitamo: „Šta se ovde radi?" i „Da li bi odigrao?". Ideja prolazi ako bar četvoro od petoro tačno kaže šta se radi. Ako ne prođe nijedna, menjamo mehaniku pre izrade. Košta oko 30 minuta jednog člana. Ista proba se ponavlja na najtanjem putu čim proradi (kriterijum uspeha 3).

**Sigurnost (za prethodna dva reda):** med

**Deep — okidač i razlog, ili "ne":** Da, predlažem Deep. Tri okidača:

- *Slab oracle · kasni signal · zavisnost od korisnika.* Mere nema, sudi žiri, a „zabavno" se vidi tek kad igraju stvarni ljudi. Dodaje: checkpoint sa pet polja, rani prototip, checkpoint „prva stvarna upotreba".
- *Više razumnih alternativa.* Vidim bar šest pravaca. Dodaje: `recommend 00` oba modela, pa sintezu.
- *Sveže spoljno znanje.* Air je nov alat, a nosi 15% i uslov za bodovanje. Dodaje: ciljanu proveru zvanične dokumentacije.

Razmotrio sam i „veliki blast radius", jer okvir vezuje troje ljudi na 24 sata. Ne predlažem ga: obavezni sealed pass, `review 00` i odobrenje grafa to već pokrivaju. Moja procena cene predloženih elemenata: 30–40 minuta, uglavnom paralelno sa pitanjima organizatoru.

**Pitanja za Luku:** *(na svako se odgovara jednom rečenicom; uz svako je preporuka)*

- **L1, blokira izbor.** Šta vas troje najbolje znate: jezik i framework, po osobi? Preporuka: stack koji znaju bar dvoje.
- **L2, blokira izbor.** Koju opremu imamo za izradu i demo: drugi ekran ili projektor, koliko telefona, kakva je mreža u sali? Preporuka: dok ne znamo, računamo samo na Lukin laptop i telefone preko sopstvenog hotspot-a.
- **L3.** Pristaješ li na probu na hodniku pre izrade (30 minuta jednog člana), i ima li oko vas ljudi van tima koje smemo da zaustavimo? Preporuka: da.
- **L4.** Važi li da se ideja zaključava najkasnije u 15:00, a ako odgovori i istraživanje do tada ne stignu, bira se po pravilima dana? Preporuka: da.
- **L5.** Isključujemo li prikupljanje ličnih podataka igrača, to jest ostaje samo nadimak? Preporuka: da; u suprotnom se aktivira okidač „lični podaci".
- **L6.** Prihvataš li Deep za 00 sa tri elementa navedena gore? Preporuka: da.
- **L7.** Ko gleda kao žiri i prezentuje, i spavate li u smenama? Preporuka: jedna osoba, izabrana sada, koja u poslednja tri sata ne vodi task izrade; san 3–4 h po osobi između 02:00 i 08:00.
- **L8.** Teku li ova i GPT sesija u Air-u? Ako da, sačuvaj sliku sada: dva agenta, isti zadatak, nezavisno, pa poređenje na `reveal 00`. To je dokaz za „comparison of their results" (pravilo 4).

### Pitanja za organizatora i mentore

*Poređana po tome koliko menjaju šta gradimo. Uz svako piše šta se menja.*

1. **Kako se sudi:** na bini sa projektorom, ili žiri obilazi stolove? Da li članovi žirija sami igraju, i može li publika da se uključi telefonom? Ako igraju žiri ili publika: pravac sa telefonima dobija, a ulazak preko QR-a za manje od 10 s ulazi u najtanji put. Ako samo gledaju: runda mora lako da se prati sa jednim ili dva igrača iz tima.
2. **Ko sudi:** ljudi koji vode štandove, ili inženjeri? Prvi u praksi više vrednuju operatera i priču štanda; drugi arhitekturu i otpornost.
3. **Trajanje i jezik prezentacije, i šta mora da se vidi u Air walkthrough-u:** Air uživo na ekranu, ili su dovoljne sačuvane sesije? Ulazi li to u vreme prezentacije? Ako mora uživo: spremamo mali stvaran zadatak ili otvorenu istoriju sesije. Ako su dovoljne slike: skupljamo ih od sada.
4. **Da li žiri gleda kod ili sam pokreće projekat?** Ako pokreće: start jednim klikom na čistoj mašini je doslovan kriterijum, i treba znati na kom sistemu. Ako samo gleda: dokaz je u demou.
5. **Koju opremu štand ima po zamisli zadatka** (laptop i veliki ekran, ekran na dodir, ima li uopšte interneta), i šta dobijamo za demo (projektor, HDMI, zvuk)? Bez pouzdanog interneta sve živi na laptopu operatera; bez zvuka igra ne sme da se oslanja na zvuk.
6. **„Od 5 minuta do celog događaja":** očekuje li se sloj koji traje ceo dan (tabela, napredak, razlog da se igrač vrati), ili su dovoljne kratke runde? Ako se očekuje: trajna tabela ulazi u najtanji put.
7. **Kontakt podaci igrača** („remembering who they met"): poželjni ili nepoželjni? Ako su poželjni: samo uz izričit pristanak, i to je zaseban task sa okidačem.
8. Smemo li da koristimo JetBrains logotipe i Kodee-ja u igri i u prezentaciji?
9. *Logistika, ne blokira:* kako i gde se predaje, i kako se potvrđuje prijem?

Mentorima: **(a)** Šta se u praksi kvari kod igara na štandu: padovi, red, pravila koja niko ne razume, reset? Odgovor pokazuje problem koji nervira (pravilo 2). **(b)** Na koju funkciju JetBrains alata studenti na štandu najčešće kažu „čekaj, to ume?"

### Teme za deep research

- **T1 — blokira izbor ideje, uz rok 15:00.** Koji formati igara za gužvu i štand dokazano zaustavljaju prolaznike i donose drugu rundu, i koja im je mehanika jasna za pet sekundi; izlaz: rangirana lista 5–8 mehanika sa razlogom, protokom i tipičnim kvarovima.
- **T2 — blokira sadržaj, ne mehaniku.** Koje konkretne funkcije JetBrains IDE-a (refaktorisanja, inspekcije, prečice) kod studenata izazivaju „čekaj, to ume?"; izlaz: 20–30 činjenica sa linkom na zvaničnu dokumentaciju, poređanih po tome koliko lako postaju potez u igri.
- **T3 — ne blokira; ciljana provera dokumentacije, ne deep research.** Šta Air danas nudi za rad više agenata i za pregled njihovih izmena; izlaz: 3–4 obrasca upotrebe koje stvarno možemo da izvedemo i sačuvamo.
- **T4 — blokira samo ako ide pravac sa telefonima.** Šta pouzdano radi za telefone kao kontrolere na lošoj mreži ili bez nje; izlaz: preporučena topologija i lista zamki.
- **T5 — ne blokira.** Šta timovi koji vode štandove navode kao glavne muke (red, reset, objašnjavanje pravila, nagrade, kontakti); izlaz: pet muka sa izvorima, za Operator Experience i za priču u prezentaciji.

Kad ideja bude izabrana, po pravilu 7 ide Gemini-ju sa nalogom da je obori.

### Pravci koje vidim

- **P1 — Arkada na jednoj stanici.** Laptop i veliki ekran, runda od 60–90 s u kojoj igrač pod pritiskom vremena rešava situacije iz IDE-a, sa tabelom dana; radi bez mreže sama po sebi.
- **P2 — Party igra sa telefonima.** Zajednički ekran je pozornica, telefoni su kontroleri preko QR-a, mnogo igrača u istoj rundi; najveća gužva, ali zavisi od mreže.
- **P3 — Van ekrana.** QR lov po sali, ili igra kamerom i pokretom na štandu; najjače „sa deset metara", najslabija pouzdanost u demou.
- **P4 — Alati 2031.** Igrači izmišljaju alate budućnosti, glasaju i klade se, a štand skuplja ideje; prirodan povod za razgovor, slabije „jasno na prvi pogled" i „naučio sam nešto o JetBrains-u".
- **P5 — Alat za štand, igra kao mamac.** Proizvod rešava problem operatera (red, početak razgovora, koga smo upoznali); jak na Operator i Booth Fit, slab na Gameplay ako je igra tanka.
- **P6 — Igra u samom IDE-u (plugin).** Igra se u pravom editoru, pa je proizvod bukvalno teren; najjača integracija, ali se ne vidi sa deset metara i traži znanje IntelliJ Platform-a.

**Šta bi presudilo:** (1) kako se sudi i može li publika da se uključi (pitanje 1 organizatoru); (2) proba na hodniku; (3) šta tim zna i koju opremu ima (L1, L2); (4) može li pravac uživo da pokaže gašenje procesa i rad bez mreže; (5) težine: P1 i P2 ciljaju Technical i Gameplay (50%), P4 i P5 su najjači na Operator i Booth Fit (25%), a tanak sloj za operatera treba u svakom pravcu.

### Odluke koje sam doneo sam (pravilo 6)

- Vreme do roka pišem ovde, a ne na vrh kartice, iako vodim task: `sealed.md` dozvoljava upis samo u sopstveni pass fajl. Karticu osvežavam na `reveal 00`.
- Ne dajem preporuku među pravcima. To je posao `recommend 00`, i ne želim da unapred usmerim izbor.

SEALED_READY 00

## Framing diff — 00

*Lead: Claude (Fable), 2026-12-05 12:24. Do roka: 23 h 35 min. Formalni par su `claude-pass.md` i `gpt-pass.md`. `gemini-pass.md` je dodatni izvor ideja, po Lukinoj reči (`task.md`, `Relayed human input`); nije zamena za GPT, jer GPT pass ima sentinel. Diff se oslanja samo na ta tri pass-a. Ideje članova su ušle posle, u poseban odeljak `task.md`. Oznaka „+G" znači da isto vidi i Gemini.*

**Odluke koje smo videli obojica:**

1. Koji potez igrača istovremeno privlači gledaoca i pokazuje konkretnu mogućnost JetBrains alata. +G
2. Koliko ljudi igra odjednom i gde živi stanje: jedna stanica, ili zajednički ekran sa telefonima. +G
3. Šta operater zatekne posle prekida. +G
4. Koju tvrdnju o zabavi i otpornosti možemo da pokažemo pred žirijem, to jest dokaz po kriterijumu. +G
5. Ko prezentuje i ko gleda kao žiri. +G
6. Proba sa ljudima van tima pre paralelne izrade.
7. Oznaka Deep: više alternativa, slab oracle i kasni signal. +G

**Odluke koje sam video samo ja:**

- Stack (+G), i podela rada sa jednim ugovorom pre paralelnog rada (+G delom).
- Vremenski plan: rok za izbor ideje, zamrzavanje funkcija, san.
- Lični podaci igrača: da ili ne.
- Okidač „sveže spoljno znanje" za Air (+G, u blažem obliku).
- Raspodela oko 60 čovek-sati po težinama; prezentacija zaslužuje oko 6 h.

**Odluke koje je video samo drugi model (GPT):**

- Koliki gubitak nedovršene runde je prihvatljiv posle pada: `unknown`. Od toga zavisi koliko sitno se stanje čuva.
- Ciljani protok je `unknown`; 500 je veličina događaja, a ne obećan broj igrača.
- Ulazak novog igrača usred partije i predaja mesta sledećem deo su najtanjeg puta, a ne dodatak.
- Proba mora da bude nema: autor ne najavljuje potez i ne objašnjava rezultat.
- Prezenter i „oko žirija" treba da budu dve osobe. Ja i Gemini smo predložili jednu. **Menjam svoju preporuku na dve:** prezenter ne može da gleda sopstveni nastup kao žiri, a i workflow kaže da autor ne zatvara sopstvenu proveru.
- Izvodljivost grafa proverava član: iz svoje kartice pokuša da započne prvi korak. To je događaj „deliverable je plan za osobu".

**Šta dodaje Gemini (dodatni izvor):**

- Pitanje organizatoru šta znači „offline": bez interneta, ili i bez lokalne mreže.
- Jezik UI-a i prezentacije; koje IDE-ove tim već ima.
- Pravac „igra u pravom IDE-u" sa odvojenim javnim ekranom, što odgovara na moju zamerku da se P6 ne vidi sa deset metara.
- Non-goals: čist kviz sa ponuđenim odgovorima; plaćeni spoljni API-ji u toku partije.
- Moderacija imena igrača na velikom ekranu, kao muka operatera.
- „Žiri sudi kroz kratku prezentaciju" Gemini vodi kao najvažniju pretpostavku. Ja sam isto napisao kao činjenicu („Žiri ne vidi štand, vidi demo"). To je greška u mom pass-u: nije provereno, i sada je prva zajednička pretpostavka ispod.

**Gde se pass-ovi razlikuju:**

- Prezenter i „oko žirija": jedna osoba (Claude, Gemini) ili dve (GPT). Jedino pravo neslaganje. Odlučuje Luka; preporuka: dve.
- Najvažnija pretpostavka. Claude: zabavu možemo da proverimo pre izrade. GPT: prolaznik vidi potez i posledicu, i ume da kaže šta je alat uradio. Gemini: žiri sudi kroz kratku prezentaciju. Različite su, ne isključuju se, i sve tri nose.
- Provera. Claude: statična slika, 5 ljudi, pre izrade. GPT: gruba verzija, 3 studenta, sa deset metara, bez najave. Gemini: na pola puta operater, rad bez mreže, gašenje procesa i štoperica. To su tri provere u tri trenutka, i postaju tri checkpoint-a.
- Deep research o mehanikama za štand: blokira izbor (Claude, Gemini) ili ne blokira (GPT).
- Sigurnost: med, med, high.

**Zajedničke pretpostavke koje nijedan nije dokazao** (izračunato gde može):

1. **Žiri sudi po kratkom demou i ne igra sam.** Nedokazano; prvo pitanje organizatoru. Ako žiri obilazi stolove i igra, težište se pomera sa pripremljenog toka na igru bez objašnjenja.
2. **Prezentacija traje 3 minuta.** 180 s = problem do 20 s + rešenje koje radi do 90. sekunde + Air 45–60 s + oko 30 s za operatera i dokaze. Runda u demou staje u najviše 60 s; isti broj daju Claude i Gemini. Sa 5 minuta dobija se još oko 120 s: dovoljno da se uživo pokažu gašenje procesa, rad bez mreže i poređenje agenata.
3. **Kratke runde su ispravno čitanje postavke,** iako u njoj piše „5 minutes to play". Protok na sat = igrača po rundi × 3600 / (runda + smena, u sekundama). Jedna stanica, 90 s + 30 s: 30 na sat. Jedna stanica, 5 min + 30 s: 11 na sat (GPT: najviše 12). Primer potrebe: ako svaki treći od 500 odigra jednom za 8 sati, to je 167 partija, 21 na sat. Jedna stanica je, dakle, dovoljna samo dok ciklus traje do oko 170 s; runda od 5 minuta traži bar dvoje igrača odjednom. „Svaki treći" i „8 sati" su moj primer, a ne podatak.
4. **Oko nas ima ljudi van tima za probu.** Nedokazano; pitanje za Luku. Koliko proba razlikuje: sa 5 ljudi i pragom 4 od 5, ideja koju razume polovina ljudi prolazi u 19% slučajeva, a ideja koju razume 80% ljudi pada u 26%. Sa 3 čoveka i pragom 2 od 3, ideja koju razume polovina prolazi u 50% slučajeva, a dobra pada u 10%. Proba hvata jasan promašaj; nije merenje. Bolje služi za poređenje dve ideje nego kao prolaz za jednu. Predlog: 5 ljudi, po GPT-ovom protokolu (sa deset metara, bez najave, doslovni odgovori, vreme do prvog samostalnog poteza).
5. **Najtanji put proradi dovoljno rano za probu sa strancima.** 3 osobe × oko 20 h = oko 60 čovek-sati. Svaki sat odlaganja izbora košta 3 čovek-sata, to jest 5%. Okvir i izbor do 15:00 troše 12,5% vremena. Kapacitet je moja procena: san i ceremonija taskova nisu odbijeni.
6. **Air walkthrough može da se pokaže sa Lukinog laptopa.** Sesije nastaju na tri laptopa, a prezentuje se sa jednog. Ako organizator traži Air uživo, sesije sa druga dva laptopa ulaze samo kao slike. Posledica, kakav god bio odgovor: bar jedna cela stvarna sesija (zahtev, izmena, provera) nastaje na Lukinom laptopu, a slike sa ostalih stižu u `prezentacija/` od prvog taska.
7. **JetBrains funkcija može da postane potez koji razume i neko ko IDE nikad nije koristio.** Nedokazano; proverava se pitanjem posle igre: „Šta je alat uradio?"
8. **„Offline" znači rad bez interneta na laptopu operatera.** Nedokazano; pitanje organizatoru (Gemini).

**Efektivna oznaka: Deep.** Okidače navode sva tri pass-a, a `decisions.md` nema Lukino odbijanje. Aktivirani elementi su u tabeli u `task.md`.

## Preporuka — 00

*Fable, 2026-12-05 14:50. Do roka: 21 h 9 min. Pročitano: `task.md` i `luka.md` (verzija zahteva `0e12d8a`), ideje članova iz četiri izvora, deep research DR-1 do DR-4. `gpt-pass.md` nisam otvarao posle `reveal 00`. Nivoi dokaza: A = tekst organizatora, H = Lukin sud, 3 = deep research i fajlovi članova, 5 = moja procena. Ništa ovde nije nivo 1: nijednu od ovih igara još niko nije igrao.*

### Šta je presudilo

1. **Organizator traži grupnu igru.** Prvi cilj na njihovom slajdu su telefoni kao kontroleri i zajednički ekran, uz „runde od 5 minuta" i brzu smenu igrača. (A)
2. **Prvi krug se igra za stolom.** Član žirija treba da uđe u igru za desetak sekundi, na našem laptopu i telefonima, i igra mora da ima smisla sa jednim do četiri igrača. (A, preneo Luka)
3. **Jedna stanica i prave prečice u browseru ne drže.** DR-4: browser ne može pouzdano da zadrži Ctrl+W, Ctrl+T i Ctrl+N; studenti prilaze ekranu u grupama od 2 do 5 i retko igraju sami; jedna stanica sa ciklusom od 100 s primi oko 36 partija na sat. (3. Izveštaj je namerno jednostran. Sam kaže da su dokazi o tabelama rekorda mešoviti, i da nije našao nijednu firmu koja je odustala od igre koja uči proizvod.)
4. **Niko nije izmerio koja mehanika je najbolja.** DR-1 to kaže izričito. Oslonac imaju pravila: jedna radnja na telefonu, ishod koji se vidi na zajedničkom ekranu, ulazak u svakom trenutku, igra radi i sa jednim telefonom, bez kucanja teksta, bez kviza koji traži čitanje. Činjenica o proizvodu treba da izazove potez, a ne da bude pitanje. (3)
5. **JetBrains funkcije se vide bez čitanja koda.** DR-3: 34 od 39 proverenih akcija daje promenu vidljivu za manje od pet sekundi, u tri oblika. Blok se skupi ili obavije (Extract Method, Surround With), više mesta se promeni odjednom (Rename), ili se promeni boja (Alt+Enter gasi crveno). Uz svaku ide i poređenje „ručno ili jednom prečicom". (3. Prečice su iz zvanične dokumentacije, ali svaku treba proveriti u našem IDE-u.)
6. **Mreža je izvodljiva i bez posebne opreme, u maloj razmeri.** DR-2: za dugmad na telefonu dovoljni su običan HTTP i WebSocket sa laptopa; kamera i senzori pokreta na telefonu tako ne rade. Preporučeni putni ruter nemamo, a Windows hotspot je po staroj dokumentaciji primao 3–10 uređaja. Za žiri za stolom to je dovoljno; veći broj igrača pokazuju botovi. (3)

### Alternative

**A — Ekipa refaktoriše zajedno** (moj predlog; radni naziv „Refactor Crew"). Na zajedničkom ekranu blokovi koda padaju u „codebase" i slažu se u toranj tehničkog duga. Svaki blok nosi jedan vidljiv problem: crveno je podvučen, dupliran je, razbacan, nekorišćen, ili isto ime stoji na više mesta. Na telefonu su četiri velika dugmeta, i svako je jedna IDE akcija sa svojom prečicom. Svi biraju akciju za blok koji pada. Ako ekipa pogodi, blok se na ekranu promeni baš onako kako ta akcija menja kod: dupli blokovi se skupe u jedan poziv, crveno pozeleni, imena se promene svuda odjednom. Ako promaši, blok ostaje kao dug i toranj raste. Toranj do vrha znači „PROD DOWN"; tri minuta preživljavanja znači „SHIPPED".

**B — Kodee Says / Junie Says** (kaludev, Luka). Tvrdnja o JetBrains alatu je tačna ili izmišljena. Igrači odgovaraju pozom i dodirom, ko pogreši ispada, poslednji preuzima tron, a publika se kladi.

**C — Patchfall, padajući predmeti, slaganje Kotlin tipova** (Jana, Luka). Jedan igrač za laptopom usmerava padajuće kartice u pravu kolonu, ili bira loše; pamti se lokalni rekord.

**D — Shortcut Hero** (kaludev). Jedan igrač na tastaturi pritiska prave prečice u ritmu; tron; klađenje.

**E — Spot the AI suggestion** (Luka, kaludev). Igrač presuđuje da li je AI predlog ispravan. Traži čitanje koda, pa ne ulazi u prvu verziju; može kasnije da bude još jedna vrsta bloka u A.

| Kriterijum | A | B | C | D |
|---|---|---|---|---|
| Technical, 25% | Lokalni server, ponovno povezivanje i botovi mogu da se pokažu uživo | Isto jezgro kao A | Bez mreže se pokazuje samo rekord posle restarta | Hvatanje prečica u browseru je nepouzdano (DR-4) |
| Gameplay, 25% | Grupa igra zajedno, toranj daje napetost; zabava nije dokazana | Smešno dok ljudi poziraju; bez poza ostaje kviz sa čitanjem | Poznato, ali razvrstavanje tipova je lako za studente tehnike; igra jedan | Jak za vešte, isključuje početnike |
| Operator, 15% | Runde idu same; ime događaja, težina, nagrade, statistika | Isto | Najjednostavniji | Izbor keymap-a i reset stanice |
| Booth Fit, 10% | IDE akcija je sam potez, i vidi se šta radi | Igrač sazna da funkcija postoji | JetBrains je u demou posle igre, a ne u potezu | Prečica ostaje u prstima |
| Prvi krug za stolom | Žiri skenira i igra za 10 s; radi i sa jednim igračem | Tražiti od žirija da čučne je rizik | Radi odmah, jedan po jedan | Jedan po jedan |
| Cilj organizatora: grupa i telefoni | Da | Da | Ne | Ne |

Air (15%) i prezentacija (10%) ne zavise od izbora igre, nego od toga kako radimo.

### Preporuka

**Graditi A, uz delove iz B i C.**

- **Iz C** uzimam ono što se vidi: blokove koji padaju i slažu se. To su Lukina ideja 3 i Janin „Patchfall". Razlika je u tome što blok ne nestaje zato što je pogođena kolona, nego zato što je izabrana prava IDE akcija. Blokovi su obični pravougaonici koda, bez rotiranja i bez brisanja redova: igra je svoja, a ne kopija Tetrisa, čiji izgled štand jedne firme ionako ne bi smeo da koristi.
- **Iz B** uzimam Kodee-ja kao saigrača i protivnika kad je igrač sam, nadimke koje dodeljuje server, runde koje kreću same, i jedan red posle svakog bloka o tome kako se to radi u IDE-u.
- **Iz kaludev-ove osnove** uzimam server na laptopu sa trajnim zapisom svake akcije, admin panel i dugme za botove.
- **Izbacujem:** tron i jednu tabelu rekorda za ceo dan, klađenje kao poseban sloj, poze i kameru kao obavezan unos, prave prečice hvatane u browseru, i svako čitanje koda. Umesto trona idu rezultat ekipe po rundi, „najbolja ekipa danas" i lični niz pogodaka.

**Zašto A, a ne B.** Obe su grupne i dele isto jezgro, pa je razlika samo u potezu. U B je potez odgovor na rečenicu koju treba pročitati, a to je kviz na koji DR-1 upozorava. Poze ga čine igrom samo dok ljudi poziraju, a kaludev sam navodi da prestaju čim se računa dodir. U A igrač ne čita rečenicu nego prepoznaje sliku, i posledica poteza je sama funkcija alata.

**Zašto C nije glavna.** Igra se jedan po jedan, a organizator traži grupu. JetBrains deo je u njoj objašnjenje posle igre, dok kriterijum traži da bude utkan u igru.

**Hook** (Lukin komentar). Prvi otkucaj svake runde je nepoštena trka. Pola ekipe mora da „kuca ručno", to jest da tapne sto puta; druga polovina pritisne jedno dugme i završi. Ekran pita: „100 KEYSTROKES — OR ONE SHORTCUT?" Zatim svi dobiju IDE akcije i igra kreće. Na prvi pogled se vide toranj koji raste ka crvenoj liniji, blok koji se skupi kad ekipa pogodi, i veliki QR „JOIN THE CREW". Broj uz akciju prikazujemo samo ako smo ga sami izbrojali na primeru u IDE-u (pravilo 3).

**Najtanji put.** Jedan laptop sa serverom i ekranom, jedan telefon sa četiri dugmeta, jedna vrsta bloka koja pada; pogodak je skupi, promašaj je ostavi. Ulazak je preko QR-a. Posle gašenja procesa toranj i rezultat su tu. Tek onda dolaze još četiri vrste blokova, bodovi, botovi, admin, i ekran koji mami kad niko ne igra. Tasteri 1–4 na laptopu rade isto što i telefon, pa igra radi i bez mreže.

**Stack.** TypeScript na serveru i na stranicama, SQLite za stanje, WebSocket. Jedan jezik za server, telefon, ekran i admin je najbrži put za agente, i piše se u WebStorm-u. Rust (Lukina ideja 5) ne preporučujem: opterećenje je nekoliko desetina poruka u sekundi, pa brzina nije usko grlo, a sporije prevođenje usporava svaki krug izmene. Kotlin sa Ktor-om (kaludev) je razumna zamena ako tim hoće priču „pisano JetBrains jezikom"; bodove ipak nosi sadržaj igre, a ne jezik servera. (5)

### Rizici predloga A

1. **Može da se oseti kao kviz.** Ako problem na bloku traži čitanje, ili ako je promena posle pogotka bleda, ostaje biranje tačnog odgovora. Zato najviše pet vrsta problema, i svaka se prepoznaje po boji i obliku.
2. **Pojedinac se gubi u ekipi.** Ako odlučuje većina, moj dodir ne deluje važan. Zato idu lični poeni za tačno i brzo, niz pogodaka, i na ekranu nadimak onog ko je prvi pogodio.
3. **Put od telefona do laptopa nije proveren.** Mreža sale možda ne dozvoljava vezu između uređaja, a hotspot prima malo uređaja. Proba sa tri telefona po listi iz DR-2 traje 20 minuta, i radi se pre nego što se išta drugo gradi za telefone.
4. **Sadržaj mora da bude tačan.** Svaku akciju i prečicu proveriti u IntelliJ IDEA ili WebStorm-u pre nego što uđe u igru.
5. **Zabava nije dokazana.** Ovo niko nije igrao; vidi drugu stavku pod „Šta bi promenilo preporuku".

### Pretpostavke

- Član žirija će skenirati QR ili uzeti naš telefon. Ako neće, igramo mi, a on gleda, uz botove.
- Pet vrsta problema se nauči na prva tri bloka, bez objašnjenja.
- U finalu postoji projektor; za stolom je dovoljan ekran laptopa.
- Troje ljudi uz agente dovede najtanji put do igrivog stanja za tri do četiri sata. (5; Luka kaže da implementacija ide brzo)

### Sigurnost

- **Pravac** (grupna igra sa telefonima u kojoj je IDE akcija potez, a ne jedna stanica): srednja do visoka. Na to pokazuju tekst organizatora, format prvog kruga i tri izveštaja.
- **Baš ova mehanika** (blokovi koji padaju i ekipa bira akciju), a ne nadvlačenje konopca ili ispadanje kao u B: niska do srednja. Poređenja nema; odlučuje proba.

### Šta bi promenilo preporuku

- **Proba mreže padne na svakom putu,** i preko mreže sale i preko hotspot-a. Jezgro tada ostaje isto, ali se igra tasterima na laptopu, jedan do dva igrača, kao u C.
- **Dve mehanike na istom jezgru.** Predlažem da dva agenta u Air-u naprave dva lica iste runde nad istim serverom: blokove koji padaju i nadvlačenje konopca. Tim odigra oba po deset minuta i bira. Tako moja najslabija procena postaje provera, a to je ujedno i poređenje rezultata dva agenta za kriterijum Air. Ako tim posle te probe kaže da je B zabavnija, B se gradi na istom serveru.
- **GPT predloži potez sa jačom posledicom** od „izaberi akciju za blok". Tada uzimamo njegov.
- **Organizator javi da žiri u prvom krugu samo gleda.** A ostaje, ali se priprema tok u kome igramo mi.

RECOMMEND_READY 00

## Sinteza preporuka — 00

*Lead: Claude (Fable), 2026-12-05 15:29. Do roka: 20 h 30 min. Formalni par su preporuke u `claude-pass.md` i `gpt-pass.md`; Gemini je i ovde dodatni izvor. Verzija zahteva: `6cc2322`; u njoj je i Lukin „Predlog za promenu pristupa".*

**Tri preporuke, svaka u jednoj rečenici:**

- **Claude, „Refactor Crew":** grupa na telefonima bira IDE akciju za blok koda koji pada; laptop radi i sam.
- **GPT, „Don't Ship That!":** jedan igrač za laptopom jednim tasterom zaustavlja pogrešnu pošiljku, a zatim zada uslov i traka stane sama, što je conditional breakpoint.
- **Gemini, „Refactor Raid: Bug Boss Arena":** grupa na telefonima u talasima od 15 s bira IDE akciju; laptop radi i sam.

**Slaganje:**

1. Shortcut Hero ne ide kao glavna igra, a Spot the AI ne ide kao zasebna. (sva tri)
2. Jedan očigledan potez, i posledica koja se vidi na ekranu. (sva tri)
3. Potez i funkcija IDE-a rešavaju isti problem; JetBrains nije objašnjenje posle igre. (sva tri)
4. Laptop sam mora da pokrije osnovnu rundu, bez mreže. (sva tri)
5. Dokazi za žiri su isti: gašenje procesa bez gubitka, operater koji igru nije pravio, stvarna Air sesija na Lukinom laptopu. (sva tri)
6. Kodee Says ili Junie Says je druga opcija kod sva tri, sa istom zamerkom: bez poza ostaje kviz.
7. Rust ne sada. TypeScript, SQLite i WebSocket predlažu Claude i Gemini; GPT stack ostavlja za kasnije.
8. Sva tri predloga imaju isti obrt, do kog su došla nezavisno: prvo ručno, pa moć alata. Kod mene je to „100 otkucaja ili jedna prečica", kod GPT-a „gledaj svaku kutiju ili zadaj uslov", kod Gemini-ja „AST moći protiv Bug Boss-a". Slaganje modela nije dokaz, ali ovo je tačka u kojoj su se poklopili ne znajući jedan za drugog.

**Materijalno neslaganje:**

1. **Telefoni u prvom potezu, ili ne.** Claude i Gemini: grupna igra na telefonima je jezgro, jer je to prvi cilj organizatora i jer studenti prilaze u grupama (DR-4). GPT: između žirija i prvog poteza ne sme da stoji telefon, jer rutera nemamo (DR-2), a Luka je rekao da telefoni nisu prioritet. Od ovoga zavisi šta se gradi prvo i čime se dokazuje Technical (25%).
2. **Koliko izbora ima potez.** GPT: jedan taster, „stani ili pusti", i jedna funkcija IDE-a pokazana do kraja. Claude i Gemini: izbor između tri ili četiri akcije, i pet ili više funkcija pokazanih kratko. GPT-ova zamerka pogađa i moj predlog: izbor između ponuđenih akcija liči na kviz. Moja zamerka njegovom: igra jedan, i student ode sa jednom funkcijom.

Nijedno od ova dva ne traži novi krug rasprave, pa unakrsno ispitivanje ne predlažem. Prvo je delom činjenica, to jest da li telefoni stižu do laptopa, i rešava ga proba mreže od 20 minuta; ostatak je Lukin sud. Drugo se rešava redosledom: jedan taster je prvi potez, a izbor akcije dolazi posle njega (ideja 1 ispod).

**Dokaz koji nedostaje:**

1. Proba mreže: tri telefona do Lukinog laptopa, preko mreže sale i preko hotspot-a, po listi iz DR-2. (nivo 1; 20 minuta)
2. Čemu štand služi i šta JetBrains meri. Luka pita ljude iz firme; prompt za DR-5 je spreman.
3. Da li neko ko igru nije pravio razume potez za pet sekundi i traži još jednu rundu. (prva verzija koja radi)
4. Tačnost sadržaja: svaka akcija proverena u našem IDE-u.
5. Kako se žiri ponaša za stolom: uzima li telefon, i koliko ostaje.

### Lukin predlog: poći od cilja štanda

Luka (`luka.md`) predlaže da ne polazimo od pitanja šta privlači pažnju, nego od toga zašto JetBrains uopšte drži štandove, i da rešenje tome direktno doprinosi. Kreativnost igre je tada manje važna od uklapanja u taj cilj i od priče u demou. Demo je bez slajdova.

**Slažem se. To ne ruši okvir, nego ga zaoštrava.** Pravilo 2 već kaže da se polazi od problema, a za svaku ideju se traže problem, tok i dokaz. Do sada je problem bio opisan iz ugla prolaznika; sada ga opisujemo iz ugla štanda.

**Šta znam o cilju štanda** (nivo 5; moje opšte znanje, ništa nije provereno kod JetBrains-a):

- **Usvajanje alata.** Student koji nauči alat nosi ga na posao, i zato firme daju besplatne studentske licence. Gleda se broj aktiviranih licenci i instalacija posle događaja.
- **Zapošljavanje.** Prakse i juniorske pozicije; štand gradi sliku poslodavca. Gledaju se prijave i kontakti.
- **Novi proizvod.** Ovaj hakaton gura Air i agente, pa je verovatno da je to i poruka štanda.
- **Razgovor.** DR-4 navodi primer 800 skeniranih bedževa bez ijedne konverzije: skeniranje bez razgovora ne vredi.
- Postavka (A) sama imenuje četiri stvari: student priđe, ode znajući nešto novo o JetBrains-u, razgovor krene, i tim zna koga je upoznao.

**Šta iz toga sledi za rešenje, koja god igra bila:**

1. Igra se završava jednim korakom dalje: šta si naučio, i jedan izbor, na primer besplatna studentska licenca, praksa, ili „pitaj nas o ovome". Bez ličnih podataka.
2. Operater vidi brojke štanda, a ne samo rezultate igre: igrače, završene runde, koje su funkcije videli, i koliko ih je otvorilo sledeći korak. To je Operator Experience (15%), i to je priča u demou.
3. Pošto slajdova nema, priča mora da bude u proizvodu: ekran koji mami je uvod, a ekran sa brojkama zaključak.
4. Poznat tip igre je u redu, i tu se slažem sa Lukom. Kopija jedne određene postojeće igre nije: štand firme ne može da nosi tuđu igru pod svojim imenom, a ja je ne bih ni pravio. Uzimamo mehaniku koja radi; lik, izgled i ime su naši.

### Najviše tri ideje

**1. „Don't Ship That!" za ekipu** (spoj GPT-ovog poteza, IDE akcija iz Claude i Gemini predloga, i Lukinog cilja; preporuka lead-a)

- **Problem štanda:** student ima editor i AI, i ne vidi zašto bi mu trebao IDE. Štand ima pet sekundi da mu to pokaže, i treba da zna koliko ih je to videlo.
- **Jedan tok:** Traka nosi ka produkciji izmene koje je napisao agent. Prvo ručno: jedna je očigledno pogrešna, ekran kaže „Wrong one? Hit STOP!", i jedan taster ili jedno dugme na telefonu zaustavlja traku. Traka ubrzava, pa ručno više ne stižeš. Tada se uključuje IDE: inspekcija sama oboji sumnjivu izmenu, a ekipa bira popravku i vidi kako ona menja kod. Na kraju su rezultat ekipe, tri poteza koja si koristio, i jedan korak dalje. Operater vidi brojke.
- **Zašto ovo:** poruka igre je rečenica iz same postavke: agenti uz determinističke alate IDE-a prave manje pogrešnih koraka, a boduje se pregled agenata umesto prihvatanja svega. Igra, proizvod i način na koji smo je pravili pričaju istu priču.
- **Dokaz:** A za poruku (postavka) i za grupu sa telefonima (slajd organizatora). 3 za jedan potez sa vidljivim ishodom (DR-1), za akcije sa vidljivom promenom (DR-3) i za grupu umesto jedne stanice (DR-4). 5 za sam spoj; niko ga nije igrao.
- **Najveći rizik:** pogrešna izmena mora da se vidi bez čitanja koda. Ako se ne vidi, ostaje kviz.

**2. Kodee Says / Junie Says** (kaludev, Luka; druga opcija kod sva tri modela)

- **Problem štanda:** student ne zna šta alati umeju, ni kako je raditi u JetBrains-u.
- **Jedan tok:** tvrdnja, odgovor pozom i dodirom, otkrivanje sa jednim redom objašnjenja; poslednji koji ostane pobeđuje.
- **Prednost za Lukin cilj:** tvrdnje mogu da budu i o praksi i poslu, a ne samo o alatu. Nijedna druga ideja to ne nosi prirodno, i sadržaj je najjeftiniji.
- **Dokaz:** 3 i 5. Sva tri modela navode istu slabost: bez poza je to kviz sa čitanjem, a žiri za stolom verovatno neće čučati.

**3. Arkada na jednom laptopu** (GPT-ov izvorni predlog; ili Janin „Patchfall" sa IDE akcijama kao kolonama, kako ga je preradio Gemini)

- **Problem štanda:** isti kao u ideji 1.
- **Jedan tok:** priđi, pritisni SPACE, promaši, ponovi sa uslovom, vidi isto u IntelliJ IDEA.
- **Prednost:** najmanji obim i nikakav rizik mreže, pa ostaje više vremena za brojke štanda i demo.
- **Dokaz:** A za samu funkciju (dokumentacija IDE-a). Protiv nje su prvi cilj organizatora (A) i nalaz da studenti prilaze u grupama (3).

**Preporuka lead-a: ideja 1,** i to tako da se prvo napravi njen deo koji je ujedno ideja 3: laptop, jedan taster, traka. Telefoni se dodaju kao još mesta u istoj rundi čim proba mreže prođe. Ako proba padne, ostajemo na ideji 3 i ništa nije bačeno. Moj „Refactor Crew" i Gemini-jev „Refactor Raid" ulaze u ideju 1 kao njen drugi deo: izbor IDE akcije i promena koda na ekranu.

### Ciljana provera dokumentacije za Air (aktiviran element)

*Izvor: zvanične stranice „Air in IDEs" — upravljanje sesijama (datum na stranici 27. 11. 2026) i pregled izmena (3. 12. 2026). Nivo 2. Blog o EAP-u nije mogao da se otvori (HTTP 403), pa ništa iz njega nije potvrđeno.*

- **Šta sesija čuva:** ime po prvom promptu, ikonu agenta, stanje, statistiku izmena i cenu, plan u pregledu sesije. Sesije mogu da se grupišu po projektu i worktree-u.
- **Kasnije pokazivanje:** završena sesija se arhivira sa „Mark as Done" i ponovo otvara iz liste završenih. Pretraga ide kroz tekst razgovora, i aktivnih i arhiviranih sesija. „Copy Session Info" kopira ID sesije, ceo zapis razgovora ili putanju do njega. Izvoz u fajl nije opisan.
- **Pregled izmena:** „Review Code" otvara diff; beleške se dodaju uz linije i šalju agentu, koji odgovara ili menja kod. **Samo jedna sesija može da bude u pregledu u isto vreme. Pregled traži Git repo i nije dostupan za sesije u terminalu.**
- **Poređenje dva agenta:** ugrađenog nema. Dokumentacija nudi samo cenu po sesiji kao osnov za poređenje, pa se poredi ručno.
- **Uspavljivanje:** zatvaranje poklopca uspavljuje računar i prekida rad. Opcija „Keep this machine awake" postoji, osim na Linux-u.
- **Nije potvrđeno:** spisak podržanih agenata, i da li se sesije prenose između računara. Stranice kažu samo da sesije rade na tvom računaru.

**Šta to znači za nas.** Luka je napisao da sve radimo preko terminala. Ako su to sesije u terminalu, Air-ov pregled izmena za njih ne postoji, a baš pregled i usmeravanje agenata nose kriterijum od 15%. Bar deo taskova izrade treba voditi kao obične agentske sesije u Air-u i na njima uraditi „Review Code" sa beleškama. Sesije sa Janinog i kaludev-ovog laptopa na Lukin stižu kao slike ili kao kopiran zapis razgovora.

## Preporuka 2 — 00

*Claude (Fable), 2026-12-05 18:30. Do roka: 17 h 29 min. Verzija zahteva: `9b36faf`, uz Lukine odgovore na 18 i 19 iz chata (`Relayed human input`). Pročitano: `task.md`, `luka.md`, DR-1 do DR-4, DR-6, DR-7 i DR-8, fajlovi članova, preporuke prvog kruga. Tuđu „Preporuku 2" nisam otvarao.*

**Šta su doneli novi izveštaji** (nivo 3; niko ih nije proveravao):

- **DR-6:** prolaznika zaustavljaju ljudi koji vidljivo nešto rade i čovek sa štanda. QR i tablet to ne rade: u jednoj studiji iz 2026. kod skenirao je 0,30% ljudi koji su prošli pored njega. Igra na telefonu spolja izgleda kao kucanje poruke, pa mora da proizvede nešto što se vidi i čuje. Rezultat treba da traži objašnjenje od čoveka. Više igranja nije isto što i više razgovora.
- **DR-7:** za pet sekundi se razume samo pravilo za jedan prst, bez čitanja. Na „još jednu" najviše teraju vidljiv napredak i ponovni start za manje od sekunde. Tabela celog dana obeshrabri većinu; bolja je tabela po satu i „najbliži rival". Publika iz struke kažnjava temu koja je samo nalepljena: predmet mora da bude u potezu.
- **DR-7 i DR-8:** protiv zajedničke arene u realnom vremenu i protiv duela uživo. Za: igra se vrti na telefonu iz zajedničkog semena, a serveru se šalje samo rezultat. DR-8 je tanak, i njegove tvrdnje o verzijama iPadOS-a ne uzimam kao proverene.
- **Programeri varaju rezultat** (DR-6, dva slučaja sa konferencija). Server zato mora sam da proveri svaku rundu.

### 1. Nove ideje

**N-Claude-1 — „Friday Deploy"** (radni naziv; odgovor na pitanje o „overkill-u")

- *Jedna rečenica:* petak je, 16:59, i imaš 60 sekundi da pošalješ što više popravki pre 17:00: prvo ručno, zatim sa moćima IDE-a, na kraju sa agentima u Air-u čiji rad samo pregledaš.
- *iPad:* veliki sat „FRIDAY 16:59:23", natpis „Ship it before 17:00", QR, i kartice igrača koji su u toku. Svakog punog minuta stiže ishod deploy-a, uz kratak zvuk.
- *Telefon:* bez menija i bez nadimka. Odmah prvi mikro-zadatak, sa jednom naredbom: „RENAME: tap every `tmp`".
- *Prvi dodir:* reč `tmp`; ona se promeni uz zvuk.
- *Tok od 60 s:* do 20. sekunde radiš ručno. Od 20. isti zadaci dobijaju jedno dugme (Rename, Reformat, conditional breakpoint, quick-fix) i idu tri puta brže. Od 40. tri agenta rade tri zadatka uporedo, a ti samo odobriš ili odbiješ rezultat; jedan je pogrešan.
- *Kraj:* „By hand 4 · IDE 9 · Air 10", funkcija na kojoj si pao, i jedno pitanje za čoveka sa štanda.
- *Čovek sa štanda:* kartice igrača na iPad-u liče na listu sesija u Air-u. Dodirom na karticu šalje igraču pojačanje, a igrač ga preuzima tako što mu se javi.
- *Zašto je ovo „overkill" koji vredi:* dvadeset mikro-zadataka je obim koji običan tim ne stiže, a za igrača je svaki jedan pokret od pet sekundi. Svaki mikro-zadatak pravi zasebna sesija agenta po istom ugovoru, pa se slab zadatak izbaci bez štete za ostale.

**N-Claude-2 — „Incident!"**

- *Jedna rečenica:* produkcija je pala, i ekipa od dvoje do četvoro viče jedni drugima naredbe, jer tvoj telefon pokazuje naredbu za tuđe dugme.
- *iPad:* „PRODUCTION IS DOWN — grab a crew", QR, i brojač rešenih incidenata.
- *Telefon:* četiri velika dugmeta sa IDE akcijama i naredba za nekog drugog: „Tell someone: RUN TESTS!"
- *Prvi dodir:* svoje dugme, kad ga neko izvikne.

**N-Claude-3 — „Booth Split"**

- *Jedna rečenica:* svakog minuta nova dilema za programere („println or debugger?"), ceo štand glasa jednim dodirom, a traka na iPad-u se vuče na jednu stranu.
- *iPad:* pitanje minuta i traka sa dve boje.
- *Telefon:* ekran podeljen na dve polovine.
- *Prvi dodir:* svoja strana; odmah vidiš podelu i svoj „tip".
- Bolje radi kao sloj na iPad-u između rundi nego kao zasebna igra.

### 2. Tabela bodova

*Zbir = Σ (ocena × težina) / 5. Svoje tri ideje sam bodovao sam, a druga dva modela ih još nisu videla; to je pristrasnost koju treba ispraviti pre izbora.*

| ID | Ideja | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | Zbir | Obrazloženje |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N-Claude-1 | Friday Deploy | 4 | 5 | 4 | 4 | 5 | 5 | 2 | 5 | 84 | Prvi dodir odmah, a potez jeste funkcija alata. Obim je rizik, ali se mikro-zadaci seku jedan po jedan. |
| B1 | Don't Ship That! | 4 | 5 | 3 | 3 | 5 | 3 | 4 | 4 | 77 | Jedan potez, a pravilo je conditional breakpoint. Posle dve runde nema ničeg novog. |
| N-Claude-3 | Booth Split | 4 | 5 | 2 | 5 | 2 | 2 | 5 | 5 | 75 | Jedan potez i tema oko koje se ljudi spore. Nema veštine, pa najbolje radi kao sloj. |
| B3 | Patchfall / Typefall | 4 | 5 | 4 | 2 | 3 | 3 | 4 | 4 | 73 | DR-7 ovaj tip stavlja na prvo mesto. Tipovi su znanje jezika, pa je veza sa alatom slabija. |
| A1 | Bug Dash | 3 | 4 | 3 | 5 | 3 | 3 | 4 | 4 | 72 | Najbolji povod za razgovor među igrama. Čitanje koda na telefonu usporava, i liči na kviz. |
| B4 | Refactor Raid / Refactor Crew | 4 | 4 | 3 | 3 | 4 | 4 | 3 | 4 | 72 | Boss na iPad-u je zajednička tačka za grupu. Izbor između akcija traži čitanje. |
| B5 | Kodee Runner | 5 | 5 | 4 | 1 | 1 | 3 | 4 | 4 | 70 | Jasno i zarazno, ali JetBrains je samo izgled. Nema teme za razgovor. |
| A2 | Kodee Says / IDE Myth Beat | 3 | 3 | 3 | 5 | 3 | 2 | 5 | 4 | 69 | „Čekaj, to ume?" otvara razgovor. Ispadanje traži grupu; sam igrač dobija kviz. |
| B2 | Padajući objekti | 5 | 5 | 3 | 1 | 1 | 2 | 5 | 4 | 67 | Najlakše za razumevanje. Bez veze sa alatom i bez povoda za razgovor. |
| B6 | KodeeClicker | 4 | 5 | 2 | 2 | 3 | 2 | 5 | 4 | 67 | Dodir je jasan, ali za 60 do 120 s nema luka. Spolja izgleda kao kucanje poruke. |
| D3 | Klađenje i berza 2031 | 3 | 4 | 3 | 4 | 2 | 3 | 4 | 3 | 66 | Mišljenja o budućim alatima otvaraju razgovor. Pravila nisu jasna na prvi pogled. |
| N-Claude-2 | Incident! | 5 | 3 | 4 | 2 | 2 | 4 | 2 | 3 | 66 | Vika i smeh privlače najviše. Traži bar dvoje i vezu u realnom vremenu. |
| A4 | Nađi liniju | 2 | 4 | 3 | 4 | 4 | 3 | 3 | 4 | 65 | Inspekcija kao razrešenje je prava veza sa alatom. Čitanje isečka traje duže od pet sekundi. |
| A5 | Pogodi reč iz Kotlina | 2 | 5 | 2 | 4 | 3 | 1 | 5 | 4 | 63 | Kucanje i razmišljanje se spolja ne vide. Dobar povod za pitanje o jeziku. |
| A3 | Dva isečka, jedan izbor | 2 | 4 | 2 | 5 | 3 | 2 | 3 | 4 | 61 | Jaka tema: pregled AI predloga. Dva isečka na telefonu su čitanje, i svaki primer traži proveru. |
| D1 | Dan u JetBrains-u | 2 | 5 | 2 | 4 | 3 | 1 | 4 | 4 | 61 | Vodi ka razgovoru o poslu. Mnogo čitanja, 2 do 4 minuta, malo ponovnog igranja. |
| C1 | Loptice sa moćima | 4 | 3 | 3 | 2 | 2 | 4 | 2 | 3 | 59 | Lepo za gledanje. Igrač malo odlučuje, JetBrains je izgled, a balans i sinhronizacija su rizik. |
| D2 | Planete | 2 | 5 | 2 | 3 | 3 | 2 | 3 | 4 | 58 | Traži predznanje o IDE-jevima i mnogo grafike. Prvi potez je spor. |
| C2 | Choose your fighter | 4 | 3 | 3 | 2 | 1 | 3 | 3 | 3 | 57 | Protivreči poruci Air-a: ti agenti su u Air-u tvoj tim. |
| C3 | Borba u realnom vremenu | 2 | 2 | 5 | 1 | 2 | 5 | 1 | 2 | 50 | Najdublja igra i najveći utisak. Uvod traje duže od pet sekundi; mreža i balans su najrizičniji. |
| D4 | QR lov „Lost Kodees" | 1 | 5 | 3 | 2 | 1 | 2 | 4 | 2 | 50 | Ne vidi se na štandu, i traži nalepnice po sali. |
| C4 | Business Card Battle | 2 | 3 | 2 | 3 | 2 | 2 | 3 | 3 | 49 | Karta je rezultat koji se pokazuje. Sama borba karata je slaba igra. |

### 3. Pet najboljih

**1. N-Claude-1 „Friday Deploy" (84).** To je i moja preporuka za gradnju.

- *Najveći rizik:* mikro-zadatak mora da se razume za sekundu i po, bez čitanja koda. Drugi rizik je obim.
- *Najjeftinija proba koja je obara:* tri mikro-zadatka kao gola stranica na telefonu, za 45 minuta. Troje ljudi van tima, bez ijedne reči objašnjenja. Ako dvoje od troje ne povuče tačan prvi potez za dve sekunde, ili niko sam ne traži još jednu rundu, ideja pada i gradi se B1.
- *Slojevi:* X1 kao tabela po satu sa najbližim rivalom · X6 kao deploy svakog minuta · X7 kao treći čin · pojačanje od čoveka sa štanda · pitanje minuta iz N-Claude-3 na iPad-u.

**2. B1 „Don't Ship That!" (77).** Ulazi u prvu ideju kao njen treći čin.

- *Najveći rizik:* pogrešna izmena mora da se vidi bez čitanja; jedan potez dosadi posle dve runde.
- *Proba:* deset kartica na traci; da li stranac uoči pogrešnu za manje od sekunde.
- *Slojevi:* X1, X7.

**3. N-Claude-3 „Booth Split" (75).**

- *Najveći rizik:* nije igra sa veštinom, pa donosi malo za Gameplay i Technical (zajedno 50%).
- *Proba:* jedno pitanje na laptopu i tri telefona; da li se ljudi oko stola posvađaju.
- *Slojevi:* sam je sloj.

**4. B3 „Patchfall / Typefall" (73).**

- *Najveći rizik:* tipovi su znanje jezika, a ne JetBrains alata; tema lako ostane samo izgled.
- *Proba:* tri kolone i deset pločica; da li stranac zna gde ide prva.
- *Slojevi:* X1, X6 (zajednički boss), X4.

**5. A1 „Bug Dash" i B4 „Refactor Raid" (po 72).**

- *Najveći rizik:* čitanje koda na telefonu, i utisak kviza. DR-7 zakazane runde za grupu stavlja na peto mesto iz istog razloga.
- *Proba:* pet pitanja; koliko sekundi prođe do prvog odgovora, i da li igrač čita ili pogađa.
- *Slojevi:* X1, X5.

**Kako se ovo slaže u jednu igru.** Prva ideja je kostur, a ostale četiri ulaze u nju: B1 je treći čin · boss iz B4 je deploy svakog minuta na iPad-u · „dodirni liniju sa bagom" iz A1 i A4 je jedan od mikro-zadataka · N-Claude-3 je pitanje minuta na iPad-u.

### 4. Lukino pitanje: najveći „overkill" koji ostaje prost za igrača

**Odgovor: širina i dokaz, a ne mreža u realnom vremenu.** Četiri stvari, i svaka se radi u zasebnim sesijama agenata:

1. **Dvadeset mikro-zadataka.** Jedan ugovor (ulaz, ishod, trajanje, seme), pa po jedna sesija agenta za svaki. Isti zadatak mogu da naprave dva agenta, a mi biramo bolji. To je baš ono što kriterijum za Air traži: različiti agenti na različitim delovima, i poređenje rezultata.
2. **Igra koja se može ponoviti do u dodir.** Seme i zapis dodira su cela runda. Server je odigra ponovo i sam izračuna rezultat, pa varanje ne prolazi. Iz istog zapisa dobijamo „duh" protivnika, botove koji igraju prave tuđe runde, i dugme „dodaj 100 igrača" za žiri.
3. **Server se gasi usred runde i ništa se ne gubi.** Telefon igra dalje sam, a rezultat pošalje kad se veza vrati. To je rečenica iz kriterijuma Technical Execution, pokazana uživo.
4. **Sadržaj proveren u pravom IDE-u.** Svaka situacija u igri je stvarna inspekcija ili refaktoring, proveren u našem IntelliJ-u ili WebStorm-u.

**Šta se seče, ovim redom:** treći čin (Air) · „duh" i izazov prijatelju · animacija deploy-a na iPad-u · broj mikro-zadataka, do četiri · podešavanja za operatera. **Ne seče se:** jasan prvi dodir, čuvanje stanja posle restarta, pokretanje jednim dodirom.

**Zašto ne borba u realnom vremenu (C3).** DR-7 i DR-8 je stavljaju u najrizičniju grupu: veza puca kad se telefon zaključa ili promeni mrežu, a uvod traje duže od pet sekundi. Kriterijum Technical Execution traži baš loš Wi-Fi i restart; igra u realnom vremenu to otežava, a igra koja šalje samo rezultat to dobija gotovo besplatno. Uz to nemamo iPhone za probu. Ako tim ipak hoće borbu: bori se protiv sačuvanog sastava prethodnog posetioca, bez veze uživo. Tako se spasavaju i C1 i C2.

### 5. Sporno

- **Sito:** „Kodee Says" sa pozama može da se vrati kao pokret telefona (nagib, tresenje), jer je server pod HTTPS-om. To bi bio pokret koji se vidi spolja, što DR-6 traži. Ne predlažem ga kao jezgro: iOS za senzor traži dozvolu, a iPhone za probu nemamo. Može da bude jedan mikro-zadatak.
- **Težine:** po DR-6 bih podigao M4 (povod za razgovor) sa 15 na 20 i spustio M3 („još jednu") sa 15 na 10, jer puno igranja ne znači puno razgovora. Vrh se tada menja ovako: N-Claude-1 84 · N-Claude-3 78 · B1 77 · A1 74 · B4 72.
- **M1 meri dve stvari:** da li se igra vidi spolja, i da li je prvi potez jasan. Po DR-6 je prva važnija nego što sam mislio. Skoro nijedna ideja sa liste je ne rešava sama; rešava je ono što se dešava oko iPad-a.
- **C2:** u obliku „Air protiv drugih agenata" ne bih ga gradio ni uz visok zbir, zbog postavke.

### 6. Dokaz, pretpostavke, pouzdanost

- **Dokaz:** A: jedan iPad, bez reda, igra služi pažnji i razgovoru, Air je tema (reč organizatora) · 3: DR-6 i DR-7 za sve što piše gore o pažnji, tipu igre i tabeli; DR-8 slabije · 5: sve moje ocene i sama ideja „Friday Deploy". Nivoa 1 nema: niko ništa nije igrao.
- **Pretpostavke:** server je na internetu, a telefoni imaju mobilne podatke ili Wi-Fi · žiri skenira svojim telefonima, verovatno i iPhone-om · na demou mi igramo ljude sa štanda · ekran štanda je prozor browsera na laptopu.
- **Air (15%):** sesije su u terminalu i „Review Code" se ne koristi; to je Lukina odluka (H). Dokaz da smo agente pregledali i usmeravali onda su kapije, krugovi review-a i odbijeni nalazi u `hakaton-stanje`, i poređenje dva agenta na istom mikro-zadatku.
- **iPhone:** nemamo ga, a žiri ga verovatno ima. Do pozajmljenog uređaja proveravamo u WebKit-u kroz Playwright; to nije isto što i Safari na telefonu.
- **Pouzdanost:** visoka da jezgro treba da bude igra za jedan prst koja se vrti na telefonu i šalje samo rezultat, sa temom u samom potezu · srednja da je „Friday Deploy" najbolji kostur · niska za svaki pojedinačan zbir; razlika manja od pet bodova ne znači ništa.
- **Šta bi promenilo preporuku:** proba sa troje ljudi padne → B1 kao jezgro · tim hoće najmanji rizik → B3 sa zajedničkim boss-om · organizatori kažu da Air mora da bude u prvom planu → treći čin postaje cela igra (B1 sa tri trake) · druga dva modela nađu rupu u prvoj ideji koju ja ne vidim.

RECOMMEND_READY 00

## Sinteza preporuka 2 — 00

*Lead: Claude (Fable), 2026-12-05 18:43. Do roka: 17 h 16 min. Sva tri pass fajla imaju „Preporuka 2 — 00" i `RECOMMEND_READY 00`. Zbirove u tuđim tabelama proverio sam na uzorku, po dva reda iz svake; slažu se sa formulom.*

**Tri preporuke, svaka u jednoj rečenici:**

- **Claude, N-Claude-1 „Friday Deploy" (84):** 60 sekundi mikro-zadataka u tri čina: ručno, sa IDE-om, sa agentima u Air-u.
- **GPT, B1 „Don't Ship That!" (89):** traka sa pošiljkama bez ijedne linije koda; kočiš pogrešnu, pa zadaš uslov. Bod iza je njegov N-GPT-1 „Bring Back the Bridge" (88).
- **Gemini, N-Gemini-1 „Air Swarm: Production Meltdown" (93):** kartice prevlačiš levo ili desno, uz IDE i Air moći i zajedničkog boss-a na iPad-u. Sigurnija varijanta je N-Gemini-3 „Merge or Revert!" (87).

### Spojena tabela: 19 ideja sa liste

*Sortirano po proseku. GPT u proseku daje oko 10 bodova više od druga dva modela (72,6 prema 63,5 i 62,6), pa redosled govori više od samog broja.*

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

### Nove ideje

*Svaku je bodovao samo njen autor. Tuđe sam bodovao i ja, ali ne naslepo: video sam autorove ocene.*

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

Moje ocene po merilima (M1–M8): N-Gemini-1: 4 5 4 3 4 5 3 5 = 81 · N-GPT-1: 4 5 3 4 4 4 2 4 = 76 · N-Gemini-3: 3 5 3 5 4 3 4 5 = 78 · N-GPT-2: 3 5 3 4 5 3 2 4 = 72 · N-Gemini-2: 3 5 4 2 2 4 2 3 = 64.

**Autor svoju ideju ocenjuje više.** Moja ocena tuđe nove ideje je za 7 do 17 bodova niža od autorove. Ista korekcija verovatno važi i za moj „Friday Deploy": 84 treba čitati kao sedamdeset i nešto.

### Slaganje

1. **Prva tri mesta sa liste su ista kod sva tri modela:** B1, pa B3 i B4. B1 je prvi kod svih.
2. **Tri glavna predloga su ista igra sa tri lica.** Zajedničko je sve ovo: runda od 45 do 60 s, jedan prst, svako na svom telefonu, isto seme za sve · igrač pregleda ono što ide ka produkciji i zaustavlja pogrešno · moć IDE-a se otključa u toku runde · Air su agenti koji rade uporedo · server sam ponovo odigra rundu i tako proverava rezultat · telefon igra dalje kad veza pukne · iPad pokazuje zajednički trenutak i tabelu po satu · na kraju stoji ono što te je prevarilo, i pitanje za čoveka sa štanda.
3. **Niko ne predlaže igru u realnom vremenu.** C3, C2, C4 i D4 su na dnu kod sva tri. Ako tim hoće borbu, sva tri kažu isto: protiv sačuvanog protivnika, nikad uživo.
4. **Ista najjeftinija proba kod sva tri:** gola stranica na telefonu, troje ljudi, bez objašnjenja; meri se vreme do prvog tačnog poteza.
5. Tabela po satu i „najbliži rival" umesto tabele celog dana. (sva tri)
6. „Kodee Says" sa pokretom telefona prolazi sito, ali ga niko ne stavlja u vrh. (Claude, Gemini)
7. Formati sa čitanjem i kucanjem (A2, A5, D1) su nisko kod sva tri.

### Materijalno neslaganje

1. **Jedan potez do kraja, ili mnogo mikro-zadataka.** GPT i Gemini: jedan potez (kočnica ili levo-desno), uz moći. Claude: dvadeset različitih mikro-zadataka. Njihov argument: raznovrsnost traži da se svaki novi zadatak shvati za sekundu, i svaki je nova prilika za zabunu. Moj: raznovrsnost donosi revanš i najbolje koristi uporedne sesije agenata.
2. **Kako izgleda „pogrešna izmena".** GPT: bez koda, sličica i broj koji se ne slažu. Gemini: kartica sa tri do četiri linije koda. Claude: reči iz koda koje se dodiruju, bez čitanja. Što je više pravog koda, veza sa alatom je jača, a prvi potez sporiji.
3. **C1, loptice sa moćima:** Claude 59, GPT 80, Gemini 70. GPT je ocenio oblik u kom novi igrač ulazi u talas koji već traje.
4. **Težine.** Claude i GPT bi dali više povodu za razgovor (M4). Gemini bi dao više tehničkom utisku (M6) i operateru (M8). Vrh ostaje isti u svakoj varijanti.

**Kako se ovo rešava.** Prvo i drugo su pitanja koja rešava proba, a ne nova rasprava: ili stranac shvati potez za dve sekunde, ili ne shvati. Uz to se ne isključuju: jedan potez je najtanji put, a mikro-zadaci se dodaju kao širina kad jezgro proradi. Treće ne menja izbor. Četvrto je Lukin sud. Unakrsno ispitivanje zato ne predlažem.

### Dokaz koji nedostaje

1. **Nivoa 1 nema.** Niko ništa nije igrao; sve ocene su nivo 5.
2. Nove ideje nisu bodovala sva tri modela. Po pravilu iz „Drugog kruga" to treba uraditi pre izbora; predlažem da to zameni proba prototipa, a odlučuje Luka (pitanje 22).
3. Safari na iPhone-u: uređaja nemamo, a žiri ga verovatno ima.
4. Javni server iz sale: kašnjenje i prekidi nisu mereni.
5. Sadržaj: svaka situacija u igri treba da bude proverena u našem IDE-u.

### Lista za izbor

- **A — „Pregled pre produkcije".** To je B1 i sve oko njega: N-Gemini-1, N-Gemini-3, treći čin N-Claude-1. Igrač jednim prstom pregleda izmene koje idu ka produkciji i zaustavlja pogrešnu. Zatim dobija više agenata uporedo (Air), pa inspekcije IDE-a koje same obeleže sumnjivo. B1 ima prosek 83,0 i prvo mesto kod sva tri modela.
- **B — „Bring Back the Bridge"** (N-GPT-1). Bez koda: kolona Kodee-ja, most, i vraćanje starije verzije jednog dela (Local History). Najlepše za gledanje na iPad-u. Rizik su crtanje nivoa i grafika; Air-a u igri nema. Autor 88, Claude 76.
- **C — „Patchfall" sa zajedničkim boss-om** (B3 i B4). Po DR-7 najsigurniji tip igre. Slabija veza sa alatom i slabiji povod za razgovor. Proseci 79,3 i 79,0.
- **D — Asinhrona arena** (N-Gemini-2, C1). Za tim koji hoće borbu: biraš tri agenta i boriš se protiv sačuvanog tima. Najveći rizik (balans, grafika) i najslabiji povod za razgovor. Autor 81, Claude 64; C1 ima prosek 69,7.

**Preporuka lead-a: A.** Ne zato što je u njoj i moj predlog, nego zato što su do nje nezavisno došla sva tri modela. Redosled izrade:

1. **Jezgro:** jedan potez, 60 s, isto seme, i kraj sa „evo šta te je prevarilo". To je B1, i to je najtanji put.
2. **Poruka:** više agenata uporedo (Air), pa inspekcije IDE-a koje obeleže sumnjivo.
3. **Otpornost:** server ponovo odigra rundu; tabela po satu; zajednički trenutak na iPad-u.
4. **Širina, tu ide „overkill":** još vrsta zadataka (mikro-zadaci iz mog predloga), „duh" rivala, botovi, pojačanje od čoveka sa štanda.

**Lice igre** (neslaganje 2) ne treba birati sada. Prvi task grafa pravi tri gola prototipa prvih dvadeset sekundi, uporedo, u tri sesije agenata: sličice bez koda, kartice sa kodom, i reči koje se dodiruju. Tim ih odigra na svojim telefonima i bira. To je ujedno prvi dokaz nivoa 1, i prvo poređenje agenata za kriterijum Air.

**Odstupam od svoje „Preporuke 2" u jednom:** tamo je kostur bio niz mikro-zadataka, a ovde je jezgro jedan potez, sa mikro-zadacima kao širinom. Razlog: dva modela od tri i DR-7 stavljaju jedan potez ispred, a pravilo dana traži najtanji put prvo.

## Apply 00 — review krug 1

*Lead: Claude (Fable), 2026-12-05 23:55. Do roka: 12 h 4 min. Čitao sam „Review 00 — krug 1" u `gpt-pass.md` (`REVIEW_READY 00 krug 1`). Lukina reč uz kapiju: adresirati samo ono što blokira; bez doterivanja procena vremena i rizika.*

| Nalaz | Težina | Šta sam uradio |
|---|---|---|
| R1 | high | Primenjeno delom: task 01 prvo odlučuje stack i odmah ga javlja tasku 03; kriterijumi taska 07 nad pravim serverom proveravaju se kad 06 isporuči putanje. Rokove nisam menjao (Lukina reč); taj deo je u `Deferred`. |
| R2 | high | Primenjeno: `content/` pripada samo tasku 08 (kartica 04 i indeks); 08 ne čeka 04. |
| R3 | high | Primenjeno: probe sa ljudima van tima su poželjne, a ne uslov (kriterijumi 02.4, 04.6 i 05.10; C1, C2 i C3). To je i ranija Lukina odluka od 14:10. |
| R4 | medium | Primenjeno usput, jer sam C2 već menjao: meri se susret bez pomoći, a prag je polovina. |
| R5 | high | Primenjeno: kad se nešto iseče, kriterijumi koji to traže otpadaju Lukinom odlukom na kartici taska; C3 više ne tvrdi bezuslovnu zabranu izrade posle 09:00. |
| R6 | medium | Odloženo, sa okidačem (`reveal 09` i C3). Ne menja podelu rada. |
| R7 | high | Primenjeno: kaludev objavljuje `main` posle svakog spajanja; task 09 dobija kriterijum 9. |
| R8 | medium | Odloženo, sa okidačem (`reveal 06`). Kriterijum 06.2 se već poziva na odluku taska 01. |

Ništa ne osporavam. Napomena reviewera o C0 (kartice umesto indeksa) je primenjena.

**Prepravka materijalna: ne.** Izmene su uske i idu po predlozima reviewera: vlasništvo jednog foldera, tri kriterijuma iz „mora" u „poželjno", jedno pravilo za sečenje, jedan imenovan vlasnik objave i dve primopredaje. Podela na taskove, redosled, ko vodi i odluke nisu menjani. Svaki child task ima svoj sealed pass, `reveal` i review, gde se kriterijumi čitaju ponovo.

**Zatvaranje:** `Odobrenje grafa:` je prazno, pa task 00 ostaje otvoren i čeka Lukino odobrenje (pitanje 31).
