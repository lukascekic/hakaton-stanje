# Tasks — hakaton

Izvor istine za status zadataka. `PORTFOLIO.md` se generiše iz ovog fajla — ne uređuje se ručno.

| id | naziv | tip | status | oznaka | čeka na | dira | čeka Luku od |
|---|---|---|---|---|---|---|---|
| 00 | init | research/decision | closed | Deep | — (graf odobren 2026-12-05 23:58). Vodi: Luka | `<state>/tasks/`, `TASKS.md`, `decisions.md`, `research/` | — |
| 01 | arhitektura | research/decision | confirm | Deep | krug 3: `confirm 01, poziv A`, pa `confirm 01, poziv B` → GPT (Astra), nad granom `task/01-arhitektura`, `8fab0e2`; zatim `apply 01` → Claude (Fable). Lukina odluka E: da li `sealed 04` kreće uporedo. Vodi: Luka | `docs/arhitektura.md` i `docs/ugovor.md` u repou `hakaton`; `<state>/decisions.md` | 2026-12-06 02:08 |
| 02 | dizajn | research/decision | review | Deep | `review 02` → Gemini (Neon), nad granom `task/02-dizajn`, `8cf98da` (grana je sada na `096c80b`: promenjena je samo stranica za probu); uporedo proba čitanja tima na 4 s, izbor varijante i odgovor o imenu; zatim `apply 02` → Claude (Fable). Vodi: Jana; Claude sesiju drži Luka | `docs/dizajn.md` i `design/` u repou `hakaton` | 2026-12-06 02:04 |
| 03 | server | software | izrada, faza 1 | Deep | kaludev: zamena žetona, merenje preko mobilnih podataka, kill test; zatim `continue 03` → Claude (Fable). `https://hakaton.autoservisx.rs` radi; K0b prošao, K1 čeka. Vodi: kaludev | `deploy/` u repou `hakaton`; sam server (van repoa) | 2026-12-06 02:30 |
| 04 | najtanji-put | software | intake | — | kad su taskovi 01 i 03 zatvoreni; zatim `sealed 04` → oba modela. Vodi: Luka | kostur repoa `hakaton`: `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `nalozi/`, koren (README, podešavanja) | — |
| 05 | igra | software | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 05` → oba modela. Vodi: Luka | `sim/`, `client/src/game/`, `client/src/ui/` | — |
| 06 | server-i-sala | software | intake | — | kad je task 01 zatvoren (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 06` → oba modela. Vodi: kaludev | `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js` | — |
| 07 | ipad-i-operater | software | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 07` → oba modela. Vodi: Jana | `tablet/`, `operator/` | — |
| 08 | sadrzaj | other | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass može i ranije, čim je graf odobren, jer izbor parova ne zavisi od formata); zatim `sealed 08` → oba modela. Vodi: Jana | `content/` | — |
| 09 | demo | other | intake | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 09` → oba modela. Vodi: Luka | `<state>/prezentacija/` | 2026-12-05 23:58 |
