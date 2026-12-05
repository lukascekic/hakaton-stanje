**Do roka:** ~23 h 55 min (nedelja, 2026-12-06 12:00).

## Predlog okvira (iz braindumpa)

### Predlog cilja
Izabrati jedan koncept igre za JetBrains konferencijski štand („BoothBait"), definisati najtanji put od početka do kraja i podeliti rad u graf taskova za tročlani tim (Luka, Jana, kaludev), tako da do roka (nedelja, 2026-12-06 12:00) postoji uživo demonstrabilna, otporna igra napravljena u JetBrains Air-u sa ubedljivim Air walkthrough-om i iskustvom za netehničkog operatera.

### Predlog kriterijuma uspeha
1. **Izbor i okvir:** Odobren jedan koncept igre (ne klasičan kviz), jasan JetBrains proizvod i skup njegovih funkcija utkanih u mehaniku, i definisana arhitektura sa jasnim stavom prema offline režimu i oporavku stanja.
2. **Proverljivost po težinama žirija:** Za svih 6 kriterijuma ocenjivanja (Technical Execution 25%, Gameplay & Replayability 25%, Use of JetBrains Air 15%, Operator Experience 15%, Booth Fit & JetBrains Integration 10%, Presentation & Live Demo 10%) postoji konkretan dokaz u grafu taskova — ne samo „radi na primeru".
3. **Graf taskova:** Podela rada za 3 člana sa jasnim `Dira:`, `Radi: svi | sam`, `Vodi:`, prvim taskom kao najtanjim putem od početka do kraja, zasebnim taskom za demo/prezentaciju (sa folderom `prezentacija/` u stanju i prikupljanjem dokaza iz Air sesija) i prepisanim „Pravilima dana" u intake svakog taska i u `decisions.md`.
4. **Spremnost za demo:** Jasan vremenski budžet prezentacije koji pokriva i igru uživo i obavezan JetBrains Air walkthrough (uslov da projekat uopšte bude ocenjen).

### Predlog non-goals
- Praviti dugu samostalnu igru („traditional game jam" kampanja, duboka priča, mnogo nivoa) umesto kratkog, protočnog iskustva za štand.
- Praviti čist multiple-choice kviz bez vizuelne mehanike razumljive sa 10 metara.
- Graditi cloud infrastrukturu, autentifikaciju naloga, bazu na udaljenom serveru ili zavisnost od stabilnog interneta/eksternih plaćenih API-ja u toku partije.
- Ulepšavanje i dodavanje sporednih funkcija pre nego što najtanji put (igra + perzistencija + osnovni operator panel) radi od početka do kraja.
- Lažiranje ili naknadno ponavljanje Air sesija samo radi demoa.
- Šta još svesno izostavljamo po želji tima (npr. podrška za mobilne telefone, zvuk, hardver): `unknown` (odlučuje Luka po izboru pravca).

### Predlog ograničenja
- **Pravila dana** (svih 8 pravila iz `task.md`, uključujući rok nedelja, 2026-12-06 12:00, obavezno prepisati u svaki child task i u `decisions.md`).
- **JetBrains Air je tvrd uslov:** Bez Air walkthrough-a u demou projekat se ne boduje (0 bodova); multi-agent rad, pregled i usmeravanje agenata nose dodatne bodove u okviru 15%.
- **Hardver i okruženje:** Prezentacija ide sa Lukinog laptopa, uživo (snimak samo kao rezerva); bez obezbeđenih licenci i hostinga organizatora; svako u timu radi na svom laptopu u Air-u.
- **Tehnološko znanje tima, raspoloživa oprema (kamera, dodatni ekran, kontroleri), jezik UI-a i prezentacije, i ko drži prezentaciju / proverava rezultat kao žiri:** `unknown` (odlučuje Luka/tim).

---

## Sealed pass — 00

Odluke koje vidim:
1. **Tip interakcije i mreže (najvažnija arhitektonska odluka):** Lokalna offline igra na jednom uređaju/ekranu vs lokalni server/hotspot sa telefonima publike kao kontrolerima (uz offline fallback) vs hibridna/kamera igra vs igra unutar pravog JetBrains IDE-a. Direktno određuje Technical Execution (25% + offline bonus), Gameplay (25%) i rizik pucanja u demou.
2. **Koji JetBrains proizvod i koje konkretne funkcije su srž igre:** Izbor 1 fokusiranog IDE-a (npr. IntelliJ IDEA, WebStorm ili PyCharm) i 5–10 „čekaj, to ume?" mogućnosti koje igrač otkriva kroz igru bez predznanja, umesto površnog brendiranja logotipom.
3. **Šta čini „5-sekundni magnet" sa 10 metara i zašto bi neko gledao i odigrao drugu rundu:** Vizuelna petlja, dužina runde (npr. 60–120 s) i veza sa 24-časovnim persistent stanjem (npr. rang-lista/dnevni rekord/timski izazov).
4. **Opseg i jednostavnost Operator Experience-a (15%):** Kako obezbediti 1-klik pokretanje, bezbedan reset runde i dana, konfiguraciju (ime događaja, težina, nagrade) i statistiku bez ikakvog terminala ili tehničkog znanja.
5. **Strategija za JetBrains Air walkthrough (15% + eliminacioni uslov):** Kako unapred strukturirati podelu rada po agentima (npr. paralelni agenti na nezavisnim modulima + poređenje rezultata + zabeleženo usmeravanje/ispravka greške) i kako to pokazati uživo u kratkom demou.
6. **Tehnološki stack i podela rada za 3 člana:** Izbor tehnologije koju tim već zna da bi najtanji put radio u prvih nekoliko sati, sa minimalnim preklapanjem (`Dira:`) između Luke, Jane i kaludev-a.
7. **Koji od pravaca i ideja članova (na `reveal 00`) ulazi u realizaciju:** Kako objektivno oceniti sopstvene ideje tima po svih 6 težina, bez pristrasnosti prema prvoj ideji.

Najvažnija pretpostavka:
Pretpostavljamo da će žiri igru procenjivati prvenstveno kroz kratku prezentaciju uživo (pretpostavka tima: 3 minuta, sa Lukinog laptopa) u kojoj moraju da stanu i live igra i Air walkthrough — ako umesto toga žiri obilazi stolove i sam igra, ili ako ima više vremena, optimalan izbor između single-screen i multi-phone/fizičke igre se bitno menja.

Najverovatniji način na koji ovo pukne:
Tim potroši prvih 10–14 sati na ambiciozan mehanizam (npr. krhka mreža za telefone preko konferencijskog Wi-Fi-ja, prekompleksan IDE plugin ili previše funkcija), pa u finišu ostane sa igrom koja puca pri restartu/lošoj mreži, sa naknadno „nalepljenim" Operator panelom (15%) i zbrzanim, neubedljivim Air walkthrough-om (eliminacioni uslov + 15%) koji ne staje u 3 minuta — ili napravi još jedan skriveni kviz koji je dosadan za gledanje sa 10 metara.

Jedan test ili provera koji bi to razlikovao:
Dva brza, merljiva testa mnogo pre kraja (npr. oko polovine hakatona, na najtanjem putu): (1) **„Test štanda i operatera"** — neko ko nije pisao kod (član koji nije radio taj deo ili treća osoba na hakatonu) sa isključenim Wi-Fi-jem pokreće igru jednim klikom, igra rundu bez objašnjenja pravila, ubija proces usred rada i ponovo ga diže da proveri očuvanje stanja; (2) **„Test 10 metara i 3 minuta"** — štoperica za kompletan live demo + Air walkthrough sa realnom sesijom, dok neko gleda ekran sa par metara udaljenosti bez zvuka.

Sigurnost (za prethodna dva reda): high

Deep — okidač i razlog, ili "ne":
**Deep** — aktivirana su dva jasna okidača iz mape:
1. **`several reasonable alternatives`** (više smislenih alternativa): postavka je potpuno otvorena po formatu (web/mobilna/desktop/plugin/agent), konceptu igre (organizator potvrdio da „trackovi" nisu obavezni) i izboru JetBrains proizvoda; aktivira **`recommend`** (nezavisne preporuke oba modela, pa sinteza lead-a) pre nego što se fiksira koncept.
2. **`weak oracle · late signal · strong dependence on a user`**: nema skripte ni kvantitativne mere — najmanje 60% ocene (Gameplay 25%, Operator 15%, Booth Fit 10%, Presentation 10%) zavisi od ljudskog utiska žirija, prolaznika i netehničkog operatera, a povratna informacija prirodno stiže prekasno (tek na prezentaciji); aktivira **checkpointe od pet polja**, **rani prototip / proveru sa Lukom** i **checkpoint „prve stvarne upotrebe"** (offline + crash-recovery + test netehničkog operatera + štoperica prezentacije).
*(Dodatno, `fresh or contested external knowledge` važi u blažem obliku za aktuelne mogućnosti JetBrains Air-a i „wow" funkcije novijih verzija IDE-a — dovoljna je ciljana provera zvanične dokumentacije, bez blokiranja.)*

Pitanja za Luku:
- [Gemini] Koji stack (jezici/okviri) sva trojica najbrže i najsigurnije pišete, i koje JetBrains IDE-ove već imate instalirane i koristite? *(Preporuka: uzeti stack koji bar dvoje već odlično zna, npr. TypeScript/web lokalno ili desktop/Python, i IDE koji je već instaliran za Air.)*
- [Gemini] Imate li na licu mesta dodatni hardver (eksterni monitor, web kameru, gamepad/klikere, mobilni hotspot) ili računamo isključivo na jedan laptop? *(Preporuka: projektovati osnovni put da 100% radi na jednom laptopu bez posebnog hardvera, a eksterni ekran/telefoni samo kao nadogradnja ako ima smisla.)*
- [Gemini] Na kom jeziku pravimo UI igre i prezentaciju (engleski ili srpski), i ko od vas troje preuzima ulogu prezentera i „očiju žirija"? *(Preporuka: UI igre na engleskom jer je postavka i JetBrains brend na engleskom, a jedna osoba od starta zadužena za demo task i realnu probu očima žirija.)*
- [Gemini] Da li je za vas prihvatljiv koncept koji potpuno radi offline na jednom računaru (bez telefona publike) ako procenimo da Wi-Fi/hotspot nosi prevelik rizik, ili vam je „telefoni kao kontroleri" prioritet? *(Preporuka: dati prednost garantovanom offline radu na jednom uređaju, ili telefonima isključivo ako lokalni hotspot prođe rani tehnički test u prvih 2 sata i postoji lokalni fallback.)*

---

### Pitanja za organizatora i mentore (sa uslovnim opcijama)

1. **Kako izgleda ocenjivanje: samo prezentacija na bini/projektoru, ili žiri i obilazi stolove da sam proba igru? Ko čini žiri (inženjeri, JetBrains DevRel, netehnički članovi)?**
   - *Ako je samo prezentacija na bini:* prioritet su vizuelni spektakl na projektoru, brz live tok od ≤60 s i čist prikaz Operator panela + Air-a.
   - *Ako žiri fizički igra za stolom:* vredi uložiti u taktilan/multi-player protok i ponovljivost za 2–3 uzastopne runde na licu mesta.
2. **Koliko tačno traje prezentacija, da li Air walkthrough ulazi u to vreme ili ide posebno, i šta tačno mora da se vidi u Air walkthrough-u (otvorene sesije uživo u IDE-u, diff-ovi, pokretanje agenta)?**
   - *Ako je ukupno ≤3 minuta sa sve Air-om:* tok igre u demou mora biti ultra-sažet (≤60 s), a Air prikaz unapred pripremljen kao otvoreni tabovi/sesije u IDE-u koje se prođu za ~45 s.
   - *Ako je 5+ minuta ili ima poseban tehnički pregled:* možemo uživo demonstrirati i simulaciju pada/opravka stanja, offline mod i poređenje više agenata u Air-u.
3. **Šta tačno podrazumeva „bonus za offline režim" — rad bez interneta (bez cloud/LLM poziva) ili i rad bez lokalne Wi-Fi mreže? I da li sala/demo prostor omogućava lokalni Wi-Fi hotspot za telefone publike?**
   - *Ako offline znači i bez Wi-Fi-ja (ili je hotspot nepouzdan u sali):* biramo single-machine offline igru (Pravac A ili C) kao primarni mod.
   - *Ako offline znači samo „bez interneta" a lokalni hotspot/LAN radi:* Pravac B (zajednički ekran + telefoni preko lokalnog servera) ostaje ravnopravan kandidat uz lokalni fallback.
4. **Da li se „5 minutes to play up to a full 24-hour event runtime" odnosi na kratke runde (1–5 min) koje se sabiraju u 24-časovno stanje štanda (rang-lista/događaj), ili se očekuje da jedna partija može da traje 5 minuta?**
   - *Ako su kratke runde (1–3 min) + 24 h persistent tabla/napredak:* idealno spajamo „short rounds, steady throughput" (kriterijum 5) i celodnevnu otpornost (kriterijum 1).
   - *Ako očekuju i dublju 5-minutnu sesiju:* dodajemo jednostavan izbor dužine/težine runde u Operator konfiguraciji.
5. **Logistika (ne blokira izbor, staviti na karticu):** Način predaje rada (repo, zip, forma), kako se potvrđuje prijem i koji je jezik prezentacije.

---

### Teme za deep research

1. **[BLOKIRA izbor koncepta]** Koje konkretne mehanike kratkih igara (1–3 min, ne klasični kvizovi) su se u praksi pokazale najuspešnijim za privlačenje gužve sa 10 metara na konferencijskim štandovima za developere, i koji su najčešći razlozi zašto štand-igre propadaju uživo.
2. **[Ne blokira izbor]** Koje malo poznate ali vizuelno jasne mogućnosti JetBrains IDE-ova (IntelliJ IDEA, WebStorm, PyCharm — refaktorisanja, inspekcije, prečice, postfix/live templates, dataflow) najbrže izazivaju „čekaj, to ume?" reakciju kod studenata bez prethodnog znanja tog IDE-a.
3. **[Ne blokira izbor; blokira samo ako se razmatra Pravac B]** Koje su tehničke zamke i najpouzdaniji obrasci za lokalne offline/LAN crowd igre sa telefonima preko laptop hotspot-a na zagušenim konferencijama (iOS/Android captive portal, WebSocket reconnect, oporavak stanja bez gubitka podataka).
4. **[Ne blokira izbor]** Koji je najefektniji, autentičan multi-agent obrazac u JetBrains Air-u (podela posla među agentima, pregled i usmeravanje, korišćenje IDE alata) koji se može jasno i ubedljivo pokazati za 45–60 sekundi u demou uživo.
5. **[Ne blokira izbor]** Koji su najčešći operativni kvarovi na celodnevnim konferencijskim kioscima kada ih vode netehničke osobe (zaglavljen ekran, slučajno zatvaranje, reset stanja, moderacija imena igrača na velikom ekranu) i koji minimalni Operator UX to pouzdano rešava.

---

### Pravci koje vidim

1. **Pravac A — Offline lokalna „arkadna" igra na jednom velikom ekranu (1–2 igrača za istim uređajem):** Brza vizuelna igra (1–2 min po rundi) u kojoj igrači rešavaju dinamičan developerski problem aktiviranjem stvarnih JetBrains IDE trikova kao „moći", sa stalnom 24-časovnom tablom rekorda i nultom zavisnošću od mreže.
   - *Presuđuje:* Maksimalna pouzdanost za Technical Execution (25% + siguran offline bonus), najjednostavniji 1-klik Operator UX (15%) i nula mrežnog rizika na bini.
2. **Pravac B — Crowd / party igra sa zajedničkim ekranom kao pozornicom i telefonima publike preko QR koda (lokalni server/hotspot + lokalni offline fallback):** Više prolaznika istovremeno ulazi telefonom u kratke runde koje publika prati na velikom ekranu, što prirodno stvara gužvu i razgovor na štandu.
   - *Presuđuje:* Najveći potencijal za Gameplay & Replayability (25%) i Booth Fit (10% — protok više igrača odjednom), ali samo ako lokalni hotspot/offline rad prođe rani test bez pucanja.
3. **Pravac C — Hibridna / „out of the screen" fizička ili kamera-igra na štandu:** Igrači gestovima pred web kamerom ili fizičkim karticama/QR rekvizitima upravljaju igrom na velikom ekranu, stvarajući najjači vizuelni magnet sa 10 metara.
   - *Presuđuje:* Najjači „5-sekundni mamac" u gužvi, ali gubi ako je osvetljenje/kamera nepouzdana ili ako JetBrains integracija ostane veštačka.
4. **Pravac D — Igra ugrađena u pravi JetBrains IDE (plugin ili companion aplikacija koja vozi sandbox IDE uz javni HUD ekran):** Igrači u kratkoj trci sa vremenom izvode stvarna refaktorisanja/inspekcije u pravom IDE-u dok drugi ekran/HUD prikazuje spektakl, tajmer i rang-listu.
   - *Presuđuje:* Najdublja autentičnost za JetBrains integraciju (10%), ali gubi na Operator Experience (15% — težak oporavak IDE-a za netehničku osobu) i čitljivosti sa 10 metara ako HUD nije odvojen i izuzetno jasan.

**Šta ukupno presuđuje između pravaca:** (1) odgovori organizatora o načinu ocenjivanja (bina vs sto) i offline/hotspot uslovima, (2) stack i hardver koji tim već ima, i (3) ravnoteža između garantovane tehničke otpornosti (25% + 15% Operator) i efekta gužve (25% Gameplay) u roku od 24 sata.

SEALED_READY 00
---

## Preporuka — 00

**Do roka:** ~21 h 14 min (nedelja, 2026-12-06 12:00).
*Provera kanonskog dokumenta (Deep): `workflow.md` verzija `0.4.0` poklapa se sa `bootstrap.md` (`0.4.0`).*

### Sažetak preporuke

**Preporuka #1 (glavni izbor): „Refactor Raid: Bug Boss Arena"** — grupna drop-in igra na telefonima (1–30+ igrača) + ugrađen lokalni tastaturni režim na laptopu, gde publika u brzim **15-sekundnim talasima** (ukupna runda 75–90 s, bez ispadanja) suzbija vizuelno očigledne bagove i „AI slop" na zajedničkom ekranu birajući prave **IntelliJ IDEA / WebStorm AST moći** iz verifikovane banke (`DR-3`), uz živu animaciju transformacije koda (pre → posle) i lokalni offline server (`TypeScript + SQLite + WebSocket`).

- **Rezerva / najjednostavniji plan B (ako 20-minutni mrežni test padne ili tim želi čistu 1-uređaj arkadu bez telefona):** **„Patchfall: IDE Edition"** — Janina lokalna Tetris-lite arkada, ali prerađena tako da kolone nisu generički `String/Number/Method` već 3 stvarne IDE akcije + `REJECT (AI Slop)`.
- **Druga alternativa sa telefonima (ako tim želi najbrži kod i fizički humor):** **„Kodee Says" bez kamere** (kaludev + Luka #1), ali sa ozbiljnim rizikom da žiri igru doživi kao kviz.
- **Odbaciti kao glavnu igru:** **„Shortcut Hero: Kodee's Throne"** (`NO-GO` po `DR-4`, plus zahteva veliki ekran i spoljnu tastaturu kojih nema po `luka.md`) i **„Spot the AI Suggestion"** kao samostalnu igru (presporo čitanje koda, samo 2 igrača — ali **ulazi kao jedan tip talasa/kartica** u preporuku #1!).

---

### Alternative i poređenje (trade-offs)

Sve četiri ozbiljne opcije procenjene su prema novim činjenicama koje menjaju sliku u odnosu na ranije beleške članova:
1. **Dva kruga suđenja (`user assertion`, `task.md`):** 1. krug je **žiri za našim stolom** (prolazi 10 timova); 2. krug je prezentacija (~5 min, srpski).
2. **Stvarna oprema (`H`, `luka.md`):** 3 laptopa, 3 telefona, dobra mreža hale — **nema putnog rutera, nema spoljne tastature, na projektor se ne računa**.
3. **Slajd organizatora (`A`/`user assertion`, `Dopuna braindumpa 2`):** Prvi cilj su *„Igre za grupu — Telefoni služe kao kontroleri, a svi prate igru na zajedničkom ekranu"*, ali Luka (`H`, `luka.md`) potvrđuje da ideja bez telefona ostaje ravnopravna ako je bolja.

| Alternativa | Osnovna petlja i koga prima | Trade-off: šta dobija | Trade-off: šta gubi / najveća slabost | Uklapanje u 1. krug (sto, bez projektora) |
|---|---|---|---|---|
| **1. Refactor Raid: Bug Boss Arena** *(PREPORUKA — sinteza DR-1 #1/#6 + DR-3 + Luka #2 + Jana REJECT)* | Zajednički ekran prikazuje „Bug Boss-a" i ogroman, kolor-kodiran blok koda sa jednim očiglednim kvarom/haosom. Svakih 15 s (5–6 talasa = ~90 s, bez eliminacije) svi telefoni biraju **1 od 2–3 ogromna dugmeta** (npr. `⚡ ALT+ENTER`, `✂️ EXTRACT METHOD`, `🚨 REJECT AI SLOP`). Tačan izbor okida **animiranu AST transformaciju koda** (12 linija se sabija u 1, string bukne u bojama sintakse, crveni bug nestaje) i skida HP Boss-u (ili gura tug-of-war bar). Na kraju: MVP runde, lični niz (prag za nalepnicu) i kartica „3 IDE poteza koje si video". Radi i direktno tastaturom na laptopu (`1/2/3`). | • Najbolji balans **svih 6 kriterijuma**: grupni telefoni + offline server/SQLite (`25%`) + drop-in svakih 15 s bez ispadanja (`25%`) + stvarni AST efekti iz IntelliJ/WebStorm-a (`10%`).<br>• **Rešava sve 4 slomljene tačke iz DR-4:** nema presretanja prečica, nema javne treme (greške su privatne na telefonu), nema zagušenja na 1 stanici, nema propalog 45s klađenja.<br>• U 1. krugu žiriju dajemo u ruke naše **3 već povezana telefona** (0 sekundi QR trenja!), plus uživo `kill -9` + `Add 50 bots`. | • Mora pažljivo da se dizajnira vizuelni prikaz transformacije da **ne zaliči na kviz** (rešenje: vizuelni problem bez čitanja teksta, animirani HP/tug-of-war i tajming/kombo ritam).<br>• Traži 20-min mrežni test na licu mesta (Wi-Fi hale vs Windows hotspot) da bi telefoni radili pouzdano. | **Odlično:** laptop je Arena, žiri uzima 2–3 spremna telefona (ili pritiska `1/2/3` ako mreža padne); za 90 s vidi celu igru, otpornost i IDE transformacije. |
| **2. Patchfall: IDE Edition** *(Jana + Luka #3/#4, uz zamenu kolona)* | Lokalna Tetris-lite arkada (30–45 s) na jednom laptopu: padajuće kod-kartice usmeravaju se levo/desno u 3 kolone + crvenu `REJECT` zonu za AI bugove; kombo, bug-metar, lokalni rekord. *(U odnosu na Janin original, kolone `String/Number/Method` se menjaju u konkretne IDE akcije/inspekcije da JetBrains veza ne bi bila spoljna.)* | • **Nula utiska kviza** — trenutna arkadna prepoznatljivost (<3 s) čak i na malom ekranu.<br>• **Nula mrežnog rizika:** 100% lokalno na 1 laptopu, bez hotspot/iOS/Android zamki (`DR-2`).<br>• Najmanji obim koda i sadržaja (15–30 kartica). | • **Samo 1 igrač odjednom:** protok ~23% od 500 studenata, redovi i isključivanje grupa od 2–5 ljudi (`DR-4`, CHI 2012).<br>• **Slabiji dokaz za `25% Technical Execution`:** nema stvarnog „bad Wi-Fi" i više klijenata (samo `kill -9` + lokalni fajl).<br>• Ne gađa #1 cilj sa slajda organizatora (grupna igra sa telefonima). | **Vrlo dobro** za samu igru (odmah radi za stolom), ali slabije pokazuje otpornost na mrežu/gužvu u poređenju sa Alt 1. |
| **3. Kodee Says sa tronom i klađenjem** *(Luka #1 + kaludev `Tri igre`, bez kamere)* | Grupna eliminaciona igra na telefonima: Kodee izbacuje tvrdnju o JetBrains-u (+ „AI runda"), igrači u 5 s biraju `PRAVI / IZMIŠLJEN` (i opciono dižu ruke / čučnu), uz zamku „Kodee kaže". Ko pogreši ispada i može da se kladi da li šampion/Kodee opstaje. | • Prihvata 1–30+ igrača, deli isti otporan LAN+SQLite server kao Alt 1.<br>• Radi bez velikog ekrana (tekst je na telefonu).<br>• Visoka energija **ako** publika stvarno radi poze. | • **Najveći rizik „utiska kviza"**: bez poza (ili za stolom pred žirijem!) svodi se na 50/50 Tačno/Netačno kviz — direktno protiv uputstva postavke (*„not just quizzes"*).<br>• **Rana eliminacija:** ko pogreši u 10. sekundi samo gleda; dodavanje klađenja uvodi drugu mehaniku.<br>• **Težak sadržaj:** traži 80–100+ tvrdnji; bez vizuelnog prikaza koda učenje je površno.<br>• Fizički gestovi pred strancima imaju visok otpor (33% komfora, `DR-4`). | **Srednje:** žiri za stolom verovatno neće čučati; bez toga deluje kao brzi Kahoot. |
| **4. Shortcut Hero: Kodee's Throne** *(kaludev #1)* **ili samostalni Spot the AI** *(Luka #2)* | Ritmičko hvatanje stvarnih IntelliJ prečica na tastaturi + duh šampiona + klađenje publike (`Shortcut Hero`); ili 1v1 čitanje 3–6 linija koda na tastaturi (`Spot the AI`). | • `Shortcut Hero`: najdirektnija mišićna memorija prečica ako imaš veliki ekran i US tastaturu.<br>• `Spot the AI`: aktuelna AI tema, dobar narativ „IDE hvata AI greške". | • **`Shortcut Hero` je oboren u `DR-4` (4/6 elemenata `BROKEN`):** browser/OS presreću prečice (`Ctrl+W`, `Ctrl+Alt+L`, `Esc`), ISO tastature lome simbole, 29,1% ne koristi VS Code / 24,3% IntelliJ, javni pritisak obara tačnost >50%, QR klađenje traje 25–46 s u rundi od 45 s, a **bez velikog ekrana i spoljne tastature ne radi**.<br>• **`Spot the AI` samostalno:** čitanje koda ne radi sa 10 m, samo 2 igrača, odbija početnike. | **Loše / neizvodljivo** za `Shortcut Hero` bez velikog ekrana; za `Spot the AI` usko (zato ulazi samo kao kategorija talasa u Alt 1). |

#### Preporuka za stack i mrežu (lako izvodljivo u ~20 h sa 3 člana u Air-u)

- **Stack: TypeScript (Node.js ili Bun) + SQLite (`WAL`, `synchronous=FULL`) + WebSocket (`ws`) + čist lokalni HTML/CSS/TS klijent bez ikakvih spoljnih CDN-ova.**
  - *Zašto NE Rust (`luka.md` #5) i NE Kotlin+Ktor (`kaludev`):* Za 50 lokalnih WebSocket konekcija Node/Bun troši <1% CPU, pa Rust ne donosi merljivu prednost u igri, a usporava iteraciju agenata (kompilacija, async/borrowing) i razdvaja jezik backenda od frontenda. Kotlin+Ktor je tematski simpatičan za JetBrains, ali Gradle + neproveren `jpackage` nose veći rizik pakovanja od jednog TypeScript monorepoa koji oba naša IDE-a (WebStorm + IntelliJ IDEA) savršeno podržavaju.
- **Mrežna topologija bez putnog rutera (prilagođeno `luka.md` + `DR-2`):**
  - Nemamo putni ruter, pa imamo **dve putanje koje testiramo u prvih 20 minuta**: (a) Wi-Fi hale (ako nema client isolation — najbrži ulaz za publiku jer su već na mreži) i (b) **Windows 11 Mobile Hotspot sa Lukinog laptopa bez interneta** (podržava ~8–10 telefona po `DR-2`, više nego dovoljno za 3–6 telefona za stolom, dok 50 istovremenih klijenata za test/demo simulira ugrađeni `"Add 50 Bots"` generator).
  - **Čist HTTP + `ws://` na LAN IP-u** (bez self-signed HTTPS upozorenja, bez zavisnosti od `.local` mDNS-a, bez API-ja koji traže secure context poput kamere/žiroskopa — sve po `DR-2`).
  - **Ugrađen 0-network fallback:** Ako oba mrežna puta zakažu na tuđim telefonima, isti server na `http://localhost` nudi trenutan 1–2 player tastaturni režim + simulirane botove.

---

### Dokazi sa nivoima

| Tvrdnja / nalaz | Izvor | Nivo dokaza | Napomena o ograničenju |
|---|---|---|---|
| Kriterijumi i težine (Tech 25%, Gameplay 25%, Air 15% + obavezan walkthrough, Operator 15%, Booth/JB 10%, Demo 10%); „not just quizzes"; bonus za offline | Postavka u `task.md` | **A** | Kontrakt izazova; u 2. dopuni slajd organizatora stavlja grupnu igru sa telefonima na 1. mesto (`user assertion`). |
| Dva kruga ocenjivanja (1. za stolom → top 10, 2. prezentacija ~5 min, srpski); publika tech studenti | Odgovori organizatora (`task.md`, `Relayed human input`) | **A / user assertion** | Preneto od organizatora; detalji šta tačno ide u Air walkthrough ostaju `unknown`. |
| Oprema: 3 laptopa, 3 telefona, dobra mreža, bez dodatnog hardvera i projektora; telefoni nisu obavezni; UI engleski; bez ličnih podataka (samo nadimak) | `luka.md` | **H** | Lukine vrednosne odluke i stvarni popis opreme. |
| Najotpornije grupne mehanike za 2–30 telefona bez voditelja su binarni izbor / tug-of-war i kratki 20–45 s talasi sa jednim velikim dugmetom; nema dokaza da jedna mehanika kauzalno pobeđuje sve ostale; izbegavati virtuelne džojstike, slobodan tekst i duge lobije | `research/dr-1-izvestaj.md` (Jackbox, AirConsole, HCI honeypot studije) | **3** | Nezavisno istraživanje (nije još lokalno provereno); nema kontrolisane A/B studije konverzije na štandu. |
| Wi-Fi hale često ima client isolation; Windows hotspot ima istorijski limit ~3–10 klijenata; običan LAN HTTP nema secure context (nema kamere/SW/motion); Android 17 Chrome ima local-IP permisiju; SQLite WAL + `resumeToken` + `clientActionSeq` + full snapshot rešava `kill -9` i duple akcije | `research/dr-2-izvestaj.md` (Apple/Android/Chrome/MDN/SQLite/Socket.IO doks) | **3** | Zahteva 20-minutni lokalni test na 3 stvarna telefona i Lukinom laptopu da pređe na **nivo 1**. |
| 39 verifikovanih IntelliJ IDEA / WebStorm mogućnosti (2025.3–2026.3), od kojih 34 daju jasnu vizuelnu promenu za <5 s bez čitanja koda (3 arhetipa: Structural Collapse/Wrap, Multi-Site Flash, Semantic Color Shift); paziti na licence (Unified IDEA, besplatan WebStorm, AI Pro nije u Student Pack-u) i OS konflikte prečica | `research/dr-3-izvestaj.md` (zvanična JB dokumentacija 2026) | **3** | Odabranih 12–18 poteza moraju se jednom proveriti u našem IntelliJ/WebStorm-u (da postanu **nivo 2/1**). |
| `Shortcut Hero` pada na 4/6 elemenata (browser/OS presretanje prečica, ISO tastature, 29,1% ne-VS Code / 24,3% IntelliJ, >50% pad tačnosti CS studenata pod pogledom publike, 25–46 s QR klađenje u 45 s rundi, solo protok ~23%, RCT N=427 pokazuje da apsolutne tabele demotivišu početnike/introverte) | `research/dr-4-izvestaj.md` (ESEC/FSE, PerDis 2026, SO 2026, Pickal 2026, MDN) | **3** | Deo studija je iz susednih domena (intervjui, učionice, Twitch); brojke protoka su matematički model. |
| Ponderisane ocene 87/100 (`Shortcut Hero`), 84,5/100 (`Patchfall`), 83,5/100 (`Kodee Says`) | `ideje-clanova-kaludev.md`, `Tri igre...`, `ideje-clanova-jana.md` | **5** | Autorske procene pre prototipa; ništa nije izmereno na uređajima. |

---

### Rizici i ublažavanje

1. **Rizik da „Refactor Raid" ipak zaliči na kviz sa 3 dugmeta (Visok — pogađa Gameplay 25%):**
   - *Ublažavanje:* (a) Nema tekstualnih pitanja — na ekranu je **vizuelni kod + vizuelni kvar/haos** (crveni bag, ogromni blok, jednobojni SQL, loš AI diff); (b) dugmad su **moći/akcije sa ikonom**, ne rečenice; (c) uvesti **ritam i fizičku tenziju** — ili brzi **Power-Tap bonus** posle tačne moći da publika zajednički „razbije" Bug Boss-a, ili kratku **„Boss Fakeout" / „AI Trap"** dinamiku; (d) svaka akcija odmah pokreće krupnu, zadovoljavajuću **animaciju stvarne AST promene** (blok se sabije, boje eksplodiraju, HP bar pada).
2. **Mreža hale blokira telefon → laptop (`client isolation`) ili hotspot puca na iOS/Android telefonima (Visok — pogađa Tech 25% i Demo 10%):**
   - *Ublažavanje:* **Obavezan 20-minutni test (nivo 1) pre pisanja igre** na Lukinom laptopu + 3 stvarna telefona (Wi-Fi hale + offline Windows hotspot sa uključenim mobilnim podacima). Pored toga, igra od prvog commita ima **lokalni tastaturni režim (`1/2/3`)** i **3 naša telefona unapred povezana za 1. krug**.
3. **Širenje obima u preostalih ~21 h (Visok — pogađa sve):**
   - *Ublažavanje:* Najtanji put (1. task izrade) pravi samo: 1 server + SQLite snapshot/idempotentnost + 1 Arena ekran + 1 telefonski ekran sa 3 dugmeta + 6 verifikovanih kartica + osnovni `/admin` reset. Tek kad to prođe `kill -9` i 3 telefona, dodaju se preostale kartice (do 15–18), animacije, `Add 50 Bots`, konfiguracija nagrada/događaja i polish.
4. **Neautentičan ili prekratak Air walkthrough (Kritičan — eliminacioni uslov + 15%):**
   - *Ublažavanje:* Od 1. taska izrade svako radi u **odvojenom Git worktree-u u Air-u**, beleži se bar 1 stvarna odbačena/ispravljena izmena agenta i bar 1 poređenje dva agenta na istom modulu, a bar jedna cela sesija je sačuvana na Lukinom laptopu (spremna već za 1. krug za stolom).
5. **Čitljivost na 15" laptopu u 1. krugu (Srednji — pogađa Booth Fit 10% i Gameplay 25%):**
   - *Ublažavanje:* Krupna tipografija (najviše 4–6 linija stilizovanog koda po kartici, ogromni vizuelni blokovi u bojama po `DR-3` arhetipovima, bez sitnih tabela); provera sa 3–5 metara na samom laptopu čim najtanji put proradi.

---

### Pretpostavke

1. **Lukin laptop može da pokrene lokalni server na slobodnom portu i da primi bar 3 telefona** (bilo preko Wi-Fi-ja hale, bilo preko Windows 11 Mobile Hotspot-a) — *neprovereno, proverava se u prvih 20 minuta izrade (nivo 1)*.
2. **Žiri u 1. krugu za stolom ima ~3–5 minuta** i spreman je da uzme ponuđen telefon u ruku (ili klikne na laptopu) na 60–90 s, plus da pogleda `kill -9` oporavak, `/admin` panel i sačuvane Air sesije.
3. **12–18 pažljivo izabranih AST/AI kartica iz `DR-3`** (mešavina language-agnostic + Java/Kotlin + JS/TS/React + 4–5 „AI Ship vs. IDE Catch" kartica) dovoljno je da runde od 5–6 talasa budu raznovrsne i bez ponavljanja tokom celog ocenjivanja.
4. **Svi članovi tima mogu brzo i pouzdano da vode agente nad TypeScript + SQLite + WebSocket kodom** u WebStorm-u / IntelliJ IDEA sa Air-om (Luka je potvrdio da stack nije ograničenje, `luka.md`).
5. **Nema potrebe za kamerom, mikrofonom ni zvukom** da bi igra bila jasna i uzbudljiva u bučnoj sali (vizuelno-prvi dizajn, zvuk opcionalan).

---

### Sigurnost (Confidence)

- **Za odbacivanje `Shortcut Hero`-a i samostalnog `Spot the AI`-a:** **High** (konvergentni dokazi nivoa 3 iz `DR-4` + tvrda činjenica nivoa `H` da nemamo veliki ekran ni spoljnu tastaturu).
- **Za izbor `Refactor Raid: Bug Boss Arena` (Alt 1) ispred `Kodee Says` (Alt 3) i `Patchfall` (Alt 2):** **Medium-High** — jasno pobeđuje po ukupnoj pokrivenosti svih 6 kriterijuma i nalaza iz `DR-1`–`DR-4`, ali ostaju dve neizmerene stvari dok ih ne probamo uživo: (a) da li je vizuelna mehanika dovoljno „igra" a ne „kviz" u očima prolaznika, i (b) kako se tačno ponašaju 3 telefona na mreži hale / hotspotu bez rutera.

---

### Šta bi promenilo moju preporuku

1. **Ako 20-minutni lokalni test mreže (nivo 1) pokaže da ni Wi-Fi hale (client isolation) ni Windows hotspot bez interneta ne mogu pouzdano da povežu sva 3 telefona za <15 s:** momentalno prelazimo na **Alternativu 2 (`Patchfall: IDE Edition`)** — čista lokalna arkada bez mreže, sa 3 stvarne IDE akcije + `REJECT` kolonom, bez gubljenja vremena na mrežne zakrpe.
2. **Ako tim (Luka, Jana, kaludev) pri pregledu proceni da želi maksimalno opipljiv arkadni „game feel" bez ikakvog rizika od poređenja sa kvizom, i svesno prihvata manji fokus na telefone:** biramo **Alternativu 2 (`Patchfall: IDE Edition`)**, a po želji kasnije dodajemo samo jednostavan telefonski „Crowd Boost / Vote Next Difficulty" sloj.
3. **Ako organizator potvrdi da u oba kruga postoji veliki ekran i da je grupno učestvovanje cele publike (20+ telefona istovremeno) presudno, a tim želi fizički spektakl bez animacija koda:** **Alternativa 3 (`Kodee Says` bez eliminacije na 1. pitanju + vizuelni IDE reveal)** postaje ravnopravan kandidat.
4. **Ako tim u prvih 30 min potvrdi da preferira Kotlin + Ktor umesto TypeScript-a** (zbog dodatnog poena kod JetBrains žirija) i bez muke podigne walking skeleton sa jednim klikom za pokretanje: arhitektura i igra ostaju iste (Alt 1), menja se samo serverski stack.

RECOMMEND_READY 00
---

## Preporuka 2 — 00

**Do roka:** ~17 h 34 min (nedelja, 2026-12-06 12:00).

### 1. Nove ideje

#### `N-Gemini-1` — Air Swarm: Production Meltdown *(odgovor na „overkill"; spoj B1 + B3 + B4/DR-7 Async Boss + Ghost Replay + Anti-Cheat)*
- **Jedna rečenica:** Jednoprstna 60-sekundna arkada sortiranja/zaustavljanja dolazećih izmena na zajedničkom satnom seed-u gde prave IntelliJ/WebStorm moći (`Alt+Enter`, `Extract Method`) i „Air Swarm" (3 paralelna AI agenta) čiste haos, dok svi telefoni asinhrono ruše zajedničkog „Legacy Monolith" Boss-a na iPad-u uz živi *ghost replay* najboljeg igrača, serversku anti-cheat re-simulaciju i offline PWA režim.
- **Prvih deset sekundi:**
  - *Na iPad-u:* Auto-play živi *ghost replay* trenutnog #1 igrača u 60 FPS, ogroman animirani HP bar „Legacy Monolith Boss-a" koji varniči na svaki pristigli udarac igrača, satni Top 5 i krupan natpis „STOP THE BUGS IN 60s" sa jednim QR kodom.
  - *Na telefonu:* Za <2 s bez prijave otvara se vertikalna traka koda sa prvom sporom, kolor-kodiranom karticom (`🚨 Null Bug` ili `✅ Clean Refactor`), velikim oznakama `⬅ REJECT` / `SHIP ➡` i dugmetom `⚡ IDE / AIR` u zoni palca.
  - *Prvi dodir:* Jedan svajp palcem ulevo odbacuje crveni bug, telefon zavibrira/blesne „SAVED PROD! +100", HP traka Boss-a padne i odmah kreće sledeća kartica.

#### `N-Gemini-2` — Air Clash: Async Agent Arena *(alternativni „overkill" za Lukinu Clash/Ballthing viziju; spoj C1 + C3 + asinhroni snapshot PvP iz DR-7)*
- **Jedna rečenica:** Asinhrona 60 FPS „auto-arena" sa dve trake gde igrač za 10 sekundi izabere 3 JetBrains Air agenta/IDE moći (`Claude`, `Codex`, `Junie` + `Alt+Enter Shield`) i jednim dodirom okida ultimativni **Air Sync** protiv snimljenog tima prethodnog posetioca ili Kodee Boss-a, bez real-time mrežnog laga i bez čekanja protivnika.
- **Prvih deset sekundi:**
  - *Na iPad-u:* Šarena 60 FPS bitka dve ekipe agenata/kula (Air Squad vs. Bug Swarm) sa efektima sudara, satnim šampionom i jednim QR kodom „BUILD YOUR AI SQUAD IN 10s".
  - *Na telefonu:* Tri velika vizuelna slota za izbor tima (ikonice agenata i IDE moći, bez zidova teksta) plus veliko dugme `⚡ QUICK FIGHT` za trenutni ulazak jednim dodirom.
  - *Prvi dodir:* Igrač tapne 3 ikone (ili `QUICK FIGHT`), bitka odmah kreće na dve trake, a u toku 45 s jednim palcem u pravom trenutku aktivira `⚡ AIR OVERDRIVE` talas.

#### `N-Gemini-3` — Merge or Revert! *(maksimalan povod za razgovor + najveća sigurnost izrade; spoj B1 + A3 + DR-6 pravilo #1)*
- **Jedna rečenica:** Brza 45-sekundna „Tinder za Pull Request-ove" igra gde palcem svajpuješ vizuelno jasne kod/AI kartice (`⬅ REVERT` / `MERGE ➡`), koristiš ograničeni `⚡ ALT+ENTER` X-Ray koji kao IntelliJ inspekcija pali crveno podvlačenje, i na kraju dobijaš duhovit „Dev profil" plus jedan konkretan kod koji te je prevario kao direktan povod za razgovor na štandu.
- **Prvih deset sekundi:**
  - *Na iPad-u:* Veliki „PROD STABILITY" merač koji skače uživo kako svi posetioci svajpuju, poslednjih 5 duhovitih profila (*„Friday Deployer"*, *„10x Inspector"*) i QR „MERGE OR REVERT? 45s".
  - *Na telefonu:* Odmah stoji prva krupna kartica (3–4 linije koda sa jasnom vizuelnom greškom ili čistim refaktorom) i dole dugme `⚡ ALT+ENTER X-RAY`.
  - *Prvi dodir:* Jedan svajp levo ili desno odmah daje „BUG CAUGHT!" ili „MERGED!", menja globalni merač i izvlači sledeću karticu.

---

### 2. Tabela bodova

*Formula: `Zbir = Σ (ocena × težina) / 5 = 4·M1 + 3·M2 + 3·M3 + 3·M4 + 2·M5 + 2·M6 + 2·M7 + 1·M8` (maks. 100).*

| ID | Ideja | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | Zbir | Obrazloženje |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A1 | Bug Dash | 3 | 3 | 3 | 4 | 3 | 3 | 4 | 4 | 66 | Čitanje koda na telefonu je sporo; live trka traži čekanje, ali greška u kodu lepo otvara razgovor. |
| A2 | Kodee Says / IDE Myth Beat | 2 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 53 | Bez poza (pale na S1) liči na 50/50 kviz sa ranim ispadanjem i skupom bankom tvrdnji. |
| A3 | Dva isečka, jedan izbor | 2 | 4 | 3 | 4 | 4 | 3 | 4 | 4 | 67 | Jak povod za razgovor („zašto je AI pogrešio?"), ali čitanje dva isečka koči prvih pet sekundi. |
| A4 | Nađi liniju | 2 | 4 | 3 | 4 | 4 | 3 | 3 | 4 | 65 | Autentičan osećaj debuggera i tema za štand, ali sitne linije koda ne rade za palac ni daljinu. |
| A5 | Pogodi reč iz Kotlina | 2 | 4 | 3 | 3 | 2 | 2 | 5 | 4 | 60 | Kucanje na telefonu u stajanju je nezgodno; tiho razmišljanje ne privlači prolaznike i tehnički je skromno. |
| B1 | Don't Ship That! | 4 | 4 | 4 | 4 | 5 | 4 | 4 | 5 | 83 | Jedan palac, instant akcija, conditional breakpoint je suština mehanike; traži vizuelan bag bez čitanja koda. |
| B2 | Padajući objekti | 4 | 5 | 3 | 2 | 2 | 3 | 5 | 4 | 70 | Trenutno jasno jednim prstom i sigurno za izradu, ali previše generički refleks bez pravog povoda za razgovor. |
| B3 | Patchfall / Typefall | 4 | 5 | 5 | 3 | 3 | 4 | 4 | 4 | 81 | Najjači arkadni žanr za revanš jednim palcem (DR-7); JetBrains mehanika i razgovor traže bolju zamenu kolona. |
| B4 | Refactor Raid / Refactor Crew | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 80 | Zajednički Bug Boss na iPad-u stvara gužvu i saradnju; paziti da talasi ne zaliče na kviz. |
| B5 | Kodee Runner | 4 | 5 | 4 | 1 | 1 | 3 | 4 | 4 | 66 | Brz ulaz i zabavan revanš uz duhove, ali čist kozmetički skin bez IDE mehanike i teme za razgovor. |
| B6 | KodeeClicker | 3 | 4 | 2 | 2 | 2 | 2 | 5 | 3 | 57 | Plitka kriva u 90 s, nevidljivo tapkanje sa strane (DR-6) i slabo koristi tehničku snagu tima. |
| C1 | Loptice sa moćima | 4 | 3 | 4 | 3 | 3 | 4 | 3 | 4 | 70 | Fizika sudara privlači pogled na iPad-u, ali pasivno gledanje ili pitanja pre borbe kvare prvih 10 s. |
| C2 | Choose your fighter | 3 | 2 | 3 | 2 | 2 | 3 | 2 | 3 | 50 | Suprotno ulozi Air-a (agenti su tvoj tim, ne protivnici); 1v1 borba pravi red i rizičan balans. |
| C3 | Borba u realnom vremenu | 3 | 1 | 4 | 2 | 2 | 3 | 1 | 2 | 47 | Real-time 1v1 puca na lošem Wi-Fi-ju i sa jednim igračem (DR-7/DR-8); ekstreman rizik izrade i učenja. |
| C4 | Business Card Battle | 2 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 54 | Kviz pre borbe ubija prvih 15 sekundi, a borba kartama je nejasna prolazniku kod iPad-a. |
| D1 | Dan u JetBrains-u | 1 | 5 | 2 | 4 | 3 | 2 | 3 | 3 | 56 | Dobar uvod u priču o firmi, ali previše čitanja na telefonu bez spektakla i želje za revanšom. |
| D2 | Planete | 3 | 4 | 2 | 4 | 3 | 3 | 3 | 3 | 63 | Simpatična mapa JetBrains alata kao povod za razgovor, ali slaba motivacija za drugu rundu. |
| D3 | Klađenje i berza 2031 | 2 | 4 | 3 | 4 | 2 | 3 | 3 | 3 | 60 | Zanimljiva tema za razgovor, ali pravila berze nisu jasna za 5 s i klađenje zamire bez mase. |
| D4 | QR lov „Lost Kodees" | 1 | 5 | 2 | 2 | 1 | 2 | 2 | 1 | 42 | Odvodi ljude od štanda umesto ka razgovoru, traži nalepnice po sali i loše se pokazuje za stolom. |
| N-Gemini-1 | Air Swarm: Production Meltdown | 5 | 5 | 5 | 4 | 5 | 5 | 3 | 5 | 93 | Pametni overkill: 1 palac svajp, IDE/Air moći, ghost replay, async Boss, anti-cheat i offline PWA. |
| N-Gemini-2 | Air Clash: Async Agent Arena | 4 | 5 | 4 | 4 | 4 | 5 | 2 | 4 | 81 | Asinhrona 2-trake bitka Air agenata protiv snimljenih timova; čuva Clash magiju bez real-time mrežnog rizika. |
| N-Gemini-3 | Merge or Revert! | 4 | 5 | 4 | 5 | 4 | 3 | 5 | 5 | 87 | Tinder-svajp za PR/AI kartice sa Alt+Enter X-Ray otkrivanjem i Dev profilom; najjači razgovor i najmanji rizik. |

---

### 3. Pet najboljih

1. **`N-Gemini-1` — Air Swarm: Production Meltdown (`93`)**
   - **Najveći rizik:** Širenje obima — pokušaj da se istovremeno ispeglaju ghost replay, Boss, anti-cheat i offline PWA pa da osnovni „game feel" svajpa/trake ostane krut ili da kartice ne budu vizuelno čitljive za <2 s bez čitanja koda.
   - **Najjeftinija proba koja bi je oborila:** U prvoj iteraciji (samo lokalna traka + 8 kartica na telefonu, bez servera) dati telefon 3 osobe van tima bez ijedne reči i meriti vreme do prvog ispravnog svajpa; ako >1 osoba zastane da čita tekst ili ne razume šta je bug za <5 s, vizuelni dizajn kartica pada i mora se svesti na čistije simbole/boje.
   - **Slojevi X koje bih dodao:** **X1** (satna tabela + „gap to next rank" na iPad-u, ne celodnevna nedostižna), **X6** (asinhroni Community Boss talasi koji se resetuju kad Boss padne), **X7** (Air Swarm kao najjača moć koja na 5 s pozove 3 paralelna agenta da počiste traku).

2. **`N-Gemini-3` — Merge or Revert! (`87`)**
   - **Najveći rizik:** Zamor od čitanja i „utisak kviza" — ako kartice imaju previše koda (čitanje na telefonu je ~2× sporije po DR-7), igra gubi arkadni ritam i izgleda kao tihi kviz gde svako gleda u svoj telefon bez socijalne vidljivosti (DR-6).
   - **Najjeftinija proba koja bi je oborila:** Napraviti 10 statičnih kartica u browseru na telefonu, pokrenuti 45 s tajmer sa 3 kolege i posmatrati sa 3 m: ako niko ne reaguje naglas niti pita „čekaj, zašto je ovo bio bug?", povod za razgovor (M4) i vidljivost (M1) nisu dovoljni.
   - **Slojevi X koje bih dodao:** **X1** (satna tabela + „poslednjih 5 Dev profila" na iPad-u kao mamac za razgovor), **X7** (`Air Review` pojačanje koje za jednu karticu upoređuje 2 agenta i pokazuje zašto je jedan halucinirao).

3. **`B1` — Don't Ship That! (`83`)**
   - **Najveći rizik:** Mehanika „zadaj pravilo (conditional breakpoint)" u drugoj fazi runde može biti nejasna za <5 s na malom ekranu telefona ako izbor pravila zahteva čitanje složenih uslova umesto 2–3 krupne ikone.
   - **Najjeftinija proba koja bi je oborila:** Nacrtati ekran prelaza iz ručnog `STOP` tastera u „postavi uslov" i testirati na 3 osobe bez objašnjenja: ako ne znaju šta da dodirnu za <5 s, uslov mora biti jednostavan vizuelni filter (npr. „Auto-stop: sve crveno / `null`").
   - **Slojevi X koje bih dodao:** **X1** (satna tabela sa najbližim rivalom), **X6** (zajednički brojač „Spasenih produkcija danas" na iPad-u), **X7** (Air režim koji automatski dodaje drugu inspekciju paralelno).

4. **`B3` — Patchfall / Typefall (`81`)**
   - **Najveći rizik:** Da kolone ostanu generički tipovi (`String/Number/Method`) bez prave JetBrains veze („čokoladirani brokoli", DR-7), i da na telefonu sa 1 palcem usmeravanje/svajp pod uglom pravi greške pri unosu (DR-7 navodi problem kosih svajpova na mobilnom 2048).
   - **Najjeftinija proba koja bi je oborila:** Testirati jednoručni unos na 2 telefona (tap na kolonu vs svajp) u 30-sekundnoj brzini: ako >10% poteza ode u pogrešnu kolonu zbog dodira ili ako igrač posle runde ne ume da navede nijednu JetBrains stvar koju je video, koncept pada.
   - **Slojevi X koje bih dodao:** **X1** (satna tabela na zajedničkom seed-u za poređenje sa drugom), **X4** (povremena `Alt+Enter` auto-sort pločica), **X7** (Air Swarm čisti celu kolonu odjednom).

5. **`N-Gemini-2` — Air Clash: Async Agent Arena (`81`)** *(napomena: `B4` Refactor Raid je odmah iza sa `80`)*
   - **Najveći rizik:** Balans, čitljivost 60 FPS animacija na dve trake na 6" telefonu i previše objašnjavanja šta radi koja jedinica u prvih 10 sekundi (M7=2).
   - **Najjeftinija proba koja bi je oborila:** Napraviti 1 minimalnu arenu sa samo 4 jedinice (bez zvuka i polisha) i pokazati je 3 osobe na telefonu: ako im treba >15 s da shvate ko pobeđuje i zašto, ili ako jedan izbor uvek dobija 100% mečeva, balans i čitljivost padaju.
   - **Slojevi X koje bih dodao:** **X1** (satna tabela + top pobednički buildovi koje možeš odmah da izazoveš), **X2** (asinhroni „Kodee/Champion Squad" na tronu koji svako može da napadne), **X7** (Air kao orkestrator koji sinhronizuje moći tvojih agenata).

---

### 4. Lukino pitanje: najveći „overkill" koji ostaje prost za igrača

**Najveći „pametni overkill" je `N-Gemini-1` („Air Swarm: Production Meltdown")**, jer koristi našu glavnu prednost (paralelni rad 3 člana u Air-u + jaki modeli + mnogo tokena) tamo gde se to **stvarno boduje** (Technical Execution 25% + offline bonus + Gameplay 25% + Operator 15% + gledanje koda), umesto na real-time 20 Hz PvP netcode (`C3`) koji DR-7 i DR-8 označavaju kao mrežnu zamku na mobilnim browserima.

- **Prosto za igrača (<5 s, 1 palac):** Skeniraj QR → odmah svajpuj kartice levo (`REJECT`) ili desno (`SHIP`) → tapni `⚡ IDE/AIR` kad se napuni → vidi svoj udarac na Boss-u i duh svog rivala.
- **„Nerealno da se stigne u 24 h" ispod haube:**
  1. Deterministički shared-seed 60 FPS motor (isti niz kartica po satu za sve prijatelje na štandu).
  2. **Živi 10 Hz *Ghost Replay*** najboljeg igrača na iPad-u (umesto statične tabele!) i trka protiv duha rivala na telefonu bez ijednog real-time mrežnog laga.
  3. **Serverski deterministički anti-cheat** (server re-simulira log poteza iz seed-a i odbacuje DevTools/curl lažirane skorove — direktan odgovor na Manychat/Aiven napade iz DR-6).
  4. **Asinhroni Community Boss** sa dinamičkim skaliranjem HP-a prema broju aktivnih igrača + SSE prenos udaraca uživo na iPad.
  5. **Puni Offline PWA režim** (Service Worker keširanje shell-a + IndexedDB outbox koji čuva odigrane runde u airplane mode-u i sinhronizuje ih čim se veza vrati) + **identičan kod za cloud HTTPS i lokalni laptop server** za `kill -9` demo + `"Add 50 Bots"` simulator opterećenja u `/admin` panelu.
  6. **Konverzaciona kartica ishoda** (DR-6 #1: tačan bag koji je prošao + „Pitaj štand kako ga IntelliJ hvata pre pokretanja").
- *(Ako tim baš želi vizuelni „Clash Royale" žanr kao čisto gejmerski overkill, druga opcija je `N-Gemini-2` — asinhroni 2-lane auto-battler bez real-time matchmakinga, ali sa znatno višim rizikom balansa i grafike.)*

**Šta se u `N-Gemini-1` seče prvo ako ponestane vremena (strogi redosled po Pravilu 8):**
1. **Reže se 1.:** *Ghost replay* na telefonu igrača (ostaje samo na iPad-u, ili tekstualni „X poena iza @Ana").
2. **Reže se 2.:** Napredna *Air Swarm* animacija preko celog ekrana (zamenjuje se jednostavnim bljeskom „IDE Auto-Fix" koji čisti 3 kartice).
3. **Reže se 3.:** Asinhroni Community Boss sa dinamičkim HP-om (iPad ostaje na satnoj tabeli + poslednjih 5 skorova + konverzacionom pozivu).
4. **Reže se 4.:** Pun Service Worker offline cache za prvi load (ostaje `localStorage`/IndexedDB outbox za preživljavanje prekida usred runde + lokalno pokretanje za `kill -9`).
5. **Nikad se ne seče (minimalno jezgro = suštinski spoj B1 + B3 + N-Gemini-3):** 60s jednoprstna traka sa 12–15 proverenih IDE/AI kartica, deljeni satni seed, serverska validacija skora, SQLite perzistencija, konverzaciona završna kartica i 1-klik `/admin` panel.

---

### 5. Sporno

- **Ideja koju je sito odbacilo, a prolazi u izmenjenom obliku:** **„Kodee Says" sa pokretom telefona (`DeviceOrientation` / `DeviceMotion`)** — sada kad radna pretpostavka koristi **HTTPS na javnom serveru** (za razliku od plain LAN HTTP-a iz DR-2!), senzori nagiba/podizanja telefona ponovo rade na modernim telefonima (uz jedan tap za dozvolu na iOS Safariju). Podizanje telefona uvis („PRAVI") ili spuštanje nadole („IZMIŠLJEN") prolazi **S1** (samo telefon + iPad, bez kamere i velikog ekrana), **S2** i **S3**, i direktno rešava problem iz DR-6 da ljudi koji gledaju u telefone deluju socijalno nevidljivo. *Ipak, ne bih je stavio u Top 5* jer Safari permission popup dodaje trenje u prvih 15 s i ostaje visok rizik utiska kviza.
- **Merila/težine koje bih korigovao pri finalnom izboru:**
  1. **Podići M6 (Tehnički utisak) sa 10 na 15, a spustiti M1 sa 20 na 15:** Žiri ocenjuje *Technical Execution* sa 25% (+ offline bonus) i izričito je potvrđeno da **sigurno gleda kod** (`luka.md`), dok sa jednim iPad-om sama igra ne može sa 10 m da zameni ljudski mamac na štandu (DR-6).
  2. **Podići M8 (Operater i demo) sa 5 na 10 (skinuti 5 sa M2 ili M3):** Kod žirija *Operator Experience (15%) + Live Demo (10%)* nose 25%, a u demou od 5–10 min na telefonima žirija izbor ideje drastično menja koliko se demo čisto i ubedljivo odvija.

---

### 6. Dokazi, pretpostavke, sigurnost i šta bi promenilo preporuku

#### Dokazi sa nivoima
- **Nivo A (kontrakt i reč organizatora):** Sito S1–S3 (samo 1 iPad, igra dodirom na telefonu, bez reda, bez voditelja); cilj igre = pažnja + povod za razgovor; dozvoljena adaptacija poznate igre; kod se gleda; offline bonus = bez interneta; demo 5–10 min bez slajdova; Air je obavezan (`task.md`, `luka.md`).
- **Nivo H (vrednosni sud i strategija tima):** Prioritet je jaka ideja i iskorišćenje našeg Air workflow-a i jakih modela („pametni overkill" koji ostaje prost za igrača); implementacija ide paralelno bez spavanja (`luka.md`, `Relayed human input`).
- **Nivo 3 (nezavisno dubinsko istraživanje — neprovereno lokalno):**
  - `DR-6`: Goli QR kod bez ljudskog signala ima 0,30% skenova; privatno tapkanje ubija *honeypot* efekat; najbolji povod za razgovor je nedovršen ishod („pitaj nas zašto"); CS studenti varaju klijentske skorove (Manychat/Aiven), pa je serverska validacija obavezna.
  - `DR-7`: 49% ljudi drži telefon jednom rukom, čitanje je ~2× sporije; Top 3 formata za 60–120 s i loš Wi-Fi su *timed falling/sorting*, *one-finger hyper-casual* i *async Community Boss*; real-time multiplayer (`.io`, Clash Royale) puca na TCP head-of-line blokiranju i prelazu Wi-Fi→4G; sub-1s retry + rast veštine + satni reset pobeđuju statične celodnevne tabele (Pickal 2026, N=427); intrinzična integracija (Habgood & Ainsworth) pobeđuje „čokoladirani brokoli".
  - `DR-8`: iPad Safari gasi neaktivne WS konekcije i zahteva heartbeat + snapshot sync; asinhroni model je daleko otporniji od 20–30 Hz real-time sinhronizacije; PWA `Wake Lock` radi od iPadOS 18.4, a Service Worker daje offline app shell.
  - `DR-3` i `DR-4`: 34 vizuelne IntelliJ/WebStorm AST promene za <5 s; obaranje `Shortcut Hero`-a i apsolutnih tabela.
- **Nivo 1 (merenje na našim uređajima):** Još uvek **nema** — iPad/iPhone Safari ponašanje, čitljivost kartica za <5 s i stabilnost javnog servera tek treba izmeriti u prvom tasku izrade.

#### Pretpostavke
1. Imamo način da za <30 min podignemo javni HTTPS server (npr. Render/Fly/Railway/Cloudflare Tunnel) koji pokreće **isti kod** kao lokalni laptop server (za `kill -9` demo).
2. Bar jedan član tima ili pozajmljen uređaj omogućava proveru na iOS Safariju (iPad/iPhone) pre demoa, jer Safari ima stroža pravila za PWA, zvuk i WS drop (`DR-8`).
3. 12–18 pažljivo biranih vizuelnih kartica iz `DR-3` (sa jasnim bojama/ikonama, ne sitnim blokovima teksta) dovoljno je za 60-sekundne runde bez čitanja.
4. Svi delovi `N-Gemini-1` mogu da se razdvoje u nezavisne module/worktree-ove za paralelne Air agente (jezgro igre + seed · backend + SQLite + anti-cheat · iPad Arena/Boss/Ghost prikaz · `/admin` + 50 botova + PWA offline).

#### Sigurnost (Confidence)
- **Za odbacivanje real-time PvP (`C3`), kvizova sa ranim ispadanjem (`A2`), čitalačkih/kucačkih formata (`A5`, `D1`) i `D4`:** **High** (konvergentni dokazi nivoa A i 3 iz `DR-4`, `DR-6`, `DR-7`, `DR-8`).
- **Za preporuku `N-Gemini-1` (i `N-Gemini-3` kao sigurnije alternative) na vrhu:** **Medium-High** — arhitektonski i psihološki najčistije pokriva sva nova saznanja, ali „game feel" kartica i čitljivost bez teksta ostaju neprovereni dok 3 čoveka ne probaju prvi prototip (nivo 1).

#### Šta bi promenilo moju preporuku
1. **Ako tim oceni da do jutra želi apsolutnu sigurnost izrade (M7=5) i najjači direktan razgovor bez ikakve Canvas animacije:** prebaciti prvi izbor sa `N-Gemini-1` na **`N-Gemini-3` („Merge or Revert!")** — zadržava se isti otporan backend, anti-cheat, offline outbox i satna tabela na iPad-u.
2. **Ako tim izričito želi najjači vizuelni „gejmerski wow" u stilu Clash Royale / Ballthing i spreman je na viši rizik balansa:** prebaciti na **`N-Gemini-2` („Air Clash: Async Agent Arena")**, uz strogo pravilo da ostane **asinhroni snapshot PvP** (nikad real-time 1v1 matchmaking).
3. **Ako u prvih 2 sata test na telefonima pokaže da javni HTTPS hosting ima nestabilnu mrežu ili kašnjenje u sali:** prioritet postaje **offline-first arhitektura** (100% lokalni gameplay na telefonu + sinhronizacija kad ima mreže + lokalni laptop failover za demo), što dodatno učvršćuje **`N-Gemini-1`** i **`B3`** u odnosu na bilo koju sinhronizovanu igru.

RECOMMEND_READY 00