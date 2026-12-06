# Demo — tok po minutima

*Task 09. Plan i razlozi su u `tasks/09-demo/task.md`. Polja `commit` i `ishod` se popunjavaju na probama K2a, K2b i K3. Dok segment nema ishod `radi`, u demou se ne pokazuje uživo.*

**Igra:** Kodee Jump (radni naziv). **Adresa:** `https://hakaton.autoservisx.rs`. **Jezik:** govorimo srpski, a UI je na engleskom.
**Uloge:** odložene (Luka, 05:37); upisuju se posle predaje, pre probe naglas. Svuda gde piše „—" u koloni „Ko", ime se upisuje tada.

## Postavka

| Uređaj | Šta je na njemu |
|---|---|
| Lukin laptop | Air sa otvorenom sesijom za segment 6 · panel operatera (`/operator/`) |
| MacBook | ekran štanda (`/tablet/`): kula, tabela, QR za ulaz |
| Telefon tima A | regrut (rezerva) · pre svake probe i svakog nastupa obrisati podatke sajta, da identitet bude nov |
| Telefon tima B | rezerva za člana žirija čiji telefon ne otvori igru · hotspot ako Wi-Fi padne |
| Terminal kod kaludev-a | komanda za gašenje, spremna (vidi „Gašenje servera") |

## Pripremljeno unapred (pravilo 3 — ovo kažemo ako pitaju)

- `bankRequired: false` u podešavanjima, da rezultat ide pravo na tabelu, bez upisa koda.
- Ekran štanda, panel i Air sesija su otvoreni pre nego što žiri priđe.
- Telefoni su napunjeni, a podaci sajta na telefonu A su obrisani.
- Na tabeli mogu da budu runde sa naših proba. Kažemo da su sa proba.
- Snimci rezerve su na Lukinom laptopu (kriterijum 5).

**Ne pripremamo** ništa što tvrdimo: runda žirija, oživljavanje, gašenje i restart i promena podešavanja dešavaju se uživo.

## Pun tok — pred svima (finale), oko 5 min 50 s

| # | Vreme | Segment | Ko | Šta se kaže (jedna rečenica) | Šta se vidi | Dokaz, a ne tvrdnja | Merilo | Ako ne radi | Commit · ishod |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00–0:20 | Problem | — | „Igra sa prošlog štanda ne radi; ljudi prolaze. Napravili smo igru koju razumeš za pet sekundi, na svom telefonu." | — | — | 6, 5 | — | — |
| 2 | 0:20–1:50 | Član žirija skenira QR sa ekrana štanda i igra | — | „Skenirajte i igrajte; ništa ne objašnjavamo." | Prvi potez; Kotlin kapije (`?.` ili `!!`); njegov Kodee se penje na kuli | Štoperica: od skeniranja do prvog poteza (cilj ispod 15 s); njegov nadimak na ekranu štanda | 2, 5 | Za najviše 5 s dajemo telefon B; inače snimak runde | · |
| 3 | 1:50–2:35 | Pad i oživljavanje | — | „Kad padneš, nastavljaš ako neko iz sale skenira tvoj kod i odigra 15 sekundi." | Drugi član žirija (ili telefon A) skenira QR sa ekrana igrača koji je pao i igra 15 s; prvi igrač nastavlja | Na ekranu igrača koji je pao: „… te je oživeo"; ista visina | 2 | Snimak sa K3; ili sečenje po R5 (Luka) | · |
| 4 | 2:35–3:05 | Operater | — | „Ovo radi čovek sa štanda, bez nas." | Panel: menja paket (ili težinu i ime događaja, ako drugog paketa nema); broj igrača i rezultati | Promena se vidi na ekranu štanda i u sledećoj rundi | 4 | Snimak | · |
| 5 | 3:05–4:05 | Gašenje servera usred runde | — | „Sad gasimo server dok igrate." | Igrač igra dalje; ekran štanda na trenutak gubi vezu, pa se vraća | Panel: `restarts` +1, a `startedSecAgo` krene od nule; tabela je ista pre i posle; runda odigrana dok je server bio ugašen stiže na tabelu | 1 | Snimak sa K3, uz tvrdnju suženu na izmereno; ako se server ne vrati za vreme sa K2a: `docker start` (kaludev), pa prelazimo na Air | · |
| 6 | 4:05–5:20 | Kako smo koristili Air | — | „Agenti su pisali kod, a mi smo ih pregledali i usmeravali; evo jednog zadatka od zahteva do provere." | Stvarna sesija na Lukinom laptopu: zahtev → izmena → nalaz pregleda koji smo uhvatili → provera koja prolazi; zatim sesija u kojoj se porede dva modela | Sama sesija; link na repo stanja sa karticama i pregledima | 3 | Sačuvan log iste sesije, otvoren u editoru; kartica taska u repou stanja | · |
| 7 | 5:20–5:50 | Kraj i reset | — | Jedna rečenica: ko, čime, dobija šta. | Izmeren broj (na primer igrača iz `tools/load`); operater jednim dodirom resetuje „za sledeći dan" | Broj je izmeren na verziji koja se pokazuje | 6, 4 | Bez broja, ako nije izmeren | · |

**Zašto ovim redom:** reset briše tabelu, a gašenju treba puna tabela, pa je reset poslednji. Gašenje ide pre Air-a, jer Air ne zavisi od servera: ako se server ne vrati, demo se svejedno završi.

## Za stolom (prvi krug, kapija za finale), oko 4 minuta

Segmenti 1 (kraći, 15 s) → 2 → 3 → 5 → **Air, 30 do 45 s, uvek, ne čekamo da žiri pita** (bez Air walkthrough-a projekat se ne boduje) → 4, ako ima vremena.

## Pred svima, sa publikom (finale, Lukina ideja)

Segment 2 postaje: **publika skenira QR sa velikog ekrana i igra**, a kula i tabela se pune dok traju ostali segmenti. Oživljavanje ide preko komšije iz publike. Server se gasi dok igra cela sala.

**Ulazi ako je ispunjen jedan uslov (Luka, 07:09):** `tools/load` je izmeren na verziji koja se pokazuje, sa bar onoliko igrača koliko očekujemo u publici. Broj: ·. Veliki ekran na bini i QR koji se čita iz sale su poželjni, ali nisu uslov.

Ako uslov nije ispunjen, igra samo član žirija, kao gore.

## Šest merila → dokaz

| Merilo | Segment | Dokaz |
|---|---|---|
| 1. Technical Execution (25%) | 5, 7 | `restarts` +1, ista tabela, runda iz vremena gašenja na tabeli; broj iz `tools/load`; sa publikom: N stvarnih igrača uživo |
| 2. Gameplay & Replayability (25%) | 2, 3 | Prvi potez bez objašnjenja, meren štopericom; oživljavanje dovodi drugog igrača; kula koju gleda sala |
| 3. Use of JetBrains Air (15%) | 6 | Stvarna sesija: zahtev, izmena, uhvaćena greška, provera; pet poslatih logova (`sesije.md`); repo stanja |
| 4. Operator Experience (15%) | 4, 7 | Netehnička osoba menja podešavanje i radi reset; brojevi igrača i rezultata na panelu |
| 5. Booth Fit & JetBrains (10%) | 1, 2 | Runda kratka, a trajanje je izmereno na probama: ·; Kotlin kapije; pitanje za čoveka sa štanda na kraju runde |
| 6. Presentation & Live Demo (10%) | ceo tok | Sve iznad uživo; rečenica „ovako izgleda na štandu" |

## Gašenje servera — doslovno

```
ssh <server> "docker exec hakaton-game sh -c 'kill -9 \$(pidof node)'"
```

- Izvor: `deploy/kill-test.mjs:65` (task 03). Isti učinak ima `ssh <server> docker exec hakaton-game pkill -KILL -x node`, komanda koju je task 04 predao tasku 06 za proveru na serveru. U demou ide ona koju task 06 izmeri na serveru, i ovde se upisuje. Ako `tools/crash` iz taska 06 prođe K2a, ide on.
- **Nikad `docker stop` ni `docker kill`**: Docker tada ne podiže kontejner sam.
- Između dva gašenja mora da prođe bar 12 s. Docker udvostručuje pauzu pre podizanja ako je kontejner živeo kraće od 10 s.
- Telefon žirija mora da ima učitanu igru pre gašenja.
- Vreme oporavka izmereno na K2a: ·

## Ishodi proba

| Proba | Vreme | Commit (`/healthz`) | 2 | 3 | 4 | 5 | 6 | 7 | Ko je bio | Beleška |
|---|---|---|---|---|---|---|---|---|---|---|
| K2a | | | | | | | | | | |
| K2b | | | | | | | | | | |
| K3 | | | | | | | | | | |
| K5 (naglas) | | | | | | | | | | trajanje: |
