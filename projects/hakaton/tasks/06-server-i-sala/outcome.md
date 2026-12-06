# Outcome — 06-server-i-sala

*Popunio lead, Claude (Opus 5.5), pri zatvaranju 2026-12-06 08:50. Kod je u `main`, `bda9d47`; potvrđeno u `origin/main`. Odlukom G (kaludev, 08:45) `main` sada sadrži i task 05 (`63b7e06`) i task 07 (`442debe`), čiji završni pregledi još traju.*

```
Oznaka i okidači koji su okinuli: Deep — istovremeni zahtevi i stanje koje preživljava restart · ugovor u upotrebi, veliki domet · slab oracle i kasni signal · tajne i bezbednost (suženo odlukom B) · sveže spoljno znanje (`node:sqlite`, service worker). Prva četiri u oba sealed pass-a.
Elementi izvršeni: sealed (Claude Fable, Gemini) · reveal i framing diff (Fable) · odobrenje okvira (kaludev, „sve po preporuki") · ciljana provera dokumentacije (SQLite, `node:sqlite`, service worker) · plan · `challenge` sa falsifier-om u istom pozivu (GPT Sol) · checkpoint-i K-0 (Cloudflare, prošao) i K-1 (lokalno, bez kontejnera) · nalog 06-1 nezavisnom autoru (Sol: `tools/verify`, P2) · review završni, poziv A (ugovor i invarijante) i poziv B (ispravnost podataka i četiri provere bezbednosti), u zasebnim pozivima · confirm · kapija puštanja (odluke E i G) · proba vraćanja verzije, dva puta nad kopijom pravih podataka.
Elementi n/a: `recommend` (nijedan pass ne imenuje više alternativa) · unakrsno ispitivanje (nema materijalnog neslaganja) · falsifier u zasebnom pozivu (odbijen odlukom B) · deep research.
Nije izvršeno: K-2, proba na dva prava telefona, i C3 iz taska 00 — nisu javljeni do zatvaranja · K-1 u kontejneru sa ograničenjima servera (Docker na kaludev-ovom računaru nema) · Safari na telefonu.
Start / kraj: `sealed 06` oko 02:55 · `reveal` 03:40 · izrada od 04:45 (rani deo, „kreni 06 bez 04") · zatvoren 08:50 (graf je predviđao 08:30).
Pozivi modela i broj review krugova: Claude — sealed i reveal (Fable 5.2), continue ×5 i apply ×3 (Fable do oko 05:25, zatim Opus 5.5, kad je kaludev prebacio model). Gemini — sealed. GPT (Sol) — challenge, nalog 06-1, review A, review B, confirm. Review krugova: 2 (krug 1 sa dva poziva, krug 2 confirm).
Lukine intervencije (broj): kaludev — 16 poruka (kapije, odluke A, B, C, E, F, G, izlazi objava i provera na serveru, Cloudflare). Luka — beleške iz taskova 04 i 05 dopisane u `task.md`; odgovor na pitanje o potezu CONTINUE u tasku 05.
Ko je prvi našao svaki blocker/high (faza): pre izrade — Sol `challenge`: sedam high (vraćanje na istom volumenu, obnova zamrznute runde, granica sata, obim K-1, objava pred K-2, „nov igrač" po ugovoru, P2/P3 koji mogu da prođu sa pogrešnim efektom). Posle izrade — Sol review A: A1 (osvežavanje pregazi sačuvanu rundu), A2 (paket pri obnovi, kod taska 05), A3 (prva kasna runda pre `hour_final`); review B: B1 (gust regrutov izveštaj po ugovoru v4), B2 (vraćanje na v3 briše rundu na telefonu). Lead, sam: proba vraćanja (stara verzija bi uključila funkcije koje nema, 06:07) · Cloudflare kešira `sw.js` 4 h (07:19) · putanja `GET /api/table` nije postojala (07:25, lead-ov propust iz plana).
False positive-i: 0. Lead je osporio deo A7 (ime iz prvog položaja) i to povukao u krugu 2, jer ugovor, odeljak 2, kaže upravo to.
Review izazvao prepravku → confirmation našao regresiju? (da/ne): da, delom: C1 je nastao prepravkom (nova granica regrutovog izveštaja nije u prethodnoj verziji); C2 nije regresija nego nedovršena ispravka B3.
Escaped defect posle zatvaranja: (upisuje se kasnije, ako se pojavi)
```

## Kriterijumi

| # | Ishod | Dokaz |
|---|---|---|
| 1 restart | da, lokalno i jednom na serveru | `tools/crash.mjs`: 200 rundi, pet `kill -9` dok je zahtev u letu i jedan pad tačno posle upisa runde; 200 od 200, ništa izgubljeno ni udvojeno; ponovljeno posle spajanja (120 od 120). Na serveru (07:33): `kill -9`, runda sa telefona i dobitnik ostaju |
| 2 lažna runda | da, po ugovoru | izmenjen opis 422; izmenjena visina ili potezi: serverova visina i `mismatch: true` (testovi taska 04 i 06). Neslaganja sa telefona na serveru: 0 |
| 3 opterećenje | da, lokalno | model A: 95% ispod 4,3 ms na serveru (prag 300); model B, skraćen: 3,8 ms; simulacija verzije 1, bez kontejnera. Sa simulacijom 3 nije ponovljeno |
| 4 tabela sata | da | `GET /api/table`, `hour_final` pre svake radnje na granici, i za prvu kasnu rundu; sakrivanje posle granice ne menja dobitnika (Sol, poziv A) |
| 5 loša mreža | da | P2 (Sol): istovremeni duplikati, prekid veze posle upisa, restart; `tools/verify` nad 723 događaja i 660 potvrda |
| 6 bez mreže | da | `tools/offline.mjs`: 10 od 10 u Chromium-u i WebKit-u, lokalno i na javnoj adresi; kontrola bez service worker-a pada |
| 7 oživljavanje | da, automatski; ručno nije | `tools/revive.mjs` preko pravog servera sa simulacijama 2 i 3: pad, regrut, nastavak, ista visina na serveru, dozvola jednom. K-2 na dva telefona nije javljen |
| 8 upis | da, bez života (ugovor v3) | `bank.api.test.ts`; kod od tri cifre, tekući i prethodni minut, jedan upis po rundi. Na javnoj adresi nije proban |
| 9 panel | da | putanje podešavanja, reset, sakrivanje, spisak, izvoz, statistika; panel taska 07 šalje isti oblik (proveren iz koda) |

## Šta nasleđuju drugi

- **Taskovi 05 i 07:** njihov kod je u `main` odlukom G. Posle svojih pregleda spajaju `origin/main` u svoje grane i u `main` dodaju samo svoje ispravke.
- **Objava:** od sada iz `main`. Vraćanje: nikad na `1d894e4` ili stariji (ne ume runde ugovora v4).
- **Pre demoa:** reset događaja iz panela (probne runde `match-…`, `Proba-…`); oživljavanje uključiti u panelu; upis na štandu po želji.
- **Otvoreno:** K-2 na dva telefona; pitanje 17 (rečenica o regrutu u ugovoru, odeljak 6); tri stavke u `Deferred`.

## Registar eksperimenata

n/a — registar ovog projekta je prazan po odluci (`workflow-experiments.md`: taskovi na hakatonu se ne upisuju).
