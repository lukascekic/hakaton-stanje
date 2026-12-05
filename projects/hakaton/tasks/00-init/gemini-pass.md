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