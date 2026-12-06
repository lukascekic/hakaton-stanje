# Claude — 05-igra

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 05

*Piše Claude Opus 5.5, sesija na Lukinom laptopu, 2026-12-06 u 04:53. Kartica za ovaj task navodi Fable, a Luka je kapiju poslao ovoj sesiji. **Do roka (12:00): 7 h 07 min.** Ova kapija nije nova izrada, pa pravilo 5 o tri sata ovde ne važi.*

*Pročitao sam `task.md` i `luka.md` ovog taska. Iz `00-init/task.md`: odeljke „DR-9, tri Lukina pravca…", „Skakač sa kapijama…", „Odluka i graf" i checkpoint C2. Iz `origin/main` (`e9f4f8b`): ceo `docs/dizajn.md`, iz `docs/ugovor.md` odeljke 3, 4, 9, 10 i 13, iz `docs/arhitektura.md` redove o semenu i proveri P5. Sa kartica 02 i 04 pročitao sam samo vrh. Kod taska 04 nisam čitao, jer još nije u `main`. Tuđi pass fajl nisam otvarao.*

Odluke koje vidim:

1. **Intake i dizajn se razilaze na pet mesta.** Dizajn je kasniji i Luka ga je prihvatio (A: `docs/dizajn.md`).
   - **Kriterijum 5** traži na kraju runde brojeve po činovima (ručno, IDE, Air) i dugmad „ponovo, oživi, upiši". Dizajn, odeljak 4: brojeva po činovima nema, jer ih je Luka izbacio. Oživljavanje je na ekranu `tel-pad`, pre slanja runde. Dugme „Enter booth code" postoji samo uz `why: "needs_bank"`.
   - **Kriterijum 1** traži novu rundu „jednim dodirom" posle pada. Kad je oživljavanje uključeno, dizajn posle prvog pada pokazuje `tel-pad` (GET REVIVED ili Finish round), pa do nove runde idu dva dodira.
   - **Kriterijum 2** traži pomoć „pri prvom susretu sa parom", a C2 po tome definiše susret bez pomoći kao drugi i treći susret sa istim parom. Dizajn daje sijalicu samo na prvom redu runde i kroz moć IDE. Ostali prvi susreti su bez pomoći.
   - **Kriterijum 9** traži bar pet stavki osećaja. Dizajn, odeljak 8, ima četiri obavezne, a peta je „ako ima vremena".
   - **Kriterijum 4** traži „jednu stvar koju igrač mora da pregleda i ispravi". U dizajnu igrač izmišljenu stepenicu prepozna i zaobiđe; ništa ne ispravlja. To bih računao kao ispunjeno. Odluka je lead-ova i lako se vraća.

   Predlog: kriterijumi se prepisuju po dizajnu. Pitanje 1.

2. **Zbog istog semena za ceo sat, mesto prave kapije može da se zapamti.** Izvori: `docs/arhitektura.md` („Podrazumevano svi u istom satu dobijaju isto seme"); ugovor, odeljak 3 (sa istim opisom runde sme da se odigra više rundi); dizajn, odeljak 1 („redosled u krugu i mesto prave kapije određuje seme"). Posledica je moj zaključak (nivo 5), a proverava je test (a) niže: ko odigra dve runde u istom satu, kapije prolazi napamet, „levo, desno, levo", bez čitanja čipa. Tako „Kotlin se vidi u potezu" pada baš kod igrača koji se vraćaju, a C2 meri pamćenje umesto čitanja. Izlaz postoji i bez izmene ugovora: `docs/dizajn.md` sme da traži više staza po satu, a mesto prave kapije može da zavisi i od toka runde, unutar `sim/`. Bira se između jednake staze za sve u satu i kapija koje se ne pamte. Pitanje 2.

3. **Prag C2 je jednak slučaju.** Na redu sa dve kapije nasumičan izbor pogađa 50%, a C2 traži „bar polovinu". Većina redova ima dve kapije: na Normal tri kapije dolaze tek od petog reda, i samo za par sa dve zamke. Po modelu početnik vidi 3 reda, a prosečan igrač 8. C2 bi zato prošao i kad niko ne čita, a pravilo za stop bi se palilo na šum. Prag treba meriti prema slučaju, posebno za dve i za tri kapije.
   Ni rok C2, 06:30, ne može da se ispuni. Izrada taska 05 kreće kad se zatvori 04, oko 06:05 po kartici taska 04, a paket Kotlin iz taska 08 stiže najranije oko 07:10. Pitanje 3.

4. **Za koga je runda od 40 do 90 s.** Kriterijum 3 meri na članovima tima. Posle sati probanja tim igra kao „dobar" igrač, a za njega model iz dizajna daje medijanu 106 s. Ako se brojevi podese tako da tim stane u 90 s, početnik pada pre 30 s. Pitanje 4.

5. **Redosled faza** (predlog za lead-a, lako se vraća). Stavke osećaja 1 do 4 ulaze u fazu 1, a ne u fazu 3: dodir bez kašnjenja, popustljivost, odgovor u istom frejmu i krive. Jeftine su kad se ugrade od početka, a skupe kad se dodaju na kraju. Faza 3 se uz to prva stiska kad vreme ističe. Kraj runde (`tel-kraj`) ide u fazu 2, jer bez njega ne rade ni oživljavanje ni upis iz taska 06.

6. **Raniji početak dela u `sim/`** (odlučuje Luka). Kapije, roj i moći mogu da se pišu i provere u `sim/` bez telefona, botovima. Ako 05 sme da počne čim je spojen deo taska 04 koji pravi `sim/` i P5 prolazi, a ne tek kad se ceo 04 zatvori, dobija se oko sat vremena. Pitanje 5.

7. **Vlasništvo** (predlog za lead-a). Po dizajnu `design/tuning.json` prelazi u task 05, ali `design/` nije u redu „Dira". Lead u „Dira" dodaje samo `design/tuning.json` i `design/check-tuning.mjs`, ili se fajl seli u `sim/`. `check-tuning.mjs` ostaje provera posle svake promene broja. Granica između `client/src/ui/` (05) i `client/src/hall/` (06) na ekranu `tel-pad` mora da bude jedna funkcija iz interfejsa telefona taska 04, a ne dogovor u hodu.

8. **Kad sme da se menja simulacija** (predlog za lead-a). Svaka izmena koda u `sim/` menja `SIM_VERSION`. Telefoni sa starom verzijom tada ponovo učitaju stranicu, a runde u toku dobijaju `old_version` i ne ulaze u tabelu (ugovor, odeljci 3 i 4). Promena broja u `tuning.json` ne menja verziju, jer ide kroz `configHash`, ali traži novu objavu servera. Kad sala počne da igra (C3, od 08:00), kod u `sim/` se menja samo uz Lukino odobrenje.

Najvažnija pretpostavka:
Da igrač u vremenu koje ima zaista pročita problem i čip, i da izbor kapije zavisi od toga šta zna. Po dizajnu igrač na početku runde ima oko 4 s, a pri kraju, na najmanjem ekranu, 1 do 1,5 s. Na toj pretpostavci stoji ceo cilj „Kotlin i Air se vide u samom potezu", a nije izmerena. Proba u tasku 02 gledala je samo mirnu sliku, bez žurbe (nivo 5). Model iz dizajna kaže da onaj ko zna sve parove stiže samo 1,31 puta više od onoga ko pogađa nasumice.

Najverovatniji način na koji ovo pukne:
U brzini igrači biraju kapiju bez čitanja: palcem prate platforme da bi preživeli, a ko se vraća, pamti mesta kapija iz istog semena. Udeo pravih izbora ostaje na slučaju, oko 50% na dve kapije. C2 kakav je sada to ne vidi, jer mu je prag jednak slučaju. Tim zatvara task u uverenju da Kotlin nosi igru, a Kotlin je samo ukras.

Jedan test ili provera koji bi to razlikovao:
Dva dela, oba jeftina.
(a) **Pre ljudi, u `sim/` (nivo 1).** Tri bota: jedan ne pomera palac, drugi bira nasumično, a treći u drugoj rundi sa istim semenom bira mesto koje je bilo tačno u prvoj. Prva dva igraju na 200 semena. Na redovima bez sijalice sva tri moraju da budu blizu slučaja: oko 50% na dve kapije, oko 33% na tri. Ako bot koji pamti pogađa preko 90%, mesto kapije se pamti, i to se rešava pre igranja sa ljudima. Bot koji ne pomera palac usput proverava pravilo „centar tačno na granici pripada levoj ploči": prava kapija ne sme da bude češće levo.
(b) **Sa ljudima.** Igra za svaki red beleži broj kapija, da li je bila sijalica, izbor, i vreme od ulaska reda u kadar do linije okidanja. C2 prolazi kad je udeo pravih na redovima bez pomoći jasno iznad slučaja: na primer bar 21 pravi od bar 30 susreta sa dve kapije, to jest 70%. Pri slučaju od 50% to je p ≈ 0,02. Redovi sa sijalicom vode se odvojeno.

Sigurnost (za prethodna dva reda): med. Da je prag C2 jednak slučaju i da sat ima jedno seme, piše u dokumentima (A). Da će igrači zaista birati nasumice ili napamet, moja je procena (nivo 5).

Deep — okidač i razlog, ili "ne":
Da, dva okidača.
1. **Slab oracle, kasni signal, zavisnost od korisnika.** Da li je igra zabavna, da li se čip čita u brzini i koliko traje runda vidi se tek kad ljudi igraju igrivu verziju, i to ne meri nijedna izvršna provera. Okidač dodaje checkpoint-e u pet polja: preformulisan C2 i jedan sa Lukom posle faze 1. Dodaje i ranu igrivu verziju i „prvu stvarnu upotrebu" (C3).
2. **Ugovor u upotrebi.** `sim/` (interfejs iz ugovora, odeljak 10, `SIM_VERSION` i `maxHeight`) koristi server taska 06 kad ponavlja rundu, a telefoni u sali kad nastavljaju zamrznutu rundu. Kapije, roj i moći menjaju simulaciju. Ako se izgubi determinizam, pada tvrdnja „server sam računa rezultat". Izmena za vreme događaja šalje runde u toku na `old_version`. Okidač dodaje:
   - review sa fokusom na ugovor i invarijante: isti ishod u Node-u, Chromium-u i WebKit-u, sa ponovljenom P5 na rundama koje imaju kapije, roj i Air; visina nikad iznad `maxHeight(steps)`, ako se pravi rezervni režim; zastoj od 40 do 80 ms na pravoj kapiji samo u crtanju, nikad u simulaciji;
   - rollout gate pre objave nove verzije simulacije dok sala već igra.

Pitanja za Luku:
1. [Claude] Da li kriterijume 1, 2, 5 i 9 prepisujem po dizajnu? To znači:
   - na kraju runde nema brojeva po činovima;
   - kad je oživljavanje uključeno, posle prvog pada do nove runde idu dva dodira, a „manje od 1 s" se meri od dodira na PLAY AGAIN;
   - pomoć je sijalica na prvom redu runde i moć IDE;
   - obavezne su četiri stavke osećaja.

   Preporuka: da.
2. [Claude] Svi u istom satu imaju isto seme, pa se mesto prave kapije pamti posle jedne runde. Da li da mesto prave kapije zavisi i od toga kako se runda igra? Platforme ostaju iste za sve u satu, a server i dalje tačno ponavlja rundu. Preporuka: da, ako bot-test (a) pokaže da se mesto pamti.
3. [Claude] C2 sa pragom „bar polovina" prolazi i kad igrači biraju nasumice. Da li prag menjamo na „bar 70% pravih, na bar 30 susreta bez pomoći sa dve kapije", a rok C2 pomeramo sa 06:30 na kraj faze 1 (procena oko 07:30, posle paketa Kotlin)? Preporuka: da.
4. [Claude] Za koga podešavamo rundu od 40 do 90 s: za tim, koji će igrati najbolje, ili za čoveka koji igra prvi put? Preporuka: za prvi put. Meri se na prve tri runde ljudi koji igru nisu igrali, a tim daje samo gornju granicu: medijana tima do oko 120 s je u redu.
5. [Claude] Sme li 05 da počne deo u `sim/` (kapije, roj, moći i bot-testovi) čim je spojen deo taska 04 koji pravi `sim/` i P5 prolazi, pre nego što se ceo 04 zatvori? Preporuka: da. Dobija se oko sat vremena, a telefon i ekrani i dalje čekaju zatvaranje taska 04.

*Ostali načini pucanja, za plan (kraće):*

- **60 sličica u sekundi** treba da se definiše kao merenje, na primer 95% sličica ispod 20 ms u 60 s igre na Normal, na svakom telefonu tima. Treba da se proveri i iPhone u režimu štednje baterije, jer Safari tada crta 30 puta u sekundi. Simulacija zato mora da ide po satu, a ne po crtanju: korak od 1/60 s ide nezavisno od ritma crtanja.
- **Kod na platformama** (tekst u fontu na svakoj platformi, u svakoj sličici) najverovatnije obara broj sličica na slabijem Androidu. Tekst se crta jednom, unapred. Rezerva je prekidač `platformCode`.
- **„Prvi potez za 2 s"** se meri preko javne adrese, sa mobilnom mrežom ili usporenjem u Playwright-u, a ne na `localhost`-u. Fontovi i Kodee-jeve slike su najveći deo stranice.
- **Paket Kotlin** stiže iz taska 08 najranije oko 07:10. Do tada se igra sa nacrtom parova iz `00-init`, koji nije proveren. C2 se meri tek na pravom paketu.
- **Dimenzija koju svi testovi drže istom:** seme, jer se u istom satu igra jedno seme. Odmah iza njega su visina ekrana, gde je iPhone SE najteži slučaj za čitanje, i ritam crtanja. Najmanji test koji menja najrizičniju dimenziju je bot (a) koji pamti.

SEALED_READY 05
