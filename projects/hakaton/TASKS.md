# Tasks — hakaton

Izvor istine za status zadataka. `PORTFOLIO.md` se generiše iz ovog fajla — ne uređuje se ručno.

| id | naziv | tip | status | oznaka | čeka na | dira | čeka Luku od |
|---|---|---|---|---|---|---|---|
| 00 | init | research/decision | review | Deep | `review 00` → GPT (Astra): pregled grafa, verzija 2; zatim `apply 00` → Claude (Fable). Vodi: Luka | `<state>/tasks/`, `TASKS.md`, `decisions.md`, `research/` | 2026-12-05 23:38 |
| 01 | arhitektura | research/decision | čeka odobrenje grafa | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 01` → oba modela. Vodi: Luka | `docs/arhitektura.md` i `docs/ugovor.md` u repou `hakaton`; `<state>/decisions.md` | — |
| 02 | dizajn | research/decision | čeka odobrenje grafa | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 02` → oba modela. Vodi: Jana | `docs/dizajn.md` i `design/` u repou `hakaton` | — |
| 03 | server | software | čeka odobrenje grafa | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 03` → oba modela. Vodi: kaludev | `deploy/` u repou `hakaton`; sam server (van repoa) | — |
| 04 | najtanji-put | software | čeka odobrenje grafa | — | kad su taskovi 01 i 03 zatvoreni; zatim `sealed 04` → oba modela. Vodi: Luka | kostur repoa `hakaton`: `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `content/`, `nalozi/`, koren (README, podešavanja) | — |
| 05 | igra | software | čeka odobrenje grafa | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 05` → oba modela. Vodi: Luka | `sim/`, `client/src/game/`, `client/src/ui/` | — |
| 06 | server-i-sala | software | čeka odobrenje grafa | — | kad je task 01 zatvoren (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 06` → oba modela. Vodi: kaludev | `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js` | — |
| 07 | ipad-i-operater | software | čeka odobrenje grafa | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 07` → oba modela. Vodi: Jana | `tablet/`, `operator/` | — |
| 08 | sadrzaj | other | čeka odobrenje grafa | — | kad su taskovi 01 i 02 zatvoreni (sealed pass može i ranije, čim je graf odobren, jer izbor parova ne zavisi od formata); zatim `sealed 08` → oba modela. Vodi: Jana | `content/` | — |
| 09 | demo | other | čeka odobrenje grafa | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 09` → oba modela. Vodi: Luka | `<state>/prezentacija/` | — |
