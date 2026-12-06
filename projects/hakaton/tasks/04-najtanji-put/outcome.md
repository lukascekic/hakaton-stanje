# Outcome — 04-najtanji-put

*Popunio lead, Claude (Opus 5.5), pri zatvaranju 2026-12-06 06:30. Kod je u `main`, `97ea51e`.*

```
Oznaka i okidači koji su okinuli: Deep — ugovor u upotrebi i veliki domet · istovremeni zahtevi i stanje koje preživljava restart · slab oracle i kasni signal · bezbednost u uskom obliku (`EVENT_SECRET`, ključ prikaza, nadimak kao tekst). Svi u oba sealed pass-a.
Elementi izvršeni: sealed (Claude Fable, Gemini) · Lukino odobrenje okvira (03:34) · plan · `challenge` (Gemini) · `falsify` u zasebnom pozivu (Gemini) · checkpoint-i K-A, K-B, K-C, C1 · review sa fokusom ugovor i invarijante (poziv A) i bezbednost i ispravnost podataka (poziv B), u zasebnim pozivima · `confirm` · provera da se nalozi mogu izvršiti (komande na kosturu, pa tri izvršenja) · provere 2 i 3 (`tools/match`, `tools/kill`) piše lead, a server izvršilac naloga; testovi otkaza od reviewer-a · kapija puštanja kroz Lukine odgovore 5, 7 i 9.
Elementi n/a: `recommend` (nijedan pass ne imenuje više razumnih alternativa) · unakrsno ispitivanje (nema materijalnog neslaganja) · deep research · rani prototip vođenja palcem (Lukina odluka, 03:34, odgovor 6: bez formalnog merenja).
Start / kraj: `sealed 04` 02:29 · zatvoren 06:30 (graf je predviđao 04:00; zavisnosti 01 i 03 su se zatvorile u 02:40 i 04:22).
Pozivi modela i broj review krugova: Claude — sealed, reveal, continue ×3, apply ×2 (Fable do 04:05, zatim Opus 5.5, jer Luka nema više reseta limita) i tri pod-agenta Opus za naloge. Gemini — sealed, challenge, falsify, review A, review B, confirm. GPT — 0 (blizu limita). Review krugova: 2 (krug 1 sa dva poziva, krug 2 `confirm` čist).
Lukine intervencije (broj): 8 poruka (kapije sa odgovorima, odluke A i B, pitanja 1–16, potvrda bloka iz taska 02).
Ko je prvi našao svaki blocker/high (faza): pre izrade — Gemini `challenge`: sedam high (N1–N6: polja za objavu, `PUBLIC_URL`, interfejs `client/src/net/`, kontejner i kopije, I7 i ključ prikaza, obim ugovora) i `falsify`: šest scenarija. Posle izrade — Gemini review: B1/A2 (`hour_final` u `onRequest`) i B2/A1 (presečen 2xx briše rundu na telefonu), oba high, oba nađena u oba poziva nezavisno.
False positive-i: 0 materijalnih. Kod dva nalaza falsifier-a osporen je razlog (zabrana `/` u `sim/`, CRLF i otisak paketa), a mera je zadržana.
Review izazvao prepravku → confirmation našao regresiju? (da/ne): ne.
Escaped defect posle zatvaranja: (upisuje se kasnije, ako se pojavi)
```

## Kriterijumi

| # | Ishod | Dokaz |
|---|---|---|
| 1 | da | Tim je igrao sa svojih telefona na `https://hakaton.autoservisx.rs` (Luka, 06:20). Objava K-B: `/healthz` vraća `93daa82` |
| 2 | da, uz suženu tvrdnju | `tools/match`: 20 od 20 rundi (Chromium i WebKit, jedna od 36.000 koraka i 6000 poteza) i obe kontrole, lokalno i na javnoj adresi. Put pravog klijenta: igra tima na javnoj adresi. Brojač neslaganja na panelu nije pročitan; predato tasku 06 |
| 3 | da, lokalno | `tools/kill --local` nad `97ea51e`: prava runda na stranici za iPad posle tri `kill -9`, i proba sa `FAULT_EXIT_AFTER_COMMIT` (isti ishod, jedna runda), u kontejneru sa ograničenjima servera. Na serveru: predato tasku 06 (blok na dnu `task.md`) |
| 4 | da | Kod sprovodi ugovor, verzija 3; tabela „Rez po odeljku ugovora" u planu; dva poziva pregleda i `confirm` bez otvorenog nalaza. Izmene ugovora su u dnevniku izmena i u `decisions.md` |
| 5 | da | `npm install`, `npm start` u `README.md`; izgrađen server bez ijednog podešavanja služi igru, iPad, panel i `/healthz` na jednom portu (06:25) |
| 6 | da, proba tima | Troje je igralo; utisak „odličan" (Luka, 06:20). Stranci nisu probali; to nije uslov |

## Šta nasleđuju taskovi 05, 06 i 07

- Kod je u `main` (`97ea51e`). Ugovor, verzija 3; `contract/`; interfejs `client/src/net/` sa dopunama za task 06.
- Task 05: igrač koji ne vodi Kodee-ja odskače večno, pa runda ne mora da se završi; kraj donose roj i brzina. Ime igre („Kodee Jump", task 02) još nije u ekranima.
- Task 06: nova objava `main`, `kill -9` na serveru i brojač neslaganja (blok na dnu `task.md`); dva niska nalaza u „Deferred".

## Za demo (pravilo 4)

Lead i tri pod-agenta su Claude, u jednoj sesiji na Lukinom laptopu; Gemini je radio sealed, challenge, falsify, review i confirm. Da li je ta sesija tekla u Air-u, zna Luka; lead to nije proverio. Primer za deo o Air-u: Gemini-jev review je našao da telefon briše rundu kad se odgovor preseče, i napisao test koji to dokazuje; ispravka je u `fec7dd0`.
