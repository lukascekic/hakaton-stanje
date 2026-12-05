## Za Luku — 2026-12-06 00:20 (task vodi kaludev)

**Do roka: 11 h 40 min.** Granica ovog taska je 02:00. Po računu se probija za oko sat (odluka B); javna adresa za task 04 ipak stiže oko 01:50.

Stanje: `revealed` — oba sealed pass-a su gotova i slažu se. Oznaka je Deep. Čekam tvoje odobrenje okvira i odgovore.
Od poslednjeg puta: Napisan je framing diff (`claude-pass.md`). · Upisani su okidači i aktivirani elementi. · Sealed pass i `reveal` radio je Claude (Fable), po tvom izboru; u grafu je bio Opus.

Pitanja (doslovno):

1. [Claude] Imaš li domen čiji DNS možeš odmah da promeniš, i koji poddomen da uzmemo? Preporuka: novi poddomen na postojećem domenu, samo za ovaj vikend.
2. [Claude] Šta na serveru sada prima saobraćaj na portovima 80 i 443 (nginx, Caddy, Traefik, Docker, nešto drugo), i kako se tamo izdaju sertifikati? Preporuka: dodajemo jedan blok u postojeći ulaz i ne instaliramo drugi.
3. [Claude] Smemo li da napravimo posebnog korisnika bez sudo prava i da sve naše držimo kod njega; i šta na serveru ne sme da se dira ni restartuje? Preporuka: da, poseban korisnik; ti nabroj šta je nedodirljivo.
4. [Claude] Ko kuca komande koje traže sudo: agent preko tvoje ssh veze, ili ti ručno po spisku koji agent pripremi? Preporuka: agent radi sve kao naš novi korisnik, a komande sa sudo pravima kucaš ti, da lozinka i tuđa podešavanja ne uđu u zapis sesije.
5. [GPT] Koju javnu adresu možemo da koristimo i koje zajedničke postavke kaludev sme da menja? Predlažem adresu pod njegovom kontrolom i proveru postojećih servisa pre prve izmene.
6. [GPT] Ko može da proveri obe mreže iz sale i kada najranije? Ako sala još nije dostupna do prelaska na 04, predlažem da se rana proba evidentira odmah, a da Luka odluči da li 04 kreće dok je kriterijum za salu još otvoren.

Pitanje 5 pokrivaju tvoji odgovori na 1 i 3. Ako odgovor na 2 ne znaš napamet, dovoljno je da dozvoliš da agent pročita server, bez ijedne izmene. Na 3 i 4 možeš reći „po preporuci".

Odluke:

- **A. Okvir.** Naš proces staje iza ulaza za HTTPS koji na serveru već postoji, pod posebnim korisnikom. Tuđe podešavanje se ne menja; dodaje se samo naš fajl. Postojeći servisi se proveravaju spolja i iznutra, pre i posle svake izmene. Kriterijum 2 se meri kroz HTTPS. Adresa provere zdravlja vraća oznaku verzije (za task 04). Tasku 06 se predaju lokacija podataka, razmak kopija i proba vraćanja kopije. Preporuka: odobri.
- **B. Elementi i vreme** (procena, nije mereno). Opcije: (1) svi elementi, a pozivi GPT-u teku u isto vreme gde su zasebni: kraj oko 02:55 · (2) svi, jedan za drugim: kraj oko 03:15 · (3) odbijaš neki element; to se upisuje u `decisions.md`. Preporuka: 1. Elementi čuvaju baš ono što je ovde rizik: tuđe servise i tajne. U 02:00 (C0) task je na kraju faze 1, a ne u završnom review-u.
- **C. Kapija pre puštanja.** Nijedna komanda koja menja server ne ide dok (1) polazno stanje nije upisano, (2) ti nisi potvrdio spisak onoga što se ne dira, i (3) ne postoji kopija svakog fajla podešavanja koji se menja. Preporuka: prihvati.
- **D. Početak taska 04** (odlučuje Luka; prenesi mu, uz pitanje 6). Preporuka: 04 kreće kad je faza 1 prihvaćena i adresa odgovara sa mobilnih podataka; provera sa Wi-Fi mreže sale ostaje otvorena na ovoj kartici dok je neko ne uradi.

Prvo čitanje servera odgovara i na pitanje 3 sa kartice taska 01 (koji sistem, šta sme da se instalira).

Posle tvog odgovora: upisujem odgovore, čitam server bez izmena (polazno stanje), pišem plan sa fazama, kapijom i checkpoint-ima, i stajem za `challenge 03` i `falsify 03` → GPT (Sol).
Sledeća kapija: `continue 03` → Claude (Fable, ova sesija), sa odgovorima u istoj poruci ili u `luka.md`.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 03-server

**Tip:** software
**Status:** revealed
**Oznaka:** Deep — okidači: tajne i bezbednost: ssh pristup serveru, ključ operatera, kriterijum 5 (oba pass-a) · veliki domet greške: na istom serveru rade tuđi servisi (oba) · kasni signal: Wi-Fi sale može da proveri samo neko u sali (GPT; kod Claude-a kao drugi način pucanja) · jaka zavisnost od korisnika: šta je na serveru zna samo kaludev (Claude). `decisions.md` nema odbijanje; Luka je 2026-12-05 rekao da može i Deep.
**Lead:** Claude (Fable) · **Reviewer:** GPT (Sol)
**Autor okvira:** Claude (Fable) — u grafu je lead bio Claude (Opus); član je 2026-12-06 za `sealed 03` i `reveal 03` izabrao Fable. Autor plana i autor isporuke upisuju se kad nastanu.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** kaludev
**Otvoren:** 2026-12-05 23:38
**Dira:** `deploy/` u repou `hakaton`; sam server (van repoa)
**Zavisi od:** odobrenog grafa; izvršno okruženje se postavlja kad task 01 izabere stack · **Blokira:** 04
**Sesija za slanje:** ne — sesija radi sa pristupom serveru
**Next step:** kaludev odobrava okvir i odgovara na pitanja sa kartice; zatim `continue 03` → Claude (Fable): upis odgovora, čitanje servera bez izmena, plan; pa `challenge 03` i `falsify 03` → GPT (Sol).

### Aktivirani elementi

*Upisao `reveal 03`, 2026-12-06 00:20, iz okidača koje imenuju sealed pass-ovi. Element koji nije ovde nije aktiviran.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass bez razrađenog rešenja | Deep, uvek | da — 2026-12-06, oba pass-a |
| kaludev odobrava okvir | Deep, uvek | |
| Plan sa fazama, pa `challenge 03` → GPT | događaj: deliverable je softver i ima faze | |
| Falsifier u zasebnom pozivu: `falsify 03` → GPT | okidač: tajne i bezbednost (oba) | |
| Review, fokus bezbednost i tajne, u zasebnom pozivu | okidač: tajne i bezbednost (oba) | |
| Review, fokus ugovori (sa 04 i 06) i invarijanta „ništa postojeće nije promenjeno" | okidač: veliki domet greške (oba) | |
| Kapija pre puštanja (odluka C na kartici) | okidači: tajne i bezbednost; veliki domet greške | |
| Checkpoint-i u pet polja, na granicama rizika iz plana | okidači: kasni signal (GPT); zavisnost od korisnika (Claude) | |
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

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

*Faze: posle svake faze checkpoint. Ako reviewer ne može da pregleda celinu u jednom pozivu, review ide po fazi (`Opseg: faza N`) — ta faza i njeni ugovori sa već prihvaćenim fazama. Završni review (`Opseg: završni`) pokriva ugovore između svih faza i završni acceptance, i samo on zatvara task.*

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

```
Granica rizika:
Šta mora da važi:
Oracle / provera:
Uslov za stop ili rollback:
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
