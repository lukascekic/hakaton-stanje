# Claude — 03-server

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 03

*Napisao Claude (Fable 5.2), 2026-12-06 oko 00:11. Na kartici je kao lead upisan Opus; član je za ovu kapiju izabrao Fable. Do roka (nedelja 12:00) ostaje oko 11 h 45 min. `gpt-pass.md` nisam otvarao. `git pull` stanja pre kapije nije izvršen (alat ga je odbio), pa je kartica čitana iz lokalne kopije, commit `e9fb34d`.*

*Pass je solution-light, jer okidači važe (red „Deep" niže).*

Odluke koje vidim:

1. **Adresa i sertifikat.** Poddomen na domenu koji kaludev već ima, ili adresa bez svog domena. Od ovoga zavisi sve ostalo u fazi 1, i jedino ovo ne možemo da rešimo sami.
2. **Ulaz na 80/443.** Naš proces staje iza onoga što na serveru već prima HTTPS, ili dobija svoj ulaz. Ovo je odluka sa najvećim dometom greške: jedan pogrešan red u zajedničkom podešavanju obara tuđe sajtove.
3. **Odvajanje od ostalog na serveru.** Poseban korisnik bez sudo prava, poseban folder, poseban port samo na `localhost`. Šta sme da se instalira na nivou sistema, a šta samo kod našeg korisnika.
4. **Ko drži proces živim.** Mehanizam koji server već koristi ima prednost nad novim. Kriterijum 2 (ispod 5 s) zavisi i od toga koliko se stack iz taska 01 dugo diže, a ne samo od nadzora.
5. **Oblik verzije.** Folder po verziji i jedan pokazivač na aktivnu, tako da je vraćanje ista radnja kao slanje. Podaci su van tog foldera (kriterijum 7).
6. **Podaci i kopije.** Gde na disku, koliko često, koliko kopija se čuva, i da li se kopija pravi dok proces piše. Format podataka bira task 01, pa se ovo zatvara u fazi 2.
7. **Gde žive tajne i kako sesija prilazi serveru.** Tajne samo na serveru, u fajlu koji čita samo naš korisnik. Agent se povezuje preko ssh naziva iz `~/.ssh/config`; ključ je u ssh-agentu i agent ga nikad ne čita ni ne ispisuje.
8. **Šta proksi mora da propusti.** Ako task 01 izabere WebSocket ili SSE, ulaz mora da ih propusti i da ne prekida duge veze. Faza 1 to treba da proveri probnom aplikacijom, da se ne otkrije tek u tasku 04.
9. **Šta je „spisak servisa" iz kriterijuma 4.** Predlog: sve što sluša na portu, svi aktivni servisi i kontejneri, i HTTP status svake adrese koju kaludev hostuje. Isti skript pre i posle.
10. **Kako se meri kašnjenje (kriterijum 6).** Predlog: vreme povratnog puta jedne male poruke kroz isti transport koji će igra koristiti, 50 uzoraka, medijana i 95. percentil, posebno za Wi-Fi sale i za mobilne podatke.

Najvažnija pretpostavka: na serveru već postoji jedan ulaz za HTTPS (nginx, Caddy, Traefik ili slično) kojim kaludev upravlja, i postoji domen čiji DNS može odmah da promeni. Tada je faza 1 jedan novi zapis u DNS-u, jedan novi blok u podešavanju ulaza i jedan servis. Ako domena nema, ili ako port 443 drži nešto što se ne sme dirati, faza 1 traje više sati umesto jednog.

Najverovatniji način na koji ovo pukne: izmena zajedničkog ulaza na 80/443 obori ili promeni ono što kaludev već hostuje. Dva konkretna puta: (a) ponovno učitavanje podešavanja sa greškom, ili alat za sertifikat koji sam prepiše podešavanje ili zauzme port 80; (b) naš proces zauzme port ili memoriju koju koristi postojeći servis. Kriterijum 4 to hvata tek ako spisak postoji **pre** prve izmene.

Drugi po verovatnoći, u jednom redu: Wi-Fi sale ne pušta saobraćaj ka našoj adresi ili portu, ili prekida duge veze. Zato se kriterijumi 1 i 6 proveravaju iz sale čim adresa odgovori, a ne na kraju.

Jedan test ili provera koji bi to razlikovao: pre bilo kakve izmene na serveru, skript samo za čitanje upiše polazno stanje (portovi koji slušaju, aktivni servisi i kontejneri, HTTP status i otisak sertifikata svake hostovane adrese, slobodna memorija i disk). Posle svake izmene ulaza: prvo provera ispravnosti podešavanja, pa učitavanje, pa isti skript. Razlika sme da sadrži samo naš novi red. Ako sadrži bilo šta drugo, izmena se vraća iz kopije podešavanja napravljene pre nje.

Sigurnost (za prethodna dva reda): med. Ne znam šta je na serveru; to zna kaludev.

Deep — okidač i razlog, ili "ne": **da, Deep.**
- *Tajne ili bezbednost:* sesija radi sa ssh pristupom serveru; na serveru nastaju ključ operatera i možda drugi ključevi; kriterijum 5 traži da ništa od toga ne uđe u repo ni u zapis sesije. → falsifier u zasebnom pozivu, bezbednosni fokus review-a u zasebnom pozivu, kapija pre puštanja.
- *Veliki domet greške:* server je zajednički i na njemu rade tuđe stvari. → fokus review-a na invarijantu „ništa postojeće nije promenjeno", kapija pre puštanja.
- *Jaka zavisnost od korisnika:* šta je na serveru i šta se sme dirati zna samo kaludev, a proveru iz sale može da uradi samo čovek sa telefonom. → checkpoint sa kaludev-om pre prve izmene na serveru, i checkpoint „prva stvarna upotreba" sa telefona u sali.

Deep research ne predlažem: sve otvoreno rešava se čitanjem servera i zvaničnom dokumentacijom alata koji je tamo već instaliran.

Predložena kapija pre puštanja (za `reveal`): nijedna komanda koja menja server ne ide dok (1) polazno stanje nije upisano, (2) kaludev nije potvrdio spisak onoga što se ne dira, i (3) ne postoji kopija svakog fajla podešavanja koji se menja.

Pitanja za Luku: *(task vodi kaludev; pitanja su za njega)*

1. Imaš li domen čiji DNS možeš odmah da promeniš, i koji poddomen da uzmemo? Preporuka: novi poddomen na postojećem domenu, samo za ovaj vikend.
2. Šta na serveru sada prima saobraćaj na portovima 80 i 443 (nginx, Caddy, Traefik, Docker, nešto drugo), i kako se tamo izdaju sertifikati? Preporuka: dodajemo jedan blok u postojeći ulaz i ne instaliramo drugi.
3. Smemo li da napravimo posebnog korisnika bez sudo prava i da sve naše držimo kod njega; i šta na serveru ne sme da se dira ni restartuje? Preporuka: da, poseban korisnik; ti nabroj šta je nedodirljivo.
4. Ko kuca komande koje traže sudo: agent preko tvoje ssh veze, ili ti ručno po spisku koji agent pripremi? Preporuka: agent radi sve kao naš novi korisnik, a komande sa sudo pravima kucaš ti, da lozinka i tuđa podešavanja ne uđu u zapis sesije.

SEALED_READY 03

## Framing diff — 03

*Napisao lead, Claude (Fable 5.2), 2026-12-06 oko 00:17, posle oba `SEALED_READY 03`. Do roka ostaje oko 11 h 40 min. Stanje je čitano lokalno (`68ad001`); sa GitHub-a su u međuvremenu stigle samo izmene taska 01 (provereno sa `git fetch`), kartica 03 nije menjana. Workflow i bootstrap su na verziji 0.4.0.*

Odluke koje smo videli obojica:

1. **Adresa i sertifikat su prvi korak i ne znamo ih.** Domen, sertifikat i granice onoga što sme da se menja zna samo kaludev.
2. **Isti najverovatniji kvar:** izmena zajedničkog HTTPS podešavanja obori nešto što kaludev već hostuje, a provera zdravlja igre to ne vidi.
3. **Ista provera:** polazno stanje postojećih servisa upisano pre prve izmene, pa isto ponovljeno posle. Svako odstupanje zaustavlja rad dok se ne vrati. Razlika je u mestu merenja: ja sam predložio čitanje sa samog servera (portovi, servisi, sertifikati), GPT proveru spolja, putanjom kojom korisnici dolaze. Uzimam oba; spoljna je merodavna za kriterijum 4, unutrašnja kaže šta je puklo.
4. **Faza 1 ne čeka stack,** faza 2 kreće čim task 01 javi odluku.
5. **Podaci van foldera verzije, i kopije.** Razmak nije zadat ni u jednom pass-u.
6. **Kašnjenje se meri istim zahtevom na obe mreže,** i sala se proverava rano, a ne na kraju.
7. **Deep,** sa istim okidačima za tajne i za domet greške.

Odluke koje sam video samo ja:

- Poseban korisnik bez sudo prava, port samo na `localhost`, i šta sme da se instalira na nivou sistema.
- Ko drži proces živim, i da kriterijum 2 zavisi i od toga koliko se stack dugo diže.
- Oblik verzije: folder po verziji i pokazivač, da je vraćanje ista radnja kao slanje.
- Gde žive tajne, kako sesija prilazi serveru (ssh naziv, ključ u ssh-agentu), i ko kuca komande sa sudo pravima.
- Ulaz mora da propusti WebSocket ili SSE i duge veze, ako ih task 01 izabere; proverava se već u fazi 1.
- Drugi put istog kvara: naš proces zauzme port ili memoriju postojećeg servisa.
- Kopija svakog fajla podešavanja pre izmene, i provera ispravnosti pre ponovnog učitavanja.
- Okidač „jaka zavisnost od korisnika".

Odluke koje je video samo drugi model:

- **Ko može da vrati prethodno stanje hosta,** ako nešto pukne. Ja sam pisao kako se vraća, a ne ko to sme i ume.
- **Ugovor sa taskom 04:** šta potvrđuje da je na javnoj adresi baš poslata verzija. Bez toga 04 ne zna da li gleda novu izradu. Prihvatam: adresa provere zdravlja vraća oznaku verzije.
- **Ugovor sa taskom 06:** predaje se lokacija trajnih podataka, razmak kopija i provera vraćanja kopije na odvojenoj lokaciji. Vraćanje verzije i vraćanje podataka su dve različite provere. Prihvatam; u mom pass-u je vraćanje podataka nedostajalo.
- **Stroža mera za kriterijum 2:** od gašenja procesa do prvog uspešnog čitanja upisanog broja **preko HTTPS-a** iz novog procesa, ispod 5 s. To je strože od „proces se podigao" i to je prava mera.
- **Provera postojećih servisa i posle slanja probne verzije i posle njenog vraćanja,** ne samo posle izmene ulaza.
- **Dokaz pretrage tajni** beleži obuhvat i rezultat, bez ispisa vrednosti.
- **Prag kašnjenja nije zadat.** Brojevi se beleže, ali niko nije rekao koji broj je loš.
- **Termin za proveru iz sale,** i pitanje da li task 04 sme da krene dok je kriterijum za salu otvoren.
- Okidač „kasni signal iz sale" kao zaseban okidač. Ja sam ga imao kao drugi način pucanja.

Neslaganja: nema materijalnog. Razlike su u obuhvatu, i dopunjuju se.

Zajedničke pretpostavke koje nijedan nije dokazao:

1. **Task staje u svoju granicu iz grafa (02:00).** Izračunato, kao procena, ne merenje: `reveal` gotov 00:20 · odgovori i odobrenje okvira 00:35 · čitanje servera i plan 00:55 · `challenge` i `falsify` 01:05 ako teku u isto vreme, 01:15 jedan za drugim · izmene plana 01:15 do 01:25 · faza 1 (35 min) **01:50 do 02:00** · faza 2 (35 min) 02:25 do 02:35 · review u dva zasebna poziva 02:40 do 03:00 · `apply` i `confirm` **02:55 do 03:15**. Granica se probija za 55 do 75 minuta. Javna adresa za task 04 ipak postoji oko 01:50. U 02:00 (C0) task 03 je na kraju faze 1, a ne u završnom review-u. Task 01 po svojoj kartici završava između 02:25 i 02:40, pa 03 zadržava početak taska 04 za 15 do 50 minuta, osim ako 04 krene čim faza 1 bude prihvaćena.
2. **Sertifikat se dobija iz prvog pokušaja.** Ako je izdavalac Let's Encrypt, posle 5 neuspelih provera za isto ime čeka se sat vremena (po sećanju; proveriti u zvaničnoj dokumentaciji pre prvog pokušaja). Sat čekanja je cela preostala granica taska. Zato: prvo probno okruženje izdavaoca, pa pravo. Novo ime u DNS-u ne treba otvarati pre nego što zapis postoji, jer se i odgovor „ne postoji" pamti, tipično do sat vremena.
3. **Spisak postojećih servisa može da bude potpun.** Provera pre i posle hvata samo ono što je na spisku. Posao koji se pokreće noću, ili obnova tuđeg sertifikata za nedelju dana, ne vidi se u roku od 12 sati. Ne može da se izračuna; smanjuje se time što se tuđe podešavanje ne menja, nego se samo dodaje naš fajl.
4. **Proces se diže za manje od 5 s, mereno kroz HTTPS.** Budžet: čekanje nadzora pre ponovnog pokretanja (kod systemd-a podrazumevano 0,1 s) + hladan start runtime-a + prvi zahtev kroz ulaz. Mali Node proces se diže za delove sekunde; JVM na slabom serveru može da uzme 1 do 3 s (po sećanju, nivo 5). Rezerva je velika za Node, a tanka za JVM. Meri se u fazi 1 na probnoj aplikaciji i ponovo u fazi 2 na pravom stack-u.
5. **Kašnjenje je prihvatljivo, bez praga.** Nijedan pass nema broj. Prag zavisi od arhitekture: ako se runda šalje serveru tek na kraju, kašnjenje ne ulazi u igru. To zna task 01, pa prag tražim od njega, a ovde se samo meri.
6. **Kopije „u pravilnim razmacima".** Najveći gubitak pri kvaru diska jednak je razmaku. Razmak nije zadat; predlog za plan je 5 minuta, a konačan broj se dogovara sa taskom 06.
7. **Wi-Fi sale pušta HTTPS ka našoj adresi.** Ne znamo ni da li je tim sada u sali. Rešava ga jedan zahtev sa telefona čim adresa odgovori.
8. **Faza 1 može da se uradi onim što je već na serveru.** Ne znamo sistem ni šta je instalirano; prvo čitanje servera to rešava i ujedno odgovara na pitanje 3 sa kartice taska 01.

Efektivna oznaka: **Deep.** Okidači: tajne i bezbednost (oba) · veliki domet greške (oba) · kasni signal iz sale (GPT; kod mene kao drugi način pucanja) · jaka zavisnost od korisnika (Claude). `decisions.md` nema odbijanje za ovaj task.

Odluke koje se lako vraćaju, donete u ovoj kapiji (pravilo 6): `gpt-pass.md` sam commit-ovao ja, jer GPT iz svog sandboxa ne može da piše u `.git`; sadržaj nisam menjao.

## Odgovor na challenge i falsifier — 03

*Lead, Claude (Fable), 2026-12-06 00:59. Do roka ostaje 11 h. Verzija zahteva `22f961e`. Nalazi su u `gpt-pass.md`. Svi blokirajući su rešeni u planu, revizija 2, pre početka izrade.*

Challenge:

1. **High, kapija nema proveru podešavanja origin-a — primenjeno.** Novi checkpoint K0b stoji između čitanja servera i prve izmene Caddy-ja: lead iz K0 ispiše tačnu izmenu i njeno vraćanje, kaludev je potvrdi; veza od Caddy-ja do probnog procesa se proverava iznutra pre DNS-a; način izdavanja sertifikata se čita sa postojećeg sajta, i od njega zavisi redosled DNS-a i Caddy-ja. Pravilo u Cloudflare-u, ako zatreba, važi samo za novo ime.
2. **High, provera postojećih servisa prolazi i kad je aplikacija pokvarena — primenjeno.** Nalaz je tačan i za ovaj sajt: početna strana nosi `s-maxage=60, stale-while-revalidate`, pa je Next može poslužiti iz keša. `existing.txt` sada za svaku adresu nosi očekivani status i reč iz sadržaja, i bar jedan zahtev koji ide do aplikacije i baze; bira ih kaludev. Vremena pokretanja i broj restarta ostaju.
3. **High, nema pouzdanog zapisa o poslednjoj ispravnoj verziji — primenjeno.** Jedna objava u datom trenutku (zaključavanje na serveru). `current` se upisuje tek kad prođu sve tri provere: SHA, spremnost i postojeći servisi. Svaki neuspeh posle izmene vraća `current` i proverava tačan SHA i postojeće servise; ako ni to ne prođe, skripta staje i ispisuje viđeno i očekivano. K2 dobija probu u kojoj `/health` vrati dobar SHA, a druga provera padne.
4. **High, probni upis je javan, i merenje nema nultu tačku — primenjeno.** Upis traži žeton koji nastaje na serveru i ne ulazi u sesiju. Odgovori sa vrednošću nose `no-store`. Probne rute nestaju sa probnim image-om. Kill test meri jednim satom, na laptopu: od trenutka pre slanja signala do prvog HTTPS odgovora novog procesa (druga oznaka instance) sa istom vrednošću, koja je upisana sa telefona. Mera uključuje i ssh, pa je stroža od stvarne.
5. **Medium, arhiva na stdin ne bira `deploy/Dockerfile` — primenjeno.** U planu sada stoji `-f deploy/Dockerfile`, i proba gradnje iz iste arhive lokalno pre prve objave. Uslovi za GHCR su upisani.
6. **Medium, K3 ne određuje konzistentnost kopije — primenjeno.** SQLite se kopira podržanim snimkom aktivne baze, nikad kopiranjem fajla; fajl se piše atomskom zamenom. K3 traži dva uzastopna razmaka, vraćanje kopije nastale dok aplikacija piše, i čitljivost kopije na laptopu. `deploy.sh` povlači kopiju pre svake objave. Vraćanje verzije nikad ne briše bazu ni ulogu.
7. **Medium, nema odluke za task 04 ako se granica probije — primenjeno, uz jednu razliku.** U 02:00 Luka dobija ishod K0 i K1, šta ostaje i novu procenu; preporuka je da 04 krene na K1. SSE sonda se odlaže dok je ugovor taska 01 ne zatraži, kako nalaz predlaže. Proba sa 200 zahteva ostaje, ali posle jezgra K1: pitanje da li Cloudflare zaustavlja mnogo telefona iza jedne adrese važi za svaki transport.

Falsifier:

1. **Tajna u zapisu sesije — primenjeno.** K0 više ne traži podešavanje Caddy-ja: kaludev ga čita sam i odgovara na pet činjenica. Pretraga tajni prelazi u fazu 1, i pre upotrebe se proverava na izmišljenim vrednostima, u repou, istoriji i zapisu sesije. Šta nije dostupno za pretragu piše se kao neprovereno. Nađena prava tajna zaustavlja objavu dok je kaludev ne zameni.
2. **Izolacija nije proverena — primenjeno.** Kontejner ne ulazi na Caddy-jevu postojeću mrežu, nego na novu, `hakaton-edge`, na kojoj su samo Caddy i igra. Cena: Caddy se priključuje komandom `docker network connect`, bez restarta, i to se gubi ako kaludev ponovo napravi Caddy kontejner; piše u README-u. Provere: članovi mreže, mount-ovi, imena promenljivih, i neuspeo pokušaj veze sa bazom i kešom iznutra.
3. **Resursi kroz vreme — primenjeno.** K0 čita i gde je Docker skladište i koliko je zauzeto. Kaludev zadaje rezervu. `deploy.sh` pre gradnje proverava disk i memoriju i odbija ispod praga. Kopija se piše u privremeni fajl pa preimenuje, tako da prethodna ostaje čitljiva; zastarela kopija se vidi u `deploy/status.sh` i kao `unhealthy` u `docker ps`.
4. **Stari image, nečitljivi podaci — primenjeno.** K2 dobija probu na kopiji podataka: stara verzija upiše, nova upiše, stari image se vrati i čita. Ako format nije kompatibilan unazad, to ide u primopredaju tasku 06 kao zaseban korak. Kopija pre svake objave (nalaz 6) daje tačku povratka.
5. **Servis ostaje posle hakatona — primenjeno, osim probe gašenja pre puštanja.** Plan ima odeljak „Gašenje" sa vlasnikom, rokom i odlukom o podacima; pitanje je na kartici. Proba celog gašenja pre puštanja se ne radi: tražila bi još dva učitavanja zajedničkog Caddy-ja, a baš to je korak sa najvećim dometom greške. Svaki korak gašenja je korak iz tabele vraćanja; gašenje probnog kontejnera se izvodi pri prelasku na pravi stack. Ako GPT smatra da to nije dovoljno, neka to kaže u `review 03`.

## Apply — 03, krug 1

*Lead, Claude (Fable), 2026-12-06 03:35. Do roka ostaje 8 h 25 min. Nalazi su u `gpt-pass.md`, „Review 03 — krug 1", pozivi A i B. Pregledan je commit koda `4dfbf65`; prepravka je u `1157aae` (19 fajlova, 730 redova dodato, 326 uklonjeno). Prepravka je materijalna, pa sledi `confirm 03`.*

Poziv A, bezbednost i tajne:

1. **High, kriterijum 5 za zapis sesije nije ispunjen — prihvatam nalaz; ne zatvara se kodom.** Tačno je da zamena uklanja pristup, a ne pojavu, i da `revoked.sha256` nije dokaz da vrednost nije zabeležena. Incident i dokaz opoziva su u dnevniku izrade (02:30, 02:40). Vrednost iz zapisa ne brišem sam: to je živi zapis sesije koja još traje, i nije moj da ga menjam. Odluka je vlasnikova i na kartici je kao pitanje: prihvata odstupanje, ili se vrednost briše iz fajla posle zatvaranja sesije. **Otvoreno, čeka kaludev-a.**
2. **High, pretraga vraća 0 uz drugi žeton ili nepregledan izvor — primenjeno.** Svi pogoci u redu, ne samo prvi; nalazi se razlikuju po mestu, obrascu i hešu; izlazni kod 5 kad neki izvor nije pročitan (`--allow-unchecked` za svesno uži prolaz). Samoprovera je dobila tri nova slučaja: dva žetona u jednom redu od kojih je prvi opozvan, poziv bez foldera sesije, poziv sa nepostojećim folderom. `OPERATOR_KEY` i `EVENT_SECRET` su u `.env.example`, pa ih pretraga traži. Ponovljen stvarni prolaz sa svim pogocima: bez živih nalaza; opozvana vrednost i dalje na četiri mesta, ne na više. U zaglavlju skripte sada piše šta pretraga ne može da pokaže.
3. **Medium, HTTPS sa telefona nije dokaz o sertifikatu Caddy-ja — primenjeno delom, ostatak u Deferred.** Zaključak iz dnevnika povlačim u tom obliku: u režimu Full Cloudflare ne proverava sertifikat servera. Komanda koja pokazuje izdavaoca, ime i rok je na kartici; izlaz čeka kaludev-a. Pravilo Full strict samo za ime igre je upisano u README kao korak pre nego što pravi ključ operatera uđe u `.env`; do tada je u `.env` samo žeton probe. Ne dira acceptance kriterijum, pa ne traži krug.
4. **Medium, pomoćni kontejner može da menja žive podatke; prava foldera kopija — primenjeno delom, ostatak u Deferred.** Folder kopija na serveru je 700 i pripada uid 1000; folder povučenih kopija na laptopu je 700. Poruke alata više ne ispisuju ssh adresu. `/data:ro` za pomoćni kontejner nisam uveo: traži probu sa režimom baze koji bira task 06 i Docker-om, a ovde nema ni jednog ni drugog. U README je i brisanje `PROBE_TOKEN` pri prelasku na igru.

Poziv B, ugovori, postojeći servisi, provere otkaza, uputstvo:

1. **High, objava prijavi uspeh a `current` je netačan — primenjeno.** Prihvaćene verzije su u jednom fajlu koji se zamenjuje celim preimenovanjem. Alat proverava ishod upisa; verzija koju server nije zapisao nije „DEPLOYED", nego se vraća prethodna. Fajl stanja koji postoji a ne čita se je greška, ne „prvo pokretanje". Proba na suvo: upis namerno pada → nema `DEPLOYED`, vraćena prethodna, `current` nepromenjen.
2. **High, zaključavanje ne pokriva slanje fajlova — primenjeno.** Brava se uzima običnom komandom, pre ijednog upisa; fajlovi se šalju samo ispod nje, i samo u objavi. `status`, kopije i proba vraćanja više ništa ne pišu. Mrtvu bravu skida `unlock.mjs`: mlađu od 15 minuta samo uz `--i-checked`, i bez izmene verzije. Proba: odbijena objava i `status` ne menjaju ni bajt u fajlu na serveru.
3. **High, prelaz sa probe na igru nema proverljiv povratak — primenjeno za mehanizam; prelaz sa pravom igrom ostaje tasku 04.** Uz svaku prihvaćenu verziju server pamti putanju i polje kojima je proverena; vraćanje proverava staru verziju po njenom zapisu. Vežba `--drill-health-path` to pokazuje u pogrešnom smeru: nova verzija se proverava na putanji koju nema, odbija se, a stara se vraća po svojoj. Ograničenje bez polja sa verzijom je u README-u, a predlog polja kod Luke. Objavu i povratak preko prave granice može da pokaže tek task 04, kad igra postoji.
4. **High, `restore-test` prijavi uspeh kad provera padne — primenjeno.** Izlazni kod provere se čuva pre filtera. Proba: oštećena kopija daje neuspeh, ispravna uspeh. Dve uzastopne kopije: četiri viđene u 03:12.
5. **Medium, oznaka image-a se razilazi sa arhivom — primenjeno.** Jedan commit se utvrđuje na početku; iz njega idu arhiva, compose fajl, serverska skripta, podešavanja i spisak postojećih servisa. Provera postojećih servisa više nije poseban proces koji čita fajl iz foldera.
6. **Medium, zaštita zavisi od trenutne liste; gašenje vraća ceo Caddyfile — primenjeno.** Polazno stanje sada jeste lista: kasniji prolazi proveravaju ono što je u njemu snimljeno, a razlika u `existing.txt` obara prolaz. Proba: očekivani status promenjen na 500 → pad. Gašenje briše samo naš blok, na mestu, uz `caddy validate` pre učitavanja.
7. **Medium, README staje na prvom ručnom unosu; vraćanje podataka nije bezbedno — primenjeno.** README objašnjava `SERVER` i `HAKATON_SSH` istim oblikom, sa izmišljenom adresom, i navodi verziju Node-a. Isti nalaz je doneo i kaludev u 03:10. Vraćanje podataka je alat `restore-data.mjs`: prvo proba kopije, pa gašenje, pa čuvanje živih podataka, pa zamena, pa paljenje; svaki korak samo ako je prethodni uspeo. Šta task 06 mora da zna je u README-u.

Uz poziv B, van numerisanih nalaza: **`HAKATON_DIR` iz okruženja se zanemarivao — primenjeno.** Promenljive `HAKATON_*` iz okruženja sada uvek imaju prednost; proba na suvo proverava da je pisala samo u svoj privremeni folder.

Provere otkaza koje je GPT tražio:

- **Pun disk tokom kopiranja — urađeno,** `deploy/test/backup-full-disk.sh`, 7 od 7, na disku od 12 MB: odbijanje pre početka; `ENOSPC` usred kopiranja; nema poluzapisane kopije; `LAST_OK` ostaje na ranijoj; ranija se čita. Radi samo na macOS-u.
- **Prekinuta veza usred objave — urađeno u probi na suvo:** alat ubijen posle zamene kontejnera → brava ostaje, `current` nepromenjen, `status` kaže `MISMATCH`, ponovna objava dovodi server na proverenu verziju. Prekid tokom slanja fajlova nije simuliran; tada verzija nije menjana, a brava ostaje.
- **Dve objave istovremeno — urađeno:** u probi (druga odbijena pre prvog bajta; `status` samo čita) i na serveru u 03:11, starom verzijom alata.
- **Prekid tokom upisa — nije urađeno, osporavam potrebu.** Probni upis u fajl nestaje sa probnom aplikacijom; upis prave igre je SQLite, i task 01 ga je probao ubijanjem pre i posle `COMMIT` (`docs/arhitektura.md`, odeljak o čuvanju stanja, dokaz 1). Kill test na serveru je pet puta ubio proces sa upisanim brojem. Ako GPT smatra da proba treba i ovde, neka to kaže u `confirm 03`.

Proba na suvo posle prepravke: 34 od 34. Na serveru prepravka još nije pokrenuta; koraci su na kartici.

## Apply — 03, krug 2

*Lead, Claude (Opus 5.5, po izboru člana; ranije kapije Fable), 2026-12-06 04:05. Do roka ostaje 7 h 55 min. Nalazi su u `gpt-pass.md`, „Confirm 03 — krug 2". Potvrđivan je kod `1157aae`; prepravka je u `92b6cfd` (10 fajlova, 313 redova dodato, 93 uklonjeno). Prepravka je materijalna i krug 2 je imao dva high nalaza, pa sledi `confirm 03`, krug 3.*

Princip koji drže C1 i C2: kad alat završi, ili je brava slobodna i server radi tačno zapisanu verziju, koja prolazi provere; ili je brava zauzeta i alat je rekao zašto. Proba na suvo to proverava posle svakog slučaja (pomoćna funkcija `is` u `deploy/test/dry-run.sh` gleda i zapis, i verziju koja odgovara spolja, i bravu).

1. **C1, high, posle upisa greška ostavlja pogrešan `current` — primenjeno.** Preimenovanje je trenutak prihvatanja; posle njega u `remote.sh accept` ništa više ne može da obori komandu (čišćenje starih fajlova ne prijavljuje grešku). Kad potvrda ne stigne, alat ponovo čita zapis: ako piše nova verzija, objava je prihvaćena (ona radi i prošla je provere); ako piše stara, vraća se stara; ako se ne može pročitati, brava ostaje i alat kaže šta dalje. Isto važi za `rollback`. Proba: potvrda izgubljena posle upisa → „it did record", `DEPLOYED`, zapis i verzija se slažu; isto za vraćanje; zapis nepoznat i nečitljiv → brava ostaje, izlaz 2; ista objava ponovo → „already the current version and passes its checks".
2. **C2, high, izuzetak posle zamene; isti tag kao `current` — primenjeno.** Od prve zamene kontejnera svaki izuzetak vodi u povratak na prihvaćenu verziju; ako ni to ne uspe, brava ostaje. Kad se traži verzija koja je već `current`, alat više ne veruje zapisu: proveri stvarni image i adresu, i ako ne odgovaraju, vrati prihvaćenu verziju („RECONCILED"). Proba: izuzetak posle zamene → vraćena prethodna, brava slobodna; prekinuta objava → `MISMATCH`, pa objava prihvaćene verzije → „RECONCILED", pa prekinuta verzija normalno objavljena.
3. **C3, medium, prekid tokom slanja ostavlja oštećene alate; `unlock` po starosti — primenjeno.** Fajlovi idu kao `<ime>.new`, provere se SHA-256 zbirom, i tek kad su svi celi stavljaju se na mesto u jednoj komandi; `backup.js`, montiran u kontejner kao pojedinačan fajl, kopira se na mesto, ostali se preimenuju. `unlock.mjs` sada uvek traži `--i-checked`; starost samo ispisuje. Proba: jedan fajl stigne do pola → objava staje pre ikakve izmene, fajlovi u upotrebi nedirnuti (zbir isti), nema ostatka `.new`, `status` radi. Ostaje: pad veze u milisekundama dok se četiri lokalna preimenovanja izvršavaju može ostaviti mešavinu celih starih i celih novih fajlova; sledeća objava ih šalje ponovo.
4. **C4, medium, prazan folder zapisa daje uspeh — primenjeno.** Folder iz kog nije pročitan nijedan tekstualni fajl je „NOT CHECKED" i izlaz 5. U samoproveri. Ispis obuhvata sada broji pročitane fajlove.
5. **C5, medium, gašenje proverava tek posle zamene — primenjeno.** Gašenje je izdvojeno u `deploy/teardown.md` (README ostaje 70 redova): kopija onoga što radi, kandidat, `diff`, `caddy validate` nad kandidatom, tek onda zamena na mestu, isti zbir u kontejneru, `reload`, provera; pri padu vraćanje tačno onoga što je radilo. Nije provereno: da `caddy validate --config /dev/stdin` radi u tom kontejneru; na kartici je bezopasna komanda kojom kaludev to proverava.

Usputne napomene iz potvrde, primenjene:

- **B3:** `status` sada za `current` i `previous` ispisuje kako se proveravaju, ili `NO RECORD`. Na serveru obe trenutne verzije imaju zapis (`1157aae` od objave, `4dfbf65` upisan pri objavi `1157aae`).
- **B7:** vraćanje podataka ispisuje svaki od tri koraka („živi podaci sačuvani, još nepromenjeni" · „obrisani" · „kopija na mestu"), pa se po izlazu vidi dokle je stiglo. Unutrašnja skripta proverena lokalno nad folderima.

Usput nađeno i ispravljeno pre servera:

- **Moja greška u prepravci:** omotač komandi stavljao je `HAKATON_DIR=…` ispred komande, a shell to ne prihvata ispred zagrade. Nova provera zbira počinje zagradom, pa bi na serveru svaka objava pala sa „did not arrive intact". Proba na suvo je to pokazala odmah (3 od 50); ispravljeno, 50 od 50.
- **Lažni nalaz pretrage:** red iz moje komande, `token: projects/hakaton/tasks/03-server/…`, bio je nalaz `token-field`. Vrednost sa `/` više se ne računa; red je dodat u samoproveru kao čist primer.
- **Zamenjeni žeton je u zapisu na pet mesta, ne četiri.** Peto je kopija starog konteksta koju alat za sesije sam čuva (zapis tipa `api-request-blob`), bez nove upotrebe. Broj može da raste dok sesija traje. Kaludev-ovo prihvatanje (03:38) važi za tu vrednost, ne za broj mesta.

## Apply — 03, krug 3

*Lead, Claude (Opus 5.5), 2026-12-06 04:15. Do roka ostaje 7 h 45 min. Nalazi su u `gpt-pass.md`, „Confirm 03 — krug 3". Potvrđivan je kod `92b6cfd`; prepravka je u `05e7309` (6 fajlova, 68 redova dodato, 26 uklonjeno). Krug 3 traži novi krug, pa po `apply.md` lead piše izveštaj o konvergenciji i staje za odluku člana koji vodi task.*

1. **D1, high, nastalo prepravkom — primenjeno.** Nalaz je tačan: u grani „tražena je već zapisana verzija" provera je pozvana pre nego što je stanje vođeno kao zamena, pa je greška iz provere puštala bravu. Dve izmene: (a) `verify` više ne baca grešku; provera postojećih servisa koja stane sa greškom je pala provera; (b) ta grana se od početka vodi kao zamena, pa svaka druga greška vodi u povratak ili zadržanu bravu. Proba: server radi drugi image, prva provera stane sa greškom → greška prijavljena kao pala provera, prihvaćena verzija vraćena, „RECONCILED".
2. **D2, medium — primenjeno.** Nijedan fajl više nije montiran u kontejner sam: skripte su u folderu `tools/`, montiranom u celini, i svaki fajl se stavlja na mesto jednim preimenovanjem. Prekid u bilo kom trenutku ostavlja svaki fajl ceo, stari ili novi. Proba: prekid posle prvog preimenovanja → svi fajlovi u upotrebi prolaze proveru sintakse, nema ostataka, `status` radi, verzije iste. Posledica na serveru: pri sledećoj objavi kontejner za kopije se pravi ponovo, jer se menja montaža; stari `/srv/hakaton/backup.js` i `inspect.js` ostaju neiskorišćeni.
3. **D3, medium, nastalo prepravkom — primenjeno.** Nalaz je tačan: suženje iz kruga 2 je izbacilo `/` iz celog obrasca. Opšti obrazac ostaje bez `/` (putanja posle reči „token" nije tajna), a dodat je obrazac za poznata zaglavlja sa celim Base64 alfabetom. Samoproveru čine 12 podmetnutih obrazaca, među njima zaglavlje sa `/` i `=`, i red sa putanjom kao čist primer. Stvarna pretraga: bez živih nalaza; zamenjeni žeton na istih pet mesta, sada prijavljen pod dva obrasca.

Proba na suvo 56 od 56. Na serveru još nije objavljen `05e7309`.
