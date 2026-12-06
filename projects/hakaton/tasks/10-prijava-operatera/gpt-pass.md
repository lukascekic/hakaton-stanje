# GPT — 10

Sealed pass, framing diff (ako je GPT lead), argumentacija i review krugovi.

## Sealed pass — 10

Do predaje u 11:15 ostalo je 2 h 03 min (provera u 09:12 CET). Ponovljenu kapiju tumačim kao zahtev za ovaj prolaz. Termin izrade, vođenje zadatka i Janina saglasnost još su otvoreni.

**Predlog cilja**

Član štanda može da koristi panel preko naloga u bazi igre bez pristupa konfiguraciji servera. Ovlašćena osoba može da uspostavi prvi pristup i promeni lozinku tokom rada štanda. Otvoreno je koliko naloga treba i ko obavlja prvo podešavanje.

**Kriterijum uspeha**

Član štanda na čistom uređaju prati uputstvo, prijavi se i izvrši dozvoljenu komandu. Prijava preživi restart, nalog preživi reset događaja, a promena lozinke poništi prethodne prijave, uključujući pristup sačuvanom ishodu komande. Alati za proveru rade svojim putem, a dnevnik i izvoz ne otkrivaju podatke za prijavu.

**Van opsega**

Promena pristupa iPad prikazu, prijava preko spoljnih servisa i uvođenje različitih uloga. Ugovor v4 i zavisnost od taska 07 su polazni uslovi. Odluka o izradi pre predaje zavisi od dogovora sa vlasnikom panela i zamrznute verzije za demo.

**Odluke koje vidim**

1. Da li štand ima jedan zajednički nalog ili nalog po osobi? Razlika određuje da li se pristup pojedincu može ukinuti bez ponovne prijave cele ekipe.
2. Ko prvi uspostavlja nalog i ko vraća pristup ako operater zaboravi lozinku usred smene? Uputstvo mora da odgovara pravima koja te osobe stvarno imaju.
3. Koliko dugo ovlašćenje treba da traje i šta se sa njim dešava pri restartu, resetu događaja i promeni lozinke? Odeljak 8 treba da opiše i granicu između radnji za prijavu i zaštićenih operaterskih komandi.
4. Kako ljudi i alati dobijaju i gube pristup i koji je redosled prelaska servera, panela i alata na novi ugovor? Zadržavanje starog pristupa u prelaznom periodu zahteva jasan uslov za gašenje.

**Najvažnija pretpostavka**

Osoba koja podiže štand može da uspostavi prvi nalog kroz postupak dostupan samo ovlašćenim osobama. Operater koji se kasnije prijavljuje može da završi svoj deo samo sa pristupom koji dobija kao član štanda. Intake opisuje sadašnji način postavljanja ključa, ali ne utvrđuje ko će imati koja prava u novom toku.

**Najverovatniji način na koji ovo pukne**

Prijava i nove komande rade na čistoj lokalnoj instalaciji, ali stara prijava posle promene lozinke i restarta i dalje dobije sačuvani ishod ranije prihvaćene komande. Provera prijave pri ponovljenom zahtevu deo je postojećeg ugovora i lako se izostavi ako se testira samo nova komanda iz panela.

**Jedan test ili provera koji bi to razlikovao**

Na testnom događaju prijavi dva operatera na odvojenim uređajima i sačuvaj ishod jedne dozvoljene komande. Promeni lozinku, restartuj server i sa starom prijavom proveri da i ponavljanje iste komande i nova komanda vraćaju 401. Zatim se prijavi novom lozinkom i proveri da ponavljanje originalne komande vraća isti ishod bez drugog upisa. Ponovi proveru sa istim klijentskim putem koji koristi panel.

**Sigurnost (za prethodna dva reda)**

med

**Deep — okidači i razlozi**

- **Tajne i bezbednost.** Uvode se pravila za nastanak naloga, prijavu, promenu lozinke i ukidanje pristupa. Pogrešno pravilo može da ostavi pristup nakon promene lozinke ili da zaključa ekipu tokom smene.
- **Ugovor u upotrebi.** Panel i alati zavise od odeljka 8. Provera ovlašćenja pre vraćanja sačuvanog ishoda je postojeća invarijanta.
- **Migracija.** Predloženi prelazak menja način pristupa postojećem događaju. Potreban je dokaz da pristup i raniji događaji prežive prelazak i restart.
- **Zavisnost od stvarnog korisnika.** Integracioni test ne pokazuje da osoba na štandu može sama da se prijavi na čistom uređaju. Prva upotreba treba da uključi člana koji ima samo prava predviđena uputstvom.
- **Više razumnih alternativa.** Zajednički nalog i pojedinačni nalozi imaju različite posledice za predaju smene i ukidanje pristupa. Postupak za prvi nalog zavisi od toga ko stvarno podešava događaj.

**Pitanja za Luku**

1. [GPT] Može li se sačekati predaja? Ako se radi pre predaje, ko preuzima zadatak i da li je Jana potvrdila izmenu panela posle taska 07?
2. [GPT] Da li moraš da možeš da ukineš pristup jednoj osobi dok ostatak ekipe ostaje prijavljen?
3. [GPT] Ko ima pristup serveru pri prvom postavljanju i može li ta osoba da vrati operateru pristup tokom smene?

SEALED_READY 10

## Preporuka — 10

Do predaje u 11:15 ostalo je oko 1 h 38 min (provera u 09:37 CET). Preporuka je nezavisna i zasniva se na odobrenom okviru od 09:32.

**Predlog za v5**

1. **Prvi admin.** Jednokratna, ponovljiva komanda na serveru upisuje odobreni imejl prvog admina u trajnu bazu. Ako je isti nalog već postavljen, komanda uspeva bez drugog upisa. Ako je postavljen drugi prvi admin, prijavljuje konflikt. Zaštita od brisanja važi na serveru i u transakciji, uz oznaku u bazi. Imejl iz `.env` uz jednokratan upis je rezerva ako deploy trenutno nema način da izvrši komandu nad istim volumenom. Automatsko dodavanje iz `.env` pri svakom startu uvodi drugi izvor ovlašćenja i rizik da se stara konfiguracija ponovo primeni.
2. **Google prijava.** Preporučujem serverski OIDC authorization-code tok preko postojeće biblioteke. Koristiti tačno registrovanu adresu povratka, jednokratni `state` vezan za browser, PKCE i `nonce`. Server proverava potpis, izdavaoca, publiku, istek i `nonce`, pa traži verifikovan imejl upisan na spisku. Pri prvom uspešnom ulasku vezati članstvo za Google `sub`. Brisanje pa ponovno dodavanje otvara novo članstvo, uz novu prijavu. Za ovaj rok pretpostavljam Gmail i Google Workspace adrese za koje Google potvrđuje vlasništvo. Za Google nalog sa spoljnim imejlom bez `hd` potrebna je dodatna provera trenutnog vlasništva pre dodele pristupa. GIS sa POST-om ID tokena i Google-ovom CSRF proverom je alternativa ako je već podešen i prođe probu u browseru. Serverski tok ima više konfiguracije za povratnu adresu, ali stranica panela ne mora da učitava Google skriptu. [Google OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect) · [Google provera ID tokena](https://developers.google.com/identity/gsi/web/guides/verify-google-id-token)
3. **Trajno stanje i prijava.** U istom SQLite fajlu dodati posebne tabele za admine, sesije i aktivne linkove. Tabela `events` ostaje izvor stanja igre prema I4. Sadašnji izvoz emituje sve redove te tabele zajedno sa `body` i `outcome`, pa je odvajanje jednostavnije i sigurnije pri vraćanju na v4. Za sesiju koristiti nasumičan identifikator u `HttpOnly`, `Secure`, `SameSite=Lax` kolačiću i njegov sažetak u bazi, sa rokom važenja. Proveriti poreklo zahteva koji menjaju stanje. Svaki `/api/op/*` prvo proverava sesiju i aktivno članstvo, pa tek onda traži sačuvani ishod. Brisanje admina i poništavanje njegovih sesija izvršiti u istoj transakciji. Restart čita postojeće sesije, a reset dira podatke igre. Potpisan token bez serverskog stanja je lakši za restart, ali neposredan opoziv svakako traži serversku proveru. Razvojna prijava koristi isti mehanizam sesije uz identitet dostupan samo u eksplicitnom lokalnom režimu. Produkcioni test treba da potvrdi da razvojna putanja ne izdaje sesiju ni pri nepotpunoj Google konfiguraciji.
4. **iPad.** Svaki link dobija sopstveni nasumičan ključ, koji se prikazuje pri izdavanju i čuva kao sažetak. Panel prikazuje aktivne linkove po oznaci ili ID-u i može pojedinačno da ih opozove. Serverski polling autorizovati pre pravljenja odgovora i zabraniti keširanje odgovora sa prikaza. Tablet već pita približno svake sekunde. Na `401` treba da ukloni i prethodni prikaz, jer trenutno `poll` vraća prethodni snimak i kada je ishod `unauthorized`. Proveriti otvoren tablet pri sledećem poll-u, uz jasnu granicu da uređaj bez mreže ne može da sazna za opoziv do ponovnog kontakta. Jedan rotirajući ključ je manja izmena, ali opoziva sve uređaje odjednom. Prilikom prelaska v5 ne sme da prihvati izvedeni stari ključ kao rezervu. Prilikom vraćanja na v4 postaviti svež `DISPLAY_KEY` i otvoriti nov link na iPad-u, da stari link ne oživi kroz v4.
5. **Alati i ograničenje pokušaja.** Za automatizaciju predlažem zasebnu mašinsku tajnu iz okruženja i samo konkretne radnje koje postojeći alati koriste, pod odvojenim putanjama ugovora. Obe vrste autorizovanih poziva mogu koristiti postojeće funkcije za komande i idempotentnost. Tako sve `/api/op/*` ostaju iza admin sesije kao u kriterijumu 5. Ne davati alatima pristup članstvima ni izdavanju linkova. Stari `OPERATOR_KEY` ostaje u okruženju radi rollback-a, bez autentikacije panela na v5. Koristiti ukupnu granicu za javne ulaze u prijavu i granicu po adresi tek kad se proveri da Fastify veruje samo stvarnom Caddy proxy-ju i njegovom prosleđivanju adrese. Granica po adresi mora da ostavi prostor za drugo legitimno prijavljivanje sa mreže štanda. Zadržavanje starog ključa na `/api/op/*` je brže za alate, ali zahteva izmenu kriterijuma 5 i ostavlja trajnu putanju ovlašćenja iz stare verzije.

**Rizici i provere koje odlučuju**

- Na kopiji postojeće baze izvršiti v4 → v5 → v4. Dokazati da komande i izvoz rade na obe verzije, da v4 može da čita svoje događaje i da opozvan iPad link ne oživi pri vraćanju. Proveriti da ni upisi članstva ni tajne nisu u izvezenim događajima. Caddy i server treba da izostave parametre povratne OAuth adrese, kolačiće i tokene iz zapisa. Odobreni kriterijum 7 treba tumačiti uz kratkotrajan kod u URL-u povratne adrese, ili izabrati GIS POST ako je i takav kod u adresi isključen.
- U dva browsera sa stvarnim Google nalozima dokazati da član sa spiska može da uđe i da osoba van spiska dobija odbijanje. Zatim obrisati prijavljenog admina i proveriti njegovu novu i prethodno prihvaćenu komandu. Proveriti da zaštićeni prvi admin ostaje zaštićen i ako drugi admin pokuša brisanje direktno kroz API. Testovi koriste lokalni verifier i rade bez mreže, a proba na čistom uređaju pokriva stvarni consent, povratnu adresu i rok od dva minuta.

**Osnov, pretpostavke i šta bi promenilo izbor**

- **H / A.** Google prijava, dodavanje po imejlu, zaštićeni prvi admin, opoziv linka i kriterijumi 5–10 potiču iz odobrene kartice i `decisions.md`. I4 je ugovor za stanje igre. Posebne tabele uvode trajno stanje pristupa izvan tog domena, što v5 treba izričito da obrazloži.
- **2.** Statički provereno na `origin/main` koda `bda9d47` u `server/src/store.ts`, `server/src/routes/op.ts`, `server/src/routes/tablet.ts` i `tablet/src/logic.ts`. Na Google strani zvanični izvori potvrđuju granice verifikacije tokena i imejla. Dokaz nivoa **1** za novu prijavu, prekid otvorenog prikaza i vraćanje verzije tek treba da se dobije kroz navedene provere.
- **Sigurnost: srednja.** Odvojene tabele i serverski opoziv bih zadržao. Preporuku o Google toku bih promenio ako stvarna OAuth registracija i proba drugog admina pokažu da je GIS POST pouzdanije dostupan, ili ako se zabrana podataka u adresi odnosi i na kratkotrajan OAuth kod. Ako drugi admin koristi Google nalog sa spoljnim imejlom bez `hd`, treba dodati proveru posedovanja adrese ili eksplicitnu potvrdu tog Google identiteta. Granicu mašinskih putanja treba izvesti iz poziva postojećih alata pre fiksiranja ugovora.

RECOMMEND_READY 10

## Challenge — 10

Provera plana iz `53f93a4`, prema odobrenom okviru i kodu `origin/main` `bda9d47`. Do predaje u 11:15 ostalo je oko 1 h 26 min (09:49 CET). Nalazi su provera plana i postojećih pozivalaca. K1–K5 još nemaju upisan ishod.

1. **High · N3 — razdvojiti mašinski pristup od pristupa panelu i linkovima.** Plan za `GET /api/op/state` izostavlja `me` uz Bearer, ali i dalje vraća `tabletLinks` i `tabletUrl`. Time trajni `OPERATOR_KEY` daje pristup linkovima. Čak i „samo čitanje“ trenutno može da upiše zaključavanje sata kroz `closeHours`, koji zovu i `opState.ts` i izvoz u `op.ts`. Uz to, `/api/op/export` daje ceo dnevnik igre. Izmene kriterijuma 5 i 7 u kartici su predlog lead-a, dok odobreni okvir daje pristup panelu Google adminima. **Predlog:** zadržati admin sesiju na putanjama panela. Mašinski snapshot i izvoz dati kroz odvojene putanje sa ugovorenim opsegom i bez emitovanja produkcionih iPad linkova. Lokalnom load testu proslediti poseban ključ testnog uređaja. Ako se zadrže dve iste GET putanje, zabeležiti odobrenje za izuzetak i precizirati različite odgovore, pravo na pun izvoz i efekat zaključavanja sata. Testirati sadržaj odgovora, ne samo 200 ili 401.
2. **High · N1 — opoziv ima dve putanje i mora da važi i pri automatskom vraćanju.** Prihvatam HMAC po nasumičnom, jedinstvenom ID-u koji se nikada ne koristi ponovo. Aktivnost reda mora se proveravati pri svakom poll-u. Plan istovremeno prihvata poseban `DISPLAY_KEY` iz `.env`, koji UI ne može da opozove. Ručni rollback traži svež ključ, ali `deploy/deploy.mjs` može automatski da vrati prethodni image pre tog koraka. Ako prethodni image koristi stari `DISPLAY_KEY` ili izvedeni ključ, ranije povučeni pristup se vraća. **Predlog:** u v5 tablet prihvata samo ključeve aktivnih redova. Svež ključ koji će koristiti v4 postaviti pre pokušaja objave v5, dok se ručni i automatski povratak još mogu verifikovati. K4 neka obuhvati oba povratka, isti trajni volumen i stvarno upisan v5 događaj iz igre. Potvrditi da nov v4 link radi, a svaki ranije penzionisan link vraća 401. Na tabli proveriti i DOM kad odgovor 401 stigne posle prethodnog uspešnog poll-a.
3. **High · Prvo vezivanje `sub` mora da potvrdi sadašnje vlasništvo imejla.** Plan prihvata svaki `email_verified === true`, pa tek tada vezuje `sub`. Google izričito navodi da za spoljnu adresu bez `hd` taj atribut može ostati tačan i posle promene vlasnika adrese. Time kasnije vezivanje identiteta ne štiti prvi ulazak, uključujući prvi admin nalog. **Predlog:** za prvo vezivanje, uključujući `OWNER_EMAIL`, proveriti identitet koji je Google autoritativno potvrdio (`@gmail.com` ili verifikovana Workspace adresa sa `hd`). Za ostale domene tražiti dodatnu potvrdu trenutnog vlasništva. Proveru dozvole, prvo vezivanje i izdavanje sesije uraditi u jednoj transakciji posle odgovora Google-a, tako da opoziv ili drugi prvi ulazak ne prepiše odluku. Dodati tri testa: spoljni imejl bez `hd`, dva različita `sub` za isti neupisan imejl i brisanje admina dok je prijava u toku. [Google provera ID tokena i vlasništva adrese](https://developers.google.com/identity/gsi/web/guides/verify-google-id-token)
4. **High · N2 — prihvatljiv je `OWNER_EMAIL` iz `.env` kao inicijalni unos, uz jednog trajno zaštićenog vlasnika.** Plan kaže „upiše ili potvrdi pri startu“, a tabela nema oznaku vlasnika. Promena konfiguracije tada može da doda novog privilegovanog admina ili da skine zaštitu prvom. **Predlog:** transakcijski upis vlasnika samo pri inicijalizaciji, sa trajnim ID-em ili jedinstvenom oznakom vlasnika. Na kasnijim startovima potvrditi isti identitet. Neslaganje tretirati kao eksplicitnu grešku konfiguracije, uz postupak za vraćanje ispravne vrednosti na serveru i bez automatskog prepisivanja. Dokazati da restart sa promenjenim `OWNER_EMAIL` ne stvara novog admina i da normalan restart čuva prvog admina i njegovu sesiju.
5. **High · Kriterijum 9 i K4 imaju pozivaoce koji po planu prestaju da prolaze.** `tools/kill.mjs:114` očekuje ugovor `3`. `tools/rollback.mjs` upisuje `PUT /api/op/settings` i `POST /api/op/hide` sa starim Bearer-om. `tools/load.mjs` model B čita iPad ključ iz `tabletUrl`, koji posle opoziva svih linkova može biti `null`. Promena samo `tools/revive` zato ne pokriva proveru iz plana. **Predlog:** zakucati očekivanu verziju prema buildu koji se proverava, ažurirati autentikaciju lokalnog rollback testa na admin sesiju, a load test opremiti namenskim testnim linkom. Dati listu stvarno izvršenih alata za v5, uključujući lokalni rollback test, i eksplicitno proveriti da `revive` i dalje demonstrira isti tok uz navedeni preduslov.
6. **Medium · Prijava mora da se oporavi od nedovršenih pokušaja.** Ugovor ograničava `login_pending` na 100, navodi rok od 10 min i trošenje pri callback-u. Plan ne kaže kada se istekli redovi brišu i kako legitiman korisnik dobija pristup posle naleta nedovršenih prijava. **Predlog:** rok proveravati na callback-u, istekle redove čistiti pre računanja kvote, a trošenje `state` uraditi atomarno. Zadržati ukupnu i razumnu granicu po izvoru kada je prosleđena adresa pouzdana. Dodati test sa kontrolisanim satom koji dokazuje da prijava ponovo radi posle isteka kvote i test da samo jedan paralelni callback potroši isti zapis. K3 prvo treba da razlikuje lošu konfiguraciju Google klijenta od nedostupnosti PKCE. Ako se izuzetak ipak prihvati, zabeležiti ga i zadržati obavezne jednokratne `state` i `nonce` vezane za browser. [RFC 9700, OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1)
7. **Medium · K1 ne potvrđuje redakciju u stvarno aktivnom Caddy-ju.** `grep log` u konfiguraciji ne dokazuje šta završava u efektivnim pristupnim zapisima, a test servera ne pokriva proxy. **Predlog:** na probnoj konfiguraciji proveriti bezopasne kontrolne vrednosti za query i poverljiva zaglavlja od zahteva do odredišta logova. Produkcioni `op_login` treba da ima `Secure` kao i `op_session`. U OAuth i admin odgovorima koji nose pristupne podatke postaviti `Cache-Control: no-store`, uz test oba načina autorizacije.

### Falsifier — 10

| Problem posle tri meseca | Signal pre objave | Provera koja bi ga razlikovala |
|---|---|---|
| Promena konfiguracije ili nova prijava vežu pogrešan nalog kao prvog admina. | `OWNER_EMAIL` se obrađuje pri svakom startu. Prvo vezivanje koristi samo `email_verified`, a dve prijave mogu istovremeno doći do istog reda. | K3 sa odobrenim i neodobrenim Google identitetom. Test sa izmenjenim `OWNER_EMAIL`, konkurentnim prvim vezivanjem i brisanjem članstva dok callback čeka Google. |
| Link koji je opozvan ponovo prikazuje podatke nakon neuspele objave. | v4 podržava stari ključ, v5 prihvata rezervni ključ iz `.env`, a procedura ga menja samo u ručnom koraku. | K4 sa namernim neuspehom provere objave na kopiji, pa isti test za ručni povratak. Opozvani v5 link i penzionisani v4 link vraćaju 401, a nov v4 link radi. |
| Ključ automatizacije ili pristupni zapis omogući pristup prikazu ili izvezenim podacima van planiranog opsega. | Plan za Bearer vraća URL-ove prikaza. K1 proverava samo deo konfiguracije, a kopije baze sadrže lične podatke. | Matrica dozvoljenog sadržaja po vrsti pristupa, provera aktivnog proxy-ja sa kontrolnim vrednostima i potvrda da kopiju baze može da pročita samo predviđeni operativni nalog. |
| Na štandu admin ostane bez mogućnosti prijave posle prekinutih OAuth pokušaja. | Postoji limit od 100 redova i nema navedene provere da oslobađanje prostora radi posle isteka. | K3 dopuniti testom oporavka kvote i probom drugog stvarnog člana na čistom uređaju, iz mreže na kojoj će voditi štand. |

**Za sintezu lead-a.** N1 prihvatljiv uz jednu opozivu putanju u v5 i proveru oba povratka. N2 prihvatljiv kao inicijalni unos trajnog vlasnika. N3 traži uži odgovor i eksplicitnu odluku o izuzetku ako Bearer ostaje na putanjama panela. Otvoreni high nalazi traže izmenu plana pre izrade relevantnog dela.

CHALLENGE_READY 10

## Review 10 — krug 1

**Poziv A, opseg završni.** Fokus: ugovor v5, odeljci 7, 8 i 8a, pristup pre sačuvanog ishoda, samo čitanje za mašinski ključ i linkovi samo za admine. Zahtev `2bf8eb6`, kod `a788f34`. Do predaje u 11:15 ostalo je oko 39 min na početku pregleda (10:36 CET).

**A1 · Medium · Mašinske GET putanje upisuju događaj u bazu po isteku sata.** Odeljak 8 i odluka člana ograničavaju `OPERATOR_KEY` na čitanje. I `GET /api/op/state` i `GET /api/op/export` posle autentikacije pozivaju `closeHours` (`server/src/routes/opState.ts:17`, `server/src/routes/op.ts:160`), koji upisuje `hour_final` (`server/src/table.ts:62–68`). Dve nezavisne provere sa jednim prihvaćenim rezultatom i satom postavljenim na `hourBoundary` potvrđuju da mašinski GET vraća 200 i kao prvi poziv dodaje `hour_final`. Klijent ne bira vreme ni pobednika, pa je uticaj kršenje obećanja o čitanju, a ne pravo na operatersku komandu. **Predložena akcija.** Razdvojiti mašinsko čitanje od trajnog zatvaranja sata ili sa članom eksplicitno ugovoriti da ova čitanja smeju da materijalizuju dospeli događaj. U prvom slučaju sačuvati invarijantu odeljka 12 da `hour_final` prethodi sledećem upisu i uskladiti prikaz pobednika sa stvarnim stanjem. U drugom slučaju dokumentovati izuzetak i prilagoditi test odobrenom ugovoru.

**A2 · Medium · Opšti redosled obrade i odeljak o izvozu još opisuju v4 pristup.** `docs/ugovor.md:57` kaže da se pristup operaterskoj komandi proverava ključem. `docs/ugovor.md:692` za izvoz navodi samo ključ operatera. Odeljak 8 i kod traže sesiju za komande i prihvataju sesiju ili mašinski ključ za izvoz. Implementer koji prati opšti redosled bi zato pogrešno autentikovao komandu. **Predložena akcija.** Na oba mesta uputiti na §8 i izričito reći da se provera važeće admin sesije obavlja pre traženja sačuvanog ishoda, uz dva važeća načina pristupa izvozu.

**Provereno u ovom pozivu.** Sačuvani ishod komande ostaje iza provere pristupa. Mašinski odgovor za stanje ima `tabletUrl: null` i izostavlja `tabletLinks` i `me`. Postojeći testovi proveravaju da mašinski ključ ne prolazi na komandama i da obrisani admin ne može da pročita sačuvan ishod. Ugovor o opozivu linka odgovara proveri aktivnog linka na serveru i tome da tablet briše snimak na 401.

**Adversarial testovi.** Dve parametrizovane provere su u lokalnoj izmeni `server/test/access.api.test.ts:417` u repou koda. `npm test --workspace @hakaton/server -- access.api.test.ts` daje 25 prolaza i dva očekivana pada na A1. Testove preuzima lead uz odluku za A1. Poziv B za podatke i bezbednost je zasebna provera istog kruga.

REVIEW_READY 10 krug 1

### Poziv B — podaci, lični podaci i bezbednost

Opseg završni, zahtev `bbd45ab`, kod `5e064f3`. Do predaje u 11:15 ostalo je oko 34 min na početku poziva (10:41 CET).

**B1 · High · Vraćanje kopije podataka poništava opoziv pristupa.** `deploy/remote.sh:179–194` kopira celu raniju bazu i automatski pokreće igru. U v5 ta baza uključuje `admins`, `sessions`, `login_pending` i `tablet_links`. Lokalna proba je kopirala bazu pre opoziva, potvrdila 401 za obrisanog admina i opozvan iPad link, pa startovala isti kod nad kopijom. Oba zahteva su ponovo dobila 200. Ponovo je dostupno i članstvo iz kopije. Ovo je putanja `restore-data`, odvojena od vraćanja image-a na v4 sa istom bazom. **Predložena akcija.** U postupku oporavka pre ponovnog javnog starta zadržati aktuelno stanje pristupa ako je pouzdano. Ako je izgubljeno, povratak mora da opozove ranije sesije, započete prijave i linkove, te da obnovi pristup samo prvom adminu dok on ponovo ne potvrdi članstva. Ako postupak oporavka v5 još nema tu zaštitu, zaustaviti automatski javni start u tom postupku. Zadržati lokalnu reprodukciju i prevesti je na stvarnu putanju oporavka kad dobije odgovarajući korak obrade pristupa.

**B2 · Medium · Aplikacija beleži slobodan tekst iz OAuth greške.** `server/src/routes/auth.ts:125–127` upisuje vrednost javnog `error` parametra direktno u dnevnik pre validacije `state`. Dužinska granica ne uklanja privatnu vrednost niti kontrolne znakove. Test sa sintetičkom kontrolnom vrednošću je potvrdio da se ona pojavljuje u dnevniku. Na `auth.ts:152–154` kod koristi i slobodan tekst iz neuspešnog odgovora za razmenu. **Predložena akcija.** Beležiti samo fiksne kategorije aplikacije ili izričito dozvoljene standardne kodove grešaka, uz proveru da kontrolna vrednost ne dolazi do dnevnika. Dovršiti K1 zasebnom probom aktivnog Caddy-ja pre upotrebe pravog naloga na javnoj adresi. Postojeća proba K1 sa kontrolnom vrednošću u `code` i `state` pokriva Caddy ako se proveri efektivni dnevnik, dok je novi test za `error` provera aplikacije.

**Potvrda A1 i A2.** U `5e064f3` mašinski GET ne upisuje `hour_final`, a stanje prikazuje očekivanog pobednika pre trajnog upisa. Obe regresione provere iz poziva A sada prolaze. Opšti redosled obrade i tekst o izvozu upućuju na v5 autentikaciju.

**Provereno za B.** Prvi admin ima trajnu oznaku. Prvo vezivanje Google `sub` sa proverom članstva i izdavanje sesije čine jednu transakciju. Brisanje admina i njegovih sesija takođe je transakcijsko. Igre i izvoz čitaju tabelu `events`, a podaci pristupa su odvojeni. Istekao ili ponovljen OAuth `state` se odbija. Lokalni testovi pokrivaju PKCE S256, `nonce`, izdavaoca, publiku, istek i pravila Gmail/Workspace. ID token stiže iz serverske razmene, a izostavljanje zasebne provere potpisa u specifikaciji je dozvoljeno uz direktnu TLS proveru pouzdane krajnje tačke. Kod na 401 briše snimak tableta i prikaz prethodnog admin naloga. Lokalni K4 je zabeležen kao prošao. K1 redakcija na proxy-ju, stvarna K3 prijava i K5 objava i oba načina vraćanja na serveru još nemaju potpun ishod. [OpenID Connect Core §3.1.3.7](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) · [Google pravila o vlasništvu adrese](https://developers.google.com/identity/gsi/web/guides/verify-google-id-token)

**Adversarial testovi.** `server/test/access.api.test.ts:472`, lokalna izmena u repou koda. `npm test --workspace @hakaton/server -- access.api.test.ts review-b.test.ts` daje 40 prolaza i dva pada koja reprodukuju B1 i B2. Potrebna je obrada oba nalaza u `apply 10` pre zatvaranja.

REVIEW_READY 10 krug 1
