# Claude — 06-server-i-sala

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 06

*Pisano 2026-12-06 oko 02:55. **Do roka (nedelja 12:00) ostalo je oko 9 h.** Pass je bez rešenja, jer okidači važe (red „Deep").*

*Pročitano: `task.md` i `luka.md` (prazan) ovog taska · odeljci iz `00-init/task.md` koje intake navodi · `docs/ugovor.md` i `docs/arhitektura.md` sa `origin/main`, commit `0b82a61` (verified locally) · kartica taska 04 (stanje `reveal`, 02:44). `gpt-pass.md` nije otvaran.*

*Za `reveal`: ovaj pass je pisao Claude Fable 5.2, a kartica imenuje Opus. Kapija je stigla sa Lukinog računara, a task vodi kaludev.*

### Kako čitam kriterijume posle ugovora (nacrt 5)

Intake je pisan pre ugovora. Četiri mesta se sada čitaju drugačije. Ugovor ima prednost: kriterijum 2 sam kaže „kako je odlučio task 01".

| Kriterijum | Kako piše | Šta kaže ugovor |
|---|---|---|
| 2 | lažna runda „biva odbijena" | Izmenjen opis runde: 422 `bad_signature`. Izmenjena visina ili potezi: runda se **prima**, upisuje se serverova visina, `mismatch: true`. Lažan broj ne prolazi, ali odbijanja nema |
| 3 | 30 klijenata, 95% ispod 300 ms, mereno na serveru | Arhitektura, P1: 100 igrača sa pravom simulacijom i položajem na 2 s, 95% ispod 500 ms kao polazna granica. Dva različita praga (pitanje 1) |
| 7 | „isti uređaj ne može da oživi dvaput" | „Jednom po sačuvanom identitetu", to jest po profilu browsera. Regrut je samo identitet bez ijedne prihvaćene runde |
| 9 | „reset sata" | Postoji samo reset događaja: `POST /api/op/reset`, novi `epoch` |

**Ugovor traži od servera više nego devet kriterijuma:** položaj i kula, promena nadimka, `hide`, `players`, `export`, `table`, dobitnik sata (`hour_final`) i dva probna prekidača `FAULT_*`. Po predlogu okvira na kartici taska 04, koji čeka odobrenje, taj task isporučuje samo opis runde, rundu, stranicu za iPad i `healthz`. Sve ostalo pada na 06, a kriterijumi to ne pominju.

Odluke koje vidim:

1. **Granica prema tasku 04.** Šta 06 zatiče: cevovod komande i tabelu događaja po arhitekturi (odeljak 3); ceo interfejs `sim/` (potez CONTINUE, `restore`, `fellAtStep`); i mesto gde se `net/` i `hall/` kače na igru (početak runde, pad, kraj). Trećeg nema ni u ugovoru ni u `Dira`: ekran „pao si" stoji između `ui/` (task 05) i `hall/` (task 06).
2. **Šta je obavezno, a šta se seče.** Deo ugovora van kriterijuma treba tasku 07 (dopuna R1 u tasku 00). Treba spisak putanja: ko koju isporučuje i kojim redom otpadaju.
3. **Model opterećenja i mesto merenja** za kriterijum 3 (pitanje 1).
4. **Ostaje li obrada komande jedan neprekinut korak.** Od toga zavise I1, I2 i I9. Izmeštanje ponavljanja runde iz tog koraka, ili više događaja u jednom upisu, menja to. Arhitektura oba nudi kao lek za spor odgovor.
5. **Trajnost upisa naspram brzine** (podešavanje SQLite-a). Tvrdnja je „pad procesa", a ne „nestanak struje". Test sa `kill -9` prolazi uz svako podešavanje, pa on ne bira; bira merenje.
6. **Sat u testovima.** Kriterijumi 4 i 8 i granica sata traže da test pomera sat servera, a da to ne postane treći probni prekidač van ugovora.
7. **Dobitnik sata između granice i prve komande.** Ugovor upisuje `hour_final` pri prvoj komandi posle granice. Čitanja u međuvremenu (`table`, `tablet`, `op/state`) već kažu `final: true`. Treba odlučiti šta tada pokreće upis.
8. **Service worker.** Šta ne dira: `/api`, i tuđe stranice `/tablet/` i `/operator/` (I5). Šta ima u kešu posle jedne jedine posete. Šta vraća kad proxy odgovori 502 dok se server diže. Ko ga registruje: ulazni fajl klijenta nije u `Dira`.
9. **Ko piše provere.** `tools/verify` i testove P2 piše model koji nije pisao server, a deo servera nastaje u tasku 04 po nalogu. `tools/` nije u `Dira` ovog taska, iako po ugovoru pripada kaludev-u.
10. **Objava.** Isti volumen i ista `EVENT_SECRET` preko svih objava; šta biva sa probnim događajima pre demoa; na šta se vraća ako nova verzija ne radi.

Najvažnija pretpostavka:

Task 04 isporučuje tri stvari iz odluke 1, i to na vreme. Račun (sve su procene, nivo 5):

- Graf daje tasku 06 izradu od 04:00 do 08:30: 4 h 30 min.
- Kartica taska 04 sada računa zatvaranje između 06:05 i 06:30. Do 08:30 tada ostaje oko 2 h do 2 h 25 min.
- Task 00 procenjuje sloj za salu na 3 h rada agenta (oživljavanje 2 h, upis 1 h), bez faze 1 i bez pregleda.
- Po tom računu u prozor staje faza 1. Oživljavanje staje samo ako se prozor produži do oko 10:00 ili ako 06 krene ranije (pitanje 3). Upis ne staje.

Najverovatniji način na koji ovo pukne:

Između provere „da li je ovo već iskorišćeno" i upisa događaja uđe čekanje (`await`). Povod postoji. Mesto čuvanja ima zamenu dnevnikom u fajlu, pa će mu interfejs lako biti asinhron. Kriterijum 3 gura ka izmeštanju ponavljanja i grupnom upisu.

Jedinstven ključ u tabeli tada štiti samo isti zahtev poslat dvaput. Tri pravila žive samo u memoriji procesa:

- dve različite runde sa istom dozvolom imaju različite ključeve (`run:{runId}`);
- dva regruta za isti poziv takođe (`revive.claim:{reviveId}:{playerId}`);
- redosled „`hour_final` pre prve radnje na granici" nema ključ uopšte.

Posledica: dva nastavka sa jednom dozvolom, dva regruta na jednom pozivu, ili dobitnik koji ne odgovara tabeli. Test restarta iz kriterijuma 1 pritom i dalje prolazi.

Sledeći po verovatnoći:

- **Drugi telefon nije „nov".** Svaki telefon koji ima prihvaćenu rundu dobija `not_new`. Timski telefoni su posle prve probe potrošeni. U demou član žirija koji je igru već probao ne može da oživi drugog. Ugovor ne kaže da li se „nov" računa po događaju ili zauvek (pitanje 2).
- **Merenje koje ne meri.** Server obrađuje komande jednu po jednu. Zahtev koji stigne dok traje tuđa obrada čeka, a sat na serveru za njega još nije krenuo. Merenje na serveru zato može da pokaže manje nego što klijent čeka. Najgori slučaj je 30 zahteva u istom trenutku: da 95% klijenata dobije odgovor ispod 300 ms, jedna obrada (ponavljanje i trajni upis) mora da stane u oko 10 ms. Koliko traje jedna obrada nije poznato dok nema simulacije iz taska 05; broj izmeren sa golim skakačem za nju ne važi.
- **Rad bez mreže posle prve posete.** Service worker se instalira pošto su fajlovi stranice već preuzeti, pa ih nema u kešu. Osvežavanje bez mreže tada ne otvara igru. Test koji stranicu učita dvaput to ne vidi.
- **Greška bez našeg zaglavlja.** Greške koje pravi sam okvir (neispravan JSON, 404, 413) nemaju `X-Contract-Version` ni oblik iz ugovora, osim ako ih server preuzme. Telefon ih tada čita kao grešku mreže i istu rundu šalje bez kraja.
- **Telefon sa QR kodom.** Igrač hoda po sali do deset minuta; ekran se gasi ili browser izbaci stranicu. Nastavak zavisi od `restore` i od toga da ekran sale po otvaranju sam nađe zamrznutu rundu. Na iPhone-u to niko nije video, jer uređaja nema.

Jedan test ili provera koji bi to razlikovao:

Protiv pravog HTTP servera, u istom trenutku i po 200 puta: (a) ista runda dvaput, (b) dve različite runde sa istom dozvolom, (c) dva regruta na isti poziv. Usred toga `kill -9`.

Zatim `tools/verify`, koji ne piše autor servera, iz izvoza broji posledice, a ne redove: svaka dozvola je potrošena najviše jednom, svaki poziv ima jednog regruta, svaka runda donosi najviše jedan život, i tabela koju server prikazuje jednaka je tabeli izračunatoj iz događaja. Uz jedinstven ključ „nije udvojena" je tačno samo po sebi; udvajanje se krije u izvedenom stanju.

Test važi tek kad padne na namerno pokvarenoj verziji, sa jednim čekanjem ubačenim pre upisa.

Sigurnost (za prethodna dva reda): med

Deep — okidač i razlog, ili "ne":

Da.

- **Istovremenost** (jak). I1, I2 i I9 zavise od redosleda unutar jednog procesa; kriterijumi 1, 3, 5 i 7. Dodaje: falsifier u istom pozivu sa `challenge`, pregled sa fokusom na integritet podataka u svom pozivu, kapiju za objavu.
- **Ugovor u upotrebi** (jak). `server/` troše taskovi 05 i 07. Dodaje: fokus pregleda na ugovor i invarijante.
- **Slab oracle i kasni signal** (kriterijumi 6 i 7). Ručna proba na dva telefona, iPhone-a nema, ponašanje se vidi tek na kraju. Dodaje: checkpoint-e sa pet polja i ranu probu na dva telefona čim oživljavanje proradi sa golim skakačem.
- **Tajne i bezbednost** (slab). Ključ operatera, `EVENT_SECRET`, potpis opisa runde. Po mapi traži falsifier u zasebnom pozivu i zaseban pregled bezbednosti. Preporuka je u pitanju 4.
- **Spoljno znanje.** `node:sqlite` je u Node-u 24 „release candidate"; ponašanje service worker-a u Safari-ju. Dodaje: ciljanu proveru zvanične dokumentacije za ta dva. Deep research ne predlažem.
- Lični podaci: ne. Nadimak je slobodan tekst, naloga nema.

Pitanja za Luku:

1. Koji prag važi za opterećenje: kriterijum 3 (30 klijenata, 300 ms, mereno na serveru) ili P1 iz arhitekture (100 igrača, 500 ms)? Preporuka: P1, jer je noviji i ima opisan model. Vreme se meri i u skripti, na istoj mašini kao server, i na serveru; na kartici pišu oba broja.
2. Da li se „nov igrač" za regruta računa unutar tekućeg događaja ili zauvek? Ugovor to ne kaže, pa je ovo pitanje za Luku kao vlasnika ugovora. Preporuka: unutar tekućeg događaja. Tada reset pred demo vraća svim telefonima pravo da ožive. Za probu na dva telefona drugi telefon svaki put otvara privatni prozor.
3. Sme li 06 da krene pre zatvaranja taska 04, i to dvojako: `tools/` (provere pisane samo iz ugovora) odmah, a izrada sa grane taska 04 čim njegove provere 2 i 3 prođu (pitanje 7 na kartici taska 04)? Preporuka: da za oba, i `tools/` ulazi u `Dira`. Bez toga po računu gore staje samo faza 1.
4. Da li okidač „tajne i bezbednost" važi u punoj meri, sa zasebnim pozivom za falsifier i zasebnim pregledom bezbednosti? Preporuka: ne. Nagrada je mala, a pravila pristupa su u tasku 01 prošla falsifier i tri kruga pregleda. Četiri provere ulaze u pregled integriteta podataka: ključ na svakoj putanji panela, ključ pre sačuvanog ishoda, potpis opisa runde, ključevi van adrese i dnevnika. Okidač možeš da odbiješ samo ti.
5. Ako oživljavanje ne prođe probu na dva telefona do 09:00, gasi se prekidačem (`reviveEnabled: false`), a upis se i ne počinje? Preporuka: da. To je red sečenja iz taska 00, a 09:00 je tri sata pre roka, posle čega pravilo 5 ne dozvoljava novu izradu bez pitanja.

SEALED_READY 06

---

## Framing diff — 06

*`reveal 06`, 2026-12-06 03:40. **Do roka je ostalo 8 h 20 min.** Verzija zahteva: `5bee136`. Pisao Claude (Fable 5.2) na kaludev-ovom računaru; kartica imenuje Opus (vidi „Ko je radio reveal" na dnu). Drugi pass je Gemini-jev, na mestu GPT-a (`gemini-pass.md`); `gpt-pass.md` je prazan obrazac.*

*Pročitano: oba sealed pass-a · `docs/ugovor.md` i `docs/arhitektura.md` sa `origin/main`, `0b82a61` · kartice taskova 03 (03:36) i 04 (02:44) i framing diff taska 04 · `research/dr-10-po-taskovima.md` · `Deferred` taska 01. Sealed pass iznad nije pisala ova sesija.*

**Šta se promenilo otkad su pass-ovi pisani** (provereno, nije iz pass-ova):

- Task 04 i dalje stoji u `reveal`. Kartica je od 02:44, Lukinih odgovora u stanju nema (03:35), a grana taska 04 ne postoji na GitHub-u. U `main` koda su samo `docs/` i workflow fajlovi.
- Task 03: `apply` kruga 1 je gotov u 03:30, prepravka je materijalna, sledi `confirm 03`. Procena kraja je 04:30. Server je otključan. Folder sa kodom na ovom računaru je do tada na grani `task/03-server`.
- Stigao je DR-10 (03:05), sa četiri pravila za ovaj task: browser unutar druge aplikacije nema service worker i ima odvojeno čuvanje · service worker se registruje samo ako postoji i nijedan ekran ga ne čeka · ekran sa QR kodom traži Wake Lock, i ponovo kad stranica postane vidljiva · runda koja čeka šalje se čim stranica postane vidljiva. Nijedno ne menja ugovor.
- Izmereno u tasku 03 (nivo 1, laptop na Wi-Fi-ju sale): zahtev do servera traje 45 ms (medijana), najviše 52 ms. Posle `kill -9` server odgovara ponovo za 0,5 do 1,5 s.

**Odluke koje smo videli obojica:**

1. Kriterijumi 2, 3, 7 i 9 su pisani pre ugovora i sada se čitaju po ugovoru (nacrt 5).
2. Prag opterećenja: kriterijum 3 (30 klijenata, 300 ms) ili P1 iz arhitekture (100 igrača, 500 ms), i gde se meri.
3. Granica unutar klijenta prema tasku 05: gde se `net/` i `hall/` kače na igru (pad, zamrzavanje, `restore`, potez CONTINUE, regrutova runda). Nije u ugovoru ni u `Dira`.
4. `tools/` nije u `Dira`, a po arhitekturi (odeljak 6) pripada tasku 06. `tools/verify` i testove P2 piše model koji nije pisao server.
5. Obrada komande ostaje jedan neprekinut korak. Svako „ubrzanje" (ponavljanje van tog koraka, više događaja u jednom upisu) otvara I1, I2 i I9.
6. Trajnost upisa naspram brzine: podešavanje SQLite-a.
7. Dobitnik sata između granice i prve komande posle nje.
8. Service worker: šta je u kešu i šta telefon dobije posle objave nove verzije.
9. Red rada i sečenje: faza 2 ima prekidače (`reviveEnabled`, `bankRequired`).
10. Deep, sa ista četiri okidača.

**Odluke koje je video samo Claude-ov pass:**

1. **Ugovor traži od servera više nego devet kriterijuma.** Prebrojano: ugovor ima 17 putanja pod `/api`. Okvir taska 04 koji čeka odobrenje isporučuje tri (`GET /api/round`, `POST /api/run`, `GET /api/tablet`), uz `/healthz` i paket. Ostalih 14 pada na task 06: nadimak, tabela, položaj, upis, četiri putanje oživljavanja i šest putanja panela. Uz njih idu dobitnik sata (`hour_final`) i dva probna prekidača `FAULT_*`.
2. Sat u testovima: kako test pomera sat servera, a da to ne postane treći probni prekidač van ugovora.
3. Greške koje pravi sam okvir (neispravan JSON, 404, 413) nemaju naše zaglavlje, pa bi telefon istu rundu slao bez kraja.
4. Rad bez mreže posle jedne jedine posete: service worker se instalira pošto su fajlovi već preuzeti.
5. „Nov igrač": telefon sa jednom prihvaćenom rundom ne može da oživi drugog, a ugovor ne kaže da li to važi po događaju ili zauvek.
6. Merenje na serveru ne vidi čekanje u redu ispred obrade.
7. Objava: isti volumen i ista tajna preko svih objava, probni događaji pre demoa, na šta se vraća.
8. Račun vremena.
9. Test istovremenosti važi tek kad padne na namerno pokvarenoj verziji.

**Odluke koje je video samo drugi model:**

1. **Kriterijum 4 prema ugovoru.** Tačno: tabela zavisi od `bankRequired` u podešavanjima te runde, a ne od opšteg „samo upisani"; granica je kraj sata plus 120 s (ugovor, „Tabela sata").
2. **Cloudflare i jedna adresa sale.** Claude-ov pass to ne pominje. Izračunato niže, tačka 3.
3. **Četiri nepotvrđene ispravke iz `Deferred` taska 01** (granica sata i trenutak upisa dobitnika · sakrivanje posle granice · izjednačenje · telefon bez brave browsera) prvi put se izvršavaju ovde. Proverio sam `Deferred`: stoje tamo, sa okidačem „task 04 ili 06 pri izradi naiđe na mesto koje mora da pretpostavi". Svaka dobija svoju proveru u planu.
4. **Lažan 409 zbog redosleda ključeva u JSON-u.** Ugovor to već odlučuje (odeljak 1: „redosled ključeva nije bitan"), pa je ovo test, a ne odluka.
5. **Ključ prikaza nema promenljivu okruženja.** Tačno: tabela u arhitekturi (odeljak 9) ga ne navodi. Isto pita i framing diff taska 04 („odakle iPad dobija ključ prikaza"). Odlučuje task 04, jer on isporučuje `GET /api/tablet`.
6. **Čitanje koje upisuje.** Prvi `GET /api/round` upisuje `config_issued` i `pack_seen`. To je jedino čitanje koje menja tabelu događaja, pa mora u isti neprekinut korak kao komande.
7. `appVersion` u `/healthz`. Kartica taska 04 (odluka B.1) već predlaže polje `commit`. Ne odlučuje se ovde.
8. Faza 1 „potpuno zatvorena i proverena" pre faze 2.
9. Ograničenje učestalosti po `playerId`, a ne po adresi, jer cela sala izlazi sa jedne adrese.

**Gde se pass-ovi razilaze.**

- **Prag.** Claude bira P1, Gemini oba, u lokalnom kontejneru. Gemini-jevo sadrži Claude-ovo; račun 2 pokazuje zašto broj bez modela dolazaka ne znači ništa.
- **Okidač „tajne i bezbednost".** Claude ga zove slabim i predlaže da ga kaludev suzi. Gemini traži punu meru: falsifier u zasebnom pozivu i svoj fokus pregleda. Po pravilu okidač važi čim ga imenuje jedan pass, a odbiti ga može samo onaj ko vodi task. Element je zato upisan kao aktiviran, a pita odluka B na kartici.
- **Faze.** Gemini traži zatvorenu fazu 1 pre faze 2. Po računu 1 faza 2 tada ne počinje pre 09:00. Pita odluka C.
- **Najverovatniji lom.** Claude: čekanje između provere i upisa, koje test restarta ne vidi. Gemini: zagušenje jednog procesa, pa ubrzanje koje razbije neprekinut korak. Drugo vodi u prvo i hvata ih isti test. Sigurnost je kod oba `med`.

Materijalnog neslaganja nema, pa unakrsno ispitivanje nije aktivirano.

**Zajedničke pretpostavke koje nijedan nije dokazao** (izračunato gde može):

1. **Task 04 isporučuje osnovu na vreme.** Trajanja su iz framing diff-a taska 04 i nisu merena. T0 je trenutak Lukinog odgovora na kartici taska 04.

   | Događaj u tasku 04 | Od T0 | Ako Luka odgovori u 03:50 |
   |---|---|---|
   | Plan | 25 min | 04:15 |
   | Kostur u kontejneru i na javnoj adresi (`challenge` i falsifier teku uporedo) | 1 h 10 min | 05:00 |
   | Tri naloga uporedo | 2 h 10 min | 06:00 |
   | Provere 2 i 3 prošle | 2 h 40 min | 06:30 |
   | Task 04 zatvoren, uz jedan krug pregleda | 3 h 15 min | 07:05 |

   Do 09:00, posle čega pravilo 5 traži pitanje za svaku novu izradu, tasku 06 ostaje: 1 h 55 min ako čeka zatvaranje taska 04, ili 2 h 30 min ako krene sa njegove grane čim provere 2 i 3 prođu. Svakih 10 minuta bez Lukinog odgovora skida 10 minuta sa oba broja.

   Potrebno (sve nivo 5): faza 1 oko 1 h 30 min (graf daje tasku 4 h 30 min, a task 00 sloju za salu 3 h; razlika je moje izvođenje) · oživljavanje 2 h · upis 1 h · pregled sa dva fokusa i primena 35 min po krugu. Ukupno 5 h 05 min.

   Šta može pre 06:30, bez koda taska 04:
   - plan, `challenge` i falsifier: odmah, pišu se samo u stanje;
   - `tools/` samo iz ugovora: od zatvaranja taska 03 (oko 04:30), jer kaludev radi u jednom folderu (njegova reč u tasku 03, oko 01:50);
   - pravila sale kao čiste funkcije sa testovima, bez HTTP-a i bez čuvanja: prelazi oživljavanja, dozvole, kod iz tajne i minuta. Procena: oko 1 h od 3 h sloja za salu. Da li se radi ovako odlučuje plan.

   **Zaključak:** faza 1 staje u oba slučaja. Oživljavanje staje samo ako važe sve tri stvari: rani početak sa grane taska 04, čista pravila unapred, i pregled faze 1 uporedo sa fazom 2. Upis ne staje pre 09:00 ni u jednom slučaju. Završni pregled pada posle 09:00.

2. **Jedan proces drži prag odziva.** Obrada ide jedna po jedna, pa je ključni broj trajanje jedne obrade runde (čitanje zahteva, ponavljanje, upis).

   | Model dolazaka | Koliko sme da traje jedna obrada runde |
   |---|---|
   | Kriterijum 3 kao nalet: 30 rundi u istom trenutku. 29. odgovor (95%) čeka 29 obrada: 300 / 29 | oko 10 ms |
   | Kriterijum 3 uz granicu iz ugovora „runda jednom u 5 s po igraču": najviše 6 rundi u sekundi. Pri 50 ms zauzetost je 30%, a prosečno čekanje oko 11 ms | oko 50 ms |
   | P1: 1,3 runde i 50 položaja u sekundi. Uz položaj od 0,2 ms (pretpostavka) zauzetost ostaje ispod 30% | oko 220 ms |

   Za ponavljanje to znači: u naletu najduža runda (36.000 koraka) mora ispod 0,29 µs po koraku, a srednja runda od 40 do 90 s ispod 1,9 do 4,3 µs po koraku. U P1 najduža runda sama mora ispod 500 ms, to jest 13,9 µs po koraku.

   Koliko obrada stvarno traje ne zna se dok nema simulacije taska 05. Broj izmeren na golom skakaču važi samo za golog skakača. Zato uz svaki broj na kartici stoje model dolazaka i verzija simulacije. Telefon uz to vidi još 45 ms puta od sale do servera.

3. **Cloudflare ne zaustavlja salu.** Arhitektura računa oko 62 zahteva u sekundi u najjačem satu, od toga 50 položaja. Sa jedne adrese sale to je 3.720 zahteva u minutu. Task 03 planira probu od 200 zahteva za 20 s, to jest 10 u sekundi: šest puta manje. Da li je uključena zaštita od botova pita kartica taska 03 (pitanje 4, bez odgovora).

   Fali proba od 60 s na 62 zahteva u sekundi, iz sale, preko javne adrese. Dovoljan je `/health`, pa ne čeka ničiji kod. Predlažem je kao prvi checkpoint plana. Ako Cloudflare seče, izlaz je pravilo samo za naše ime (R1 iz taska 03). Ređe javljanje položaja bi bilo izmena ugovora, pa ide Luki.

4. **Proba na dva telefona može da se ponovi.** Jedan pokušaj traje najmanje oko 30 s: pad, QR, 900 koraka regrutove runde, čitanje na 2 s, odbrojavanje. Svaki pokušaj troši identitet na drugom telefonu, jer regrut posle toga više nije „nov". Ponavljanje traži privatni prozor ili brisanje čuvanja. Za privatni prozor Safari-ja nije potvrđeno da čuvanje radi (arhitektura, „Nije potvrđeno"), a browser bez brave se ne javlja kao regrut. Uz odgovor „po događaju" na pitanje 2 dovoljan je reset događaja između pokušaja.

5. **Granica unutar klijenta biće dogovorena pre izrade.** Ne može da se izračuna. Nema je ni u ugovoru ni u `Dira`, a taskovi 05 i 06 rade uporedo. Pitanje 8 na kartici.

6. **Safari na iPhone-u se ponaša kao u dokumentaciji.** Ne može da se izračuna; uređaja nema. Tvrdnja ostaje u granicama tabele iz arhitekture.

**Odlučio lead** (lako se vraća):

- Opterećenje se meri u lokalnom kontejneru sa ograničenjima iz `deploy/compose.yml`. Upisuju se oba vremena, u skripti i na serveru. Na javnoj adresi ide samo kratak dimni test. Razlog: sa jedne adrese kroz Cloudflare merili bismo Cloudflare, a ne server (račun 3).
- Pitanje o `appVersion` u `/healthz` se ne odlučuje ovde. Ugovor pripada tasku 04; ovaj task sprovodi ono što tamo bude odlučeno.
- Četiri pravila iz DR-10 ulaze u plan kao pravila za `hall/` i `net/`.
- Rezervni režim provere se ne pravi. To nije moja odluka nego ugovor (odeljak 13), dok P5 prolazi.

**Ko je radio reveal.** Kapija `reveal 06` je stigla u Fable 5.2 sesiju na kaludev-ovom računaru u 03:29. Sesija je neposredno pre toga napisala da kartica imenuje Opus. Lukina reč od 03:00 je da nastavak rade Opus i Sol, pa `Sledeća kapija` ostaje na Opus-u. Sve što nastavak treba je u fajlovima.

---

## Continue — 06, plan

*`continue 06`, 2026-12-06 04:10. **Do roka je ostalo 7 h 50 min.** Verzija zahteva: `f0b5cd8`. Pisao Claude (Fable 5.2), u sesiji u koju je kapija stigla. kaludev-ov odgovor je doslovno u `task.md`, „Relayed human input": „sve po preporuki".*

**Šta je urađeno u ovoj kapiji:** upisan odgovor · ciljana provera dokumentacije · plan i četiri checkpoint-a u `task.md` · zapis o odluci B u `decisions.md`. Sledeći element traži drugi model: `challenge 06`.

### Provera dokumentacije

Stranice su pročitane 2026-12-06 oko 04:05, kroz alat za čitanje stranica. Nivo dokaza je 2, osim gde piše drugačije.

| Tvrdnja | Šta piše | Izvor | Posledica |
|---|---|---|---|
| `node:sqlite` je sinhron | „All APIs exposed by this class execute synchronously", za `DatabaseSync` i za `StatementSync` | nodejs.org, dokumentacija za Node v24.23.0, stranica „SQLite" | Čuvanje može da ostane bez `Promise`. Odluka 1 plana |
| Stanje modula | „Stability: 1.2 - Release candidate"; zastavica nije potrebna | ista stranica | Isto što je task 01 pročitao. Nema pomoćne funkcije za transakcije; jedan `INSERT` je sam po sebi transakcija |
| Upis preživljava pad procesa uz svako podešavanje | „Transactions are durable across application crashes regardless of the synchronous setting or journal mode" | sqlite.org/pragma.html, `synchronous`. Rečenica je stigla kroz sažetak alata, a ne doslovno; zato je za nju nivo 3 | `kill -9` ne razlikuje podešavanja; bira merenje. Odluka 5 |
| WAL sa `synchronous=NORMAL` gubi samo pri nestanku struje | „transactions are no longer durable and might rollback following a power failure or hard reset" | sqlite.org/wal.html, odeljak 2.3, doslovno | Nestanak struje ne tvrdimo, pa je ovo dozvoljen izlaz ako upis obori prag |
| Stranica pri prvoj poseti nije pod service worker-om | „Existing documents will have to be reloaded to actually be controlled"; `clients.claim()` to menja | MDN, „Using Service Workers" i „Clients: claim()" | Zahtevi prve posete ne prolaze kroz worker, pa on sam mora da preuzme fajlove |
| `cache.addAll` sam preuzima fajlove, i pada ako jedan ne uspe | „takes an array of URLs, retrieves them, and adds the resulting response objects"; izuzetak kad status nije u opsegu 200 | MDN, „Cache: addAll()" | Spisak fajlova mora da bude tačan, pa nastaje pri gradnji. Jedan pogrešan red i rada bez mreže nema, bez ikakve poruke. Zato K-1 traži probu posle jedne jedine posete. Odluka 7 |

**Nije nađeno:** ništa posebno o Safari-ju na ovim stranicama. Za iPhone važi tabela iz arhitekture.

### Zašto ovako

- **Sinhrona obrada (odluka 1).** Oba pass-a kao najverovatniji lom vide čekanje između provere i upisa. Jedinstven ključ u tabeli štiti samo isti zahtev poslat dvaput. Dve različite runde sa istom dozvolom i dva regruta za isti poziv imaju različite ključeve, pa ih štiti samo to što između provere i upisa ništa drugo ne može da uđe. Uz sinhrono čuvanje to važi samo po sebi. Cena: dok traje ponavljanje duge runde, ostali čekaju. Koliko, pokazuje K-1.
- **Dobitnik sata (odluka 3).** Ugovor traži upis pre prve komande posle granice i pri pokretanju. Čitanje koje bi upisivalo bilo bi drugo mesto upisa. Pošto posle granice ništa ne ulazi u taj sat, dobitnik izračunat iz događaja pre granice je isti onaj koji će biti upisan.
- **Sat spolja (odluka 4).** Task 04 već tako radi u testovima servera. Promenljiva okruženja za sat bila bi treći probni prekidač, a ugovor ih ima dva.
- **Pravila sale kao čiste funkcije (odluka 8).** Mogu da se pišu i testiraju pre nego što kostur stigne, i testovi se prepisuju pravo iz tabela ugovora.
- **Zaustavljanje na nepoznatom događaju.** Stara verzija koja ćutke preskoči `event_reset` prikazala bi stari događaj kao tekući. Glasan pad vidi alat za objavu, koji čeka `/healthz`.
- **Vremena.** Tabela u planu nema rezervu, i to piše u planu. Poštenije je reći sada nego u 08:30.

### Šta plan ne pokriva

- Izazov i „duh", nalozi, podešavanje servera: van obima po intake-u.
- Rezervni režim provere: ne pravi se, po ugovoru.
- Izmena ugovora: nijedna. Pitanje 2 traži jednu rečenicu u ugovoru, i nju piše task 04 ako Luka odgovori.

---

## Odgovor na challenge — 06

*`continue 06`, 2026-12-06 04:45. **Do roka je ostalo 7 h 15 min.** Verzija zahteva: `eea0662`. `gpt-pass.md` ima `CHALLENGE_READY 06`; falsifier je u istom pozivu. Sedam nalaza visoke težine i jedan srednje: svi su primenjeni na plan, nijedan nije osporen. Činjenice na koje se nalazi pozivaju proverio sam u repou.*

| # | Nalaz | Provereno | Šta je promenjeno u planu |
|---|---|---|---|
| 1 | Prva objava nema proveren povratak na istom volumenu | Tačno: `deploy/deploy.mjs` pri neuspeloj proveri zove `goBack` na prihvaćenu verziju; `rollback.mjs` bira zapisanu prethodnu. `applyEvent` u kosturu preskače nepoznate događaje | „Puštanje i vraćanje": kopija volumena i SHA pre objave, proba vraćanja na kopiji, i vraćanje u dva koraka ako verzija taska 04 ne čita novu tabelu ispravno. Proba je uslov K-1 |
| 2 | Interfejs ne vraća dovoljno za nastavak zamrznute runde | Tačno: `sim.restore` traži `config` i oblik paketa te runde, a `game.round` može da prepiše druga kartica | „Interfejs u klijentu": zapis nosi ceo `config`, `packHash`, `reviveId` i stanje; pravilo izbora i brisanja. K-2 dobija probu sa promenjenim paketom i težinom |
| 3 | Granica sata i dobitnik traže jednu semantiku | Tačno: ugovor, odeljak 8, kaže da `hours[].winner` dolazi iz događaja `hour_final`, pa bi se tabela i panel razlikovali do prve komande | Odluka 3: `hour_final` se upisuje na početku svakog zahteva, i čitanja; sat se čita jednom po zahtevu; runda za zatvoren sat prvo dobija `hour_final`. Čitanje kao okidač javlja se Luki |
| 4 | K-1 traži pun P1 pre nego što njegove putanje uđu u obim | Tačno: 1000 rundi na 1,3 u sekundi je oko 13 minuta; `pos` i `hide` su bili iza K-1 | Red faze 1: `hide` uz stavku 1, najmanji `pos` ispred opterećenja. K-1 pokreće skraćen model B; šta se beleži je u „Provere" |
| 5 | K-2 i C3 imaju različite uslove, a objava nije u rasporedu | Tačno | „Vremena": red za probu vraćanja, odobrenje i objavu. K-2 ima lokalni i javni deo. U 08:00 lead javlja šta se pokazuje; sečenje upisa je jedna odluka za kriterijum 8, C3, task 07 i demo |
| 6 | Podrazumevano pravilo za regruta menja doslovni ugovor | Tačno: ugovor kaže „nikad ranije nije bio regrut", a „po događaju" važi samo za brojače | Odluka 10: do Lukine odluke važi doslovni tekst, kroz celu istoriju identiteta |
| 7 | P2 i P3 mogu da prođu sa pogrešnim efektom | Tačno: dve komande sa različitim ključem daju po jedan red i mogu da potroše istu dozvolu | „Provere": spisak potvrda van procesa kao ulaz za `tools/verify`; kontrolna varijanta sa barijerom i isključenim redom; beleženje trenutka svakog gašenja; ponavljanje nad prelazima sale i nad dva `bankId` |
| 8 | Prekidači operatera moraju da prate napravljene faze | Tačno: `bankRequired` važi po izdatom podešavanju runde, pa bi runde ostale na `needs_bank` | Odluka 12: izdata podešavanja nose `false` dok funkcija nije napravljena. Dopuna testova za kriterijum 9 |

**Falsifier.**

| Red | Šta je promenjeno |
|---|---|
| 1. „Sačuvano", pa rezultat nestane pri objavi | „Provere", stavka „Preko objave i reseta". Ako ne stane, piše da nije izvršeno |
| 2. Server živ posle greške pri primeni događaja | Odluka 11: greška posle upisa gasi proces. Uslov K-1 |
| 3. Mreža sale blokira rundu iako je K-0 prošao | K-0 ostaje rana sonda; pravi tok se potvrđuje u javnom delu K-2. Test za odgovor posrednika |
| 4. Ključ u dnevniku | Odluka 13, i četiri provere u pregledu ispravnosti podataka |

### Dve stvari koje nisu iz challenge-a

- **Lukina odluka iz taska 02** (04:05, beleška u `task.md`): upis na štandu ne donosi život, kod su tri cifre. Iz plana su izašli `life`, `game.life.*` i provera „jedna runda, jedan život". Ugovor menja task 04.
- **kaludev, „nikako sinhrono zapravo".** Kostur taska 04 je već sinhron: `server/src/store.ts` koristi `DatabaseSync`, a nalog `04-2` kaže „između koraka 2 i 6 nema nijednog `await`". To je kod drugog taska i odluka arhitekture iz taska 01, pa ga ne menjam. Promenio sam ono što je moje: plan više ne traži sinhrono čuvanje, nego da komande idu jedna po jedna, a pitanje 12 se ne šalje Luki. Moja preporuka je da čuvanje ostane kakvo jeste: `node:sqlite` nema asinhron oblik, a asinhron omotač bi tražio red komandi da bi dozvola ostala „jednom". Ako kaludev hoće promenu, odlučuje Luka (pitanje 14).

### Rani deo

Po kaludev-ovoj reči „kreni 06 bez 04" grana `task/06-server-i-sala` polazi od `e3a016c`. Pišu se samo novi fajlovi. Ovo odstupa od pravila da se grana pravi od `origin/main` i od Lukinog uslova „posle provera 2 i 3"; razlog i rizik su u planu, „Rani deo".

---

## Izrada — 06, do 06:15

*Claude (Opus 5.5) od oko 05:25; ranije u izradi Fable 5.2. Grana `task/06-server-i-sala`, `f640107`. Verzija zahteva: `faf3a24`.*

**Šta je napravljeno, po kriterijumu:**

| Kriterijum | Kod | Provera | Ishod |
|---|---|---|---|
| 1 restart | — (server iz taska 04) | `tools/crash.mjs` | 200/200, šest gašenja, lokalno, bez kontejnera |
| 2 lažna runda | — (task 04) | `server/test/api.test.ts` (task 04) | prolazi |
| 3 opterećenje | `Server-Timing` u `app.ts` | `tools/load.mjs` A, B, nalet | 95% ispod 4,3 ms (A), lokalno |
| 4 tabela sata | `routes/op.ts` (sakrivanje), zatvaranje sata jednim čitanjem | `op.api.test.ts`, `bank.api.test.ts` | prolazi |
| 5 loša mreža | `FAULT_DROP_AFTER_COMMIT` | `player.api.test.ts`; P2 piše Sol (nalog 06-1) | delom |
| 6 bez mreže | `routes/sw.ts`, registracija u `net/` | `tools/offline.mjs` | 10/10, Chromium i WebKit; kontrola pada |
| 7 oživljavanje | `hall/revive.ts`, `routes/revive.ts`, dozvola u `routes/run.ts`, `client/src/hall/` | `hall.revive.test.ts`, `revive.api.test.ts`, `hall.flow.test.ts` | server i telefon gotovi; čeka potez „nastavi" (task 05) i poziv iz igre |
| 8 upis | `hall/bank.ts`, `routes/bank.ts`, `client/src/hall/booth.ts` | `hall.bank.test.ts`, `bank.api.test.ts`, `hall.booth.test.ts` | gotovo; čeka poziv iz igre. Deo o životu otpao (ugovor v3) |
| 9 panel | `routes/op.ts`, `routes/player.ts`, `opState.ts` | `op.api.test.ts` | prolazi |

**Odluke izrade** (lako se vraćaju):

- **Service worker služi server** (`GET /sw.js`), sa spiskom fajlova koje je zaista učitao i imenom keša po verziji. Razlog: `vite.config.ts` ima `publicDir: false` i pripada tasku 04; ovako se ništa tuđe ne menja, a spisak je uvek tačan.
- **Podešavanja se u tabeli događaja čuvaju već ugašena** (`settings_changed` nosi prihvaćene vrednosti i u telu). Razlog: proba vraćanja je pokazala da `93daa82` čita telo, pa bi posle vraćanja uključio funkcije koje nema. Odstupanje: ugovor, odeljak 12, kaže da je telo „telo zahteva"; ovde je to telo posle gašenja. Ponovljen isti zahtev i dalje dobija sačuvan ishod.
- **Oživljavanje i upis ostaju ugašeni** (`server/src/hall/features.ts`) dok ih igra ne pozove. Razlog: uključeni bez ekrana ostavili bi runde van tabele (`needs_bank`) ili igrače bez nastavka.
- **Upis na štandu napravljen pre K-2**, suprotno redu iz plana, jer oživljavanje do kraja čeka task 05. Ništa iz faze 1 i 2a nije čekalo zbog toga.
- **`tools/crash.mjs` umesto proširenja `tools/kill.mjs`**: Docker na ovom računaru nema; `tools/kill.mjs` ostaje provera u kontejneru.
- **Regrut je „nov" po događaju** (kaludev, 05:00); ugovor v3 još kaže „nikad" (pitanje 17).
- **Svaka putanja čita sat jednom i prvo zatvara sat**, kako je task 04 uradio u svom pregledu.

**Za pregled, šta pogledati prvo:** `routes/run.ts` (dozvola i potez CONTINUE, spojeno sa izmenama taska 04), `routes/op.ts` (podešavanja u telu događaja), `hall/revive.ts` (`applyHallEvent` i rekonstrukcija posle restarta), `client/src/hall/flow.ts`.

---

## Apply — 06, krug 1, poziv A

*`apply 06`, 2026-12-06 08:02. **Do roka je ostalo 3 h 13 min.** Verzija zahteva: `bebc614`. `gpt-pass.md` ima „Review 06 — krug 1, poziv A" i `REVIEW_READY 06 krug 1`. Opseg: završni. Poziv B (ispravnost podataka) još nije stigao. Kod posle obrade: `6b7cfd8`, spojen sa ugovorom v4 iz taska 05 (`63dd201`). Lead: Claude (Opus 5.5).*

| # | Nalaz | Ishod | Dokaz |
|---|---|---|---|
| A1 high | posle osvežavanja ista runda se ponovo nastavlja i pregazi sačuvano telo | **primenjeno**, u dva sloja: `submitRun` nikad ne menja telo već sačuvano pod istim `runId`; `frozenRun()` i `onFall` preskaču i brišu zamrznutu rundu čija runda već čeka slanje | `client/test/review06.test.ts`, A1: drugo telo (101 korak, bez dozvole) ne menja prvo (300 koraka, sa dozvolom). Test pada bez ispravke |
| A2 high | `resumeFrozen` u `client/src/main.ts` briše zamrznutu rundu kad se paket promenio | **prosleđeno tasku 05**: fajl je njegov (`main.ts`). Sa naše strane je sve spremno: `frozenRun()` vraća i paket i podešavanja te runde. Beleška sa tačnom izmenom je na dnu `05-igra/task.md`. Za demo: paket se menja samo iz panela, a demo ga ne menja | — |
| A3 high | prva runda za već zatvoren sat stoji pre `hour_final` | **primenjeno**: `closeHourOf` u `table.ts`, poziva ga `run.ts` tik pre upisa runde koja se prima; odbijena runda ne ostavlja trag | `op.api.test.ts`: redosled `hour_final`, pa `run_accepted`, `winner: null`, jedan i posle restarta. Test pada bez ispravke |
| A4 medium | osvežavanje između čuvanja poziva i slanja gasi oživljavanje | **primenjeno**: obnovljen poziv koji server nema (404) šalje se još jednom, istim `reviveId`, samo dok je ekran otvoren | `review06.test.ts`, A4 |
| A5 medium | ponovljena izmena podešavanja posle objave dobija 409 | **primenjeno**: telo događaja nosi i `requested`; ponovljen zahtev se poredi sa njim. Stariji zapis bez `requested` poredi se kao do sada. `settings` ostaje prihvaćena vrednost, pa verzija taska 04 čita isto | `op.api.test.ts`, A5 |
| A6 medium | odbijena brava se računa kao dobijena | **primenjeno**: `identityLocked()` iz `client/src/net/` je tačno samo uz dobijenu bravu i trajno sačuvan identitet; `recruitMission` koristi samo to | `review06.test.ts`, A6: dobijena · odbijena · bez brave · brava bez čuvanja |
| A7 medium | prvi položaj ne uspostavlja ime; igrač samo sa kule ne može da se sakrije | **delom primenjeno, delom osporeno.** Sakrivanje igrača koga ima samo na kuli: primenjeno. Ime iz položaja: osporeno, jer se položaji namerno ne čuvaju (arhitektura, odeljak 3: „Položaji za kulu: ne, namerno"), pa ime ne sme da zavisi od njih; ime daje prva runda ili `POST /api/player` (odeljak 2) | `op.api.test.ts`, A7 |

**Prepravka materijalna: da** — pet izmena u kodu servera i telefona, i spoj sa ugovorom v4. Po pravilu sledi `confirm 06`. Pre toga stiže poziv B.

**Posle obrade, sve provere:** testovi: server 113, telefon 91, simulacija 40, iPad 24, panel 7, `tsc`. Oživljavanje od kraja do kraja preko pravog servera (`tools/revive.mjs`): pad na 1527, nastavak do 1534, isti broj na serveru, dozvola potrošena jednom. Za A1 i A3 test pada kad se ispravka ukloni.

---

## Apply — 06, krug 1, poziv B

*`apply 06`, 2026-12-06 08:18. **Do roka je ostalo 2 h 57 min.** Verzija zahteva: `afeea12`. `gpt-pass.md` ima „Review 06 — krug 1, poziv B" i `REVIEW_READY 06 krug 1`. Kod posle obrade: `5c1612a` (spojeni su i taskovi 05 i 07). Lead: Claude (Opus 5.5). Ovo su popravke nalaza na putu koji se pokazuje; nove izrade nema.*

| # | Nalaz | Ishod | Dokaz |
|---|---|---|---|
| B1 high | regrutov izveštaj sa više od 900 poteza (MOVE na svakom koraku i POWER uz njega, ugovor v4) dobija 400 | **primenjeno**: granica je dva poteza po koraku, 1800; telo ostaje do 32 KB | `revive.api.test.ts`, B1: 990 poteza, 200 i `ready`. Test pada bez ispravke |
| B2 high | vraćanje sa v4 na v3 gubi potvrde i podešavanja; telefon briše rundu kad stariji server kaže 400 | **primenjeno u dva dela.** (1) Telefon: odbijanje servera koji govori stariji ugovor nije konačno; runda ostaje i šalje se ponovo. (2) Vraćanje: alat se vraća na zapisanu prethodnu verziju, a to je posle sledeće objave `6b7cfd8`, koja ume i v4 i polje `requested`. Pravilo: posle prvih rundi v4 server se nikad ne vraća na `1d894e4` ili stariji | `review06.test.ts`, B2; test pada bez ispravke. `tools/rollback.mjs --old 6b7cfd8` nad kopijom pravih podataka (`20261206T062838Z`): iste runde, tabela, podešavanja |
| B3 medium | greška posle upisa ostavlja čitanja iza potvrđenog stanja | **primenjeno**: `record` hvata grešku pri primeni i zaustavlja proces (podrazumevano `exit 70`; kontejner ga vraća i stanje se gradi iz tabele). To je odluka plana 11, koja do sada nije bila napravljena | `revive.api.test.ts`, B3 |
| B4 medium | razvojno pokretanje ispisuje ključeve, i kad su zadati iz okruženja | **primenjeno**: `startupLines` pokazuje ključ samo dok je razvojni podrazumevani | `player.api.test.ts`, B4 |

Uz to: stari test mrežnog dela je lažnim serverom slao ugovor 3; sada šalje tekući, jer se odgovor starijeg ugovora posle B2 namerno ne briše.

**Posle obrade:** testovi: server 116, telefon 92, simulacija 40, iPad 51, panel 17, `tsc`. **Prepravka materijalna: da.** Krug 1 je gotov, sa oba poziva. Sledi `confirm 06` (krug 2), kod Sol-a, za ispravke iz oba poziva.

---

## Apply — 06, krug 2 (confirm)

*`apply 06`, 2026-12-06 08:38. **Do roka je ostalo 2 h 37 min.** Verzija zahteva: `c02a93a`. `gpt-pass.md` ima „Confirm 06 — krug 2" i `CONFIRM_READY 06 krug 2`. Kod posle obrade: `bda9d47`, sa najnovijim taskom 05 (`63b7e06`, simulacija verzije 3) i taskom 07 (`442debe`). Lead: Claude (Opus 5.5).*

| Nalaz | Ishod |
|---|---|
| A1, A3, A4, A6, B1, B4 | zatvoreni u potvrdi |
| A2 | **zatvoren spajanjem**: ispravka je u kodu taska 05 (`845e899`, `client/src/main.ts` koristi `frozen.pack`), sada na grani taska 06. U browseru nije proveravano |
| A5, stari zapisi bez `requested` | **Deferred**: na javnoj adresi takvi zapisi postoje samo od pre `6b7cfd8`; ponovljen zahtev se za njih poredi posle istog koraka gašenja, kao ranije |
| A7, ime iz prvog položaja | **primenjeno; ranije osporavanje povlačim.** Ugovor, odeljak 2, doslovno kaže da server igrača upoznaje „iz prve runde ili prvog položaja koji stigne". Prvi položaj sada upisuje `player_named`, jednom po igraču, bez ključa; sam položaj se i dalje ne čuva. Test pada bez ispravke |
| A7, spisak igrača na panelu | **Deferred**: `GET /api/op/players` nabraja igrače sa rundom; igrač samo sa kule se tu pojavi posle prve runde, a do tada se sakriva po ID-ju |
| B2, B3 | zatvoreni delom u potvrdi; ostatak su C1 i C2 |
| C1 medium | **Deferred, uz pravilo vraćanja**: verzija na koju se vraća posle sledeće objave je `5c1612a`, koja prima regrutov izveštaj do 1800 poteza. Dok je prethodna `6b7cfd8`, vraćanje bi odbilo gust izveštaj regruta; poziv tada istekne, runda se šalje bez nastavka. Ne dira kriterijume 1 do 9 |
| C2 medium | **primenjeno**: `record` obuhvata i sam upis; svaka greška od upisa do izmene stanja zaustavlja proces. Test sa greškom posle COMMIT-a (Sol-ova proba) pada bez ispravke |

**Prepravka materijalna: ne** — dve male ispravke sa testovima i spajanje. Ništa nije osporeno, ništa blokirajuće ne ostaje; srednji nalazi koji ne diraju kriterijume su u `Deferred` (pravilo tima za review taskova izrade, `.workflow/config.md`).

**Posle obrade, sve provere nad `bda9d47`:** testovi: server 119, telefon 105, simulacija 80, iPad 51, panel 17, lint, `tsc`, gradnja. Oživljavanje od kraja do kraja preko pravog servera (`tools/revive.mjs`, simulacija 3): pad, regrut, nastavak do 1622, server ponovio istu visinu, dozvola potrošena. Rad bez mreže: 10 od 10.

**Zatvaranje čeka odluku G** (kartica): spajanje u `main` sa sobom nosi i kod taskova 05 i 07, čiji pregledi još traju.
