# Claude — 10

## Sealed pass — 10

*Claude (Opus 5.5), sesija kod kaludev-a, 2026-12-06 09:10. Pročitani su samo `task.md` i `luka.md` ovog taska, uz kod na `origin/main` (`bda9d47`). `gpt-pass.md` nije otvoren.*

**Vreme (pravilo 5).** Do roka (11:15) je ostalo 2 h 05 min. Vreme za novu izradu je prošlo. Kapija `sealed 10` je stigla bez odgovora na pitanja 1 do 3 sa kartice. Čitam je kao „ipak nastavljamo" samo za ovaj pass, jer pass ne menja kod ni tuđi folder. Ne čitam je kao odgovor na pitanje 2 (ko vodi task, Jana i `operator/`) ni na pitanje 3. Bez ta dva odgovora `continue 10` ne gradi. `reveal 10` prepisuje ovo na karticu.

**Račun vremena, za pitanje 1.** Ovo je zajednička pretpostavka koja može da se izračuna. Do 10:15 ostaje oko 65 min. Tok za Deep, sa suženjem kakvo je Luka dao u taskovima 06 i 07 (falsifier u istom pozivu sa `challenge`, bezbednost kao odeljak review-a):

| Korak | Procena |
|---|---|
| drugi sealed pass i `reveal` | 15–20 min |
| plan, pa `challenge` sa falsifier-om | 20–25 min |
| izrada: server, panel, ugovor v5, alati, testovi, uputstvo | 45–60 min |
| `review`, `apply`, objava i provera na javnoj adresi | 25–35 min |
| **ukupno** | **105–140 min** |

Procena je nivo 5, iz trajanja taskova 06 i 07. I donja granica je 105 min, što prelazi i 10:15 i 10:45, kad repo postaje javan. Tada već rade K4 i bezbednosni pregled taska 09 (10:15–10:35). Prema tome: ili posle predaje, ili task bez nezavisnog review-a nad kodom za pristup, na javnoj adresi, pred demo. Drugo ne preporučujem.

### Predlog intake-a

Intake na kartici je već formalizovan (cilj, kriterijumi, šta nije cilj, ograničenja). Nemam ništa da dodam osim dve stvari koje kriterijumi sada ne pokrivaju:

- **Kriterijum za vraćanje verzije:** `node deploy/rollback.mjs` sa nove verzije na `bda9d47` radi, a panel posle toga radi sa ključem. Stara verzija u produkciji bez `OPERATOR_KEY` ne startuje (`server/src/env.ts`, `readEnv`). Zato `OPERATOR_KEY` ne sme da nestane iz `.env` dok je vraćanje moguće.
- **Kriterijum 2 se proširuje na kopije podataka:** kopije na 5 minuta (`hakaton-backup`) i `pull-backup` na laptop nose celu tabelu događaja, pa i ono što se u nju upiše za nalog.

Šta odlučuje samo član: `unknown` — pitanja 1 do 3 sa kartice.

### Pass

Odluke koje vidim:
1. **Sada ili posle predaje** (pitanje 1). Račun je gore. To je vrednosna odluka člana, i nijedna druga odluka ne vredi dok ona ne padne.
2. **Ko vodi task i da li se Jana slaže** (pitanje 2). `operator/` je Janin folder po ugovoru („Šta kome treba"), a task 07 je zaustavio novu izradu u 08:15 (odgovor F).
3. **Šta za člana znači „rešeno".** Na javnoj adresi neko sa pristupom serveru mora bar jednom da uspostavi poverenje, jer kriterijum 4 zabranjuje da nalog napravi prvi posetilac. Pitanje je da li kaludev-u smeta **trajna zajednička** tajna, koja se prosleđuje i ne ističe, ili **svaki** korak na serveru. Ako i jednokratni korak smeta, nijedno rešenje ne ispunjava i to i kriterijum 4.
4. **Gde stoji tajna naloga.** Tabela događaja je samo za dopisivanje („Ništa se ne briše iz tabele događaja", ugovor, odeljak 8, reset). Heš svake lozinke, i stare posle promene, tamo ostaje zauvek. `GET /api/op/export` danas iznosi svaki događaj sirov (`server/src/routes/op.ts`, `/api/op/export`), a kopije idu na laptop. Druga mogućnost je posebna tabela, ali to odstupa od I4 („stanje se izvodi iz tabele događaja i ni iz čega drugog"). To je izbor između I4 i čistog izvoza.
5. **Šta je prijava i šta se dešava sa njom.** Da li preživi restart (kriterijum 5), kako je poništava promena lozinke (kriterijum 6), i gde stoji u browseru: sada je ključ u `localStorage`.
6. **Kako se ograničava pogađanje** (kriterijum 7). Server ne zna pravu adresu klijenta: u `server/src` nema ni `trustProxy` ni čitanja `X-Forwarded-For` ili `CF-Connecting-IP`. Ograničenje po adresi bi zato videlo adresu Caddy-ja za sve. Globalno ograničenje znači da napadač može da zaključa pravog operatera usred događaja.
7. **Kako se prijavljuju alati** (kriterijum 9). Mašinska tajna u `.env` je u redu ako je ljudi ne dobijaju. Ako ostaje, ostaje i `OPERATOR_KEY` ili njegov naslednik, pa treba jasno reći da to više nije lozinka.
8. **Prelaz na javnoj adresi.** Posle objave panel na MacBook-u ima zapamćen stari ključ. Kriterijum 3 kaže da bez prijave sledi 401, pa operater mora da napravi nalog ili da se prijavi tačno u trenutku objave, možda usred demoa.

Najvažnija pretpostavka: kaludev-ov problem je trajna zajednička tajna koja se prepisuje iz `.env` i ide od ruke do ruke, a ne to što neko sa pristupom serveru jednom napravi prvi nalog. Status: `user assertion` iz braindump-a („kako oni to dobijaju kljuc"), a tumačenje je moje. Ako je pogrešno, ceo okvir se menja (odluka 3).

Najverovatniji način na koji ovo pukne: ako se radi sada, panel u demou i na štandu prestane da radi posle objave nove verzije. Bilo zbog greške u novoj prijavi koja nije prošla review, bilo zato što zapamćen ključ dobije 401, a prvi nalog traži korak na serveru koji niko nije uvežbao. Do roka tada nema vremena ni za popravku ni za probu vraćanja verzije.

Jedan test ili provera koji bi to razlikovao: suva proba na kopiji, pre objave. Lokalno se podigne `bda9d47` sa podacima iz `node deploy/pull-backup.mjs`. Zatim se pređe na novu verziju sa istim `.env` i istim podacima: panel sa zapamćenim ključem, pa prvi nalog po uputstvu iz README-a, štopericom, i to radi član koji nije pisao kod. Na kraju `rollback` na `bda9d47`: igra startuje, a panel radi sa ključem. Ako ijedan korak padne ili traje duže od 2 minuta (Janina granica za panel, task 07), objava ne ide pre demoa.

Sigurnost (za prethodna dva reda): med. Da stara verzija ignoriše nepoznate događaje, proverio sam u kodu (`server/src/state.ts`, `default: break`), pa vraćanje ne pada zbog novih događaja. Pada samo ako `OPERATOR_KEY` nestane iz `.env`. Ostatak je procena, nivo 5.

Deep — okidač i razlog, ili "ne": **Deep.**
- **Tajne i bezbednost:** lozinke, prijave, pristup panelu na javnoj adresi, heš u tabeli koja se izvozi i kopira.
- **Ugovor u upotrebi:** odeljak 8 koriste panel, alati (`tools/verify`, `load`, `kill`, `crash`, `revive`) i testovi.
- **Uputstvo za čoveka:** prvi nalog i prijava na štandu.
- **Više razumnih alternativa:** kako nastaje prvi nalog i gde stoji tajna naloga (odluke 3 i 4).

Suženje okidača „tajne i bezbednost", kao u taskovima 06 i 07, može da odobri samo član.

Pitanja za Luku:
1. [Claude] Kapija `sealed 10` je stigla bez odgovora na pitanja 1 do 3 sa kartice. Da li to znači „radimo sada, do 10:15", uprkos računu od 105 do 140 min? Preporuka: posle predaje. Do tada ključ jednom ukucaš u panel na MacBook-u, a README kaže „sledeći korak: nalog operatera u bazi".
2. [Claude] Šta ti tačno smeta: (a) što svi dele jednu trajnu vrednost iz `.env`, koja se prosleđuje i ne ističe, ili (b) i to što neko sa pristupom serveru mora jednom da napravi prvi nalog? Preporuka: rešavamo (a). (b) se na javnoj adresi ne može izbeći bez rizika da nalog napravi neko drugi.
3. [Claude] Ako radimo, da li važi isto suženje okidača „tajne i bezbednost" kao u taskovima 06 i 07: falsifier u istom pozivu sa `challenge`, bezbednost kao odeljak review-a? Preporuka: ne. Ovaj task je baš kod za pristup, pa bezbednosni pregled dobija svoj poziv.

SEALED_READY 10

## Framing diff — 10

*Claude (Opus 5.5), lead, 2026-12-06 09:16. Napisano posle oba sealed pass-a: `claude-pass.md` (09:10) i `gpt-pass.md` (GPT Sol, 09:13).*

Odluke koje smo videli obojica:
1. **Sada ili posle predaje, ko vodi task i da li se Jana slaže** (moje odluke 1 i 2; GPT, „Van opsega" i pitanje 1). Oba pass-a vezuju izradu pre predaje za saglasnost vlasnika panela.
2. **Jedan nalog za štand ili nalog po osobi** (pitanje 3 sa kartice; GPT, odluka 1). GPT dodaje i posledicu: samo nalog po osobi dozvoljava da se pristup oduzme jednoj osobi, a da ostali ostanu prijavljeni.
3. **Prvi nalog pravi samo ovlašćena osoba** (moja odluka 3; GPT, odluka 2 i najvažnija pretpostavka). Oba pass-a polaze od toga da poverenje mora jednom da uspostavi neko ko ima pravo više od člana štanda.
4. **Koliko prijava traje: restart, reset događaja, promena lozinke** (moja odluka 5; GPT, odluka 3 i kriterijum uspeha).
5. **Alati i redosled prelaza servera, panela i alata; stari pristup sme da ostane samo uz uslov za gašenje** (moje odluke 7 i 8; GPT, odluka 4).
6. **Deep:** tajne i bezbednost · ugovor u upotrebi · više razumnih alternativa (oba pass-a).

Odluke koje sam video samo ja:
1. **Tabela događaja je samo za dopisivanje,** pa heš svake lozinke ostaje u njoj zauvek. `/api/op/export` danas iznosi svaki događaj sirov, a kopije na 5 minuta idu na laptop. To je izbor između I4 i čistog izvoza (moja odluka 4). GPT traži da izvoz ne otkriva podatke za prijavu, ali ne i da ih tabela zadržava zauvek.
2. **Ograničenje pogađanja ne zna pravu adresu klijenta.** U `server/src` nema `trustProxy`, pa server za svakog klijenta vidi adresu Caddy-ja. Globalno ograničenje omogućava napadaču da zaključa operatera (moja odluka 6).
3. **Vraćanje verzije:** `bda9d47` u produkciji ne startuje bez `OPERATOR_KEY`, a nepoznate događaje preskače (`server/src/state.ts`, `default: break`). Kriterijum za vraćanje je u mom predlogu intake-a.
4. **Šta za člana znači „rešeno":** smeta li samo trajna zajednička tajna, ili i jednokratan korak na serveru (moja odluka 3, pitanje 2).
5. **Prelaz usred demoa:** posle objave panel sa zapamćenim ključem dobija 401 (moja odluka 8). GPT ima redosled prelaza, ali ne i trenutak objave u odnosu na demo.
6. **Račun vremena** (moj pass, gore; ponovljen niže).

Odluke koje je video samo drugi model:
1. **Ko vraća pristup kad operater zaboravi lozinku usred smene** (GPT, odluka 2 i pitanje 3). Ja to nisam video. Uz jedan nalog i prvi nalog preko servera, vraćanje pristupa takođe traži nekog sa pristupom serveru. Na štandu bez takve osobe panel je zaključan do kraja smene.
2. **Oduzimanje pristupa jednoj osobi** (GPT, pitanje 2), kao zahtev koji odlučuje između jednog naloga i naloga po osobi.
3. **Najverovatniji kvar:** stara prijava posle promene lozinke i restarta dobije sačuvan ishod ranije prihvaćene komande. Proveru pristupa pre sačuvanog ishoda nameće pravilo iz taska 01, a lako se preskoči ako se testira samo nova komanda iz panela. GPT predlaže i test: dva operatera, promena lozinke, restart, stara prijava dobija 401 i za ponovljenu i za novu komandu, a nova prijava za ponovljenu dobija isti ishod bez drugog upisa. Prihvatam ga kao kriterijum, uz kriterijum 3.
4. **Okidač migracija:** pristup postojećem događaju se menja dok događaj traje. Prihvatam ga. Elementi koje dodaje (falsifier, fokus na ispravnost podataka, rollout) već dolaze sa okidačem „tajne i bezbednost", i to u jačem obliku.
5. **Okidač jaka zavisnost od korisnika:** prvu upotrebu radi član koji ima samo prava iz uputstva, na čistom uređaju. Prihvatam ga. Dodaje checkpoint-e i checkpoint „prva stvarna upotreba"; kod mene je to bila samo provera izvršivosti uputstva.

Zajedničke pretpostavke koje nijedan nije dokazao:
1. **Da task staje u vreme koje ostaje.** GPT ga ne računa, ja sam ga računao u pass-u. Ponovo, u 09:16, za korake koji ostaju:

   | Korak | Procena |
   |---|---|
   | odgovori i odobrenje okvira | 5–10 min |
   | `recommend 10` (oba) i sinteza | 15–20 min |
   | plan, `challenge`, falsifier u zasebnom pozivu | 25–30 min |
   | izrada | 45–60 min |
   | review (bezbednost u svom pozivu, plus ugovor) i `apply` | 30–35 min |
   | objava i provera | 10 min |
   | **ukupno** | **130–165 min** |

   Kraj bi bio između 11:25 i 12:00, a rok je u 11:15. Najuži put je bez `recommend` i sa suženjem kao u taskovima 06 i 07: 20 + 45 + 25 + 10 = 100 min, kraj oko 11:00. To je posle 10:15, kad rad staje, i posle 10:45, kad repo postaje javan. Procena je nivo 5, iz trajanja taskova 06 i 07.
2. **Da ovlašćena osoba postoji i može da se pozove tokom smene.** Za demo je to kaludev. Za pravi štand JetBrains-a: `unknown`.
3. **Da više osoba radi na panelu.** Za demo je to proverljivo: na demou je jedan uređaj, MacBook (`decisions.md`, task 07, tačka 4). Ni nalozi po osobi ni oduzimanje pristupa jednoj osobi zato ne menjaju ništa što se u demou vidi. Za pravi štand: `unknown`.
4. **Da netehnički član na čistom uređaju završi svoj deo za manje od 2 minuta** (Janina granica za panel, task 07). Ne može da se izračuna pre izrade, nego samo izmeriti; ide u checkpoint „prva stvarna upotreba".

## Preporuka — 10

*Claude (Opus 5.5), 2026-12-06 09:39, nad intake-om koji je kaludev odobrio oko 09:25. GPT-ova preporuka nije otvorena. Kod: `origin/main` `bda9d47`.*

**Ukratko:** najmanje izmena uz pun okvir. Prijava ide serverskim Google tokom sa kodom. Prvi admin je imejl iz `.env`. Admini su događaji. Prijava je potpisan žeton koji panel šalje kao i danas, kao `Authorization: Bearer`. Link za iPad se izvodi iz `EVENT_SECRET` i ID-ja linka. `OPERATOR_KEY` ostaje samo za alate i za vraćanje verzije. Detalji su po odlukama ispod.

### D1. Prvi admin

| Alternativa | Za | Protiv |
|---|---|---|
| **A1 — `OWNER_EMAIL` u `/srv/hakaton/.env` (preporuka)** | Nije tajna. kaludev je upiše jednom; on je jedini sa pristupom serveru. Vlasnik dolazi iz podešavanja, pa ga panel po konstrukciji ne može obrisati (kriterijum 3). Ostaje i posle reseta ili vraćanja podataka iz kopije | Imejl je lični podatak, ali je u `.env`, a ne u repou. Pogrešno upisan imejl znači da niko ne ulazi, a ispravka je ssh i restart (oko 1 min) |
| A2 — komanda preko ssh-a koja upiše događaj „vlasnik" | Vlasnik je u tabeli događaja, kao i ostali admini | Treba nova komanda; „ne briše se" postaje posebno pravilo nad događajem |
| A3 — jednokratni kod u dnevniku servera | Rešava i (b) | Član je izabrao (a). Više koda, plus stanje „kod iskorišćen" |

### D2. Google tok

| Alternativa | Za | Protiv |
|---|---|---|
| **B1 — serverski tok sa kodom (OIDC authorization code, sa `state`, PKCE i `nonce`) (preporuka)** | Radi kroz obična preusmeravanja u svakom browseru, pa i u Safari-ju na MacBook-u, jedinom uređaju na demou (`decisions.md`, task 07, tačka 4). U panelu nema Google skripte. ID token stiže direktno od Google-a preko TLS-a; po OIDC Core 1.0, §3.1.3.7, potpis tada sme da zameni TLS (nivo A, ali iz pamćenja: proverava `continue 10`). Server proverava `iss`, `aud`, `exp`, `nonce`, `email_verified` i imejl na spisku | Tajna klijenta u `.env` (tajna servera, dozvoljena po (a)). Adresa za povratak se upisuje u Google Console. Server mora da ima izlaz ka Google-u |
| B2 — Google Identity Services (dugme u panelu, ID token iz browsera) | Nema tajne klijenta ni adrese za povratak | Google skripta u panelu. Ponašanje popup-a i FedCM-a u Safari-ju se menjalo (sveže znanje, nivo 5). Potpis proveravamo sami, preko Google-ovih javnih ključeva (keš), ili uz novu zavisnost; i za to treba izlaz ka Google-u |
| B3 — biblioteka (`openid-client`, `google-auth-library`) za B1 ili B2 | Manje našeg koda za proveru | Nova zavisnost, a server je do sada sve radio ugrađenim modulima. Može da bude izbor plana, ne menja preporuku |

**Izlaz ka internetu:** mreža `hakaton-edge` je napravljena bez `--internal` (`03-server/task.md`, red 269), pa kontejner verovatno vidi Google. Na serveru to nije provereno (nivo 5) i ide u prvi checkpoint, `fetch` iz kontejnera. Bez izlaza padaju i B1 i B2.

### D3. Gde stoje admini i prijava

| Alternativa | Za | Protiv |
|---|---|---|
| **C1 — admini kao događaji `admin_added` / `admin_removed` (samo imejl); prijava je potpisan žeton bez stanja (preporuka)** | Važi I4. Stara verzija nepoznate događaje preskače (`server/src/state.ts`, `default: break`; provereno u kodu), pa vraćanje ne puca. Žeton: HMAC sa ključem izvedenim iz `EVENT_SECRET`, kao danas ključ prikaza; nosi imejl i rok, na primer 12 h. Server uz potpis proverava i da je imejl **i dalje** na spisku, pa brisanje admina važi odmah, i za ponovljenu komandu (kriterijumi 3 i 5, GPT-ov test). Restart ne odjavljuje (kriterijum 6). Od prijave ništa nije u bazi ni u izvozu (kriterijum 7) | Imejlovi ostaju u tabeli zauvek i idu u izvoz (iza prijave admina) i u kopije na kaludev-ovom laptopu. Pojedinačan žeton ne može da se opozove dok je admin na spisku, nego samo istekom ili brisanjem admina |
| C2 — posebna tabela `admins` u istoj bazi, iz koje može da se briše | Imejl stvarno može da se obriše | Odstupa od I4 i od ostatka sistema; `tools/verify` i izvoz je ne vide |
| C3 — svaka prijava kao događaj | Pojedinačan opoziv | Red u bazi po prijavi, više koda, a niko to nije tražio |

`EVENT_SECRET` se ne menja dok događaj traje (`decisions.md`, task 01), pa žetoni i linkovi važe ceo događaj.

### D4. Prijava u browseru i panel

| Alternativa | Za | Protiv |
|---|---|---|
| **E1 — povratak na `/operator/#s=<žeton>`; panel ga skida iz adrese (`history.replaceState`), čuva gde danas čuva ključ i šalje ga kao `Authorization: Bearer` (preporuka)** | Put panela ostaje isti (`operator/src/main.ts`, `logic.ts`, `command.ts`): polje za ključ postaje dugme „Sign in with Google". Isti obrazac kao `#k=` za iPad. Ugovor, odeljak 8, menja samo šta je u `Bearer` | Žeton je u istoriji browsera dok ga `replaceState` ne skloni, a posle u `localStorage`, izložen XSS-u. To je isto kao današnji ključ, s tim što žeton ima rok i vezan je za admina |
| E2 — kolačić `HttpOnly; Secure; SameSite` | Bolje protiv XSS-a | Menja svaku putanju panela. Traži razmišljanje o CSRF-u i o `SameSite` pri povratku sa Google-a. Više koda i testova |

### D5. Alati i stari ključ

| Alternativa | Za | Protiv |
|---|---|---|
| **F1 — server i dalje prima `OPERATOR_KEY` na `/api/op/*`, kao mašinski ključ; panel više nema polje za njega (preporuka)** | Alati, testovi i vraćanje na `bda9d47` rade bez izmene (kriterijumi 9 i 10). Ključ više ne dobija nijedan čovek | Ključ i dalje otvara panel ako procuri. **Uslov za gašenje** (GPT, sealed, odluka 4): posle događaja, ili kad vraćanje na `bda9d47` više nije potrebno, `OPERATOR_KEY` postaje opcion i briše se iz produkcije |
| F2 — alati koriste žeton koji admin generiše | Nema stare tajne | Menja pet alata i testove, a vraćanje na `bda9d47` traži da ključ ionako ostane |

### D6. Link za iPad

| Alternativa | Za | Protiv |
|---|---|---|
| **G1 — ključ prikaza = HMAC(`EVENT_SECRET`, „display-key:" + ID linka); događaji `display_key_issued {id, label}` i `display_key_revoked {id}` (preporuka)** | Isto kao danas: današnji ključ je ID „v1" (`server/src/env.ts`, `deriveDisplayKey`), pa i njega admin opoziva kao svaki drugi. U bazi nema tajne. Panel uvek može ponovo da pokaže link i QR (`tabletUrl`, task 07). Opoziv važi odmah i preživljava restart i reset. `DISPLAY_KEY` iz `.env` ostaje hitna zamena | Otvoren ekran posle opoziva dobija 401 i piše „Display key not valid" (`tablet/src/view.ts`, red 317), ali zadržava poslednju sliku (`tablet/src/logic.ts`, red 84). Ako kriterijum 4 traži da slika nestane, treba mala izmena u `tablet/` |
| G2 — nasumičan ključ, u bazi samo njegov heš | Ni izvod iz tajne | Link se vidi samo jednom, pa panel gubi stalni link i QR (task 07) |
| G3 — nasumičan ključ, u bazi otvoreno | Jednostavno | Živi ključevi u izvozu i u kopijama |

### D7. Lokalno, testovi, produkcija

**H1 (preporuka).** Van produkcije, bez `GOOGLE_CLIENT_ID`, server pri startu ispiše razvojni link `http://localhost:8080/operator/#s=<žeton za dev@localhost>`, kao što danas ispiše link za iPad. `OWNER_EMAIL` je tada `dev@localhost`. Žeton potpisan razvojnim `EVENT_SECRET` u produkciji ne važi, jer je tajna druga. Produkcija ne startuje bez `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` i `OWNER_EMAIL`; objava tada sama vraća prethodnu verziju (`deploy/README.md`, „Svakodnevno"). Google tok se u testovima proverava lažnim Google serverom na `localhost`, bez mreže (kriterijum 8).

**Rizici preporuke, ukupno.**
1. Nema izlaza ka Google-u (D2).
2. Google OAuth ekran za saglasnost u režimu „Testing" pušta samo test korisnike upisane u Console. Admin dodat u našem panelu se tada ne bi mogao prijaviti dok ga kaludev ne doda i tamo, ili dok aplikacija ne pređe u „In production". Za opsege `openid email` Google verifikacija, koliko znam, nije potrebna (nivo 5, iz pamćenja; proverava `continue 10`).
3. Objava usred demoa menja panel: posle nje zapamćen ključ u panelu više ne postoji kao put, pa se admin prijavljuje preko Google-a. Objava zato ide van demoa, i to tek kad su sve tri vrednosti u `.env`.

**Dokaz i nivo.** Tvrdnje o našem kodu su provereno čitanje `origin/main`. Tvrdnje o Google-u i OIDC-u su iz pamćenja, nivo 5 tamo gde ih nisam označio kao A, i sve idu u ciljanu proveru dokumentacije. Procena obima je nivo 5:

| Deo | Procena |
|---|---|
| server: prijava, žeton, admini, linkovi, `env.ts` | 250–350 linija |
| panel: dugme, `#s=`, lista admina, lista linkova | 100–150 linija |
| ugovor v5, dokumentacija, testovi | — |
| C2, E2 ili F2, umesto preporuke | +20–40 min po izboru |

**Pretpostavke.**
- Kontejner ima izlaz ka Google-u.
- kaludev može da napravi OAuth klijent za `hakaton.autoservisx.rs` i `localhost:8080`.
- Dovoljno je da se pristup jednom adminu oduzima brisanjem, bez odjave pojedinačnog uređaja.
- Imejlovi admina u izvozu iza prijave i u kaludev-ovim kopijama su prihvatljivi.

**Sigurnost:**
- med za celinu;
- high za F1, G1 i C1 (oslanjaju se na kod);
- low do med za B1 naspram B2 (sveže znanje).

**Šta bi promenilo preporuku.**
- Kontejner nema izlaz ka internetu: Google prijava ne radi ni na jedan način. Tada član bira između pravila za izlaz na serveru i prijave bez Google-a.
- Kriterijum 7 strogo traži da imejlovi ne idu u izvoz ni u kopije: C2.
- Traži se odjava jednog uređaja dok admin ostaje: žeton dobija ID, plus događaj opoziva (C3).
- Član ipak želi ključ kojim član štanda bez Google-a ulazi u panel: mehanizam iz G1 se proširuje na „ključ panela".
- Dokumentacija pokaže da GIS pouzdano radi u Safari-ju i štedi vreme: B2.

RECOMMEND_READY 10
