## Za Luku — 2026-12-06 10:20 (task vodi Jana; Claude sesiju drži Luka)

Nema akcije za Luku.

Stanje: `closed`, 10:20. Kod taska 07 je u `main`: poslednja izmena, `60648b4` (rotacija 7 s / 3 s), ušla je kaludev-ovim spajanjem `18699cd` u 10:11.
Od poslednjeg puta:
- `confirm 07` (Gemini) je čist: svih sedam nalaza iz kruga 1 je zatvoreno, nova rotacija je proverena, novih nalaza nema;
- prolaze `npm test`, `npm run check`, build i e2e ekrana štanda i panela u tri browsera, na stanju istom kao `main` posle spajanja `18699cd`;
- moj push u `main` nije bio potreban: dok je provera trajala, kaludev je granu 07 i task 05 već spojio u `main`;
- nije urađeno: checkpoint 2 nad pravim serverom. Tvoj uslov, da su 06 i 05 u `main`, sada je ispunjen. Za zatvaranje nije potreban; kako se radi, piše u „Primopredaja — zatvaranje".

Pitanja: nema.
Odluke: nema novih.
Posle tvog odgovora: —
Sledeća kapija: nema, task je zatvoren.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 07-ipad-i-operater

**Tip:** software
**Status:** closed — 2026-12-06 10:20, posle čistog `confirm 07` (krug 2, `Opseg: završni`); kod u `main` (`60648b4`, spoj `18699cd`)
**Oznaka:** Deep. Okidači:
1. slab oracle i jaka zavisnost od korisnika: kriterijume 2 i 6 meri čovek koji ekran nije pravio (oba pass-a). Jana je odbila te provere (odluke A i D). Kriterijumi 2 i 6 zato ostaju nepotvrđeni;
2. tajne i bezbednost: panel drži `OPERATOR_KEY` u browseru i prikazuje nadimke koje piše bilo ko (oba). Sužen odlukom E;
3. sveže spoljno znanje: da li Safari i Chrome traže dodir za Wake Lock i fullscreen (Claude). Rešeno proverom dokumentacije, u „Plan".

`decisions.md` nema Janino odbijanje oznake. Odbila je samo pojedine elemente (A, D) i suzila okidač 2 (E); zapis je u `decisions.md`, 2026-12-06.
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
**Next step:** — (zatvoren). Neobavezno: checkpoint 2 nad pravim serverom, Luka; uslov (06 i 05 u `main`) je ispunjen u 10:11.

### Aktivirani elementi

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| Sealed pass, bez detaljnog rešenja | Deep | da, oba |
| Jana odobrava okvir | Deep | da — odluka A, sa Janinim izmenama |
| Rani checkpoint sa članom: sa 3 m čita ime i visinu rekorda na skici | slab oracle i zavisnost od korisnika (oba) | ne radi se — Jana, odluka A. Čitljivost je nepotvrđena |
| Checkpoint-i sa pet polja: kraj faze 1 nad primerima iz ugovora · prvi rad nad pravim serverom · kraj faze 2 | isto | 1 i 3 da (07:25); 2 čeka Luku |
| Checkpoint „prvo pravo korišćenje": štoperica, član koji panel nije video, prazan browser (kriterijum 6) | isto | ne radi se — Jana, odluka D. Vreme nije mereno |
| Provera izvršivosti spiska za operatera i uputstva za budan ekran | događaj: uputstvo za čoveka (Gemini) | da za spisak: `operator/test/e2e.mjs` ga prolazi doslovno u tri engine-a. Uputstvo za budan ekran čita reviewer |
| Ciljana provera zvanične dokumentacije: Wake Lock i fullscreen u Safari-ju i Chrome-u; `navigator.clipboard` | sveže spoljno znanje (Claude) | da — u „Plan", 2026-12-06 06:30 |
| Falsifier | tajne i bezbednost (oba) | ne. U istom pozivu sa `challenge 07` (odluka E) |
| Fokus pregleda na bezbednost | isto | ne. Odeljak u `review 07` (odluka E) |
| Rollout gate: spisak pre spajanja u `main` | isto; obavezan i po odluci E | ne — spisak u „Plan" |
| Plan | događaj: softver u dve faze | da — 2026-12-06 06:35 |
| `challenge 07` → Gemini | isto | da — 2026-12-06 06:41; obrada u `claude-pass.md`, „Obrada challenge-a — 07" |
| Adversarial testovi drugog modela: oporavak posle pada servera, I8, kriterijum 3 | događaj: jaka automatska provera za kriterijume 3, 4 i 8 | ne — u `review 07`. Autorovi testovi su u `tablet/test` i `operator/test` |
| Zapis u `decisions.md`: odluke A–E | odluke A i E | da — 2026-12-06 |
| `recommend` | n/a — uslov nije aktiviran. Nijedan pass ne imenuje više razumnih alternativa; izbor u B je Janin vrednosni sud | — |
| Unakrsno ispitivanje | n/a — uslov nije aktiviran. Nema materijalnog neslaganja; jedino neslaganje, okidač 3, rešila je provera dokumentacije | — |

*Falsifier: `isti poziv` sa `challenge 07` (odluka E).*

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

## Usklađeni kriterijumi (odobreni — odluka A, Jana, 2026-12-06 oko 06:20)

*Važe za plan i review umesto kriterijuma iz intake-a; intake iznad ostaje kakav je. Janine izmene predloga: veličine sa skice se ne menjaju, kod je tačno tri cifre, a fizičke provere se ne rade. Razlozi su u `claude-pass.md`, „Framing diff". Izvori: `docs/dizajn.md` §5 i §6 i `docs/ugovor.md` v3, oba u `main` (`97ea51e`).*

1. **Ekran štanda**, ležeći, od 1024×768 naviše; u demou na MacBook-u, u punom ekranu. Pravi se po skicama `design/ekrani/tablet*.png`.
   - Stalno su na ekranu: naziv, QR sa „Scan to play" i kod od tačno tri cifre sa odbrojavanjem.
   - Smenjuju se dva pogleda: kula stoji 7 s, a tabela 3 s (Luka i Jana, 2026-12-06 09:23; bilo je 5 s i 5 s). Tower: kula sa Kodee-jem za svakog ko igra, na njegovoj visini, i linija rekorda. Leaderboard: tabela sata, gde su samo upisani kad je upis obavezan, i tabela regruta.
2. **Veličine su kao na skici i ne povećavaju se** (`design/ekrani-stand.html`):
   - ime rekorda je `3cqmin`, a visina rekorda `8cqmin`;
   - cifra koda je `8.4cqmin`;
   - QR je `28cqmin`, sa mirnom zonom od 4 modula.

   **Nepotvrđeno**: da se sa 3 m čita, i da telefon skenira QR sa 0,5 m. Fizička provera se ne radi (Jana, odluka A), a njen izostanak ne blokira rad. Po računu, ime rekorda (23 px na 1024×768) sa 3 m verovatno nije čitljivo. Ni kartica ni demo ne tvrde čitljivost ni skeniranje.
3. **Upis.** Novi upis se pojavi na tabeli za najviše 3 s i zasvetli, da se vidi da je stigao. Ako se kula vratila sa tabele koju je otvorio nov red, a još nije navršila 7 s, upis čeka da ih navrši, pa u gužvi stiže za najviše 8 s (odluka B, odobrena; 7 s i 8 s umesto 5 s i 6 s: Luka i Jana, 2026-12-06 09:23).
4. **Oporavak.** Ekran se sam oporavlja: kad server nestane pa se vrati, nastavlja bez dodira. Ekran se ne gasi; gde browser to ne ume, na panelu piše šta operater treba da podesi. *(Isto kao u intake-u.)*
5. **Panel operatera**, na jednoj adresi i uz ključ:
   - podešavanja: naziv, nagrade, težina, paket, oživljavanje, obavezan upis;
   - START NEW EVENT, sa potvrdom. „Reset sata" ne postoji, jer ga nema ni u ugovoru ni u dizajnu;
   - brojevi: igrači, runde, regruti, upisi u ovom satu;
   - po dizajnu i sati sa dobitnicima i lista igrača sa Hide. Ta dva dela se seku prva.
6. **Spisak za operatera.** Panel i spisak se prave tako da član koji panel nije video izvede tok bez pomoći, za manje od 2 minuta. Kreće sa praznog browsera i adresu i ključ dobija porukom. Koraci: otvori panel i unese ključ · START NEW EVENT · promeni paket i SAVE · otvori ekran štanda.
   - Vreme se ne meri (Jana, odluka D); na kartici stoji „nije mereno".
   - Da li se spisak može izvesti doslovno, proverava automatski test, po natpisima na panelu.
7. Posle starta ništa na ekranu štanda ne traži dodir. *(Isto.)*
8. **Browseri.** Ekran štanda i panel rade:
   - u Safari-ju na MacBook-u iz demoa, jedinom uređaju na demou (odluka C);
   - u Playwright WebKit-u, Chromium-u i Firefox-u, za ostale browsere.

## Odluke lead-a

*Lako se vraćaju. Jedan red je na vrhu kartice.*

- **Tekst na ekranu je na engleskom**, po `docs/dizajn.md` §9 i po skicama. Srpski probni tekstovi iz naloga 04-3 („Povezivanje", „Ključ prikaza ne važi") se menjaju. Odgovara na Gemini-jevo pitanje 4.
- **QR se pravi lokalno**, bez spoljnog servisa i bez nove zavisnosti u `package-lock.json`. Taj fajl je van foldera koje 07 dira. Odgovara na Gemini-jevo pitanje 4.
  - Enkoder je biblioteka Project Nayuki „QR Code generator" (TypeScript, MIT), prepisana bez izmena u `tablet/src/vendor/`, sa licencom.
  - Kôd ne pišemo sami jer QR telefonom niko neće proveravati (A). Zato je bolja široko korišćena biblioteka nego naš enkoder.
  - Nivo ispravke je M. Mirna zona je 4 modula, unutar belog polja.
- **Proveru izvršivosti spiska radi Playwright**, jer čovek panel ne prolazi (odluka D). Test ide po spisku sa panela i klikće doslovno po natpisima (`getByRole(..., { name })`). Ako spisak i panel kažu različito, test pada.
- **Budan ekran.** Prvi klik na ekran štanda u istom potezu traži fullscreen i Wake Lock. Posle `visibilitychange` stranica pokušava ponovo, bez poruke na ekranu. Panel uz to navodi `caffeinate -d` u Terminalu.
  - Razlog: WebKit traži klik za Wake Lock, pa ga Safari ne vraća sam kad se prozor sakrije. Na demou su panel i ekran štanda na istom MacBook-u, pa se prozori menjaju.
  - Izvori su u „Plan", provera dokumentacije.
- **Pravi server** za checkpoint 2 je privremen spoj grane 07 sa granom `task/06-server-i-sala`, u zasebnom worktree-ju. Ne šalje se na GitHub. Razlog: u `main` server još ne daje kulu, kod ni regrute, a od putanja panela ima samo `GET /api/op/state`.
- **Tipovi zahteva panela** (`settings`, `reset`, `hide`, `players`) stoje u `operator/src` po `docs/ugovor.md` §8, jer ih `contract/` u `main` nema, a `contract/` nije u „Dira". Kad ih task 06 doda u `contract/`, panel prelazi na njih.
- **Slike i fontovi se uvoze iz `design/`** i ne kopiraju se.
- **I8 ima dve linije odbrane:** samo `textContent`, sa testom iz naloga 04-3 koji pada na `innerHTML` i `insertAdjacentHTML`, i CSP u `<meta>` u `tablet/index.html` i `operator/index.html`. `innerHTML` iz skice `design/ekrani-stand.html` (red 513) se ne prepisuje.
- **Redosled seče (pravilo 8).**
  - Ekran štanda: prvo QR, kod, tabela sata, oznaka da veze nema i oporavak; zatim kula; zatim smena pogleda i tabela regruta.
  - Panel: prvo podešavanja, START NEW EVENT i brojevi; zatim sati i dobitnici; zatim lista igrača sa Hide.
- **Izrada (07:25):**
  - Lista igrača sa Hide je urađena, jer je vremena bilo pre 08:15. Ona je jedini način da operater skloni ružan nadimak sa javnog ekrana.
  - `tabletUrl` nosi ključ prikaza, pa se ne prikazuje kao tekst, nego samo kao dugme-link „Open booth screen". Dugme „Copy link" sa skice zato nije urađeno.
  - Natpis „Click once for full screen" stoji do prvog klika, a najduže 30 s.
  - Kad server javi noviji `X-Contract-Version`, stranica štanda se jednom sama osveži.
  - U biblioteku za QR dodata je samo reč `export` na tri prostora imena. Test proverava otisak (SHA-256) u odnosu na izvor.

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

*Autor: Claude (Opus), 2026-12-06 06:35. Proverava ga `challenge 07` → Gemini, sa falsifier-om u istom pozivu (odluka E). Kriterijumi su u odeljku „Usklađeni kriterijumi".*

**Posle challenge-a (07:05):** nalazi C1–C6 i F1–F4 menjaju plan kako piše u `claude-pass.md`, „Obrada challenge-a — 07". Ta tabela važi ispred teksta ispod kad se razlikuju. Pravilo B je ispravljeno i ovde.

### Polazište

- **Grana i kod.** Grana `task/07-ipad-i-operater` pravi se od `origin/main` (`97ea51e`), gde je kod taska 04:
  - kostur `tablet/` i `operator/`;
  - ključ iz `#k=`, koji se briše iz adrese;
  - čitanje jednom u sekundi i oznaka da veze nema;
  - polje za ključ operatera;
  - statički test za I8 iz naloga 04-3.

  Kostur se proširuje, ne piše se ponovo.
- **Server u `main` još nije pun.** `GET /api/tablet` daje prazne `tower` i `recruiters` i `bank.code: null`, a od putanja panela ima samo `GET /api/op/state`.
  - Pune podatke i putanje `settings`, `reset`, `hide` i `players` ima grana `task/06-server-i-sala` (`f640107`).
  - Zato se gradi nad primerima iz ugovora (§7 i §8), a pravi server se proverava u checkpoint-u 2.
- **Granice.** Menjaju se samo `tablet/` i `operator/`. `contract/`, `vite.config.ts`, `server/` i `package-lock.json` ostaju isti. Stranice gradi postojeći `npm run build`.
- **Pretpostavka iz odgovora C:** na demou su panel i ekran štanda na istom MacBook-u, u Safari-ju. Panel otvara ekran štanda u novom prozoru, linkom iz `tabletUrl`, pa `navigator.clipboard` nije potreban.

### Faza 1 — ekran štanda (`tablet/`)

Koraci idu obrnutim redom seče: prvo ono što se seče poslednje.

1. **Osnova po skici:**
   - CSS iz `design/ekrani-stand.html` (`container-type: size`, `cqmin`) ide u zaseban `.css` fajl, ne inline, zbog CSP-a;
   - fontovi i Kodee se uvoze iz `design/`;
   - tekst je na engleskom;
   - CSP u `<meta>`: `default-src 'self'; img-src 'self' data:; style-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'`. Položaji se postavljaju kroz `style.setProperty`, ne kroz atribut `style`.

   Stalno su na ekranu:
   - naziv događaja;
   - QR sa „Scan to play" i adresom iz `joinUrl`;
   - kod od tačno tri cifre, sa trakom do promene (`bank.changesInSec`). Kad je `bank.code` `null`, polje koda je kako kaže `docs/dizajn.md` §5, a ako tamo ne piše, ne prikazuje se.

   Stanja, kao u ugovoru §7 i na skici `tablet-povezivanje`:
   - ekran „Connecting" dok prvi odgovor ne stigne;
   - oznaka da veze nema, uz poslednju sliku;
   - poruka kad ključ prikaza ne važi.
2. **Tabela sata**, do 10 redova. Red čiji `verify` nije `replay` ima oznaku, a uz `verifyMode: lenient` ide napomena.
3. **Kula:**
   - Kodee za svakog iz `tower` (do 50), na njegovoj visini;
   - linija rekorda, sa imenom i visinom;
   - sekcije kao na skici.
4. **Smena pogleda, kula 7 s i tabela 3 s, po pravilu B,** i tabela regruta. *(Do 09:23 je bilo 5 s i 5 s.)*
5. **Budan ekran:**
   - prvi klik na ekran u istom potezu traži `requestFullscreen()` i `navigator.wakeLock.request('screen')`;
   - na `visibilitychange` stranica pokušava ponovo, bez ikakve poruke;
   - natpis „Click for full screen" stoji samo do prvog klika;
   - stranica radi i bez fullscreen-a i bez Wake Lock-a.

**Pravilo B, tačno** (ispravljeno posle nalaza C1; trajanja promenjena posle kruga 1 review-a, Luka i Jana, 09:23. Testovi faze 1 ispod još navode stara trajanja, a važe nova). `rotation.ts` je čista funkcija od vremena i dve uzastopne slike, bez DOM-a.
- Nov red je par (nadimak, visina) kog u prethodnoj slici nije bilo, brojano kao multiskup. Promena samog mesta nije nov red.
- Prvo čitanje ne ističe ništa.
- Nov red dok je kula na ekranu prebaci ekran na tabelu **odmah**. Izuzetak: ako se kula vratila sa prethodne prinudne tabele pre manje od 7 s, prelazi tek kad tih 7 s istekne.
- Isticanje traje 3 s i kreće kad tabela postane vidljiva. Tabela ostaje na ekranu dok isticanje traje, ali najduže 6 s (svoje 3 s i jedno isticanje), pa smena ide dalje. Red koji stigne kad je tabela na toj granici čeka sledeću tabelu (nalaz R1).
- Bez novih redova kula stoji tačno 7 s, a tabela tačno 3 s.
- U mirnoj sali upis stiže za najviše oko 1 s. U gužvi stiže za najviše 8 s: 1 s do čitanja, plus najviše 7 s kule.

**Moduli.** Logika ostaje odvojena od DOM-a, kao u kosturu:
- `logic.ts` (postoji);
- `rotation.ts`;
- `tower.ts`, visina u položaj na ekranu;
- `qr.ts`, oko `vendor/qrcodegen.ts`.

**Testovi faze 1.** Piše ih autor; pre koda svaki prvo padne iz očekivanog razloga.
- **vitest:**
  - `rotation`: svaka grana pravila B, i granice 0 s, 4,9 s i 5 s;
  - `tower`: visina 0, visina iznad rekorda, 50 igrača;
  - oporavak: lažni `fetch` padne pa proradi, stranica nastavlja bez dodira, a poslednja slika ostaje dok veze nema;
  - I8: nadimak `<img src=x onerror=alert(1)>` ostaje tekst;
  - statički test u `tablet/src` i `operator/src`, zajedno sa `vendor/`, pada na `innerHTML`, `outerHTML`, `insertAdjacentHTML` i `document.write`. Biblioteka u `vendor/` samo računa i ne dira DOM.
  - QR: veličina je `17 + 4·verzija` modula, tri tražilice su na svojim uglovima, mirna zona je 4 modula.
- **Playwright, nad izgrađenim stranicama, bez pokretanja servera:**
  - `page.route` vraća fajlove iz `dist/web` i odgovore `/api/*` iz primera ugovora, na `https://` adresi, da Wake Lock radi;
  - tri engine-a: WebKit, Chromium i Firefox;
  - dve veličine, 1024×768 i 1440×900, sa slikom ekrana;
  - u konzoli nema nijedne CSP greške;
  - nijedan element ne izlazi van ekrana;
  - `#k=` nestaje iz adrese;
  - kriterijum 3 na lažnom satu (`page.clock`): nov red je na tabeli za najviše 3 s kad je kula bila 5 s, a za najviše 6 s u najgorem slučaju.

### Faza 2 — panel operatera (`operator/`)

Koraci idu obrnutim redom seče.

1. **Osnova panela:**
   - ključ kao do sada: polje, `localStorage`, samo zaglavlje `Authorization`;
   - podešavanja: šest polja, a SAVE šalje svih šest (`PUT /api/op/settings`);
   - START NEW EVENT, sa potvrdom u samoj stranici, bez `window.confirm` (`POST /api/op/reset`);
   - brojevi: igrači, runde, runde u ovom satu, regruti, upisi u ovom satu;
   - link „Open stand screen" iz `tabletUrl`;
   - spisak za operatera i uputstvo za budan ekran, na samom panelu.
2. Sati sa dobitnicima (`hours`).
3. Igrači sa Hide (`GET /api/op/players`, `POST /api/op/hide`).

**Pravila panela:**
- Svaka radnja dobija nov `changeId` (`crypto.randomUUID()`). Ponovljen pokušaj iste radnje šalje isti `changeId`, po ugovoru §1.
- Čitanje stanja ne prepisuje polje koje operater upravo menja.
- Odgovor 401 vraća na polje za ključ.
- Ključ se nikad ne pojavljuje u adresi, u konzoli ni u tekstu stranice.
- Nadimci se upisuju samo kroz `textContent`.

**Uputstvo za budan ekran, na panelu, na engleskom.** Smisao: „Na Mac-u jednom klikni na ekran štanda; prelazi u pun ekran i traži da ostane budan. Safari to izgubi kad promeniš prozor, zato u Terminalu pokreni `caffeinate -d` i ostavi ga otvorenog. Pun ekran se dobija i sa Control–Command–F."

**Testovi faze 2:**
- **vitest:**
  - telo zahteva ima tačno šest podešavanja, a `difficulty` je 1–3;
  - isti `changeId` pri ponovljenom pokušaju, a nov pri novoj radnji;
  - reset traži dva koraka;
  - polje u izmeni ostaje posle čitanja stanja;
  - 401;
  - I8 za nadimke u satima i u listi igrača.
- **Playwright** u tri engine-a, sa `page.route`:
  - prolaz po spisku sa panela, doslovno po natpisima;
  - ključ nije u adresi ni u `tabletUrl` linku.

### Rollout gate — spisak pre spajanja u `main` (odluka E)

- [x] `/api/op/*` bez ključa daje 401: testovi servera taska 06 (`server/test/op.api.test.ts`, `api.test.ts`, 26 testova) na spoju sa granom 07, `07-proba-06`, 08:00.
- [x] Ključ operatera nije u adresi, u konzoli ni u tekstu stranice (`operator/test/e2e.mjs`, tri engine-a).
- [x] `#k=` nestaje iz adrese posle učitavanja (`tablet/test/e2e.mjs`).
- [x] Statički test za `innerHTML` i srodne prolazi.
- [x] CSP je u oba `index.html`, a u konzoli nema CSP grešaka, u tri engine-a.
- [x] `npm test`, `npm run check` i Playwright prolaze — ponavlja se na commit-u koji se spaja. Urađeno 10:15 na `6b1f475` (grana 07 posle `git merge origin/main`), čije je stablo isto kao `main` na `18699cd`: `npm test` (svi paketi), `npm run check`, build, `tablet/test/e2e.mjs` (60 provera) i `operator/test/e2e.mjs` (51 provera) u tri engine-a.
- [x] Spajanje ide po `CLAUDE.md`, „Ulazak u `main`". Prvi pokušaj (`8c8c920`, provere prošle) GitHub je odbio jer se `main` pomerio: kaludev je u 10:11 spojio granu 07 na `60648b4` i task 05 (`18699cd`). Ponovljeno od koraka 2: posle spajanja grana je ista kao `main`, provere prolaze, pa push nije potreban. `git merge-base --is-ancestor 60648b4 origin/main`: da. Posle toga je u `main` ušao samo `README.md` (task 09); `tablet/` i `operator/` su isti kao u `60648b4`.

### Review

Review je jedan, `Opseg: završni`, posle faze 2. Bezbednost je odeljak u njemu (odluka E). Adversarial testove u istom pozivu piše Gemini:
- oporavak posle pada servera;
- I8;
- kriterijum 3.

Ako se faza 2 iseče, završni review pokriva ono što je predato, a tvrdnja se sužava na to.

### Vreme (rok 11:15)

| Korak | Do |
|---|---|
| `challenge 07` (Gemini) | gotovo, 06:41 |
| obrada nalaza, faza 1, checkpoint 1 | 07:50 |
| osnova panela (korak 1 faze 2), checkpoint 3 | 08:15 — izrada staje (F: „ne") |
| checkpoint 2, nad pravim serverom: kad Luka pokrene server | uporedo |
| `review 07`, `apply 07`, spajanje u `main` | 09:00 |

Posle 08:15 nema nove izrade (odgovor na F). Ostaju pregled, popravke na putu koji se pokazuje i spajanje.

### Šta se ne tvrdi

Tri stvari nisu proverene (odluke A i D):
- čitljivost sa 3 m;
- skeniranje QR-a sa 0,5 m;
- vreme panela ispod 2 minuta.

Kartica i demo ih vode kao nepotvrđene. Ako neko usput skenira QR telefonom, ishod se upiše, ali to nije uslov.

### Ciljana provera dokumentacije — gotovo, 2026-12-06 06:30

- **Wake Lock.**
  - Safari na macOS-u ga ima od verzije 16.4. Danas ga imaju svi glavni browseri; MDN ga vodi kao Baseline 2025.
  - Radi samo u bezbednom kontekstu (`https`, `localhost`) i samo dok je stranica vidljiva. Kad se prozor sakrije, zaključavanje se gubi, pa se traži ponovo na `visibilitychange`.
  - Izvori: [web.dev](https://web.dev/blog/screen-wake-lock-supported-in-all-browsers), [MDN](https://developer.mozilla.org/docs/Web/API/Screen_Wake_Lock_API), [Chrome](https://developer.chrome.com/docs/capabilities/web-apis/wake-lock), [caniuse](https://caniuse.com/mdn-api_navigator_wakelock).
- **WebKit traži klik za `wakeLock.request`.**
  - Poziv iz `visibilitychange` zato ne uspeva. Tako kaže WebKit-ov programer u [WebKit bug 255363](https://bugs.webkit.org/show_bug.cgi?id=255363).
  - Posledica: u Safari-ju zaključavanje vraća samo klik, pa je za demo pouzdan put `caffeinate -d`.
- **Fullscreen traži klik u svim browserima.** Safari ima API bez prefiksa od verzije 16.4.
  - Jedna prijava u WebKit Bugzilla, iz aprila 2026, kaže da Safari 26.4 ponekad odbije fullscreen i iz klika. To nije provereno (nivo 5).
  - Zato stranica radi i bez fullscreen-a, a uputstvo navodi i Control–Command–F.
- **`navigator.clipboard`** nije potreban, jer panel otvara ekran štanda linkom na istom MacBook-u.

---

## Primopredaja — izrada, 2026-12-06 07:25

**Kod:** grana `task/07-ipad-i-operater`, commit `8e0002e`, na GitHub-u. Grana je od `origin/main` `97ea51e`, a menja samo `tablet/` i `operator/`.

**Šta je urađeno:**
- **Ekran štanda (`tablet/`)**, po `design/ekrani-stand.html`:
  - stalni deo: naziv, QR sa „Scan to play" i adresom, kod od tri cifre sa trakom do promene;
  - pogledi Tower i Leaderboard se smenjuju po pravilu B (`rotation.ts`);
  - kula: najviše 12 igrača i „+N more", sekcije po 200 linija i jedna Air sekcija iznad 2000 (`tower.ts`);
  - stanja: Connecting, offline uz poslednju sliku, pogrešan ključ, `lenient`;
  - `bank.code: null` daje veći QR na mestu koda, a prazni regruti tabelu sata preko cele širine;
  - Wake Lock i fullscreen idu na klik;
  - stranica se gradi jednom, a QR se ne pravi ponovo dok se `joinUrl` ne promeni.
- **Panel (`operator/`)**, po skici „operater":
  - ključ i Lock;
  - šest podešavanja i SAVE SETTINGS;
  - Open booth screen i uputstvo za budan ekran (`caffeinate -d`);
  - brojevi i red zdravlja servera, sati i dobitnici;
  - igrači sa pretragom i Hide;
  - spisak „How to run";
  - START NEW EVENT sa potvrdom (Cancel na mestu prvog klika);
  - komande ponavljaju isti `changeId` kad odgovor ne stigne.
- **Za oba:** CSP u `<meta>` i tekst na engleskom. Ime je „Kodee Jump" u naslovima, a „KODEE JUMP" na ekranu.

**Kako se pokreće:**
- `npm ci`, `npm test`, `npm run check`;
- `npm run build`, pa `node tablet/test/e2e.mjs [folder za slike]` i `node operator/test/e2e.mjs`. Ovi testovi ne pokreću server: Playwright sam služi `dist/web` i lažni API;
- server: `npm start` (lokalno `http://localhost:8080`, ključ operatera `dev-operator-key`).

**Šta nije urađeno ili nije provereno:**
- Checkpoint 2 nad pravim serverom čeka Luku.
- Čitljivost sa 3 m, skeniranje QR-a i vreme panela nisu provereni (A, D).
- Testovi nisu pisani pre koda niti pušteni prvo crveni, zbog roka. Zamena: pravilo B je proveren namerno pokvarenim kodom, i test za gužvu tada pada.
- Za WebKit je otkriveno da Playwright, dok snima ekran, ubacuje svoj stil, i naš CSP ga odbija. Greške nastale tokom snimanja se zato ne broje. Bez snimanja WebKit nema nijednu CSP grešku.
- Pravi Safari na MacBook-u nije proban; WebKit iz Playwright-a jeste.

## Primopredaja — zatvaranje, 2026-12-06 10:20

**Kod:** u `main`. Poslednja izmena taska 07 je `60648b4`, a u `main` je ušla kaludev-ovim spajanjem `18699cd` (10:11). Grana `task/07-ipad-i-operater` je na `6b1f475`, sa istim stablom kao `18699cd`.

**Šta je urađeno posle prve primopredaje:**
- popravke R1–R4, R5 (deo 1) i R7 iz kruga 1 review-a (`442debe`);
- rotacija: kula 7 s, tabela 3 s (`60648b4`).

**Kako se pokreće** (i za checkpoint 2, ako ga Luka radi): u PowerShell-u, u `C:\Users\Luka\hakaton`:
1. `git pull`, pa `npm ci`;
2. `npm start`: gradi stranice i pokreće server na `http://localhost:8080`;
3. panel je na `http://localhost:8080/operator/`, a ključ operatera je `dev-operator-key`. Ekran štanda se otvara dugmetom „Open booth screen" na panelu.

**Šta nije urađeno:**
- checkpoint 2 nad pravim serverom (vidi „Checkpoints");
- čitljivost sa 3 m, skeniranje QR-a i vreme panela (odluke A i D);
- pravi Safari na MacBook-u nije proban, samo WebKit iz Playwright-a;
- R6 je u „Deferred".

## Checkpoints

*Aktivirani okidačem „slab oracle". Ishod upisuje lead kad checkpoint prođe ili padne.*

**Checkpoint 1 — kraj faze 1, nad primerima iz ugovora**
```
Granica rizika: ekran štanda prvi put ceo, nad primerima iz ugovora §7
Šta mora da važi: kriterijumi 1, 3, 7 i 8; veličine i raspored kao na skici
Oracle / provera: testovi faze 1 u tri engine-a. Slike ekrana 1024×768 i 1440×900 uporedo sa `design/ekrani/tablet*.png`. Čitljivost se ne proverava (A)
Uslov za stop ili rollback: test pada i posle dve popravke, ili raspored odstupa od skice → stop, opis na kartici
Ishod: prošao, 2026-12-06 07:25, kod `8e0002e`.
  - vitest: 48 testova u `tablet/` (pravilo B, kula, QR, oblik odgovora, I8). Test za gužvu pada kad se pravilo B pokvari: proveren namerno pokvarenim kodom.
  - `node tablet/test/e2e.mjs`: 60 provera u WebKit-u, Chromium-u i Firefox-u, na 1024×768 i 1440×900.
    · ništa ne izlazi van ekrana; sve slike se učitaju; nema CSP greške;
    · `#k=` nestaje iz adrese; "+26 more" pri 38 igrača;
    · kriterijum 3: nov red je na tabeli i zasvetli za 0,3 do 0,8 s;
    · kriterijum 4: odgovor 502 daje oznaku "offline" uz poslednju sliku, a ekran se vraća bez dodira;
    · I8: markup u svakom tekstualnom polju ostaje tekst.
  - Slike ekrana su uporedo sa `design/ekrani/tablet*.png`: raspored je isti.
  - Razlika od skice: igrači sa skoro istom niskom visinom se preklapaju pri dnu kule, jer kula, kao i skica, ima samo dve trake.
  - Čitljivost nije proverena (A).
```

**Checkpoint 2 — prvi rad nad pravim serverom**
```
Granica rizika: pravi podaci (kula, kod, regruti) i prave putanje panela, sa servera iz taska 06
Šta mora da važi:
  - odgovori imaju oblik iz ugovora §7 i §8;
  - kriterijum 4: kad se server ugasi, ostaje poslednja slika i oznaka da veze nema;
    kad se podigne, ekran nastavlja bez dodira;
  - `/api/op/*` bez ključa daje 401
Oracle / provera:
  - privremeni spoj grana 07 i 06 u zasebnom worktree-ju, koji se ne šalje na GitHub;
  - server na localhost pokreće Luka; komandu daje lead kad stigne do ovog koraka;
  - Playwright protiv localhost-a, i Luka jednom pogleda ekran u Safari-ju
Uslov za stop ili rollback: oblik odgovora se razlikuje od ugovora → stop. To je nalaz za task 06; ugovor važi
Ishod: pomeren. Luka, 07:44: test se radi kad se spoje 06 i 05, da se vidi i igra. Spoj 07 i 06 (`7a310fd`) je u `C:\Users\Luka\hakaton-wt\07-proba-06`: izgrađen, a 63 testa `tablet/` i `operator/` prolaze. Provera 401 je urađena testovima servera; vidi spisak pre spajanja.
  Do zatvaranja (10:20) nije urađen. Uslov je ispunjen u 10:11: 06 i 05 su u `main`. Ostaje Luki, neobavezno. Ako nađe grešku, ona se upisuje u `outcome.md` kao escaped defect.
```

**Checkpoint 3 — kraj faze 2**
```
Granica rizika: panel menja stanje servera (podešavanja, nov događaj)
Šta mora da važi: kriterijumi 5 i 7; spisak se izvodi doslovno; posle START NEW EVENT ekran štanda pokazuje praznu tabelu
Oracle / provera:
  - Playwright prolaz po spisku, u tri engine-a;
  - isto nad pravim serverom iz checkpoint-a 2: `epoch` raste, paket se menja
Uslov za stop ili rollback: ponovljena komanda posle prekida ide sa novim `changeId`, ili čitanje prepiše polje u izmeni → stop
Ishod: prošao nad lažnim API-jem, 2026-12-06 07:25 (`node operator/test/e2e.mjs`), 39 provera u tri engine-a:
  - spisak se izvodi doslovno, po natpisima;
  - dupli klik na Confirm reset šalje jednu komandu;
  - SAVE SETTINGS šalje svih šest podešavanja;
  - ključ operatera nije u adresi, tekstu ni linku;
  - čitanje ne prepisuje polje koje se menja;
  - 401 vraća na ključ i krije komande;
  - Hide šalje jednu komandu za igrača nađenog pretragom.

  Nad pravim serverom: čeka checkpoint 2 (posle zatvaranja, neobavezno).
```

---

## Review

Opseg: završni
Review krug: 2
Kod: grana `task/07-ipad-i-operater`, commit `8e0002e` (od `origin/main` `97ea51e`). Stanje: verzija zahteva iz commit-a kartice.
Fokus:
1. Usklađeni kriterijumi 1–8 i ugovor §7 i §8. Pravilo B je u `tablet/src/rotation.ts`.
2. **Bezbednost**, kao odeljak (odluka E):
   - I8: samo `textContent`, a statički test skenira `.ts` i `index.html`;
   - CSP u oba `index.html`;
   - ključ operatera samo u zaglavlju, `localStorage` i dugme Lock;
   - `#k=` se briše pre prvog crtanja;
   - `safeHttpUrl` za link ka ekranu štanda;
   - komande: `changeId` po telu, zaključano dugme, potvrda reseta;
   - Hide.
3. Adversarial testovi (Gemini): oporavak posle pada servera, I8, kriterijum 3.
Krug 1: Gemini, `REVIEW_READY 07 krug 1`. Obrada je u `claude-pass.md`, „Apply — 07, krug 1": 4 medium primenjena, R5 delom osporen, R6 u „Deferred".
Krug 2: Gemini, `CONFIRM_READY 07 krug 2` nad `8e0002e..60648b4`: svih sedam nalaza zatvoreno, rotacija 7 s / 3 s proverena, novih nalaza nema. Čist krug sa `Opseg: završni` zatvara task.
Posle kruga 1, pre `confirm 07`: rotacija kula 7 s / tabela 3 s (Luka i Jana, 09:23), commit `60648b4`. Obrada je u `claude-pass.md`, „Apply — 07, krug 1, dodatak". `confirm 07` proverava `8e0002e..60648b4`.
Prepravka materijalna: ne

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz: R6 (review 07, krug 1, low). Kad je visina rekorda tačno na vrhu ose (1600, 1800, 2000…), natpis rekorda i Kodee vire iznad kule, preko traka kartica.
Zašto sada ne blokira: retko je, jer visina mora biti tačno okrugla; tekst se i dalje čita, a izgled se seče poslednji (pravilo 8).
Revisit trigger: neko u demou ili na štandu stigne tačno do 1600, 1800 ili 2000 linija, ili posle predaje.
```

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

- **Luka, 2026-12-06 oko 05:00, chat (Claude sesija), uz kapiju:** „reveal 07; koristimo gemini neon umesto gpt sol zbog limita;"
- **Jana, preko Luke, 2026-12-06 oko 06:20, chat (Claude sesija), uz kapiju `continue 07`.** Odgovori na pitanja A–E sa kartice od 05:05, brojevi 1–5 su A–E. Doslovno:

  > 1. sto se tice uskladjenih kriterijuma prijhvataju se uz ove izmene: ne povećavati ime, visinu rekorda ni QR; kod treba da bude tačno tri cifre. Nećemo raditi fizički checkpoint vidljivosti, uključujući proveru čitljivosti sa 3 m ni skeniranja QR-a sa 0,5 m. Zadrži dimenzije sa skice, ali označi čitljivost i skeniranje kao neproverene/nepotvrđene, a ne kao uspešno testirane. Izostanak tog checkpointa ne treba da blokira nastavak rada.
  > 2. da
  > 3. safari, na demo-u bice samo MacBook, na demou nece biti drugog uredjaja, ali takodje treba biti kompatibilan i s ostalim pregledeacima
  > 4. niko nece koristiti stopericu da proveri to jer nije neophodno, znamo da ce osobi biti potrebno manje od 2 minuta, ali to ne treba spreciti svakako pravilno planiranje i implementaciju ovog plana, samo taj test nece biti sproveden
  > 5: Da. Neka Gemini uključi pokušaj obaranja bezbednosnog plana u isti poziv sa challenge 07, a bezbednosne provere budu odeljak u review 07. Rollout kontrolna lista pre spajanja u main ostaje obavezna.

- **Beleška iz taska 05-igra (lead taska 05, Claude), 2026-12-06 06:42, na Lukin zahtev.** Luka, u chatu sesije taska 05, na pitanje „Da li da upišem beleške drugim taskovima?": „da, posalji beleske". Šta to znači za task 07: ime igre je **Kodee Jump** (`docs/dizajn.md` §7), a u `main` u fajlovima taska 07 još piše staro ime: `tablet/index.html`, red 6 (`<title>Kodee skače — štand</title>`), i `operator/index.html`, red 7 (`<title>Kodee skače — panel</title>`). Na to je ukazao lead taska 04. Task 05 menja ime samo u svojim fajlovima (`client/index.html`, `client/src/ui/`).
- **Luka, 2026-12-06 oko 07:00, chat (Claude sesija), uz kapiju `continue 07`; odgovor na pitanje F sa kartice od 06:35:** „Odgovor: ne, jer postoji sansa da ostanemo bez tokena i budemo morali da cekamo do 8:30 za reset; ime treba da bude Kodee Jump (ispravi ako nije); continue 07"
- **Luka, 2026-12-06 oko 07:44, chat (Claude sesija), uz kapiju:** „apply 07; a ovaj test radimo kada se merguju 06 i 05, da se vidi i game deo"
- **Luka, 2026-12-06 oko 07:50, chat (Claude sesija), pitanje:** „I jos jedna stvar, gde su booth codes na ipad ekranu? Ne vidim ih". Odgovoreno u chatu: kod je na ekranu samo kad server šalje `bank.code`. Server iz `main` uvek šalje `null`, a server taska 06 kod šalje tek kad je na panelu uključeno „Booth code required".

- **Beleška iz taska 05-igra (lead taska 05, Claude), 2026-12-06 09:13, na Lukin zahtev.** Luka, u chatu sesije taska 05: „I jos jedna stvar, umesto 5 sekundi kula 5 sekundi leaderboard, neka bude 7 sekundi kula a 3 sekunde leaderboard". Za task 07 to znači: na ekranu štanda kula stoji **7 s**, a tabela **3 s**, umesto 5 s i 5 s. Na grani taska 07 to je `tablet/src/rotation.ts`, `VIEW_MS = 5000` (red 12), koji danas važi za oba pogleda. Treba ga razdvojiti na dve vrednosti (kula 7000, tabela 3000), uz isto ponašanje za isticanje novog upisa (`HIGHLIGHT_MS`, `MAX_TABLE_MS`), i tanku liniju ispod kartica koja se puni za vreme tekućeg pogleda. Task 05 ovaj folder ne dira.
- **Luka, 2026-12-06 oko 09:23, chat (Claude sesija), uz kapiju; odgovor na pitanje o zaštiti kule posle prinudne tabele (5 s ili 7 s), postavljeno u chatu u 09:20:** „apply 07; biram drugu opciju (7s), Jana se slaze;"
