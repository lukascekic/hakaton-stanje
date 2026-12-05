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
