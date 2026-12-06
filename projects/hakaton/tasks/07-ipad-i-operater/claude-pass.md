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
