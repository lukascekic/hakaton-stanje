# GPT — 03-server

## Sealed pass — 03

Na početku kapije, 6. decembra oko 00.10 po beogradskom vremenu, do predaje u 12.00 ostalo je oko 11 h 50 min, a do granice za 03 u grafu oko 1 h 50 min. Workflow i bootstrap su na verziji `0.4.0`. Lokalna verzija zahteva je `e9fb34d`, a lokalni commit koda `23822cb`. Svežinu stanja na GitHub-u nisam mogao da proverim iz sandboxa.

### Odluke koje vidim

- Kaludev treba da potvrdi koja je javna HTTPS adresa pod njegovom kontrolom, koje delove postojećeg hostinga sme da menja i ko može da vrati prethodno stanje. Pre prve izmene treba zabeležiti koji postojeći servisi rade i kako se svaki proverava preko putanje kojom mu korisnici pristupaju. Javna adresa i SSH pristup su prijava člana tima. Domen, sertifikat, postojeći servisi i granice pristupa su `unknown`.
- Faza 1 može da dokaže HTTPS i oporavak probnog procesa pre izbora stack-a. Faza 2 počinje čim 01 javi odluku o stack-u. Za 04 treba unapred znati šta potvrđuje da je na javnoj adresi baš poslata verzija. Za 06 treba predati lokaciju trajnih podataka i dogovoriti učestalost kopija i proveru vraćanja kopije na odvojenoj lokaciji. Vraćanje verzije i vraćanje podataka imaju različite provere.
- Kaludev i osoba sa telefonom u sali treba da dogovore termin za proveru sa važećim sertifikatom. Za Wi-Fi sale i mobilne podatke treba zabeležiti uspeh, greške i trajanje istog HTTPS zahteva pod uporedivim uslovima. Prihvatljiv prag kašnjenja nije zadat. Proba sa druge mreže može ranije da otkrije problem sa javnom adresom.

### Najvažnija pretpostavka

Kaludev može da dodeli igri javnu HTTPS adresu i pokrene je tako da zamena verzije i restart ostave podatke igre i postojeće servise dostupnim. To treba potvrditi stvarnim stanjem hosta i proverama koje kaludev priznaje kao dokaz da njegovi servisi rade.

### Najverovatniji način na koji ovo pukne

Provera zdravlja nove igre prođe, a promena zajedničkog HTTPS podešavanja prekine jedan ranije hostovan servis. Sa telefona se greška ne vidi ako se proverava samo adresa igre.

### Jedan test ili provera koji bi to razlikovao

Sa uređaja van servera zabeležiti očekivani odgovor svakog postojećeg servisa pre prve izmene. Ponoviti iste provere posle uključivanja HTTPS-a za igru, posle slanja probne verzije i posle njenog vraćanja. Svako odstupanje od početnog stanja zaustavlja objavu dok se raniji servis ne oporavi. Poseban dokaz za samopodizanje je da posle potvrđenog upisa jedinstvenog broja, od gašenja samo probnog procesa do prvog uspešnog HTTPS čitanja tog broja iz novog procesa prođe manje od 5 s.

**Sigurnost** — `med`. Provera razlikuje kvar igre od regresije na zajedničkom hostu ako spisak i početni rezultati pokrivaju postojeće servise. Stvarno podešavanje hosta je `unknown`.

### Deep — okidači i razlog

- **Tajne i bezbednost.** Pristup hostu i ključ operatera uvode mogućnost curenja kroz repo ili zapis sesije. Potrebni su zaseban falsifier, zaseban bezbednosni pregled i kapija objave. U dokazu o pretrazi zabeležiti obuhvat i rezultat bez ispisa vrednosti tajni.
- **Veliki domet greške.** Na hostu već rade drugi servisi. Pregled treba da proveri njihov pristup i stanje podataka kroz objavu i vraćanje verzije, uz proveru pre i posle svake promene koja ih može pogoditi.
- **Kasni signal iz sale.** Stvarnu Wi-Fi mrežu može da proveri samo neko u sali. Potrebne su rana proba sa telefona i prva provera u sali na obe mreže. Dok se druga ne obavi, rezultat za Wi-Fi sale ostaje otvoren.

### Pitanja za Luku

- [GPT] Koju javnu adresu možemo da koristimo i koje zajedničke postavke kaludev sme da menja? Predlažem adresu pod njegovom kontrolom i proveru postojećih servisa pre prve izmene.
- [GPT] Ko može da proveri obe mreže iz sale i kada najranije? Ako sala još nije dostupna do prelaska na 04, predlažem da se rana proba evidentira odmah, a da Luka odluči da li 04 kreće dok je kriterijum za salu još otvoren.

SEALED_READY 03

## Challenge — 03

Na početku kapije, 6. decembra u 00.46 po beogradskom vremenu ostalo je 11 h 14 min do predaje i 1 h 14 min do granice za 03. Pregledana kartica je iz lokalnog commita `4a2d38d`, plan navodi verziju zahteva `e12597f`, a lokalni commit koda je `23822cb`. `git pull` je blokiran zbog upisa u `.git`. K0 i odgovore o Cloudflare-u tretiram kao otvorene ulaze za primenu plana.

1. **High — Kapija objave nema proveru koja razrešava konfiguraciju origin-a pre puštanja.** Faza 1 dodaje DNS pa Caddy blok uz pretpostavku da se postojeći put može preslikati, a K1 je tek pred predaju adrese tasku 04. Sertifikat koji vidi laptop potvrđuje vezu do Cloudflare-a. K0 još treba da utvrdi kako se Caddy zaista podešava, da li može da dosegne naš kontejner i koji TLS režim važi za novo ime. Pre prve promene zajedničkog podešavanja neka kaludev potvrdi konkretan način izmene i vraćanja, vezu do probnog procesa iz proxy mreže i način izdavanja i provere sertifikata za novo ime. Redosled DNS/TLS vezati za taj način izdavanja. Eventualno Cloudflare pravilo ograničiti na novo ime, uz proveru pre i posle na postojećim adresama. [Cloudflare dokumentacija o režimima i pravilima po hostu](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

2. **High — Provera postojećih servisa može proći i kad se aplikacija pokvari.** Faza 0 predviđa status i rok sertifikata spolja, a K0 proverava vreme pokretanja kontejnera. Keširana stranica može dati isti status dok dinamička putanja ne radi. Pre prve promene neka kaludev za svaki postojeći servis izabere makar jednu bezbednu reprezentativnu proveru sa očekivanim rezultatom. Za sajt uključiti dinamički zahtev koji zaista stiže do aplikacije i proveru očekivanog sadržaja ili odgovora. Ponoviti ih posle promene Caddy-ja, objave i vraćanja. Zadržati i poređenje vremena pokretanja i broja restarta iz K0.

3. **High — Deploy i rollback nemaju pouzdan zapis o poslednjoj ispravnoj verziji.** Faza 2 upisuje prethodni tag pre izmene, a automatsko vraćanje vezuje samo za izostanak očekivanog SHA. Pad `check-existing.sh` posle ispravnog `/health`, neuspešan `compose up` ili prekinuta SSH sesija ostavljaju neodređen ishod. Dva pokretanja mogu istovremeno da promene isti `releases.log`. Na serveru izvršavati jednu objavu ili rollback u datom trenutku. Sačuvati potvrđenu prethodnu verziju i ažurirati zapis o aktivnoj verziji tek posle provere očekivanog SHA, spremnosti i postojećih servisa. Za neuspeh posle promene predvideti vraćanje ili izričit stop sa ispisom opaženog i očekivanog stanja. Posle vraćanja proveriti tačan prethodni SHA i postojeće servise. K2 dopuniti probom u kojoj nova verzija vrati očekivani SHA, a jedna od ostalih provera padne.

4. **High — Probni upis je na javnoj putanji, a merenje nema preciznu nultu tačku.** U fazi 1 stranica upisuje jedan broj na javnoj adresi, bez navedene kontrole upisa. Drugi zahtev može zameniti broj i učiniti dokaz neodređenim. Ograničiti probni upis na kaludev-a, onemogućiti keš za proveru vrednosti i ukloniti probne rute pri prelasku na pravi stack. Razjasniti ko pokreće test i kako kaludev potvrđuje tačan probni proces. Za kriterijum 2 meriti jednim monotonskim satom od slanja signala do prvog HTTPS odgovora novog procesa sa istom potvrđeno upisanom vrednošću. Upis izvesti sa telefona kako kriterijum traži.

5. **Medium — Arhiva na stdin ne bira Dockerfile iz `deploy/`.** Faza 2 smešta Dockerfile u `deploy/`, a `git archive HEAD` šalje koren repoa kao kontekst. Podrazumevana putanja pri izgradnji iz tar arhive je Dockerfile u korenu arhive. U plan upisati eksplicitan izbor `deploy/Dockerfile` uz kontekst u korenu i probu izgradnje iz iste arhive na bezbednom izvršnom okruženju pre prve objave. Ako K0 odabere GHCR, pre prelaska potvrditi da postoje pristup za izgradnju i preuzimanje odgovarajuće arhitekture, način prijave bez ispisa tajni i proba vraćanja bez ponovne izgradnje. [Docker dokumentacija o kontekstu iz tar arhive](https://docs.docker.com/build/concepts/context/#local-tarballs)

6. **Medium — K3 ne određuje konzistentnost i izvršivost periodične kopije.** Faza 2 pominje kopiranje fajla ili SQLite-a na pet minuta, a K3 vraća poslednju kopiju. Vraćanje kopije napravljene bez upisa ne pokriva kopiranje dok aplikacija radi. Za SQLite plan vezati za podržan snimak aktivne baze, a za fajl za verziju koju aplikacija objavljuje atomskom zamenom. K3 neka potvrdi dva uzastopna intervala, oporavak kopije napravljene dok je aplikacija aktivna i čitljivost kopije preuzete na laptop. Upisati ko i kada izvršava `pull-backup.sh`. Ako se koristi Postgres, odvojiti vraćanje aplikacije od brisanja baze i uloge. Podaci ostaju dostupni za vraćanje verzije. [SQLite dokumentacija o kopiji aktivne baze](https://sqlite.org/backup.html)

7. **Medium — Plan nema odluku za prelazak na 04 ako se prekorači granica iz grafa.** Kartica procenjuje K1 oko 02.05 i završetak oko 03.20, a 04 zavisi od zatvorenog 03 i ima granicu u 04.00. Na proveri tempa u 02.00 dati Luki ishod K0/K1, preostale provere i novu procenu. Moj predlog je da se SSE sonda odloži dok je ugovor iz 01 ne zatraži, a da se vreme prvo uloži u javni HTTPS, oporavak i dokaz da postojeći servisi rade. Ako se menja zavisnost za 04 ili neki kriterijum, upisati Lukinu odluku i koji dokaz još nedostaje.

CHALLENGE_READY 03

## Falsifier — 03

Na početku kapije, 6. decembra oko 00.51 po beogradskom vremenu, do predaje je ostalo oko 11 h 9 min, a do granice za 03 oko 1 h 9 min. Pregledana kartica je iz lokalnog commita `4a2d38d`, plan navodi verziju zahteva `e12597f`, a lokalni commit koda je `23822cb`. Sandbox je ponovo blokirao `git pull`. Ovo su pretpostavke o incidentu tri meseca posle puštanja i predlozi provera pre prve objave.

1. **Pristupni ključ je ostao u zapisu sesije, a skener je prijavio čist rezultat.** Signal je K0, koji dopušta lepljenje celog Caddy podešavanja ili bloka za postojeći sajt, dok se pretraga uvodi tek u fazi 2. Tajna može biti u zaglavlju, URL-u ili u uvezenom podešavanju, čak i ako je `.env` sačuvan samo na serveru. Pre K0 neka kaludev prenese samo potrebne činjenice o učitavanju podešavanja, mreži i režimu TLS-a. Pre puštanja proveriti na izmišljenim vrednostima da pretraga obuhvata stvarno dostupan izvoz sesije, istoriju Git-a i dnevnike komande za objavu, uz ispis lokacije bez vrednosti. Ako zapis nije dostupan, kriterijum 5 za zapis ostaje neproveren. Ako se otkrije prava tajna, zaustaviti objavu dok njen vlasnik ne opozove ili zameni pristup.

2. **Kvar u igri prerastao je u incident na postojećim servisima jer granica izolacije nije proverena.** Signal je da I2 ograničava javno izlaganje i privilegije procesa, dok put zahteva stavlja igru na mrežu zajedničkog Caddy-ja. K0 može da pokaže da su na toj mreži i produkcioni servisi koji igri ne trebaju. Pre objave neka kaludev lokalno potvrdi spisak mreža i članova za igru, odsustvo nepotrebnih mount-ova i da igra dobija samo svoje pristupne podatke. Ako je moguć mrežni segment sa samo proxy-jem i igrom, proveriti da proxy na njemu i dalje može da prosledi zahtev. Ako 01 izabere zajednički Postgres, kaludev proverava da namenski nalog može da radi u našoj bazi i da nema prava nad postojećim bazama. Za nalaz je dovoljan ishod provere bez pristupnih podataka ili spiska internih adresa.

3. **Gradnja i kopije su vremenom potrošile resurse hosta i zaustavile upise postojećeg sajta.** Signal je da K0 ima jednokratni snimak resursa i `df` za `/`, dok ograničenja iz I2 važe za aplikacioni kontejner. Gradnja image-a, zadržane kopije i njihove privremene datoteke takođe troše resurse. Pre odabira mesta gradnje utvrditi na kojim datotečnim sistemima su Docker skladište, volumen igre i `backups/`, kao i rezervu koju kaludev želi da sačuva postojećim servisima. Na odvojenom okruženju simulirati neuspešnu kopiju zbog nedostatka prostora i proveriti da dobra prethodna kopija ostaje čitljiva i da je greška vidljiva operateru. Ako K0 pokaže malu rezervu, primeniti planiranu gradnju van servera pre prve objave.

4. **Posle objave je vraćen stari image, ali podaci više nisu čitljivi.** Signal je da K2 proverava jedan prethodno upisan podatak, a očekuje da isti volumen preživi zamene verzija. Dve verzije sa istim formatom mogu proći proveru i propustiti kvar čim novija upiše drugačiji format. Na kopiji podataka prvo upisati podatak starom verzijom, zatim novom, pa vratiti stari image i proveriti očekivano čitanje i upis. Ako format nije kompatibilan unazad, u primopredaji 06 zabeležiti da takva izmena traži zaseban korak oporavka podataka i proveru vraćanja pre objave. Proba se izvodi bez vraćanja kopije preko aktivnog volumena.

5. **Privremeni javni servis ostao je aktivan posle hakatona.** Signal je da plan daje stalno ime igre i samopodizanje kontejnera, a tabela vraćanja ima pojedinačne korake bez vlasnika i datuma gašenja. Pre javnog puštanja zabeležiti ko i kada uklanja probne rute, kada gasi igru i koliko dugo čuva podatke. Ako kaludev odluči da servis ostane dostupan, odrediti ko proverava sledeću obnovu sertifikata, svežinu kopija i šta radi ako provera padne. Proba gašenja treba da potvrdi da je igra ugašena, da je odluka o čuvanju podataka sprovedena i da postojeći servis i dalje prolazi svoju dinamičku proveru iz K0.

Za odluku o puštanju prvo proveriti šta sme da uđe u sesiju, stvarnu izolaciju i rezervu na zajedničkom hostu. K2 i K3 treba da daju dokaz o vraćanju verzije i oporavku podataka pre nego što 06 počne da upisuje stvarne rezultate.

FALSIFY_READY 03

## Review 03 — krug 1, poziv A

**Opseg** — završni. **Fokus** — bezbednost i tajne. Verzija zahteva `2219a69`, lokalni indeks `bf0ae20`, commit koda `4dfbf65`. Na početku kapije, oko 03.02 po beogradskom vremenu, do predaje je ostalo oko 8 h 58 min. Sandbox je blokirao `git pull`. Proverio sam kod i pokrenuo lokalne probe sa izmišljenim vrednostima. Stanje servera i originalni zapis sesije ocenjujem po dokazima sa kartice.

1. **High — kriterijum 5 za originalni zapis sesije ostaje neispunjen.** Dnevnik beleži četiri pojave žetona koji je u trenutku prvog lepljenja važio. Posle zamene stari je vraćao 401, pa je prema tom dokazu izgubio mogućnost upisa. Zamena uklanja pristup, a četiri pojave ostaju u originalnom zapisu. Zabeležiti incident i dokaz opoziva uz već upisano izuzeće sesije iz predaje. Ako je izvodljivo, ukloniti vrednost iz dostupnih zapisa i ponoviti pretragu. Ako originalni zapis ostaje, za zatvaranje ovog kriterijuma potrebna je izričita odluka vlasnika kriterijuma uz sačuvan opis odstupanja. `revoked.sha256` je evidencija opoziva, a ne dokaz da vrednost nije bila zabeležena.

2. **High — skener može da vrati 0 i kad postoji drugi žeton ili kad zapis nije pregledan.** `scanText` i pretraga istorije uzimaju samo prvi pogodak po obrascu. Završna deduplikacija koristi lokaciju i obrazac pre razvrstavanja po hešu, pa bi izgubila različite vrednosti i posle proširenja iteracije. U izolovanoj probi zapis sa dva izmišljena žetona istog obrasca, od kojih je prvi bio evidentiran kao opozvan, dao je izlaz 0 bez živog nalaza. Poziv bez putanje do sesije takođe je dao 0, uz `NOT CHECKED`. Obraditi sve pogotke, deduplikovati po lokaciji, obrascu i hešu, i vratiti posebnu nenultu šifru kad obavezni izvor nije proveren. Dodati obe probe u samoproveru. Ona trenutno nalazi devet podmetnutih obrazaca, ali koristi po jednu vrednost u datoteci. Imena budućih tajni iz `deploy/README.md` treba da budu pokrivena i kroz `.env.example`. Pretraga obrazaca i dostupnih izvoza daje dokaz samo za svoj obuhvat.

3. **Medium — prihvatanje HTTPS-a na telefonu je korišćeno kao dokaz o sertifikatu Caddy-ja.** Dnevnik beleži režim Cloudflare `Full` i zaključuje da je Caddy dobio sertifikat jer `/health` spolja radi. U režimu `Full` Cloudflare ne proverava sertifikat origin-a. Kaludev treba lokalno da potvrdi izdavaoca, važenje i ime na sertifikatu koji Caddy služi za igru i da prenese samo rezultat. Pre uvođenja pravog ključa operatera potvrditi proveru identiteta origin-a za ime igre, po mogućstvu kroz pravilo samo za to ime. Postojeće adrese proveriti pre i posle promene. [Cloudflare dokumentacija za režim Full](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full/)

4. **Medium — pomoćni kontejner može da menja žive podatke i prava kopija zavise od okruženja.** U `compose.yml` backup ima `network_mode: none`, korisnika `node`, ograničenja resursa i samo potrebne mount-ove, ali je `/data` montiran za pisanje. `backup.js` otvara bazu za čitanje i zapisuje kopiju u `/backups`. Probati `/data:ro` sa istim načinom rada SQLite WAL-a koji će koristiti 06, pa zadržati samo pristup koji dokazano treba. `remote.sh` i `pull-backup.mjs` stvaraju direktorijume kopija bez izričitog režima pristupa. Ograničiti pristup direktorijumima na serveru i laptopu, pa potvrditi da backup i ovlašćeni nalog i dalje mogu da naprave, preuzmu i pročitaju kopiju.

**Ostale provere u fokusu A.** Probni image radi kao `node`, Compose uklanja capabilities i ne objavljuje port. Prema K0b, igra je na namenskoj mreži samo sa Caddy-jem, a probni proces nije razrešio imena četiri postojeća servisa. Kartica beleži priključenje mreže i dodavanje vhost bloka kao dve izmene postojećeg hostinga, uz ista vremena pokretanja i tri uspešne spoljne provere. Stvarni diff Caddy konfiguracije nisam mogao nezavisno da proverim. Kaludev može lokalno uporediti aktivni fajl sa kopijom iz K0b i preneti samo potvrdu da je dodat isključivo blok za igru.

Proba šalje žeton u zaglavlju zahteva za upis. Aplikacioni kod ne ispisuje vrednost u uspešnom odgovoru ili redovnom dnevniku. U `remote.sh` nisam našao slanje `.env` drugom servisu. Pre predaje sanitizovati SSH izlaz jer greške alata mogu ispisati privatni SSH cilj, koji je prema kartici već prisutan u zapisu sesije. Pre prave igre potvrditi da proxy i aplikacija ne beleže zaglavlje sa ključem operatera i da se probni žeton ukloni iz okruženja tada kada probne rute nestanu.

REVIEW_READY 03 krug 1

## Review 03 — krug 1, poziv B

**Opseg** — završni. **Fokus** — ugovori sa 04 i 06, postojeći servisi, provere otkaza i izvršivost uputstva. Verzija zahteva `2219a69`, ažurirana kartica `701e92d`, lokalno stanje `ff6af86`, commit koda `4dfbf65`. Na početku kapije, 6. decembra oko 03.06 po beogradskom vremenu, do predaje je ostalo oko 8 h 54 min. Proverio sam lokalni commit i koristio lokalne zamene za Docker i HTTPS. Stanje na serveru ocenjujem po dokazima sa kartice.

1. **High — objava može prijaviti uspeh i ostaviti netačan `current`.** `deploy.mjs` i `rollback.mjs` ignorišu izlazni kod upisa `current` i `previous`. U izolovanoj probi, neuspeo je samo upis `current`, a alat je ispisao `DEPLOYED` i izašao sa 0. Pokrenut je bio novi image, `current` je još pokazivao stari i zaključavanje je bilo slobodno. Potvrditi svaki upis i zapisati oba taga kao jednu atomsku promenu. Pri grešci posle promene image-a vratiti potvrđenu verziju ili zadržati zaključavanje i prijaviti razliku dok se stanje ne uskladi. Razlikovati grešku čitanja stanja od prvog pokretanja bez zapisa.

2. **High — zaključavanje ne obuhvata slanje Compose fajla i pomoćnih skripti.** `connect()` ih prepisuje pre zaključavanja u deploy-u i rollback-u, a pozivaju ga i komande za status i kopije. U izolovanoj probi `status.mjs` je prepisao prethodni Compose fajl dok je zaključavanje druge objave bilo zauzeto. Odvojiti povezivanje od slanja fajlova i premestiti sve produkcione izmene pod istu bravu. Status, povlačenje i proba kopije treba da koriste postojeće fajlove. Pre preuzimanja napuštene brave potvrditi da raniji proces više ne menja server.

3. **High — prvi prelaz sa probe na igru nema proverljiv povratak.** README traži promenu `healthPath` sa `/health` na `/healthz`. Ista lokalna konfiguracija služi za proveru upravo objavljene i prethodne verzije. Ako prva objava igre padne, prethodna proba može ispravno raditi, a skripta će je proveravati na ruti koju nema. Čuvati putanju i očekivani format uz svaki prihvaćeni tag, ili unapred dokazati zajednički ugovor za oba image-a. `GET /healthz` iz ugovora 01 ima `simVersion` i `contractVersion`, bez git SHA. Sa `versionField: null` može se dokazati koji image Docker prijavljuje i da javna adresa odgovara, dok veza između te dve činjenice ostaje neproverena. Za 04 dogovoriti polje sa `APP_VERSION` ili zabeležiti ograničenje i pokazati publikaciju i automatsko vraćanje preko granice između probe i igre.

4. **High — `restore-test` može prijaviti uspeh kad provera kopije padne.** U `remote.sh` status cevovoda `docker run | grep -v` dolazi od filtera. Podmetnuti Docker je ispisao jednu poruku o grešci i izašao sa 17, a `remote.sh restore-test` je vratio 0. Sačuvati izlazni kod kontejnera pre filtriranja i proveriti da oštećena kopija daje nenulti status i da ispravna kopija daje uspeh. Za kriterijum 7 kartica dokazuje najmanje jednu čitljivu kopiju i preuzimanje na laptop. Period od pet minuta je podešen, a dve uzastopne kopije još čekaju dokaz u K3.

5. **Medium — oznaka image-a može se razići sa sadržajem arhive.** `deploy.mjs` pamti kratki SHA, a nakon pripreme i povlačenja kopije izvršava `git archive HEAD`. Dnevnik je već zabeležio promenu grane usred probe u istom radnom folderu. Na početku vezati pun SHA, proveru dostupnosti na origin-u i arhivu za isti commit. Konfiguraciju potrebnu za objavu uzeti iz te iste verzije. Proba sa promenom grane posle izbora SHA treba da zadrži isti izabrani sadržaj ili da odbije objavu pre promene servera.

6. **Medium — zaštita postojećih servisa zavisi od trenutne liste, a gašenje vraća ceo Caddyfile.** `check-existing.mjs` proverava da su URL-ovi iz polaznog stanja prisutni, dok izmene očekivanog statusa, sadržaja ili provere sa zaobilaženjem keša prihvata iz trenutnog fajla. Sačuvati i porediti očekivanja za iste URL-ove. Dokazi na kartici podržavaju prolaz tri spoljne provere posle K2. Pri gašenju sačuvati eventualne kasnije izmene postojećih servisa tako što se ukloni samo blok igre, provera konfiguracije se obavi pre učitavanja, a zatim se ponove spoljne provere i poređenje stanja kontejnera i mreže.

7. **Medium — README se zaustavlja na prvom ručnom unosu i ne čuva oporavak podataka kroz grešku.** Prvo pitanje pri doslovnom prolazu je „Šta upisujem u `HAKATON_SSH` i šta tačno stavljam umesto `SERVER`?” Navesti isti format SSH cilja na oba mesta, uz lokalni primer sa bezazlenom vrednošću, i verziju Node-a koju alati zahtevaju. Korak za vraćanje podataka čisti živi volumen pre nego što se pokaže da je izabrana kopija čitljiva. Odvojena naredba zatim može da podigne igru i kad je kopiranje stalo. Prvo proveriti izabranu kopiju i izvršiti oporavak na probnom volumenu. Za stvarno vraćanje propisati gde ostaje sačuvano prethodno stanje i kada se proces ponovo podiže. Ugovor sa 06 treba da navede `/data`, vlasnika procesa, razmak i zadržavanje kopija, ko ih prenosi sa servera i kako se proverava da stari image može da čita i piše format posle nove verzije.

### Provere otkaza za potvrdu

- **Pun disk tokom kopiranja.** Na privremenom volumenu započeti sa jednom dobrom kopijom i učiniti da sledeći upis prijavi nedostatak prostora posle početne provere rezerve. Proveriti da prethodna kopija ostaje čitljiva, nedovršena se ne prikazuje kao dobra, a stanje prijavljuje grešku ili zastarelu poslednju uspešnu kopiju.
- **Prekid tokom upisa.** Sa poznatim početnim brojem zaustaviti samo probni proces u odvojenom okruženju između privremenog upisa i zamene fajla, pa ponoviti posle zamene. Posle restarta čitanje mora dati ceo stari ili ceo novi zapis u odgovarajućoj tački. Pošto upis dobije uspešan odgovor, očekuje se nova vrednost.
- **Prekinuta SSH veza usred objave.** Odvojeno simulirati prekid posle promene kontejnera, pre upisa stanja, i prekid tokom pripreme fajlova. Posle ponovnog povezivanja proveriti tačan image, javni odgovor i stanje brave. Alat mora vratiti potvrđenu prethodnu verziju ili zadržati bravu sa tačnim uputstvom za usklađivanje.
- **Dve objave istovremeno.** Na izolovanom okruženju namerno zaustaviti prvu posle zaključavanja, pa pokrenuti drugu sa drugom Compose datotekom. Druga mora biti odbijena pre promene prvog bajta na serveru. Usput pokrenuti i status da se utvrdi da ostaje samo čitanje.

Pokrenuo sam tri ciljane probe u privremenom okruženju i potvrdio nalaze 1, 2 i 4. Kompletna proba iz README-a traži pristup postojećim adresama i lokalni HTTP listener, koji je sandbox odbio. Čist privremeni checkout bez `deploy/local.env` dodatno je pokazao da `loadLocalEnv()` zanemaruje `HAKATON_DIR` iz okruženja kad ga nema u lokalnom fajlu, i zato dry-run pada na podrazumevanu putanju `/srv/hakaton`. Pre ponovne samostalne probe ispraviti override i proveriti da proba uvek koristi samo svoj privremeni direktorijum. Na serveru nisam izvršavao korake iz README-a.

REVIEW_READY 03 krug 1

## Confirm 03 — krug 2

**Opseg** — završni. **Fokus** — potvrda nalaza iz oba poziva prvog kruga. Verzija zahteva za potvrdu `54893be`, ažurirana kartica `0674bc5`, lokalno stanje `f6d39ef`, commit koda `1157aae`. Na početku kapije, oko 03.42 po beogradskom vremenu, do predaje je ostalo oko 8 h 18 min. Sandbox je blokirao `git pull`. Provere ispod su lokalne, sa zamenama za Docker i HTTPS. Izvršenje na serveru uzimam iz dnevnika na kartici.

### Ishod nalaza iz kruga 1

| Nalaz | Ishod i dokaz |
|---|---|
| A1 — žeton u zapisu | **Odstupanje prihvaćeno.** Kaludev je u 03.38 eksplicitno prihvatio da četiri pojave opozvanog žetona ostanu u originalnom zapisu. Kriterijum 5 za originalni zapis ostaje evidentiran kao neispunjen. |
| A2 — skener | **Delom zatvoren.** Samoprovera nalazi svih 11 obrazaca i drugi žeton u istom redu. Za izostavljen i nepostojeći izvor vraća 5. Prazan direktorijum je još prihvaćen kao uspeh, C4. |
| A3 — TLS | **Delom zatvoren, ostatak može u Deferred.** Izlaz sa servera pokazuje važeći Let's Encrypt sertifikat za ime igre. README i kartica traže proveru origin-a za isto ime pre prvog pravog ključa. To je dovoljan okidač za ponovnu proveru u 04/06. |
| A4 — prava kopija | **Delom zatvoren, ostatak može u Deferred.** Direktorijumi kopija imaju režim 700. Backup i dalje ima pristup za pisanje u `/data`. Probu montiranja samo za čitanje vezati za stvarnu bazu u 06, kako je upisano. |
| B1 — tačnost stanja objave | **Delom zatvoren, i dalje blokira.** `current` i `previous` su u jednom fajlu i poznat neuspeh pre upisa više ne daje `DEPLOYED`. Pri neuspehu posle upisa ili izuzetku posle promene kontejnera stanje još može da ostane neusaglašeno sa slobodnom bravom, C1 i C2. |
| B2 — brava pre izmene | **Delom zatvoren.** Status i proba kopije više ne šalju fajlove, a objava uzima bravu pre slanja. Delimičan neuspeh slanja i ručno otključavanje još imaju ivice iz C3. |
| B3 — povratak preko promene health putanje | **Delom zatvoren, ostatak vezati za 04.** Aktivna proba ima svoj zapis `/health`. Vežba na serveru vraća tu verziju kad nova padne na drugoj putanji. Prelaz na pravu igru i javnu potvrdu git SHA proverava 04. Stare verzije bez metapodataka i dalje koriste zadatu rezervnu putanju, pa pre prelaza potvrditi da neposredno prethodna prihvaćena verzija ima svoj zapis. |
| B4 — lažni uspeh čitanja kopije | **Zatvoren.** Podmetnuta provera koja ispiše grešku i završi sa 17 sada daje 17. Na kartici su upisane uzastopne kopije i stvarni oporavak probnog podatka. |
| B5 — SHA i arhiva | **Zatvoren.** Objava iz jednog lokalno utvrđenog commita uzima arhivu, Compose, pomoćne skripte, config i listu provera. Pročitani tok više ne preuzima `HEAD` u kasnijem koraku. |
| B6 — postojeći servisi i gašenje | **Zatvoren za proveru postojećih servisa.** Polazno stanje sada čuva očekivanja i padne ako ih lista promeni. Dokaz na kartici potvrđuje dodavanje samo bloka igre. U README-u se pri gašenju uklanja samo taj blok. Bezbedniji redosled validacije ostaje u C5. |
| B7 — README i vraćanje podataka | **Zatvoren za tok dokazan na serveru.** README navodi SSH cilj i Node, a vežba na serveru pokazuje proveru kopije, čuvanje prethodnih podataka, zamenu i ponovno čitanje broja. Ako komanda padne dok tek čuva prethodne podatke, izlaz treba da kaže da li je kopija sačuvana i da li je sadržaj živog volumena menjan. |

### Nalazi potvrde

1. **High · nastalo prepravkom: da — posle upisa novog `release` fajla greška može ostaviti pogrešan `current`.** U lokalnoj probi odbio sam samo čišćenje starih fajlova posle uspešnog preimenovanja novog zapisa. Klijent je odbio objavu, vratio stari image i pustio bravu, a `current` je ostao na novom tagu. Ista neizvesnost postoji kad se SSH prekine posle preimenovanja a pre potvrde. Ako ishod upisa nije potvrđen, pročitati i usaglasiti stvarni zapis i pokrenuti image pre puštanja brave. Ako veza ili provere to ne dozvoljavaju, ostaviti bravu i dati postupak za oporavak. Primena važi i za rollback, koji koristi isti `accept()`.

2. **High · nastalo prepravkom: ne — izuzetak posle zamene i pokušaj oporavka istim tagom ostavljaju server na neusaglašenoj verziji.** Lokalna proba sa zastojem zapisivanja rezultata provere posle `up` dala je izlaz 1, `current` je ostao stari, novi image je ostao pokrenut, a brava je bila slobodna. Druga proba je pokrenula deploy taga koji piše u `current`, dok Docker služi drugi tag. Alat je vratio 0 uz „Nothing to do“. To obara put oporavka iz novog README-a. Od početka zamene tretirati svaki izuzetak kao nepotvrđeno stanje i vratiti potvrđenu verziju ili zadržati bravu. Za jednak tag proveriti i stvarni image i dostupnost pre izlaza 0, uz put koji vraća `current` kad se razlikuju. U postojeću probu prekida dodati oporavak baš ponovnim slanjem prihvaćenog taga.

3. **Medium · nastalo prepravkom: ne — slanje fajlova je pod bravom, ali prekid tokom pisanja može ostaviti oštećene alate.** `ship()` i dalje radi `cat >` direktno u aktivne fajlove. Vraćanje greške iz slanja završava u grani koja skida bravu, a hard prekid klijenta ostavlja je zauzetom. Oba mogu ostaviti nepotpun `remote.sh`, pa oporavak pomoću njega nije pouzdan. Fajlove primiti i proveriti pre aktiviranja, uz način zamene koji čuva mount pomoćne skripte. Probu prekida iz prvog kruga ponoviti tokom slanja, uz oracle da se posle prekida može pročitati stanje i vratiti prethodna verzija. Novi `unlock.mjs` treba da traži potvrdu da je izvršavanje stalo i za staru bravu. Samo starost od 15 minuta ne dokazuje da je izvršavanje završeno.

4. **Medium · nastalo prepravkom: ne — postoji put do zelenog ishoda bez ijednog zapisa sesije.** Proba u čistom privremenom repou sa postojećim praznim direktorijumom dala je izlaz 0 i `session records: 0 files`. Nula pročitanih zapisa treba da bude `NOT CHECKED` i da dobije isti nenulti status kao izostavljen direktorijum. Dodati taj slučaj u samoproveru i pri potvrdi kriterijuma navesti obuhvat konkretnih zapisa.

5. **Medium · nastalo prepravkom: da — uputstvo gašenja validira tek pošto je aktivni fajl zamenjen.** Ako uklanjanje bloka proizvede pogrešan fajl, validacija zaustavlja reload, ali loš fajl ostaje za sledeći restart Caddy-ja. Validirati kandidata pre kopiranja preko aktivnog fajla, pa potvrditi konfiguraciju koja će zaista biti učitana. Dokumentovati povratak na neposredno prethodni fajl ako provera ili reload padnu. Ovo ostaje u gašenju posle događaja.

**Provere otkaza.** Prihvatam obrazloženje za izostavljanje prekida usred probnog upisa kao prepreke zatvaranju. Kriterijum 2 traži potvrđen upis, restart i očuvanje broja, što kartica meri pet puta. Dokaz SQLite prekida iz 01 pripada pravoj igri. Za pun disk i konkurentnu objavu na serveru koristio sam zabeležene ishode lead-a. Ponovio sam samoproveru skenera i proveru statusa čitanja kopije, kao i tri ciljane probe promena stanja. Kompletan dry-run i produkcione komande nisam izvršavao.

**Ishod potvrde.** C1 i C2 blokiraju završni `apply 03` dok oporavak ne sačuva usklađenost image-a, potvrđenog zapisa i brave, ili dok se neusaglašenost ne evidentira uz zadržanu bravu.

CONFIRM_READY 03 krug 2

## Confirm 03 — krug 3

**Opseg** — završni. **Fokus** — C1–C5 i neposredne posledice izmena. Verzija zahteva `1c91add`, lokalno stanje `746f37a`, commit koda `92b6cfd`. Na početku kapije, oko 04.05 po beogradskom vremenu, do predaje je ostalo oko 7 h 55 min. Sandbox je blokirao `git pull`. Pokrenuo sam lokalne probe sa zamenama za Docker i HTTPS i stvarnim kodom objave. Kartica još navodi `1157aae` na serveru.

| Nalaz | Ishod i dokaz |
|---|---|
| C1 — izgubljena potvrda upisa | **Zatvoren za reprodukovani slučaj.** U lokalnoj probi zapis je zamenjen, a potvrda namerno izostavljena. Ponovno čitanje našlo je novu verziju, alat je završio sa 0, image i `current` su se slagali, a brava je oslobođena. Rollback koristi isti `accept()`. |
| C2 — izuzetak i ponovna objava istog taga | **Delom zatvoren, i dalje blokira.** Izuzetak posle zamene sada vraća i proverava prethodnu verziju. Ponovna objava prihvaćenog taga popravlja neusaglašenost kad provera vrati negativan ishod. Kad provera baci izuzetak, neusaglašenost ostaje sa slobodnom bravom, D1. |
| C3 — slanje i otključavanje | **Delom zatvoren.** Podmetnuti nepotpun prijem ostavlja aktivne fajlove netaknute. `unlock` sada uvek traži potvrdu. Delimičan upis pri aktiviranju pojedinačno montiranog `backup.js` i dalje može da ošteti aktivni fajl, D2. |
| C4 — prazan folder zapisa | **Zatvoren.** Samoprovera sada za prazan folder daje 5. Izmena obrasca za zaglavlja donela je zasebnu regresiju, D3. |
| C5 — validacija pre aktiviranja Caddy konfiguracije | **Zatvoren u uputstvu.** Kandidat se validira pre kopiranja na aktivnu putanju. Uputstvo čuva neposredno prethodni fajl i kaže kako se vraća. Izvršivost `caddy validate --config /dev/stdin` u stvarnom kontejneru još čeka izlaz tražen na kartici. |

### Nalazi potvrde

1. **High · nastalo prepravkom: da — provera istog taga može osloboditi bravu dok i dalje radi drugi image.** U `deploy.mjs` grana `current === tag` poziva `verify()` pre nego što označi stanje kao neusaglašeno. U izolovanoj probi `current` je bio `aaa1111`, pokrenuti image `zzz9999`, a provera postojećih servisa je bacila izuzetak kakav može dati neuspešan upis snimka. Alat je izašao sa 1, ostavio `zzz9999` i oslobodio bravu. Dok se u toj grani ne potvrdi da zapisani image zaista radi i prolazi provere, voditi je kao stanje koje pri grešci traži povratak ili zadržavanje brave. U dry-run dodati kombinaciju neusaglašenog image-a i izuzetka iz verifikacije.

2. **Medium · nastalo prepravkom: ne — ispravan prijem ne garantuje ceo aktivni `backup.js`.** `ship()` sada verifikuje privremene fajlove, ali za montiranu skriptu radi kopiranje preko aktivnog fajla. U lokalnoj probi svi primljeni zbirovi su prošli. Prekinuo sam samo kopiranje aktivne skripte. Od prethodnog fajla od 31 bajta ostao je novi fragment od 12 bajtova i brava je bila slobodna. To može pokvariti buduće pokretanje servisa kopija. Aktivirati skriptu atomskom zamenom uz kontrolisano ponovno montiranje, ili sačuvati prethodni sadržaj pod bravom i dokazati da je vraćen ako aktiviranje padne. Probu prekinutog prijema dopuniti prekidom tokom aktiviranja.

3. **Medium · nastalo prepravkom: da — popravka lažnog nalaza za putanje propušta žetone sa standardnim Base64 znakom.** U čistom privremenom repou `1157aae` je našao izmišljenu vrednost u zaglavlju probe, dok je `92b6cfd` nad istim zapisom vratio 0. Uzrok je uklanjanje znaka `/` iz celog obrasca za zaglavlja. Odbacivati putanju prema kontekstu generičkog polja, a zadržati prepoznavanje dozvoljenih znakova u poznatim zaglavljima. Samoprovera treba da pokrije i lažni nalaz za putanju i prepoznavanje sintetičkog žetona u zaglavlju.

**Ishod potvrde.** D1 i dalje blokira zatvaranje po invarijanti objave. Popravke upisa i oporavka rade u pokrivenim slučajevima, a naredni krug ima smisla ograničiti na zajednički uslov za puštanje brave, aktiviranje fajlova i regresiju skenera. Po pravilu iz kartice, lead prosleđuje nalaze uz odluku za krug 3. Kompletan dry-run, Caddy proveru i produkcione korake nisam izvršavao.

CONFIRM_READY 03 krug 3
