# Outcome — 01-arhitektura

*Popunjava lead pri zatvaranju. Od Luke se ništa ne traži.*

```
Oznaka i okidači koji su okinuli: Deep — više razumnih alternativa · istovremeni zahtevi i stanje koje preživljava restart · ugovor koji koriste svi taskovi izrade · sveže spoljno znanje o Safari-ju · bezbednost · slab oracle i kasni signal
Elementi izvršeni: sealed pass, oba modela · Luka odobrio okvir · recommend, oba modela, i sinteza lead-a · ciljana provera zvanične dokumentacije · falsifier u zasebnom pozivu · pregled u dva fokusa, tri kruga · provera da čitalac može da radi po ugovoru (kriterijum 2: tri probe drugog modela; kriterijum 6: Lukina reč) · sedam zapisa u decisions.md · dva checkpoint-a upisana, izvršava ih task 04 · prompt za deep research DR-10
Elementi n/a: unakrsno ispitivanje — uslov nije aktiviran (lead je promenio stav o čuvanju stanja, pa materijalnog neslaganja nije bilo) · plan i challenge — uslov nije aktiviran (deliverable su dva dokumenta)
Start / kraj: 2026-12-06 00:01 (sealed 01) / 2026-12-06 02:40 (closed). Trajanje 2 h 39 min; granica iz grafa je bila 02:00
Pozivi modela i broj review krugova: Claude 10 kapija (sealed, reveal, continue ×3, recommend, apply ×4) i jedan pomoćni agent za proveru dokumentacije · GPT 9 poziva (sealed, recommend, falsify, review ×2, confirm ×4) · 3 kruga pregleda, opseg završni
Lukine intervencije (broj): 6 poruka sa odgovorom ili odlukom (odgovori na osam pitanja i odluke A do D · izbor TypeScript-a · domen i dva pitanja · pitanje 10 i potvrda članova · sealed 04 uporedo · krug 3: stani) i 4 kapije bez sadržaja
Ko je prvi našao svaki blocker/high (faza): sve je našao GPT; lead nijedan. Falsifier: 5 high. Pregled, krug 1: 1 blocker (prijavljen iz oba poziva) i 11 high. Krug 2: 8 high. Krug 3: 2 high. Pre toga je GPT-ova izvršena proba u recommend-u promenila odluku o čuvanju stanja
False positive-i: nijedan nalaz nije osporen. Lead je jednom odstupio od preporuke (nagrada u rezervnom režimu, posle falsifier-a i kruga 1); pregled to nije prihvatio i lead je u krugu 2 uzeo predlog pregleda
Review izazvao prepravku → confirmation našao regresiju? (da/ne): da, oba puta. Krug 2: 6 od 10 nalaza nastalo je prepravkom iz kruga 1. Krug 3: 3 od 4 nastala su prepravkom iz kruga 2
Escaped defect posle zatvaranja: (upisuje se kasnije, ako se pojavi)
```

## Acceptance kriterijumi pri zatvaranju

| # | Kriterijum | Stanje | Dokaz |
|---|---|---|---|
| 1 | Arhitektura: odluka, razlog, odbačeno i nivo dokaza za devet pitanja | ispunjen | pregled, krug 2, poziv A: „prethodni nalaz za §6, §7 i §9 je zatvoren" |
| 2 | Ugovor; proba „lažni server i klijent samo iz ugovora" ostaje bez spiska | **nije potvrđen** | Proba je rađena tri puta. U trećoj su ostala dva mesta u pravilima tabele; ispravljena su u `0b82a61`, a četvrta proba nije rađena. Zatvoreno Lukinom odlukom `krug 3: stani` |
| 3 | Za svaki deo merila „Technical Execution" mehanizam i provera | ispunjen na papiru | pregled, krug 2. Provere P1 do P7 su opisane; **nijedna nije izvršena**, jer task nema kod |
| 4 | Tvrdnje o Safari-ju na iPhone-u i iPad-u proverene u zvaničnoj dokumentaciji, sa datumom | ispunjen | pregled, krug 3. Tri izvora u tabeli i jedan u odeljku 8 naveo je pregled, a ne lead; to piše uz njih. Na uređaju ništa nije probano |
| 5 | Zapis u `decisions.md` za svaku odluku koja se skupo vraća | ispunjen | sedam zapisa; pregled, krug 2 |
| 6 | Jana i kaludev su pročitali ugovor i potvrdili | ispunjen Lukinom rečju | Luka, chat, oko 02:00: „prihvataju ugovor". Nisu stigle njihove dve rečenice. Čitali su nacrt 3; zaključan je nacrt 5 |

## Primopredaja

- **Šta je urađeno.** `docs/arhitektura.md` i `docs/ugovor.md`, nacrt 5, u `main` repoa `hakaton`, commit `0b82a61`. Sedam zapisa u `decisions.md`.
- **Kako se pokreće.** Nema šta: task nema kod. Provera pre spajanja je bila jednokratna skripta van repoa: čita svih 28 JSON primera iz ugovora i proverava primer izvoza. Prošla je nad `0b82a61`. Ako taskovima izrade zatreba, task 04 je može uneti u `tools/`.
- **Šta nije urađeno.** Nijedna od provera P1 do P7 nije izvršena. Kriterijum 2 nije potvrđen do kraja. Na iPhone-u i iPad-u ništa nije probano. Izveštaj DR-10 nije stigao.
- **Šta taskovi izrade treba da znaju.** Izmena ugovora ide prvo Luki, pa u dnevnik izmena na dnu ugovora. Prvi koraci taska 04 su provere P5 i P3 (checkpoint-i C1 i C2 u `task.md`). Rezervni režim provere se ne pravi dok P5 prolazi.

## ORIENTATION.md

Nije napravljen. Sistem još nema kod, a koren repoa pripada tasku 04. Mapa sistema je do tada `docs/arhitektura.md`. Predlog za task 04: kad najtanji put proradi, napraviti `ORIENTATION.md` iz stvarnog stanja, sa uputom na invarijante I1 do I10.

## Registar eksperimenata

Ništa se ne upisuje: registar projekta kaže da se taskovi sa hakatona u njega ne unose.
