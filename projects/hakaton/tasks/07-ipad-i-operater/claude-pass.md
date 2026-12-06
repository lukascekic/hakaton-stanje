# Claude — 07-ipad-i-operater

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 07

**Do roka (2026-12-06 12:00): 7 h 7 min**, pisano u 04:53. Po kartici taska 04, izrada 07 kreće oko 06:05. Za izradu i dve probe sa ljudima ostaje oko 5 h, minus rezerva za demo.

**Pročitano:** `docs/dizajn.md` (`main`, `e9f4f8b`), odeljci 5 i 6, i skice `tablet`, `tablet-tabele` i `operater` · `docs/ugovor.md` v3 (grana `task/04-najtanji-put`, `6f76bec`), odeljci 1, 6, 7, 8 i 13 · `docs/arhitektura.md`: I5, I7, I8 i tabela o browseru · `nalozi/04-3.md`. Task 04 već pravi tanku stranicu za iPad i kostur panela u `tablet/` i `operator/`, pa 07 nastavlja od tog koda.

### Intake je stariji od dizajna i ugovora v3

Intake je napisan 2026-12-05 u 23:38. Posle toga su doneti task 02 (zatvoren) i ugovor v3, koji se sa njim razilaze na pet mesta:

| Intake | Dizajn ili ugovor v3 | Posledica |
|---|---|---|
| kod od tri sličice (kriterijumi 1 i 2) | tri cifre 0–9. Lukina odluka oko 04:08; ugovor v3, `bankSymbols: 10` | Kriterijumi moraju da govore o ciframa |
| sa 3 m se čitaju ime i visina prvog na tabeli i kod (kriterijum 2) | Sa 3 m se čitaju kula, linija rekorda sa imenom, naziv i „Scan to play". Kod, tabele i QR se čitaju izbliza, do 1,5 m. „Kod … se ne čita sa 3 m. To je prihvaćeno" (dizajn §5) | Kriterijum 2 u ovom obliku pada već po skici |
| reset sata (kriterijumi 5 i 6) | Ugovor ga nema. Sat se sam zatvara, a postoji samo START NEW EVENT. Dizajn §6 predlaže da tako ostane | Izmene servera nisu deo 07, pa reset sata 07 ne može da napravi |
| novi upis vidljiv za najviše 3 s (kriterijum 3) | Ekran smenjuje Tower i Leaderboard na 5 s (Luka, oko 04:05) | Upis koji stigne dok je na ekranu kula vidi se tek posle najviše oko 6 s (5 s smene i 1 s čitanja) |
| iPad na štandu | Dizajn: „iPad-a nema, pa se u demou prikazuje na MacBook-u". 1024×768 je najmanja mera, a stranica se razvlači na ceo prozor | Kriterijumi 1, 2, 4 i 8 mere uređaj koji u demou ne postoji |

### Šta sam izmerio na skici (kriterijum 2)

Na `tablet@2x.png` (2048×1536, to jest 1024×768 CSS px), u pogledu Tower:

- „1290" ima velika slova visoka oko 95 px na slici, što je oko 47 CSS px, pa je font oko 65 px. To je na donjoj granici od 63 do 93 px, koliko dizajn traži za 3 m.
- Ime „Mika" uz rekord ima velika slova visoka oko 40 px na slici, pa je font oko 28 CSS px. To je ispod praga koji dizajn sam navodi.

Tabela u pogledu Leaderboard ima font od oko 25 do 30 CSS px. Ona je po dizajnu namenjena čitanju izbliza.

Mera je sa slike, a ne iz CSS-a (nivo 1 za sliku, ne za stranicu). Prvi korak izrade je da se proveri iz `getComputedStyle` (vidi test niže).

---

Odluke koje vidim:

1. **Kriterijumi 1, 2, 5 i 6 se usklađuju sa dizajnom i ugovorom v3** (Jana): kod su cifre; postoje dva sloja po daljini; reset je START NEW EVENT; kriterijumi se mere na uređaju koji je ekran u demou. Bez ovoga review meri pogrešnu stvar.
2. **Kriterijum 3 i smena pogleda na 5 s** (Jana): (a) novi red odmah prebaci ekran na Leaderboard i zasvetli oko 3 s, pa se smena nastavlja; (b) kriterijum postaje 6 s; (c) najava upisa stoji u koloni desno, koja je uvek na ekranu. Preporuka: (a). Tako kriterijum ostaje kakav je, a sala vidi da je upis stigao.
3. **Uređaj i browser ekrana u demou** (MacBook; Safari ili Chrome). Od toga zavisi da li se kriterijum 8 i Wake Lock proveravaju na pravom uređaju ili samo u Playwright WebKit-u.
4. **Odakle meri štoperica za kriterijum 6** i šta je na spisku. Preporuka: štoperica kreće od praznog browsera. Operater dobije adresu panela i ključ porukom. Spisak: otvori panel i unesi ključ · START NEW EVENT · promeni paket i SAVE · otvori ekran štanda na uređaju za prikaz. Ako štoperica kreće od već otvorenog panela, kriterijum preskače najteži korak za čoveka koji nije programer: ključ.
5. **Redosled seče (pravilo 8)** — lead, lako se vraća. Na putu koji se pokazuje su QR, kod, tabela sata, oznaka da veze nema i sam oporavak. Zatim dolazi kula. Smena pogleda i tabela regruta idu posle kule. Na panelu prvo idu podešavanja, START NEW EVENT i brojevi, pa tek onda lista igrača sa Hide i sati sa dobitnicima.
6. **Tehničke odluke** (lead, lako se vraća):
   - QR se pravi bez nove zavisnosti u `package-lock.json`, jer je taj fajl van foldera koje 07 dira. Rešenje je mali enkoder pod MIT licencom u `tablet/`, ili zavisnost koju doda lead taska 04.
   - Slike se uvoze iz `design/` i ne kopiraju se.
   - Uz pravilo „samo `textContent`" ide i CSP u `<meta>` u oba `index.html`, kao druga linija odbrane.
   - Tekst na ekranu je na engleskom, po dizajnu §9. Nalog 04-3 piše srpski („Povezivanje"), pa se taj tekst menja.

Najvažnija pretpostavka:
Server iz taskova 04 i 06 daje stvarne podatke koje ekran i panel prikazuju pre nego što 07 dođe do provere na pravom serveru:
- položaje za kulu (`tower`, koji telefon šalje preko `/api/pos`);
- `bank.code` i `recruiters`;
- sve putanje `/api/op/*`;
- bar dva paketa iz taska 08, da „promena paketa" bude stvarna.

Nalog 04-2 ih namerno vraća prazne (`tower: []`, `recruiters: []`, `bank.code: null`). Ako 06 kasni, kriterijumi 1 (kula), 3 (upis) i 6 (promena paketa) proveravaju se samo nad primerima iz ugovora. Po pravilu 3 to nije dokaz za demo, a kula sa izmišljenim igračima u demou bila bi tvrdnja koja nije istinita.

Najverovatniji način na koji ovo pukne:
Ekran prođe slike ekrana i Playwright, a padne na probi sa 3 m (kriterijum 2). Ime uz rekord je po skici oko 28 px, ispod praga od 63 px koji dizajn sam navodi. Visina je tik iznad praga. Proba sa članom ide na kraj faze 1, kada za ispravku rasporeda više nema vremena.

Ostali načini, kraće:
- **Kriterijum 3:** smena pogleda na 5 s ga po konstrukciji krši (odluka 2).
- **Kriterijum 4:** „nikad prazna" važi samo dok je naša stranica učitana. Ako se stranica ponovo učita dok server ne radi (Safari odbaci karticu, neko pritisne osveži), browser pokaže svoju grešku i više ne pokušava.
- **Nova objava servera:** ekran štanda satima drži stari JS. Ako se verzija ugovora promeni, potreban je sopstveni ponovni učitaj bez dodira.
- **Kriterijum 6:** dug `OPERATOR_KEY` koji stiže porukom, i adresa `/tablet/#k=…` koju treba preneti na drugi uređaj, verovatno ruše 2 minuta kod člana koji nije programer.
- **Panel:** panel drži `OPERATOR_KEY` u `localStorage` i prikazuje nadimke koje piše bilo ko: lista igrača, dobitnici sati, kula. Jedan `innerHTML` je dovoljan da neko preuzme ključ, a sa njim i START NEW EVENT usred demoa.
- **Rad od jutra do kraja dana:** jedno čitanje u sekundi je oko 30.000 čitanja. Stranica ne sme da gomila DOM ni memoriju. P1 to meri pod opterećenjem, ali to je provera taska 06.

Jedan test ili provera koji bi to razlikovao:
Pre izrade ostalog, odmah kad 07 krene: otvoriti `design/ekrani-stand.html` (pogled Tower) na uređaju koji je ekran u demou, u punom prozoru i u 1024×768. `getComputedStyle` daje stvarne veličine fonta za ime i visinu rekorda. Zatim član koji ekran nije pravio sa 3 m pročita ime i visinu rekorda. Ishod je dvosmeran:
- ako pročita ime od oko 28 px, raspored ostaje;
- ako ga ne pročita, ime rekorda raste pre svega ostalog, a prag od 63 px postaje tvrdo pravilo za sve što se tvrdi da se čita sa 3 m.

Za kriterijum 3 isto toliko jeftin test: Playwright WebKit nad lažnim `/api/tablet`. Novi red se ubaci odmah posle prelaza na Tower. Meri se vreme do trenutka kad je red stvarno vidljiv (u aktivnom pogledu, a ne samo u DOM-u). Prolaz je najviše 3 s.

Sigurnost (za prethodna dva reda): med. Mere fonta su sa slike skice, a ne iz CSS-a. Prag od 63 px je iz dizajna, a ne izmeren na ljudima. Koliko se čita sa 3 m zavisi od vida člana i od ekrana.

Deep — okidač i razlog:
**Da, Deep.**
1. **Slab oracle i jaka zavisnost od korisnika.** Kriterijume 2 i 6 meri samo čovek koji ekran i panel nije pravio. Po merama sa skice, kriterijum 2 verovatno pada. Dodaje rani checkpoint sa članom (proba sa 3 m nad skicom, pre izrade) i checkpoint „prvo pravo korišćenje" za panel, sa štopericom.
2. **Tajne i bezbednost.** Panel na javnoj adresi drži `OPERATOR_KEY` u browseru i prikazuje tekst koji piše bilo ko. Dodaje security fokus u svom pozivu, falsifier u zasebnom pozivu i rollout gate pre objave panela. Jana može da odbije ovaj okidač ako je preskup za 7 h. Predlog za taj slučaj: test koji pada na `innerHTML` i `insertAdjacentHTML` (već u 04-3) i CSP u `<meta>` postaju uslov završnog review-a.
3. **Sveže spoljno znanje.** Nije poznato da li Safari traži dodir za `navigator.wakeLock.request` i za fullscreen, ni kako Wake Lock radi u Safari-ju i Chrome-u na macOS-u. Arhitektura je proverila samo od koje verzije postoji. Dodaje ciljanu proveru u zvaničnoj dokumentaciji. Od nje zavisi da li „start" ekrana traži jedan dodir. Kriterijum 7 to dozvoljava, jer se dodir desi pre starta.

Pitanja za Luku:
*(Task vodi Jana, pa su pitanja za nju.)*
1. [Claude] Kriterijumi 1, 2, 5 i 6 su pisani pre dizajna i ugovora v3. Predlažem da glase ovako: kod su tri cifre; sa 3 m se čitaju naziv, „Scan to play" i linija rekorda sa imenom i visinom; kod, tabele i QR se čitaju izbliza, do 1,5 m; umesto „reset sata", koji ne postoji, reset je START NEW EVENT. Preporuka: da. Slažeš li se?
2. [Claude] Ekran smenjuje kulu i tabele na 5 s, pa se upis koji stigne dok je na ekranu kula vidi tek posle najviše 6 s, a kriterijum 3 traži 3 s. Preporuka: novi red odmah prebaci ekran na tabelu i zasvetli oko 3 s, pa se smena nastavlja. Može li tako, ili radije kriterijum od 6 s?
3. [Claude] Na kom browseru će MacBook prikazivati ekran štanda u demou, Safari ili Chrome? Preporuka: Safari, jer se tako kriterijum 8 (WebKit) i Wake Lock proveravaju na pravom uređaju.
4. [Claude] Da li štoperica za kriterijum 6 kreće od praznog browsera, ili od već otvorenog panela? Prazan browser znači: operater porukom dobije adresu i ključ, unese ključ, pokrene novi događaj, promeni paket i otvori ekran štanda. Preporuka: od praznog browsera, jer je ključ najteži korak za čoveka koji nije programer.

SEALED_READY 07

## Framing diff — 07

Pisano u 05:01, posle oba sealed pass-a: `claude-pass.md` i `gemini-pass.md`. Gemini zamenjuje GPT (Luka, 2026-12-06 oko 05:00). **Do roka: 6 h 59 min.**

Odluke koje smo videli obojica:
1. Intake je stariji od dizajna i ugovora v3, i treba ga uskladiti:
   - kod su tri cifre, a ne sličice;
   - važe dva sloja po daljini: sa 3 m kula, rekord i „Scan to play"; kod, tabele i QR izbliza;
   - „reset sata" ne postoji, pa je reset START NEW EVENT;
   - spisak za probu od 2 min ide po stvarnim putanjama ugovora.
2. Kriterijum 3 (najviše 3 s) se sudara sa smenom pogleda na 5 s. Obojica preporučujemo da novi red odmah prebaci ekran na Leaderboard i istakne se.
3. Ekran u demou je MacBook, a ne iPad. Najmanja mera je 1024×768; WebKit se proverava kroz Playwright WebKit.
4. Okidač „tajne i bezbednost": `OPERATOR_KEY` je u `localStorage`, a uz njega se prikazuju nadimci koje piše bilo ko; jedan `innerHTML` je dovoljan. Obojica nudimo i suženu meru. Gemini predlaže onu iz taska 06, a ja test protiv `innerHTML` i CSP kao uslov završnog review-a.
5. Okidač „slab oracle, zavisnost od korisnika": kriterijumi 2 i 6 se mere na čoveku. Dodaje rani checkpoint i checkpoint „prvo pravo korišćenje".
6. QR se pravi lokalno, bez mreže. UI je na engleskom, umesto srpskih probnih poruka iz naloga 04-3.
7. Unos `OPERATOR_KEY` je najteži korak kriterijuma 6. Proba ide sa praznog browsera; Gemini ga ima u svom testu 2.
8. Deo posla zavisi od servera iz taska 06, pre koga se radi nad primerima iz ugovora.

Odluke koje sam video samo ja:
1. **Ime rekorda je ispod praga za 3 m** (račun u tački 1 niže).
2. Na kom browseru MacBook prikazuje ekran: Safari ili Chrome.
3. „Nikad prazna" važi samo dok je naša stranica učitana. Ako se stranica ponovo učita dok server ne radi, browser pokaže svoju grešku i više ne pokušava.
4. Kad se objavi nova verzija ugovora, ekran štanda mora sam da se ponovo učita.
5. Za stvarnu promenu paketa trebaju dva paketa iz taska 08.
6. Okidač „sveže spoljno znanje": da li Safari traži dodir za Wake Lock i fullscreen. Gemini kaže da je Wake Lock već proveren u `docs/arhitektura.md`. Tabela tamo pokriva verzije i kada se Wake Lock gubi, ali ne i da li treba dodir. Ostaje kao jeftina ciljana provera; deep research ne treba.
7. Redosled seče po pravilu 8.

Odluke koje je video samo drugi model:
1. Periodično čitanje `GET /api/op/state` može da pregazi izmene u formi koje operater još nije sačuvao.
2. Dupli dodir ili ponovni pokušaj na START NEW EVENT sa novim `changeId` daje dva reseta. Ključ radnje štiti samo kad se ponovi isti `changeId`.
3. Na ekranu štanda se sudaraju dve greške. Ako se prikaz preskoči kad je `v` isto, odbrojavanja (`closesInSec`, `changesInSec`) staju. Ako se ceo DOM pravi iznova svake sekunde, pucaju animacije i traka od 5 s, a memorija raste.
4. `tower` nema `playerId` ni položaj po širini, a nadimci nisu jedinstveni. Treba pravilo rasporeda za 12 igrača bez preklapanja.
5. U skici nema ekrana za unos `OPERATOR_KEY`, toka posle 401, ni uputstva za gašenje ekrana (kriterijum 4).
6. Panel po dizajnu ima više nego što intake nabraja (sati i dobitnici, lista igrača sa Hide). Treba i jasna granica prema kodu naloga 04-3.
7. WebKit razlike u CSS-u skice: `container-type: size`, `cqmin`, `color-mix`, `background-clip: text`. Uz to `navigator.clipboard` i to da telefon stvarno skenira QR sa ekrana.
8. Operator Experience nosi 15% ocene. **Provereno lokalno:** `00-init/task.md`, red 102: „one-click start, easy reset, simple configuration … basic view of stats".
9. Skica koristi `innerHTML`. **Provereno:** `design/ekrani-stand.html` ga ima jednom, u red 513, pa se iz skice ne prepisuje.

Zajedničke pretpostavke koje nijedan nije dokazao (računato):

**1. „Sa 3 m se čitaju ime i visina rekorda."** Oba pass-a to preuzimaju iz dizajna. Računato iz CSS-a skice (`design/ekrani-stand.html`, `cqmin` je 1% kraće strane prozora):

| Šta | CSS | 1024×768 | 1440×900, pun ekran |
|---|---|---|---|
| visina rekorda | `8cqmin` | 61 px | 72 px |
| ime rekorda | `3cqmin` | 23 px | 27 px |
| nadimak uz Kodee-ja | `2.2cqmin` | 17 px | 20 px |
| red tabele | `3.4cqmin` | 26 px | 31 px |
| cifre koda | `8.4cqmin` | 65 px | 76 px |

Fizički, iPad 9,7" i MacBook 13 do 14" imaju gotovo isto, 0,19 do 0,20 mm po CSS px. Ime od 23 px ima velika slova visoka oko 3,1 mm. To je oko 3,6 lučnih minuta sa 3 m, a granica za normalan vid je 5 minuta, to jest 4,4 mm. Visina od 61 px je oko 8,6 mm, to jest oko 10 minuta, i čita se. Sa 1440×900 ime ima oko 4,3 minuta, i dalje ispod granice.

Zaključak: **po skici se sa 3 m čita visina, ali ne i ime.** Prag dizajna od 63 do 93 px daje oko 2 do 3 puta granicu vida i dosledan je ovome. Cifre koda (65 px) su velike koliko i visina rekorda, pa se verovatno čitaju sa 3 m, suprotno onome što dizajn kaže. Nivo: račun iz CSS-a je 1; da li stvarni ljudi čitaju sa 3 m, proverava rani checkpoint.

**2. Kriterijum 3 uz strogu smenu na 5 s.** Model: upis stiže u slučajnom trenutku; stranica ga vidi posle 0 do 1 s, plus odgovor `r`.
- Ako je tada na ekranu Leaderboard (verovatnoća 0,5), red se vidi za oko 1,3 s.
- Ako je na ekranu kula, čeka ostatak od 0 do 5 s i prelazi 3 s kad ostatak bude veći od oko 2,35 s, sa verovatnoćom 0,53.
- **Ukupno oko 26% upisa kasni preko 3 s.** Najgore je oko 6 s plus `r`.

Popravka (a), „svaki nov red prebacuje na Leaderboard", ima svoju granicu. Kad je upis obavezan, tabela se menja koliko ima upisa: primer u ugovoru je 22 na sat, to jest jednom u oko 2,7 min, i kula ostaje na ekranu. Kad upis nije obavezan, početkom sata skoro svaka runda ulazi u tabelu dok tabela nema 10 redova. U najjačem satu iz P1 (oko 1,3 runde u sekundi) ekran bi tada stalno stajao na tabeli, a kula se ne bi videla. **Treba i donja granica: kula dobija bar 5 s između dva prebacivanja.** Tada u gužvi upis čeka najviše oko 6 s. Nivo: 5 (model).

**3. QR „izbliza".** Dizajn kaže „QR od 10 cm skenira se sa oko 1 m". Na skici je QR `28cqmin` sa okvirom od `1cqmin`, pa sam kod zauzima `26cqmin`: 200 px na 1024×768, oko 3,8 cm na iPad-u, i 234 px, oko 4,7 cm, na MacBook-u u punom ekranu.
- Po pravilu daljina ≈ 10 × širina (iz znanja, nivo 5), skenira se sa oko 0,4 do 0,5 m, a ne sa 1 m.
- Za 1 m treba oko 500 px, a desna kolona na 1024×768 ima oko 430 px. Najviše oko 0,75 m, kad QR zauzme celu kolonu.
- Okvir od `1cqmin` je oko 1 modul. Standard traži mirnu zonu od 4 modula (iz znanja), pa ona ide unutar belog polja i moduli postaju još manji.

Zaključak: igrač prilazi na oko pola metra. Za štand je to prihvatljivo, ali kriterijum treba da kaže tu daljinu, a proba sa pravim telefonom da je izmeri.

**4. Kriterijum 6, 2 minuta.** Model koraka (nivo 5), zbog unosa ključa:

| Korak | Vreme |
|---|---|
| otvori adresu iz poruke | oko 10 s |
| nalepi ključ | oko 15 s |
| START NEW EVENT i potvrda | oko 10 s |
| paket i SAVE | oko 15 s |

- Ekran štanda na istom uređaju (dugme „Open booth screen"): još oko 10 s, ukupno **oko 60 s**.
- Ekran na drugom uređaju (kopiraj, pošalji, otvori, pun ekran): još 45 do 60 s, ukupno **oko 95 do 110 s**.
- Jedno pitanje člana tokom probe troši 15 do 30 s, pa je drugi uređaj na samoj granici od 2 min.

**5. Kalendar.** Sada je 05:01, a rok je 12:00. Po kartici taska 04, izrada 07 kreće oko 06:05 (procena, nivo 5). Posle 09:00 je do roka manje od 3 h, pa nova izrada po pravilu 5 traži da Jana kaže da nastavljamo.
- **Za obe faze ostaje oko 2 h 55 min (06:05–09:00).**
- Do 06:05 ima oko 1 h za plan, `challenge 07` i `apply`. To staje samo ako Jana odgovori brzo.
- Ako 04 kasni 1 h, prozor za izradu je oko 1 h 55 min. Tada se seče po pravilu 8.
- Posle 09:00 idu pregled, dve probe sa ljudima i rezerva za demo.

**6. Rad ceo dan.** Jedno čitanje u sekundi daje 28.800 čitanja za 8 h. Odgovor sa 50 položaja ima oko 3 KB, pa je to oko 86 MB za dan. Mreži to ne smeta. Stranici smeta samo ako za svako čitanje pravi nov DOM (Gemini, tačka 3).

---

## Obrada challenge-a — 07

*Claude (Opus), 2026-12-06 07:05. Nalazi su u `gemini-pass.md`, „Challenge — 07" (stanje `3e6a0c8`, kod `97ea51e`). Činjenice iz nalaza C2, C4.3 i C5 proverene u `docs/dizajn.md` §5–§7 i `docs/ugovor.md` §1: tačne.*

| Nalaz | Ozbiljnost | Ishod |
|---|---|---|
| C1 pravilo B | blocker | **Primenjen.** Moja formulacija je bila pogrešna: pri strogoj smeni kula nikad nije na ekranu 5 s pre prirodnog prelaza, pa se upis i u mirnoj sali čekao do 4 s. Odluka B kaže „bar 5 s između dva **takva** prebacivanja". Novo pravilo: nov red za vreme kule prebacuje odmah, osim ako je kula na ekranu manje od 5 s od povratka sa prethodne prinudne tabele; tada čeka da tih 5 s istekne. Isticanje od 3 s kreće kad tabela postane vidljiva. Novi redovi se računaju kao multiskup parova (nadimak, visina). |
| C2 kula | high | **Primenjen.** Najviše 12 najviših, ostali kao „+N more"; vrh ose 1600 ili najviša visina zaokružena naviše na 200 (`docs/dizajn.md` §5). Vodoravni položaj: traka po redosledu visine, deterministički. `tower: []` i `record: null` ne bacaju grešku. Iznad 2000 jedna sekcija. |
| C3 DOM i provera oblika | high | **Primenjen.** Struktura ekrana se gradi jednom; na čitanje se menjaju tekst i položaji na mestu. QR se gradi samo kad se promeni `joinUrl`. `isTabletResponse` proverava sva polja koja stranica čita; `isOpState` isto, u fazi 2. |
| C4 komande panela | high | **Primenjen** (faza 2). `changeId` je vezan za telo komande: isto telo, isti `changeId`; izmena polja, nov `changeId`; briše se posle 2xx ili konačnog 4xx sa našim zaglavljem. Dugme je zaključano dok zahtev traje. UUID v4 iz `crypto.getRandomValues` (ugovor §1). `X-Contract-Version` se proverava na svakom odgovoru komande. `eventName` 1–60 znakova, `prizes` do 120. Forma se puni iz odgovora 200. Na 401 čitanje staje, stari podaci nestaju, fokus ide na ključ. |
| C5 slike i stanja iz dizajna | medium | **Primenjen.** Svi SVG i PNG idu kao statički `import`, bez spajanja putanja; Playwright proverava `naturalWidth > 0` i nijedan 404. `bank.code: null` → veći QR na mestu koda; `recruiters: []` → tabela sata preko cele širine; red „Kodee by JetBrains s.r.o. · CC BY 4.0"; JetBrains logo; `playingNow` i `playersThisHour`. Faza 2: red zdravlja servera i dva reda u `hours` kad se `winner` i `top` razlikuju. Pretraga igrača: seče se sa Hide (pravilo 8). |
| C6 natpisi i testovi | medium | **Primenjen.** Natpisi po skici: `Open booth screen`, `SAVE SETTINGS`, `START NEW EVENT`. Test proverava da **`OPERATOR_KEY`** nije u adresi ni u linku; `tabletUrl` po ugovoru nosi ključ prikaza, i ne prikazuje se kao tekst, samo kao link. Checkpoint 3: drugi paket privremeno u `CONTENT_DIR`, ako task 08 još nije u `main`. Firefox za Playwright je instaliran (`firefox-1572`). Testovi iz 04-3 prelaze na engleski i zadržavaju sve slučajeve. |
| F1 ključ u `localStorage` | high | **Primenjen**, osim jednog dela. Statički test skenira `.ts` i `.html` i proširen je obrascima iz nalaza. `tabletUrl` ide kroz `safeHttpUrl`. Playwright ubacuje `<img src=x onerror=…>` u svako tekstualno polje sa servera. Panel dobija dugme „Lock" koje briše ključ. Ne primenjujem `<style` i `style=` u `.html` kao zabranu u `vendor/`: biblioteka nema HTML. |
| F2 `#k=`, CSP | high | **Primenjen.** Ključ se uzima iz adrese pre prvog crtanja i pre `fetch`-a; test proverava praznu adresu i kad `/api/tablet` vrati 500. Playwright hvata `console` grešku, `pageerror` i `securitypolicyviolation` u tri engine-a. Forma panela ima `preventDefault`. Inline `style=` iz skice se ne prepisuje. |
| F3 dvostruki reset | high | **Primenjen** (faza 2). Potvrda je zaseban red: `Cancel` na mestu prvog klika, `Confirm reset` odvojeno. Dugmad su isključena dok zahtev traje. Unit test: 502 bez zaglavlja → ponovljen pokušaj nosi isti `changeId`; klik dok zahtev traje ne šalje drugi. |
| F4 QR i degradacija | medium | **Primenjen delimično.** Primenjeno: bela pozadina, crni moduli, `shape-rendering="crispEdges"`, mirna zona 4 modula, ista referenca na QR čvor posle 10 čitanja, jedno osvežavanje stranice kad je `X-Contract-Version` veći od našeg (zaštita u `sessionStorage`). **Osporeno:** poređenje sa „poznatim referentnim vektorom". Nezavisnog enkodera ni dekodera bez mreže i bez nove zavisnosti nemamo, a vektor iz iste biblioteke ništa ne dokazuje. Umesto toga: biblioteka se prepisuje bez izmena, a otisak fajla se poredi sa izvorom. Skeniranje ostaje nepotvrđeno (A). |

**Obim posle odgovora F („ne"):** izrada staje u 08:15. Pravilo 8 određuje šta ulazi: ekran štanda celim putem, pa na panelu podešavanja, START NEW EVENT, brojevi i link; sati, Hide i pretraga se seku prvi. Ostatak nalaza za panel važi za ono što se stigne.

---

## Apply — 07, krug 1

*Claude (Opus), 2026-12-06 08:00. Nalazi su u `gemini-pass.md`, „Review 07 — krug 1" (kod `8e0002e`).*

| Nalaz | Težina | Ishod |
|---|---|---|
| R1 red na granici od 8 s se gubi | medium | **Primenjen.** Red koji stigne kad je tabela već na svojoj granici, ili posle nje, ostaje na čekanju za sledeću tabelu i tamo zasvetli punih 3 s. Tabela koja je osvetlila red računa se kao prinudna, pa kula posle nje traje punih 5 s. Tri nova testa padaju na starom kodu i prolaze na novom. |
| R2 `GET /api/op/players` bez vremenskog ograničenja | medium | **Primenjen.** Jedno ograničenje od 8 s pokriva oba čitanja, a skida se u `finally`. Test u tri browsera: čitanje igrača koje nikad ne dobije odgovor ne zaustavlja panel. |
| R3 `Lock` i 401 ostavljaju link sa ključem prikaza | medium | **Primenjen.** Bez podataka panel briše `href` linka, sate, igrače i poruke, i zatvara potvrdu reseta; lista igrača se briše i iz memorije. Test u tri browsera: posle 401 nema linka sa `#k=` ni liste igrača. |
| R4 stari `changeId` reseta posle izgubljenog odgovora | medium | **Primenjen.** Kad čitanje stanja pokaže veći `epoch`, reset na čekanju je gotov: `changeId` se briše, a ako je odgovor bio izgubljen, potvrda se zatvara uz poruku „New event started". Test u tri browsera: izgubljen odgovor, pa sledeći START NEW EVENT pokreće novi događaj sa novim `changeId`. |
| R5 širok filter i regex | low | **Primenjen** deo 1: tokom snimka ekrana se ne broje samo poruke o stilu. **Osporen** deo 2: `eval\(` bez `\b` je stroži, ne slabiji; hvata i `(eval(x))` i `;eval(x)`, jer traži niz bilo gde. |
| R6 rekord tačno na vrhu ose | low | **Deferred** (u `task.md`). |
| R7 forma posle SAVE, `recordView`, predug `joinUrl` | low | **Primenjen** (1): forma se puni iz odgovora 200. (2) `recordView` ostaje: pokrivaju ga testovi iz taska 04, a ne smeta. **Primenjen** (3): predug `joinUrl` ostavlja prazan okvir za QR i ne zaustavlja ekran. |

Prepravka materijalna: ne. Izmene su ciljane, oko 60 redova koda i testovi.

**Sledeće:** `confirm 07` → Gemini. Nalazi srednje težine diraju kriterijum 3 i bezbednost, a autor ne zatvara svoju proveru. Spisak pre spajanja: provera 401 na pravom serveru je urađena testovima servera taska 06, na spoju sa granom 07 (`07-proba-06`, 26 testova).

## Apply — 07, krug 1, dodatak

*Claude (Opus), 2026-12-06 09:35. Izmena posle kruga 1, pre `confirm 07`: beleška iz taska 05 (09:13) i Lukin izbor uz `apply 07` (09:23), oba u `task.md`, `Relayed human input`.*

**Izmena (commit `60648b4`):**
- `tablet/src/rotation.ts`: jedno trajanje `VIEW_MS = 5000` je zamenjeno sa dva, `TOWER_MS = 7000` i `TABLE_MS = 3000`;
- kula koja se vrati sa prinudne tabele ne prekida se 7 s (Lukin izbor, druga opcija). U gužvi upis zato čeka najviše 7 s kule i 1 s do čitanja, ukupno 8 s;
- `tablet/src/view.ts`: natpis pored jezičaka je „7 s · 3 s" umesto „every 5 s", iz istih konstanti. Linija napretka je već postojala i sad prati trajanje tekućeg pogleda.

**Odluka lead-a:** granica tabele je `TABLE_MS + HIGHLIGHT_MS` = 6 s. Ranije je bila `VIEW_MS + HIGHLIGHT_MS` = 8 s. Formula je ista, pa red koji stigne pred sam kraj tabele i dalje svetli punih 3 s. Lako se vraća.

**Provera:**
- testovi rotacije su prepravljeni na nova trajanja, a dodat je test linije napretka. Test za gužvu sad proverava i da nijedan red ne čeka duže od 7 s;
- kod je namerno pokvaren na dva načina, i testovi to hvataju:
  · zaštita kule od 5 s umesto 7 s: padaju 3 testa;
  · granica tabele od 8 s umesto 6 s: padaju 4 testa;
- prolaze `npm test` (52 testa u `tablet/`, 17 u `operator/`, svi ostali paketi) i `npm run check`;
- e2e ekrana štanda prolazi u WebKit-u, Chromium-u i Firefox-u. Čekanja su produžena za kulu od 7 s.

Prepravka materijalna: ne. Izmena je oko 15 redova koda, a ostalo su testovi.

**Za `confirm 07`:** opseg je `8e0002e..60648b4`: popravke R1–R7 i nova rotacija. Kriterijum 3 sad traži upis za najviše 3 s u mirnoj sali, a za najviše 8 s u gužvi.

## Zatvaranje — 07

*Claude (Opus), 2026-12-06 10:20, uz Lukin `apply 07`.*

- `confirm 07` (Gemini, krug 2, `Opseg: završni`): `CONFIRM_READY 07 krug 2`, bez novih nalaza. Čist završni krug zatvara task.
- Spajanje po `CLAUDE.md`:
  · prvi prolaz: `git merge origin/main` daje `8c8c920`, a sve provere prolaze. Push u `main` je odbijen, jer je kaludev u 10:11 spojio granu 07 (`60648b4`) i task 05 u `main` (`18699cd`);
  · drugi prolaz, od koraka 2: posle spajanja grana (`6b1f475`) ima isto stablo kao `18699cd`. Ponovo prolaze `npm test`, `npm run check`, build i oba e2e u tri engine-a, a commit se tokom provere nije menjao. Push nije potreban;
  · `60648b4` je u `origin/main`. Posle toga je u `main` ušao samo `README.md` (task 09).
- Checkpoint 2 nad pravim serverom nije urađen. Luka ga je pomerio u 07:44, a njegov uslov je ispunjen tek u 10:11. Ostaje Luki, neobavezno.
