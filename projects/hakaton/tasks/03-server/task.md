## Za Luku — 2026-12-06 01:06 (task vodi kaludev)

**Do roka: 10 h 55 min.** Granica taska je 02:00. Nova procena: K1 (javna adresa radi) oko 02:15, kraj oko 03:55. Preporuka za Luku: task 04 kreće na K1, ne na zatvaranje.

Odlučio lead (lako se vraća; razlozi u Planu): igra ide na svoju Docker mrežu `hakaton-edge`, samo sa Caddy-jem · objava upisuje verziju kao ispravnu tek kad prođu i provere tvog sajta, inače se sama vraća · kopija podataka se povlači pre svake objave · alati su Node skripte (`node deploy/ime.mjs`), ne `.sh`: jedan runtime, rade i na Windows-u, i mogu da se probaju lokalno.

Stanje: `izrada, faza 1` — nalazi GPT-a su obrađeni (7 i 5, svi primenjeni osim probe gašenja), plan je u reviziji 2. Kod faze 1 je u repou, grana `task/03-server`, commit `9d1c77b`. Na serveru još ništa nije menjano; čeka K0.
Od poslednjeg puta: `challenge 03` i `falsify 03` gotovi. · K0 je promenjen: **podešavanje Caddy-ja ne lepiš**, nego odgovaraš na pet činjenica. · Na pitanja 2 do 4 odgovor još nije stigao. · Kod faze 1 je proban lokalno, bez Docker-a i bez servera: upis traži žeton, broj preživljava `kill -9`, oporavak 216 ms. · Pretraga tajni je prošla proveru na podmetnutim vrednostima; repo, istorija i zapis ove sesije su čisti. · `www.autoservisx.rs` vraća 301 na glavni sajt.

Pitanja (doslovno):

1. [Claude] Pokreni na serveru komande iz odeljka „K0" niže (ništa ne menjaju), pogledaj izlaz, i nalepi ga uz `continue 03`. Uz to odgovori na pet činjenica o Caddy-ju iz istog odeljka, svojim rečima.
2. [Claude] Cloudflare, zona `autoservisx.rs`: koji je SSL/TLS režim (Flexible, Full ili Full strict), i da li je uključen Bot Fight Mode ili pravilo koje ograničava broj zahteva? Preporuka: samo pročitaj i javi; ništa ne menjaj.
3. [Claude] Koje ime uzimamo: `app`, `server` ili `host`? Preporuka: `app`. DNS zapis još ne pravi i ime ne otvaraj u pregledaču dok plan to ne kaže; odgovor „ne postoji" pamti se 30 minuta.
4. [Claude] Podaci igre: tvoj predlog je postojeći Postgres. Sa strane servera preporučujem fajl ili SQLite na našem volumenu, jer tada ne diramo tvoju produkcionu bazu. Ako task 01 ipak izabere Postgres: posebna baza i posebna uloga sa ograničenim brojem veza, a ne tabela u bazi autoservisa. Slažeš li se?
5. [Claude, po nalazu GPT-a] Kojim adresama proveravamo da tvoj sajt stvarno radi? Treba bar jedna koja ide do aplikacije i baze, i za svaku šta očekujemo: status i jednu reč iz odgovora. Preporuka: početna strana, `www`, i jedan API poziv koji čita iz baze.
6. [Claude, po nalazu GPT-a] Koliko slobodnog prostora i memorije čuvamo za tvoje servise? Preporuka: objava se odbija ispod 5 GB diska ili 1,5 GB memorije.
7. [Claude, po nalazu GPT-a] Do kada igra ostaje na serveru, i ko je gasi? Preporuka: ti, najkasnije 7 dana posle hakatona; kopija podataka ostaje kod tebe.

Na 4, 6 i 7 možeš reći „po preporuci".

Odluke:

- **A, B, C:** kao na prethodnoj kartici; nisi ih osporio.
- **D** (odlučuje Luka): otvoreno, i sada hitnije. Prenesi mu i odeljak „Za task 01" iz Plana.

Posle tvog odgovora: upisujem K0, pišem tačnu izmenu Caddy-ja za tvoju potvrdu (K0b), pa ti dajem komande faze 1, jednu po jednu.
Sledeća kapija: `continue 03` → Claude (Fable, ova sesija), sa izlazom K0 i odgovorima.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 03-server

**Tip:** software
**Status:** izrada, faza 1
**Oznaka:** Deep — okidači: tajne i bezbednost: ssh pristup serveru, ključ operatera, kriterijum 5 (oba pass-a) · veliki domet greške: na istom serveru rade tuđi servisi (oba) · kasni signal: Wi-Fi sale može da proveri samo neko u sali (GPT; kod Claude-a kao drugi način pucanja) · jaka zavisnost od korisnika: šta je na serveru zna samo kaludev (Claude). `decisions.md` nema odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** GPT (Sol)
**Autor okvira:** Claude (Fable) — u grafu je lead bio Claude (Opus); član je 2026-12-06 za `sealed 03` i `reveal 03` izabrao Fable. **Autor plana:** Claude (Fable), 2026-12-06. **Autor isporuke:** Claude (Fable); `review 03` zato radi GPT.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** kaludev
**Otvoren:** 2026-12-05 23:38
**Dira:** `deploy/` u repou `hakaton`; sam server (van repoa)
**Zavisi od:** odobrenog grafa; izvršno okruženje se postavlja kad task 01 izabere stack · **Blokira:** 04
**Sesija za slanje:** ne — sesija radi sa pristupom serveru
**Next step:** kaludev kuca komande K0 na serveru i odgovara na pitanja sa kartice; zatim `continue 03` → Claude (Fable): K0, K0b, pa koraci faze 1 na serveru. Kod faze 1 je u repou, commit `9d1c77b`.

### Aktivirani elementi

*Upisao `reveal 03`, 2026-12-06 00:20, iz okidača koje imenuju sealed pass-ovi. Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-06, oba pass-a |
| kaludev odobrava okvir | Deep, uvek | da — 2026-12-06 00:38: uz `continue 03` dao je svoj okvir (Docker kontejner, postojeći proxy, komande kuca on). Reč „odobravam" nije napisao; lead to čita kao odobrenje i tako piše na kartici |
| Plan sa fazama, pa `challenge 03` → GPT | događaj: deliverable je softver i ima faze | da — plan 2026-12-06 00:46; `challenge 03` 00:46, sedam nalaza (četiri high, tri medium), svi primenjeni u reviziji 2 |
| Falsifier u zasebnom pozivu: `falsify 03` → GPT | okidač: tajne i bezbednost (oba) | da — 2026-12-06 00:51, pet scenarija; primenjeni, osim probe gašenja pre puštanja (osporeno, razlog u `claude-pass.md`) |
| Review, fokus bezbednost i tajne, u zasebnom pozivu | okidač: tajne i bezbednost (oba) | |
| Review, fokus ugovori (sa 04 i 06) i invarijanta „ništa postojeće nije promenjeno" | okidač: veliki domet greške (oba) | |
| Kapija pre puštanja (odluka C na kartici) | okidači: tajne i bezbednost; veliki domet greške | |
| Checkpoint-i u pet polja, na granicama rizika iz plana | okidači: kasni signal (GPT); zavisnost od korisnika (Claude) | upisani K0, K0b, K1, K2, K3; ishodi čekaju |
| Checkpoint sa kaludev-om pre prve izmene na serveru | okidač: zavisnost od korisnika (Claude) | |
| Checkpoint „prva stvarna upotreba": telefon u sali, obe mreže | okidač: kasni signal iz sale (GPT) | |
| Provera da član može doslovno da izvrši `deploy/README.md` | događaj: deliverable sadrži uputstvo za osobu (kriterijum 8) | |
| Provere otkaza piše model koji nije pisao skripte, u `review 03`, bez posebne kapije | događaj: izrada sa čvrstom proverom (kriterijumi 2 i 3) | |

*Falsifier: `zaseban poziv` (okidač bezbednost).*

*Nije aktivirano:* `recommend` (nijedan pass ne imenuje više razumnih alternativa) · deep research i ciljana provera izvora kao element (nijedan pass ne imenuje sveže ili sporno spoljno znanje; ograničenja izdavaoca sertifikata proveravaju se u zvaničnoj dokumentaciji u okviru plana) · teach-back · provera migracije i zastarevanja.

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Javna HTTPS adresa na kaludev-ovom serveru, na kojoj naš proces radi, sam se diže posle pada, i na koju se nova verzija šalje jednom komandom. Pri tome ništa što kaludev već hostuje ne strada, i nijedna tajna ne ulazi u repo ni u zapis sesije.

### Acceptance kriterijumi

1. Adresa provere zdravlja odgovara preko HTTPS-a sa telefona, i preko mobilnih podataka i preko Wi-Fi mreže sale. Sertifikat je važeći.
2. Probna aplikacija: telefon upiše jedan broj; proces dobije `kill -9`; sam se podigne za manje od 5 s; broj je i dalje tu.
3. Nova verzija se šalje jednom komandom iz repoa, a prethodna se vraća jednom komandom. Obe su isprobane.
4. Servisi koji su na serveru radili pre ovog taska rade i posle. Postoji spisak i provera pre i posle.
5. Tajne (ključevi, lozinke, ključ operatera) nisu u repou ni u zapisu sesije; provera pretragom. Sesija ovog taska nije među pet koje se šalju.
6. Izmereno je kašnjenje od telefona u sali do servera, preko Wi-Fi mreže i preko mobilnih podataka. Brojevi su na kartici.
7. Podaci igre su na disku van foldera verzije, i kopiraju se u pravilnim razmacima.
8. `deploy/README.md`, najviše jedna strana: kako se diže, gasi, gleda dnevnik i vraća verzija.

### Non-goals

Kod igre · API i ugovor (task 01) · tabela, oživljavanje i upis (task 06).

### Provera (oracle)

Zahtev sa telefona (kriterijum 1) · skripta gašenja (kriterijum 2) · proba slanja i vraćanja verzije (kriterijum 3) · provera servisa pre i posle (kriterijum 4) · pretraga repoa i zapisa (kriterijum 5).

### Faze

1. HTTPS, prosleđivanje do našeg procesa, pokretanje i samopodizanje. Ovo ne zavisi od stack-a i kreće odmah.
2. Izvršno okruženje po odluci taska 01, slanje i vraćanje verzije, podaci i kopije.

### Ograničenja

**Pravila dana** — doslovno iz `00-init/task.md`:

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

### Noseći ulazi

| Ulaz | Status |
|---|---|
| kaludev ima server sa javnom adresom, pristupa mu preko ssh, i na njemu već hostuje neke stvari | user assertion (Luka, 2026-12-05) |
| Domen i sertifikat za HTTPS | unknown — prvi korak faze 1 |
| Šta je na serveru već instalirano i šta tamo radi | unknown — zna kaludev |
| Stack | referenced but unavailable — odlučuje task 01 |
| Bez HTTPS-a nema service worker-a, pa ni rada bez mreže | nivo 3 (DR-8); proverava task 01 u zvaničnoj dokumentaciji |
| Šalje se pet Air sesija, i tim bira kojih pet | user assertion (organizatori, preko Luke) |

---

## Plan

*Revizija 2, 2026-12-06 00:59. Autor plana: Claude (Fable). Verzija zahteva `22f961e`; commit koda `23822cb`. Reviziju 1 je pregledao GPT (`challenge 03`, `falsify 03`); odgovor na svaki nalaz je u `claude-pass.md`. Revizija 1 je u istoriji stanja, commit `4a2d38d`.*

*Imena alata: gde plan kaže `deploy/ime.sh`, u repou je `deploy/ime.mjs` i pokreće se sa `node deploy/ime.mjs`. Odluka lead-a, 01:02; razlog je na kartici.*

### Šta je utvrđeno

| Činjenica | Dokaz |
|---|---|
| Zona `autoservisx.rs` je na Cloudflare-u i sajt ide kroz njega (adrese su Cloudflare-ove) | `dig`, 00:40 — verified externally |
| Na serveru zahteve prima Caddy (`via: 1.1 Caddy`) | `curl`, 00:40 — verified externally |
| Sertifikat koji telefon vidi izdaje Cloudflare (Google Trust Services), važi do 2027-01-28 | `openssl`, 00:42 |
| Sajt šalje HSTS sa `includeSubDomains; preload`: svaki poddomen radi samo preko HTTPS-a | `curl`, 00:40 |
| Početna strana nosi `s-maxage=60, stale-while-revalidate`: može stići iz keša aplikacije i kad baza ne radi | `curl`, 00:42 |
| `app`, `server`, `host` ne postoje; zona nema džoker zapis; odgovor „ne postoji" pamti se 1800 s | upit pravo autoritativnom serveru, bez keša |
| Iz sale, Wi-Fi, laptop: TCP do Cloudflare-a (Beograd) medijana 8 ms; zahtev posle TLS-a medijana 45 ms, najviše 52 ms, 15 merenja | `curl -w`, 00:42 — nivo 1 za laptop; telefon nije meren |
| Docker, Caddy sa Let's Encrypt-om, Redis, Postgres, Nest/Next aplikacija; pun pristup | user assertion (kaludev, 00:38) |
| Lokalno: Mac arm64, Docker klijent 29.2.1, servis nije pokrenut | lokalno, 00:40 |
| Arhitektura i rezerva servera, kako je Caddy podešen i kako dobija sertifikat, režim Cloudflare-a | `unknown` — rešava K0 |

### Put zahteva

Telefon → Cloudflare (njegov sertifikat) → Caddy na serveru → kontejner `hakaton-game` na mreži `hakaton-edge`, bez otvorenog porta na hostu → podaci na volumenu `hakaton-data`.

Isti put već radi za postojeći sajt, i iz sale. Zapis u DNS-u koji zaobilazi Cloudflare bi otkrio adresu servera i tražio novi javni sertifikat na serveru, pa ga ne biram.

### Invarijante

- **I1. Tuđe se ne dira.** Nijedan postojeći kontejner se ne gasi, ne restartuje i ne gradi ponovo; tuđi compose fajlovi se ne menjaju. Dozvoljene su tačno dve izmene tuđeg, obe potvrđene u K0b: Caddy se priključuje na mrežu `hakaton-edge` (`docker network connect`, bez restarta), i u podešavanje Caddy-ja ulazi naš blok (kopija fajla, `caddy validate`, `caddy reload`). Nikad `restart`, `docker system prune`, `docker volume prune`, ni `docker compose down` van našeg foldera.
- **I2. Naš kontejner je ograđen.** Svoj folder i svoj compose projekat; bez `ports:`; na mreži je samo sa Caddy-jem, pa ne vidi bazu, keš ni aplikaciju; jedini mount je naš volumen; ograničenje memorije i procesora; `restart: unless-stopped`; ograničen dnevnik; proces nije root.
- **I3. Tajne žive samo na serveru,** u `.env` u našem folderu, sa pravima 600; pravi ih kaludev. U repou je `.env.example` sa imenima bez vrednosti. U sesiju ne ulazi: podešavanje Caddy-ja, `cat .env`, `docker inspect` bez `--format`, `docker compose config`.
- **I4. Verzija je vidljiva.** Image nosi oznaku kratkog git SHA. `/health` vraća taj SHA i oznaku instance, sa `Cache-Control: no-store`. To je ugovor sa taskom 04.
- **I5. Podaci nisu u image-u.** Preživljavaju novu verziju i vraćanje prethodne. Vraćanje verzije nikad ne briše podatke, bazu ni ulogu.
- **I6. Ispravna verzija je zapisana.** Na serveru fajl `current` nosi poslednju verziju koja je prošla sve provere. Menja ga samo uspešna objava ili vraćanje. Objava i vraćanje se ne izvode u isto vreme.

### Faza 0 — čitanje servera, bez izmena

Komande i pet činjenica o Caddy-ju su u K0. Iz njih se čita: arhitektura i rezerva (da li image sme da se gradi na serveru), gde je Docker skladište, ime Caddy kontejnera, da li se Caddy podešava fajlom ili labelama, kako postojeći sajt dobija sertifikat, i vreme pokretanja svakog postojećeg kontejnera. To vreme je mera za I1: posle svakog koraka mora da ostane isto.

Spolja: `deploy/check-existing.sh` čita `deploy/existing.txt`. Svaki red je adresa, očekivani status i reč koja mora da bude u odgovoru. Bar jedan red ide do aplikacije i baze; redove bira kaludev (pitanje 5). Skripta šalje i parametar protiv keša i beleži rok sertifikata. Pokreće se sa laptopa pre prve izmene i posle svakog koraka koji menja server.

### Faza 1 — HTTPS, prosleđivanje, samopodizanje

1. `deploy/probe/`: mali Node server bez zavisnosti. `/health` (verzija, oznaka instance, vreme pokretanja) · čitanje jednog broja · upis broja samo uz žeton iz `.env` (telefon ga nosi u delu adrese posle `#`, pa ne stiže u dnevnike) · `/ping` · stranica za telefon: polje za broj i dugme koje 50 puta pozove `/ping` i ispiše medijanu i 95. percentil. Svi odgovori sa vrednošću nose `no-store`. Broj se piše u privremeni fajl, pa preimenuje.
2. `deploy/Dockerfile.probe` i `deploy/compose.yml` po I2. Slika: aktuelni Node LTS, zakucana verzija; `init: true`.
3. `deploy/scan-secrets.sh`: traži obrasce (privatni ključ, token, adresa baze sa lozinkom, ime iz `.env.example` sa vrednošću) u repou, njegovoj istoriji i zapisima sesije koji su na laptopu. Ispisuje fajl, red i ime obrasca, nikad vrednost. Pre upotrebe se dokazuje na izmišljenim vrednostima: podmetnute moraju biti nađene. Šta nije dostupno za pretragu (na primer zapis Air-a van laptopa) piše se kao neprovereno.
4. Redosled na serveru; svaki korak kuca kaludev, posle K0 i K0b:
   - (a) naš folder, `.env` sa žetonom, mreža `hakaton-edge`;
   - (b) probni kontejner se diže; spolja se ne vidi;
   - (c) Caddy se priključuje na `hakaton-edge`; iznutra se proverava da Caddy vidi `/health` probe, i da proba **ne** vidi bazu ni keš;
   - (d) DNS zapis i naš blok u Caddy-ju, redom koji određuje način izdavanja sertifikata: ako Caddy sertifikat traži proverom preko mreže, DNS ide prvi; ako koristi DNS proveru ili sopstveni sertifikat, redosled nije bitan i Caddy ide prvi. Blok je kopija oblika postojećeg sajta;
   - (e) provere.
5. Provere faze 1:
   - Kriterijum 1: `/health` sa telefona, Wi-Fi sale i mobilni podaci; sertifikat važi.
   - Kriterijum 2: `deploy/kill-test.sh`, pokreće ga kaludev sa laptopa. Broj je pre toga upisan sa telefona. Skripta pročita broj i oznaku instance, zapamti vreme, pošalje `kill -9` procesu u kontejneru (`docker exec`, na Node proces, ne na PID 1), i svakih 100 ms čita preko HTTPS-a dok ne dobije isti broj sa druge oznake instance. Jedan sat, na laptopu; mera uključuje i ssh. Pet puta zaredom ispod 5 s. `docker kill` se ne koristi: Docker ručno zaustavljen kontejner ne diže ponovo (po dokumentaciji; potvrđuje se jednom u ovoj probi).
   - Kriterijum 4: `check-existing.sh`, i vremena pokretanja i broj restarta iz K0.
   - Kriterijum 5: `scan-secrets.sh`.
   - Kriterijum 6: brojevi sa telefona, obe mreže, na karticu.
6. Checkpoint K1. Adresa se daje tasku 04.
7. Posle K1, ne blokira 04: 200 zahteva za 20 s sa adrese sale, da li Cloudflare traži proveru za botove (`cf-mitigated`) · da li Cloudflare kešira `.js` bez zaglavlja (`cf-cache-status`). Proba dugih veza (SSE) radi se samo ako ih ugovor taska 01 traži.

### Faza 2 — pravi stack, slanje i vraćanje, podaci

Kreće kad task 01 javi stack i čuvanje stanja. Probni image i njegove rute tada nestaju.

1. `deploy/Dockerfile` za pravi stack; kontekst je koren repoa.
2. `deploy/deploy.sh`, pokreće ga kaludev sa laptopa:
   - odbija ako radni folder nije čist ili commit nije na GitHub-u;
   - na serveru uzima zaključavanje (jedna objava ili vraćanje u datom trenutku); ako zatekne tuđe, staje i ispisuje ko ga drži i od kada;
   - proverava rezervu diska i memorije (pitanje 6) i odbija ispod praga;
   - povlači kopiju podataka na laptop (`pull-backup.sh`);
   - `git archive HEAD` šalje preko ssh u `docker build -f deploy/Dockerfile -t hakaton-game:<sha> -` na serveru; na serveru nema repoa ni ključa za njega;
   - `docker compose up -d` sa novom oznakom;
   - tri provere: `/health` vraća novi SHA (do 60 s) · spremnost · `check-existing.sh`;
   - tek kad sve tri prođu, upisuje novi SHA u `current`, a stari u `previous`;
   - ako bilo koja padne, ili `compose up` ne uspe: vraća verziju iz `current`, proverava njen tačan SHA i postojeće servise, i kaže šta je palo. Ako ni vraćanje ne prođe, staje i ispisuje viđeno i očekivano stanje; zaključavanje ostaje.
3. `deploy/rollback.sh`: isto zaključavanje; diže verziju iz `previous`, bez gradnje; proverava tačan SHA i postojeće servise; zatim zamenjuje `current` i `previous`. `deploy/status.sh` ispisuje `current`, `previous`, zaključavanje, starost poslednje kopije i članove mreže. Čuva se poslednjih pet naših image-a; brišu se samo po imenu `hakaton-game:<oznaka>`.
4. Proba gradnje iz iste arhive, sa `-f deploy/Dockerfile`, lokalno pre prve objave (traži pokrenut Docker Desktop).
5. Ako K0 pokaže da server nema rezerve: image gradi GitHub Actions i šalje u GHCR, server ga samo preuzima. Pre prelaska se potvrđuje: gradnja za arhitekturu servera, prijava na serveru bez ispisa tajne, i vraćanje bez ponovne gradnje. Komande za kaludev-a ostaju iste.
6. Podaci i kopije, kriterijum 7. Podrazumevano: fajl ili SQLite na `hakaton-data`. Pomoćni kontejner u našem compose projektu pravi kopiju na 5 minuta u `backups/` i čuva poslednjih 48. SQLite se kopira podržanim snimkom aktivne baze (`.backup`), nikad kopiranjem fajla; običan fajl aplikacija piše atomskom zamenom. Kopija se piše u privremeni fajl pa preimenuje, pa prethodna ostaje čitljiva i kad nema mesta. Kopija starija od 15 minuta čini pomoćni kontejner `unhealthy`. `pull-backup.sh` pokreće `deploy.sh` pre svake objave, i kaludev ručno pre početka igranja. Ako 01 izabere Postgres: `deploy/pg-init.sql` pravi posebnu bazu i ulogu sa najviše 10 veza; kopija je `pg_dump` samo naše baze; kaludev proverava da uloga nema prava nad postojećim bazama. To traži izmenu prava u produkcionoj bazi, pa je i to razlog za pitanje 4.
7. `deploy/README.md`, najviše jedna strana; kaludev ga izvršava doslovno, na čist terminal.
8. Checkpoint-i K2 i K3.

### Vraćanje svakog koraka

| Korak na serveru | Vraćanje |
|---|---|
| naš folder i kontejner | `docker compose down` u našem folderu; volumen ostaje |
| Caddy na mreži `hakaton-edge` | `docker network disconnect hakaton-edge <caddy>` |
| DNS zapis | brisanje zapisa u Cloudflare-u |
| blok u Caddy-ju | vraćanje kopije, `caddy validate`, `caddy reload` |
| nova verzija | `deploy/rollback.sh` |
| baza i uloga, ako ih bude | samo pri gašenju: `DROP DATABASE`, `DROP ROLE`, naše |

### Gašenje

Vlasnik i rok: pitanje 7 na kartici. Redosled: poslednja kopija na laptop · blok iz Caddy-ja · Caddy sa mreže · `docker compose down` · DNS zapis · odluka o volumenu i kopijama · `check-existing.sh`. Ako servis ostaje duže, kaludev je taj koji gleda obnovu sertifikata i starost kopija. Proba celog gašenja pre puštanja se ne radi; razlog je u `claude-pass.md`.

### Provere otkaza

Piše ih GPT u `review 03`. Predlog obuhvata: ubijanje procesa usred upisa · verzija koja pada pri pokretanju · verzija sa dobrim SHA uz pad provere postojećih servisa · pun volumen pri kopiranju (lokalno, na malom volumenu) · stari image nad podacima koje je pisala nova verzija. Ponovno pokretanje celog servera se ne proba, jer bi oborilo tuđe servise; proverava se čitanjem (`systemctl is-enabled docker`, politika ponovnog pokretanja).

### Otvoreni rizici

- **R1.** Cloudflare može da zaustavi mnogo telefona iza jedne adrese sale. Meri se posle K1. Izlaz: pravilo samo za naše ime.
- **R2.** Caddy je zajednički. Čuvaju ga I1 i K0b.
- **R3.** Gradnja image-a i kopije troše resurse servera sa produkcijom. Prag u `deploy.sh`; rezerva je GHCR.
- **R4.** Zajednički Postgres širi domet greške na produkcionu bazu. Pitanje 4.
- **R5.** Adresa igre na JetBrains štandu nosi ime tuđeg proizvoda (`autoservisx.rs`). Vrednosna stvar; ide Luki i Jani.
- **R6.** Vreme. K1 oko 02:15, kraj oko 03:55; svaki korak na serveru čeka kaludev-a. U 02:00 Luka dobija ishod K0 i K1, šta ostaje i novu procenu.
- **R7.** Veza Caddy-ja sa mrežom `hakaton-edge` nestaje ako kaludev ponovo napravi Caddy kontejner. `status.sh` to pokazuje; komanda je u README-u.

### Za task 01

*Lead taska 03 ne piše u tuđu karticu; kaludev prenosi Luki.*

- **Odgovor na pitanje 3 sa kartice 01:** server ima Docker; naš proces je kontejner i donosi svoj runtime. Moduli koji se prevode grade se u image-u, ne na hostu.
- **Cloudflare je na putu.** Veza bez saobraćaja se prekida; očekujem oko 100 s. Ako ugovor ima duge veze, treba otkucaj na najviše 30 s, i tada javite, da se izmeri.
- **Keš.** Cloudflare može da kešira `.js`. `index.html` i `sw.js` treba da nose `Cache-Control: no-cache`, a ostali fajlovi ime sa hešom. Inače telefon posle slanja verzije vidi staru.
- **Čuvanje stanja.** Sa strane servera najmanje rizika nosi fajl ili SQLite na našem volumenu. Postgres postoji i može, uz posebnu bazu i ulogu, ali traži izmenu prava u produkcionoj bazi.
- **Format podataka.** Vraćanje verzije ne vraća podatke. Izmena formata koja nije kompatibilna unazad traži svoj korak; to ide i tasku 06.
- **`/health`** vraća SHA verzije. Task 04 tako zna šta je na javnoj adresi.
- **Task 04** može da krene kad prođe K1; ne mora da čeka zatvaranje taska 03. Odlučuje Luka.

### Izrada — dnevnik

*Piše lead. Šta je urađeno, čime je provereno, i šta nije.*

**2026-12-06 01:06 · faza 1, deo u repou · commit koda `9d1c77b`, grana `task/03-server`**

- Urađeno: `deploy/probe/` (probna aplikacija) · `deploy/Dockerfile.probe` · `deploy/compose.yml` · `deploy/check-existing.mjs` · `deploy/kill-test.mjs` · `deploy/scan-secrets.mjs` · `deploy/.env.example`, `deploy/local.env.example`, `deploy/existing.txt.example`.
- Provereno lokalno, Node 22.23.2, bez Docker-a (nivo 1 samo za logiku koda, ne za server): upis bez žetona 401, pogrešan žeton 401, bez podešenog žetona 503, pogrešna vrednost 400, prevelik zahtev 413 · svi odgovori nose `no-store` · broj preživljava `kill -9` · `kill-test.mjs` u dva prolaza meri 216 i 215 ms, uz zamenu za Docker-ovo ponovno pokretanje · `check-existing.mjs` na živom sajtu: prolazi, pada kad reč nedostaje, pada kad red nestane iz spiska, ne snima polazno stanje ako neka provera već pada · `scan-secrets.mjs --self-test`: sedam podmetnutih obrazaca nađeno, i u JSON zapisu sesije; čist fajl bez nalaza.
- Samoprovera pretrage je uhvatila dve greške pre upotrebe: vrednost posle `\n` u JSON zapisu nije bila nađena, i sopstveni komentar je davao lažan nalaz. Obe su ispravljene.
- Pretraga tajni, stvarni prolaz: repo (27 fajlova), istorija (10 commit-a, sve grane) i zapis ove sesije na laptopu (6 fajlova): bez nalaza. Zapisi Air-a van foldera `~/.claude/projects/` nisu pretraženi: neprovereno.
- Nije urađeno: gradnja image-a nije probana (Docker Desktop nije pokrenut) · ništa na serveru · `deploy.mjs`, `rollback.mjs`, `status.mjs`, kopije i README su faza 2.

---

## Checkpoints

```
K0 — čitanje servera (zavisnost od korisnika)
Granica rizika: prva komanda koja menja server.
Šta mora da važi: polazno stanje je upisano; kaludev je potvrdio da je spisak kontejnera potpun i da se ništa sa njega ne dira; `existing.txt` ima redove koje je izabrao kaludev i svi prolaze; rezerva diska i memorije je iznad praga.
Oracle / provera: izlaz komandi niže, pet činjenica o Caddy-ju, i `deploy/check-existing.sh` sa laptopa.
Uslov za stop ili rollback: spisak nije potvrđen, ili neki red iz `existing.txt` već sada ne prolazi.
Ishod:
```

Komande za K0. Ništa ne menjaju. Kuca ih kaludev na serveru:

```bash
id -un; uname -srm; nproc; free -m
docker info --format 'root={{.DockerRootDir}} docker={{.ServerVersion}}'; docker compose version --short
df -h / "$(docker info --format '{{.DockerRootDir}}')"; docker system df
docker ps -a --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}\t{{.Networks}}'
docker ps -q | xargs docker inspect --format '{{.Name}} started={{.State.StartedAt}} restarts={{.RestartCount}} policy={{.HostConfig.RestartPolicy.Name}}'
docker network ls --format '{{.Name}}' | xargs -n1 docker network inspect --format '{{.Name}}: {{range .Containers}}{{.Name}} {{end}}'
docker compose ls
docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}'
systemctl is-enabled docker
# umesto CADDY upiši ime Caddy kontejnera iz spiska iznad
docker inspect CADDY --format '{{range .Mounts}}{{.Source}} -> {{.Destination}}{{println}}{{end}}'
```

Podešavanje Caddy-ja **ne lepiš**. Otvori ga sam i odgovori:

1. Da li se Caddy podešava fajlom (Caddyfile) ili labelama na kontejnerima?
2. Ima li fajl red `import`?
3. Na šta pokazuje `reverse_proxy` u bloku za `autoservisx.rs`: ime kontejnera i port?
4. Ima li taj blok red `tls`? Ako ima, koja mu je prva reč posle `tls`: `internal`, putanja do fajla, ili ništa pa blok sa `dns`? Vrednosti ne prepisuj.
5. Ima li na vrhu fajla opšti blok sa `acme_dns` ili `email`? Samo da ili ne.

```
K0b — pre prve izmene tuđeg (veliki domet greške)
Granica rizika: Caddy dobija novu mrežu i naš blok.
Šta mora da važi: lead je iz K0 ispisao tačne komande i tačan blok, i kako se svaka vraća; kaludev ih je pročitao i potvrdio; postoji kopija podešavanja Caddy-ja; iznutra je provereno da Caddy vidi `/health` probe.
Oracle / provera: kaludev-ova potvrda u chatu, doslovno preneta; `caddy validate` prolazi pre `caddy reload`.
Uslov za stop ili rollback: `caddy validate` ne prolazi → ništa se ne učitava. Posle učitavanja bilo koji red iz `existing.txt` pada → vraćanje kopije i ponovno učitavanje.
Ishod:
```

```
K1 — prva stvarna upotreba (kasni signal iz sale)
Granica rizika: javna adresa se daje tasku 04.
Šta mora da važi: `/health` odgovara sa telefona preko Wi-Fi mreže sale i preko mobilnih podataka; kill test prolazi pet puta ispod 5 s, sa brojem upisanim sa telefona; postojeći servisi su nepromenjeni; proba ne vidi bazu ni keš; pretraga tajni je čista i dokazana na podmetnutim vrednostima; brojevi kašnjenja su na kartici.
Oracle / provera: telefon u sali; `deploy/kill-test.sh`; `deploy/check-existing.sh`; vremena pokretanja iz K0; `deploy/scan-secrets.sh`.
Uslov za stop ili rollback: postojeći servis je promenjen → vraćanje Caddy bloka i gašenje našeg kontejnera. Wi-Fi sale ne propušta → adresa se ne daje tasku 04 dok se ne zna zašto. Nađena prava tajna → stop dok je kaludev ne zameni.
Ishod:
```

```
K2 — slanje i vraćanje verzije na pravom stack-u
Granica rizika: `deploy.sh` postaje komanda kojom se objavljuje `main`.
Šta mora da važi: nova verzija se vidi na `/health`; vraćanje vraća tačan prethodni SHA; podatak upisan pre slanja postoji posle slanja i posle vraćanja; verzija koja pada pri pokretanju se sama vraća; verzija sa dobrim SHA uz pad provere postojećih servisa se sama vraća; dve objave u isto vreme: druga staje. Na kopiji podataka: stara verzija upiše, nova upiše, stari image čita i piše.
Oracle / provera: `deploy.sh`, `rollback.sh`, `status.sh`, čitanje `/health` i upisanog podatka.
Uslov za stop ili rollback: podatak nestane, ili `/health` ostane na pogrešnoj verziji → objave staju dok se ne popravi. Format nije kompatibilan unazad → zapis u primopredaji tasku 06.
Ishod:
```

```
K3 — kopija i njeno vraćanje
Granica rizika: task 06 počinje da upisuje prave rezultate.
Šta mora da važi: dve uzastopne kopije na 5 minuta; kopija nastala dok aplikacija piše vraća se na probno mesto i sadrži upisani podatak; kopija povučena na laptop se čita; kad nema mesta, prethodna kopija ostaje čitljiva i greška se vidi.
Oracle / provera: proba vraćanja na probnom volumenu; `deploy/pull-backup.sh`; `deploy/status.sh`.
Uslov za stop ili rollback: kopija se ne može vratiti → task 06 dobija lokaciju podataka tek kad proba prođe.
Ishod:
```

---

## Review

Opseg: završni | faza N *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 1
Fokus:
Prepravka materijalna: da | ne

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

**2026-12-06 00:38 · chat u sesiji Claude Code (Air), uz kapiju `continue 03` · kaludev**

> Pitanja 1: autoservisx.rs, mogu dns da izmenim
>
> Pitanje 2: trenutno sajt Prima sajt za autoservis ideja je da se napravi tipa app.autoservisx.rs server.autoservisx.rs host.autoservisx.rs
> Pitanje 3:Ja imam vps na njemu imam docker na dockeru imam neki container koji je proxy i koji radi lets encrypt imam redis cache, imam postgresdb i imam nest/next.js app, ideja mi je da ova app bude docker container i da koristi drugu tabelu u postgres
> Pitanje 4: ja kucam sve komande napravi da bude docker build koji ja pokrecem sa ono dve tri komande zato sto je docker.
> Pitanje 5: vec sam odgovorio moj je dns moj je vps imam vps sudo access
> Pitanje 6:Imam mreza u sali i okej je ja sam trenutno povezan na nju mozes da je proveris

*Kako lead čita odgovore (nije deo citata):* domen je `autoservisx.rs`, a ime jedno od `app`, `server`, `host` (pitanje 1) · zahteve prima proxy kontejner koji radi Let's Encrypt (pitanje 2) · naša aplikacija je Docker kontejner; šta se ne dira nije nabrojano, pa je to ceo spisak postojećih kontejnera, i potvrđuje se u K0 (pitanje 3) · sve komande na serveru kuca kaludev (pitanje 4) · DNS i server su njegovi, sa sudo pravima (pitanje 5) · kaludev je u sali i na njenoj mreži; proveru sa telefona može da uradi on (pitanje 6). Na odluke A, B i C sa kartice nije odgovoreno izričito; kako su pročitane piše na kartici.
