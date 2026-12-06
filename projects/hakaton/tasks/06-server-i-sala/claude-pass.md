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
