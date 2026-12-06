## Za Luku — 2026-12-06 05:05 (task vodi Jana; Claude sesiju drži Luka)

**Do roka: 6 h 55 min.** Za izradu obe faze ostaje oko 2 h 55 min, od 06:05 (procena sa kartice taska 04) do 09:00. Posle 09:00 nova izrada traži tvoju reč.

**Odlučio lead (lako se vraća; razlozi u „Odluke lead-a"):**
- tekst na ekranu je na engleskom;
- QR se pravi lokalno, bez mreže i bez izmene `package-lock.json`;
- slike se uvoze iz `design/`;
- uz pravilo „samo `textContent`" ide CSP u oba `index.html`;
- redosled seče je po pravilu 8.

Stanje: `reveal` je gotov. Oznaka je **Deep**. Oba pass-a predlažu Deep, iz istih glavnih okidača.
Od poslednjeg puta: oba sealed pass-a su gotova (Claude i Gemini). Gemini zamenjuje GPT. Računom, u `claude-pass.md`, „Framing diff":
- po skici se sa 3 m čita visina rekorda (61 px), ali ne i ime (23 px);
- uz strogu smenu na 5 s oko 26% upisa kasni preko 3 s;
- QR na skici je 4 do 5 cm, pa se skenira sa oko pola metra, a ne sa 1 m.

Pitanja (doslovno):
  1. [Claude] A — Odobravaš okvir (Deep, aktivirani elementi niže) i usklađene kriterijume iz odeljka „Predlog usklađenih kriterijuma"? Glavne razlike: kod su cifre · sa 3 m se čitaju ime i visina rekorda, a ime zato raste · QR sa 0,5 m · reset je START NEW EVENT. Preporuka: da.
  2. [Claude] B — Nov red odmah prebaci ekran na tabelu i zasvetli 3 s, ali kula ostaje na ekranu bar 5 s između dva takva prebacivanja. U gužvi upis zato čeka najviše 6 s. Može? Preporuka: da.
  3. [Claude] C — Na kom browseru će MacBook prikazivati ekran štanda u demou, Safari ili Chrome? Preporuka: Safari, jer se tako WebKit i Wake Lock proveravaju na pravom uređaju.
  4. [Claude] D — Štopericu za kriterijum 6 meri član koji panel nije video, sa praznog browsera. Preporuka: kaludev ili Luka, oko 09:00, jer si ti crtala panel u tasku 02. Ko?
  5. [Gemini] E — Okidač „tajne i bezbednost" sužavamo kao u tasku 06: falsifier ide u istom pozivu sa `challenge 07`, a bezbednosne provere su odeljak u `review 07`, a ne poseban poziv. Rollout gate ostaje, kao spisak pre spajanja u `main`. Preporuka: da, jer je prozor za izradu oko 2 h 55 min.
  *(Pitanja iz sealed pass-ova stoje doslovno, sa ishodom, u odeljku „Pitanja iz sealed pass-ova".)*
Odluke: A–E, iznad.
Posle tvog odgovora: Claude (Opus) upisuje odluke u `decisions.md` i piše plan, faza 1 i faza 2, sa checkpoint-ima. Pre izrade ide rani checkpoint: član sa 3 m čita skicu na MacBook-u iz demoa. Plan zatim proverava Gemini.
Sledeća kapija: tvoji odgovori na A–E, u `luka.md` ili preko Luke u chatu. Zatim `continue 07` → Claude (Opus). Posle toga `challenge 07` → Gemini (Neon), kapiju šalješ ti.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 07-ipad-i-operater

**Tip:** software
**Status:** reveal
**Oznaka:** Deep. Okidači:
1. slab oracle i jaka zavisnost od korisnika: kriterijume 2 i 6 meri čovek koji ekran nije pravio (oba pass-a);
2. tajne i bezbednost: panel drži `OPERATOR_KEY` u browseru i prikazuje nadimke koje piše bilo ko (oba);
3. sveže spoljno znanje: da li Safari i Chrome traže dodir za Wake Lock i fullscreen (Claude; Gemini misli da je pokriveno u `docs/arhitektura.md`, ali tamo nije).

`decisions.md` nema Janino odbijanje. Za okidač 2 čeka se odluka E.
**Lead:** Claude (Opus) · **Reviewer:** Gemini (Neon)
**Zamena:** Gemini za GPT — sealed i sve dalje kapije drugog modela. Razlog: limit kod GPT-a. Rekao Luka, 2026-12-06 oko 05:00 (doslovno u `Relayed human input`).
**Autor plana:** Claude (Opus) · **Autor isporuke:** Claude (Opus) · **Challenge i review:** Gemini (Neon)
**Sesije:** Claude sesiju drži Luka i šalje kapije lead-u. Jana šalje kapije Gemini-ju sa svog računara.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** Jana
**Otvoren:** 2026-12-05 23:38
**Dira:** `tablet/`, `operator/`
**Zavisi od:** 01 (ugovor) i 02 (dizajn) za sealed pass; 04 (najtanji put) za izradu · podatke daje server iz 06; do tada primeri iz `docs/ugovor.md`
**Sesija za slanje:** kandidat — operater koji igru nije pravio izvodi start, promenu paketa i reset
**Next step:** čekaju se Janini odgovori na A–E sa kartice. Zatim `continue 07` → Claude (Opus): zapisi odluka, rani checkpoint sa 3 m, ciljana provera dokumentacije, plan. Posle toga `challenge 07` → Gemini (Neon). Izrada kreće kad se zatvori task 04.

### Aktivirani elementi

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass, bez detaljnog rešenja | Deep | da, oba |
| Jana odobrava okvir | Deep | ne — pitanje A |
| Rani checkpoint sa članom: na MacBook-u iz demoa otvori se `design/ekrani-stand.html`, pogled Tower, i član koji ekran nije pravio sa 3 m čita ime i visinu rekorda. Ide pre izrade kule | slab oracle i zavisnost od korisnika (oba) | ne |
| Checkpoint-i sa pet polja: kraj faze 1 nad primerima iz ugovora · prvi rad nad pravim serverom · kraj faze 2 | isto | ne |
| Checkpoint „prvo pravo korišćenje": štoperica, član koji panel nije video, prazan browser (kriterijum 6) | isto | ne |
| Provera izvršivosti: član doslovno izvodi spisak za operatera i uputstvo na panelu za ekran koji se ne gasi | događaj: uputstvo za čoveka (Gemini) | ne |
| Ciljana provera zvanične dokumentacije: da li `navigator.wakeLock.request` i fullscreen traže dodir u Safari-ju (iPadOS i macOS) i u Chrome-u; uslovi za `navigator.clipboard` | sveže spoljno znanje (Claude) | ne |
| Falsifier | tajne i bezbednost (oba). Po mapi ide u zasebnom pozivu; predlog E je da ide u istom pozivu sa `challenge 07` | ne — odluka E |
| Fokus pregleda na bezbednost | isto. Po mapi ide u svom pozivu; predlog E je da bude odeljak u `review 07` | ne — odluka E |
| Rollout gate: spisak pre spajanja u `main` — 401 bez ključa, ključ nije u adresi, `#k=` se briše, nema `innerHTML`, CSP | isto | ne |
| Plan, pa `challenge 07` → Gemini | događaj: softver u dve faze | ne |
| Adversarial testovi drugog modela: oporavak posle pada servera, I8, kriterijum 3 | događaj: jaka automatska provera za kriterijume 3, 4 i 8 | ne |
| Zapisi u `decisions.md`: usklađeni kriterijumi (A) · sužen okidač (E) | odluke A i E | ne |
| `recommend` | n/a — uslov nije aktiviran. Nijedan pass ne imenuje više razumnih alternativa; izbor u B je Janin vrednosni sud | — |
| Unakrsno ispitivanje | n/a — uslov nije aktiviran. Nema materijalnog neslaganja; jedino neslaganje, okidač 3, rešava jeftina provera | — |

*Falsifier: `zaseban poziv` po mapi okidača; `isti poziv` ako Jana odobri E.*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Ekran za iPad koji se čita sa tri metra i pokazuje da sala igra, i panel kojim čovek sa štanda, koji nije programer, pokreće i vodi igru. Oba se grade po skicama iz taska 02. iPad posle starta niko ne dira.

### Acceptance kriterijumi

1. Ekran za iPad, ležeći, od 1024×768 naviše, po skici iz dizajna: kula sa malim Kodee-jem za svakog ko trenutno igra, na njegovoj visini; linija rekorda sata; tabela sata (samo upisani); tabela regruta; kod od tri sličice sa odbrojavanjem; QR za ulaz.
2. Čita se sa 3 m: član koji ekran nije pravio sa te udaljenosti pročita ime i visinu prvog na tabeli i kod od tri sličice.
3. Novi upis se pojavi na tabeli za najviše 3 s, tako da se vidi da je stigao.
4. Ekran se sam oporavlja: kad server nestane pa se vrati, nastavlja bez dodira. Ekran se ne gasi; gde browser to ne ume, na panelu piše šta operater treba da podesi.
5. Panel operatera, na jednoj adresi i uz ključ: start, reset sata, izbor paketa, prekidači za oživljavanje i obavezan upis, statistika (igrači, runde, regruti, upisi po satu).
6. Član koji panel nije pravio izvede po spisku start, promenu paketa i reset, bez pomoći, za manje od 2 minuta. Vreme je na kartici.
7. Posle starta ništa na iPad-u ne traži dodir.
8. Ekran radi u WebKit-u (Playwright WebKit, dok ne stigne pravi uređaj).

### Non-goals

Kodee koji prati prolaznike (seče se prvi) · zvuk · nadvlačenje strana · izmene servera (task 06).

### Provera (oracle)

Slika ekrana u rezoluciji iPad-a · proba čitanja sa 3 m (kriterijum 2) · štoperica za kriterijum 6 · gašenje i podizanje servera dok je ekran otvoren (kriterijum 4).

### Faze

1. Ekran za iPad nad primerima iz ugovora, pa nad pravim serverom.
2. Panel operatera, pa proba sa članom koji ga nije pravio.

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
| `docs/ugovor.md`: podaci za iPad i putanje operatera | referenced but unavailable — nastaje u tasku 01 |
| Skice ekrana za iPad i panela | referenced but unavailable — nastaju u tasku 02 |
| Na štandu je jedan iPad; na hakatonu ga zamenjuje laptop sa istim ekranom | user assertion (organizatori i Luka, 2026-12-05) |
| Wake Lock u Safari-ju na iPad-u | nivo 3 (DR-8); proverava task 01 u zvaničnoj dokumentaciji |
| Čovek sa štanda nije programer; pokretanje mora da bude jednostavno | user assertion (organizatori) |

---

## Predlog usklađenih kriterijuma (čeka odluku A)

*Predlog lead-a. Intake iznad ostaje kakav je. Ako Jana prihvati A, ovi kriterijumi važe za plan i review. Razlozi su u `claude-pass.md`, „Framing diff". Izvori: `docs/dizajn.md` §5 i §6 (`main`, `e9f4f8b`) i `docs/ugovor.md` v3 (`task/04-najtanji-put`, `6f76bec`).*

1. **Ekran štanda**, ležeći, od 1024×768 naviše; u demou na MacBook-u, u punom ekranu. Pravi se po skicama `design/ekrani/tablet*.png`.
   - Stalno su na ekranu: naziv, QR sa „Scan to play" i kod od tri cifre sa odbrojavanjem.
   - Na 5 s se smenjuju dva pogleda. Tower: kula sa Kodee-jem za svakog ko igra, na njegovoj visini, i linija rekorda. Leaderboard: tabela sata, gde su samo upisani kad je upis obavezan, i tabela regruta.
2. **Čitanje.**
   - Sa 3 m član koji ekran nije pravio pročita ime i visinu rekorda u pogledu Tower, i „Scan to play".
   - Sa 1,5 m pročita kod i prvi red tabele.
   - Pravi telefon skenira QR sa 0,5 m.

   Po skici je ime rekorda 23 px, a prag za 3 m je 63 px, pa ime mora da poraste. To je odstupanje od skice i odluka lead-a.
3. **Upis.** Novi upis se pojavi na tabeli za najviše 3 s i zasvetli, da se vidi da je stigao. Kad se tabela menja češće nego što kula stigne da bude 5 s na ekranu: najviše 6 s (odluka B).
4. **Oporavak.** Ekran se sam oporavlja: kad server nestane pa se vrati, nastavlja bez dodira. Ekran se ne gasi; gde browser to ne ume, na panelu piše šta operater treba da podesi. *(Isto kao u intake-u.)*
5. **Panel operatera**, na jednoj adresi i uz ključ:
   - podešavanja: naziv, nagrade, težina, paket, oživljavanje, obavezan upis;
   - START NEW EVENT, sa potvrdom. „Reset sata" ne postoji, jer ga nema ni u ugovoru ni u dizajnu;
   - brojevi: igrači, runde, regruti, upisi u ovom satu;
   - po dizajnu i sati sa dobitnicima i lista igrača sa Hide. Ta dva dela se seku prva.
6. **Proba sa štopericom.** Član koji panel nije video, sa praznog browsera, adresu i ključ dobija porukom. Po spisku, bez pomoći i za manje od 2 minuta: otvori panel i unese ključ · START NEW EVENT · promeni paket i SAVE · otvori ekran štanda. Na kartici stoje vreme i prvo pitanje koje je postavio.
7. Posle starta ništa na ekranu štanda ne traži dodir. *(Isto.)*
8. Ekran radi u Playwright WebKit-u i u browseru MacBook-a iz demoa (odluka C).

## Odluke lead-a

*Lako se vraćaju. Jedan red je na vrhu kartice.*

- **Tekst na ekranu je na engleskom**, po `docs/dizajn.md` §9 i po skicama. Srpski probni tekstovi iz naloga 04-3 („Povezivanje", „Ključ prikaza ne važi") se menjaju. Odgovara na Gemini-jevo pitanje 4.
- **QR se pravi lokalno**, bez spoljnog servisa i bez nove zavisnosti u `package-lock.json`. Taj fajl je van foldera koje 07 dira. Rešenje je mali enkoder pod MIT licencom u `tablet/`, ili zavisnost koju doda lead taska 04. QR ima mirnu zonu od 4 modula unutar belog polja. Odgovara na Gemini-jevo pitanje 4.
- **Slike i fontovi se uvoze iz `design/`** i ne kopiraju se.
- **I8 ima dve linije odbrane:** samo `textContent`, sa testom iz naloga 04-3 koji pada na `innerHTML` i `insertAdjacentHTML`, i CSP u `<meta>` u `tablet/index.html` i `operator/index.html`. `innerHTML` iz skice `design/ekrani-stand.html` (red 513) se ne prepisuje.
- **Redosled seče (pravilo 8).**
  - Ekran štanda: prvo QR, kod, tabela sata, oznaka da veze nema i oporavak; zatim kula; zatim smena pogleda i tabela regruta.
  - Panel: prvo podešavanja, START NEW EVENT i brojevi; zatim sati i dobitnici; zatim lista igrača sa Hide.

## Pitanja iz sealed pass-ova

*Doslovno, sa ishodom.*

Claude (`claude-pass.md`, „Sealed pass — 07"):
1. [Claude] Kriterijumi 1, 2, 5 i 6 su pisani pre dizajna i ugovora v3. Predlažem da glase ovako: kod su tri cifre; sa 3 m se čitaju naziv, „Scan to play" i linija rekorda sa imenom i visinom; kod, tabele i QR se čitaju izbliza, do 1,5 m; umesto „reset sata", koji ne postoji, reset je START NEW EVENT. Preporuka: da. Slažeš li se? → **pitanje A**, sa računom o veličini imena i o QR-u.
2. [Claude] Ekran smenjuje kulu i tabele na 5 s, pa se upis koji stigne dok je na ekranu kula vidi tek posle najviše 6 s, a kriterijum 3 traži 3 s. Preporuka: novi red odmah prebaci ekran na tabelu i zasvetli oko 3 s, pa se smena nastavlja. Može li tako, ili radije kriterijum od 6 s? → **pitanje B**, uz donju granicu za kulu.
3. [Claude] Na kom browseru će MacBook prikazivati ekran štanda u demou, Safari ili Chrome? Preporuka: Safari, jer se tako kriterijum 8 (WebKit) i Wake Lock proveravaju na pravom uređaju. → **pitanje C**.
4. [Claude] Da li štoperica za kriterijum 6 kreće od praznog browsera, ili od već otvorenog panela? Prazan browser znači: operater porukom dobije adresu i ključ, unese ključ, pokrene novi događaj, promeni paket i otvori ekran štanda. Preporuka: od praznog browsera, jer je ključ najteži korak za čoveka koji nije programer. → Oba pass-a polaze od praznog browsera, pa je to u predlogu kriterijuma 6. Ostaje ko meri: **pitanje D**.

Gemini (`gemini-pass.md`, „Sealed pass — 07"):
1. `[Gemini]` **Kriterijumi 1 i 2 (kod za upis i čitanje sa 3 m):** Da li ažuriramo kriterijume 1 i 2 po zatvorenom dizajnu (`docs/dizajn.md` §5) i ugovoru v3 — kod su tri cifre čitljive izbliza (≤ 1,5 m), a sa 3 m se čitaju kula, linija rekorda (ime i visina prvog) i „Scan to play"? **Preporuka:** da, uskladiti sa zatvorenim dizajnom i ugovorom v3 da ne rušimo skicu ekrana. → **pitanje A**.
2. `[Gemini]` **Kriterijum 3 vs smena pogleda na 5 s:** Kad stigne novi upis u tabelu dok je na ekranu Kula, da li ekran treba odmah da prebaci na Tabele (uz vidljivo isticanje novog reda) da ispuni rok ≤ 3 s, ili ostaje strogi ciklus od 5 s? **Preporuka:** odmah prebaciti na Tabele na 5 s uz isticanje novog reda, jer to zadovoljava i kriterijum 3 i živ utisak u demou. → **pitanje B**.
3. `[Gemini]` **„Reset sata" u kriterijumima 5 i 6:** Pošto ugovor nema ručni reset sata nego `POST /api/op/reset` (`START NEW EVENT` uz potvrdu), da li kriterijume 5 i 6 i spisak za probu od 2 min vezujemo za „novi događaj" (unos ključa → otvaranje ekrana štanda → promena paketa i čuvanje → `START NEW EVENT` uz potvrdu)? **Preporuka:** da, bez izmene ugovora, kako predlaže `docs/dizajn.md` §6. → **pitanje A**, kriterijumi 5 i 6 u predlogu.
4. `[Gemini]` **Jezik interfejsa i QR generator:** Da li svi tekstovi u `tablet/` i `operator/` idu na engleskom (kao u `docs/dizajn.md`, `ekrani-stand.html` i odluci za task 08, zamenjujući srpske probne poruke iz naloga `04-3`), i da li je u redu lokalni QR generator (mala zavisnost ili sopstveni SVG modul, bez mreže)? **Preporuka:** da za engleski UI i da za lokalni QR generator bez spoljnih poziva. → **odlučio lead**: da i da, u „Odluke lead-a". Lako se vraća.
5. `[Gemini]` **Sužavanje okidača „tajne i bezbednost":** S obzirom na ~7 h do roka, da li sužavamo `secrets or security` kao u tasku 06 — falsifier u istom pozivu sa `challenge 07`, a bezbednosne provere (I8 bez `innerHTML`, `OPERATOR_KEY` van URL-a, provera `X-Contract-Version`, brisanje `#k=`, potvrda pre reseta) u glavnom `review 07` — uz zapis u `decisions.md`? **Preporuka:** da, jer su pravila ključeva i pristupa već prošla falsifier i 3 kruga pregleda u tasku 01. → **pitanje E**.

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

- **Luka, 2026-12-06 oko 05:00, chat (Claude sesija), uz kapiju:** „reveal 07; koristimo gemini neon umesto gpt sol zbog limita;"
