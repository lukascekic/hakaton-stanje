# Tasks — hakaton

Izvor istine za status zadataka. `PORTFOLIO.md` se generiše iz ovog fajla — ne uređuje se ručno.

| id | naziv | tip | status | oznaka | čeka na | dira | čeka Luku od |
|---|---|---|---|---|---|---|---|
| 00 | init | research/decision | closed | Deep | — (graf odobren 2026-12-05 23:58). Vodi: Luka | `<state>/tasks/`, `TASKS.md`, `decisions.md`, `research/` | — |
| 01 | arhitektura | research/decision | closed | Deep | — (zatvoren 2026-12-06 02:40, Lukinom odlukom `krug 3: stani`; `docs/arhitektura.md` i `docs/ugovor.md` su u `main`, commit `0b82a61`; prihvaćen rizik je u `Deferred` taska). Vodi: Luka | `docs/arhitektura.md` i `docs/ugovor.md` u repou `hakaton`; `<state>/decisions.md` | — |
| 02 | dizajn | research/decision | review, krug 2 | Deep | `confirm 02` → Gemini (Neon), nad granom `task/02-dizajn`, `5d9e59b`; zatim `apply 02` → Claude (Fable). Luka je izabrao izgled JetBrains IDE-a i kapije kroz koje se prolazi; izgled je prenet na sve ekrane i pravila. Vodi: Jana; Claude sesiju drži Luka | `docs/dizajn.md` i `design/` u repou `hakaton` | — |
| 03 | server | software | review, krug 2 | Deep | `confirm 03` → GPT (Sol); zatim `apply 03` → Claude (Fable). Ispravljeni alati rade na serveru (`1157aae`). Od kaludev-a: vežba `restore-data`. `https://hakaton.autoservisx.rs` radi; adresa može tasku 04. Vodi: kaludev | `deploy/` u repou `hakaton`; sam server (van repoa) | 2026-12-06 03:36 |
| 04 | najtanji-put | software | reveal | Deep | Luka: odobrenje okvira (odluka A), tri izmene ugovora (odluka B) i pitanja 2 i 5 do 13 na kartici; zatim `continue 04` → Claude (Fable). Sealed pass-ovi: Claude i Gemini. Vodi: Luka | kostur repoa `hakaton`: `sim/`, `client/`, `server/`, `tablet/`, `operator/`, `nalozi/`, koren (README, podešavanja) | 2026-12-06 02:44 |
| 05 | igra | software | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 05` → oba modela. Vodi: Luka | `sim/`, `client/src/game/`, `client/src/ui/` | — |
| 06 | server-i-sala | software | reveal | Deep | kaludev: odobrenje okvira (odluka A), bezbednost (B), red i sečenje (C) na kartici; Luka: pitanja 2 i 8 sa kartice i pitanje 7 sa kartice taska 04; zatim `continue 06` → Claude (Opus). `reveal 06` je radio Fable 5.2 kod kaludev-a. Sealed pass-ovi: Claude i Gemini. Izrada servera čeka kostur taska 04; po računu do 09:00 staje faza 1. Vodi: kaludev | `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js` | 2026-12-06 03:40 |
| 07 | ipad-i-operater | software | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass i `reveal` idu dok traje task 04; izrada čeka da se 04 zatvori); zatim `sealed 07` → oba modela. Vodi: Jana | `tablet/`, `operator/` | — |
| 08 | sadrzaj | other | intake | — | kad su taskovi 01 i 02 zatvoreni (sealed pass može i ranije, čim je graf odobren, jer izbor parova ne zavisi od formata); zatim `sealed 08` → oba modela. Vodi: Jana | `content/` | — |
| 09 | demo | other | intake | — | kad je graf odobren (`Odobrenje grafa:` u `00-init/task.md`); zatim `sealed 09` → oba modela. Vodi: Luka | `<state>/prezentacija/` | 2026-12-05 23:58 |
