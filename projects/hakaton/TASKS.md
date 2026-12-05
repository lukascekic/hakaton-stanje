# Tasks — hakaton

Izvor istine za status zadataka. `PORTFOLIO.md` se generiše iz ovog fajla — ne uređuje se ručno.

| id | naziv | tip | status | oznaka | čeka na | dira | čeka Luku od |
|---|---|---|---|---|---|---|---|
| 00 | init | research/decision | closed | Deep | — (graf odobren 2026-12-05 23:58). Vodi: Luka | `<state>/tasks/`, `TASKS.md`, `decisions.md`, `research/` | — |
| 01 | arhitektura | research/decision | building | Deep | `recommend 01` → Claude (Fable) i GPT (Astra), uporedo; zatim `continue 01` → Claude (Fable). Lukina odluka o stack-u (Kotlin ili TypeScript) je otvorena. Vodi: Luka | `docs/arhitektura.md` i `docs/ugovor.md` u repou `hakaton`; `<state>/decisions.md` | 2026-12-06 00:42 |
| 02 | dizajn | research/decision | revealed | Deep | odobrenje okvira i odgovore na pitanja sa kartice; zatim `continue 02` → Claude (Fable). Vodi: Jana; Claude sesiju drži Luka, drugi model je Gemini (Neon) | `docs/dizajn.md` i `design/` u repou `hakaton` | 2026-12-06 00:37 |
| 03 | server | software | plan | Deep | `challenge 03` i `falsify 03` → GPT (Sol), i kaludev-ovo čitanje servera (K0); zatim `continue 03` → Claude (Fable). Vodi: kaludev | `deploy/` u repou `hakaton`; sam server (van repoa) | 2026-12-06 00:46 |
| 04 | najtanji-put | software | intake | — | kad su taskovi 01 i 03 zatvoreni; zatim `sealed 04` → oba modela. Vodi: Luka | kostur repoa `hakaton`: `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `nalozi/`, koren (README, podešavanja) | — |
| 05 | igra | software | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 05` → oba modela. Vodi: Luka | `sim/`, `client/src/game/`, `client/src/ui/` | — |
| 06 | server-i-sala | software | intake | — | kad je task 01 zatvoren (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 06` → oba modela. Vodi: kaludev | `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js` | — |
| 07 | ipad-i-operater | software | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 07` → oba modela. Vodi: Jana | `tablet/`, `operator/` | — |
| 08 | sadrzaj | other | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass može i ranije, čim je graf odobren, jer izbor parova ne zavisi od formata); zatim `sealed 08` → oba modela. Vodi: Jana | `content/` | — |
| 09 | demo | other | intake | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 09` → oba modela. Vodi: Luka | `<state>/prezentacija/` | 2026-12-05 23:58 |
