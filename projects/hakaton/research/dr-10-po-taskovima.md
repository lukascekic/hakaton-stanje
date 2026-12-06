# DR-10 po taskovima

*Napisao lead taska 01, 2026-12-06 03:05, po Lukinom `DIRECT`. Izvor: `research/dr-10-izvestaj.md`. Pitanje izveštaja: šta se na pravim telefonima lomi kod igre koja se otvara iz QR koda, a proba na računaru to ne pokaže.*

## Šta ovo jeste, a šta nije

- **Ne menja ugovor ni arhitekturu.** Nijedan nalaz ne traži drugu poruku ni drugu odluku. Potvrđuje invarijantu I7 (dodaci su dodaci), fiksni korak simulacije i proveru P5 kao prvi korak taska 04.
- **Donosi pravila za klijenta.** Ugovor ih ne pokriva jer nisu poruke. Zato su ovde, razvrstana po tasku.
- **Nivo dokaza.** Izveštaj je nivo 3. Tanak je i nema linkove. Dve stavke niže su zaključak lead-a, nivo 5, i tako su označene.

## Gde izveštaju ne verovati

Za ove dve tvrdnje važi tabela „Tvrdnje o browseru na iPhone-u i iPad-u" u `docs/arhitektura.md`, koja je nivo 2:

| Izveštaj kaže | Šta važi |
|---|---|
| U privatnom režimu čuvanje ne radi i upis baca grešku (izvor iz 2012.) | WebKit danas opisuje privremenu sesiju po kartici. Šta god da je tačno, svaki upis se radi uz hvatanje greške, a „sačuvano" se prikazuje tek kad upis uspe |
| Wake Lock ne radi na stranici dodatoj na početni ekran | Radi od iOS-a 18.4. U kartici Safari-ja radi od 16.4 |

Stavka o razilaženju simulacije potiče iz jednog projekta sa fizikom na razlomcima. Naša simulacija koristi samo cele brojeve, pa je to potvrda pravila, a ne nov rizik.

## Task 02 — dizajn

- **iPhone ne vibrira.** Vibracija sme da bude samo dodatak na Androidu; nijedan znak igraču ne sme da zavisi od nje.
- **Zvuk kreće tek posle dodira.** Ne računati na zvuk pre prvog dodira igrača.
- **Zona za upravljanje ne počinje od same leve ivice.** *Zaključak lead-a, nivo 5:* u prikazu Safari-ja unutar druge aplikacije povlačenje sa leve ivice zatvara ceo prikaz, a Kodee se vodi palcem levo i desno.

## Task 04 — najtanji put

- **Stranica:** `overscroll-behavior: none`, `touch-action: none` na platnu, bez zumiranja dvostrukim dodirom i štipanjem. Bez toga povlačenje nadole osvežava stranicu usred runde.
- **Bez istorije u browseru:** prelazak između ekrana ne pravi nove stavke istorije, da potez „nazad" nema gde da odvede.
- **Petlja igre izvršava onoliko koraka koliko je vremena prošlo,** a ne jedan po crtanju. iPhone u režimu štednje crta 30 puta u sekundi, noviji telefoni do 120.
- **Test za to.** *Zaključak lead-a, nivo 5:* ako petlja izvršava jedan korak po crtanju, telefon u režimu štednje igra upola sporije, zapis poteza je ispravan i server ga prihvata, pa bi tabelom vladali spori telefoni. Provera P5 to ne hvata, jer meri ishod, a ne brzinu. Treba test sa lažnim satom: na 30 i na 120 crtanja u sekundi petlja mora da izvrši 60 koraka u sekundi.
- **Gornja granica nadoknade.** *Zaključak lead-a, nivo 5:* petlja treba da dozvoli najmanje četiri koraka po crtanju, da i telefon koji crta 15 puta u sekundi igra pravom brzinom. Tek ispod toga igra sme da uspori.
- **Stranica u pozadini:** kad stranica nije vidljiva, runda se pauzira. Po povratku nema nadoknade vremena provedenog u pozadini.
- **Čuvanje na telefonu:** svaki upis uz hvatanje greške; ako ne uspe, igra radi dalje u memoriji.
- **Proba u Safari-ju na Mac mini-ju:** spisak iz odeljka 3 izveštaja. Koraci 1, 2 i 7 rade na Mac-u, a korak 6 delimično, kao prebacivanje kartice. Koraci za simulator samo ako je Xcode već instaliran. Korak 1 očekuje grešku pri upisu u privatnom režimu; to možda neće videti, i nije neuspeh probe.

## Task 05 — igra

- Sve iz taska 04 o petlji i pauzi važi i ovde, jer task 05 menja `sim/` i `client/src/game/`.
- **Zvuk:** otključati na prvom dodiru (dugme za početak runde).
- **Vibracija:** samo kao dodatak, uz proveru da postoji.
- **Tresenje telefona,** ako ne bude isečeno: iPhone traži dozvolu za senzor pokreta, i to posle dodira igrača. Bez dozvole moć mora da ima drugi način punjenja.
- **Upravljanje.** *Zaključak lead-a, nivo 5, iz stavke o levoj ivici kod taska 02:* radi kad povlačenje počne bilo gde na platnu, a ne samo od ivice.

## Task 06 — server i sala

- **Browser unutar druge aplikacije** (Instagram, TikTok, Facebook): vrlo verovatno nema service worker, a čuvanje mu je odvojeno od Safari-ja. Igra tu radi po I7. Vredi prepoznati taj slučaj i ponuditi „otvori u Safari-ju", jer inače identitet i rezultati ne prelaze u pravi browser.
- **Service worker je dodatak:** registruje se samo ako postoji; nijedan ekran ne čeka na njega.
- **Ekran sa QR kodom za oživljavanje:** tražiti Wake Lock, i ponovo ga tražiti kad stranica opet postane vidljiva. Na iOS-u starijem od 16.4 ga nema: ekran će se ugasiti, pa se po povratku stanje obnavlja iz sačuvane runde i čitanje se nastavlja.
- **Slanje posle povratka:** tajmeri u pozadini staju. Runda koja čeka šalje se čim stranica postane vidljiva, kako ugovor već traži.

## Task 07 — iPad i operater

- **Wake Lock na iPad-u:** radi u kartici Safari-ja. Na stranici dodatoj na početni ekran radi tek od iPadOS-a 18.4. Tražiti ga, i ponovo ga tražiti po povratku na stranicu.
- **Uputstvo operateru:** isključiti automatsko zaključavanje ekrana na iPad-u. To je jedini način koji ne zavisi od verzije.
- **Posle spavanja ili prelaska u drugu aplikaciju** stranica se obnavlja jednim čitanjem (I5).

## Task 09 — demo

- **QR kod skenirati kamerom telefona,** a ne iz druge aplikacije. Kamera otvara pravi browser.
- **Tvrdnja u prezentaciji** ostaje ona iz arhitekture: provereno u Safari-ju na macOS-u; za iPhone se oslanjamo na zvaničnu dokumentaciju.

## Šta izveštaj sam kaže da ne zna

- Kako se ponašaju browseri unutar pojedinih aplikacija; proverio je samo izveštaje o Facebook-u i Instagram-u.
- Kada telefon ugasi karticu u pozadini.
- Šta rade browseri pojedinih proizvođača Android telefona.

Svako od ovoga rešava samo proba na telefonu koji se zatekne u sali.
