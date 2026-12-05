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
