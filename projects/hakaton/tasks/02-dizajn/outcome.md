# Outcome — 02-dizajn

*Popunjava lead pri zatvaranju. Od Luke se ništa ne traži.*

```
Oznaka i okidači koji su okinuli: Deep — slab oracle, kasni signal i zavisnost od korisnika; više razumnih alternativa; veliki domet; spoljno znanje.
Elementi izvršeni: sealed pass (Claude, Gemini) · odobrenje okvira · ciljana provera izvora (slabo: pretraga, sažeci) · checkpoint-i C1 i C2 · rani prototip (stranica za probu, delom) · pregled sa fokusom na ugovore, tri kruga · provera da 05, 07 i 08 mogu doslovno da rade po dokumentu · šest zapisa u decisions.md.
Elementi n/a: falsifier (uslov nije aktiviran) · plan i challenge (isporuka je pravljena odjednom) · unakrsno ispitivanje (nije bilo neslaganja) · deep research · teach-back. `recommend 02` nije izveden kao kapija: Luka je tri od četiri teme odlučio sam, a četvrtu su rešile tri varijante i proba.
Start / kraj: 2026-12-06 00:14 (sealed) / 04:41 (spojeno u main, e9f4f8b).
Pozivi modela i broj review krugova: Claude Fable 5.2 (lead do 04:05) i Claude Opus 5.5 (lead od 04:05), uz šest fork agenata za skice; Gemini (Neon) umesto GPT-a: sealed pass i tri kruga pregleda (review, confirm, confirm).
Lukine intervencije (broj): 9 — odgovori uz continue (01:05), proba prebrza (01:56), proba duža (02:00), izbor C i proba meri pamćenje (02:25), primedbe na izgled i ime (02:55), prihvaćene preporuke za izgled (03:10), primedbe na štand i telefon i dodatni život (04:05), dva odgovora o životu i kuli (04:08), beleške za 04 i 06 (04:29).
Ko je prvi našao svaki blocker/high (faza): sva četiri high nalaza (tok pada i oživljavanja, SimConfig i pravila simulacije, panel operatera, ekran štanda) našao je Gemini u krugu 1. Uzrok kod tri od njih je noviji nacrt ugovora taska 01, koji lead nije ponovo pročitao. Lukine primedbe su pokrenule najveću prepravku: izgled (generičan, bez pravog Kodee-ja) i dodatni život koji je stigao iz taska 00 neprovereno.
False positive-i: nema.
Review izazvao prepravku → confirmation našao regresiju? (da/ne): ne.
Escaped defect posle zatvaranja: (upisuje se kasnije, ako se pojavi)
```

**Kriterijumi:**

| # | Ishod |
|---|---|
| 1 | da — `docs/dizajn.md` pokriva svih osam pitanja |
| 2 | da — `design/tuning.json`, proveren skriptom `design/check-tuning.mjs` |
| 3 | da — tri varijante kao slike u stvarnoj veličini; tim je izabrao C, razlog je upisan |
| 4 | izmenjen Lukinom odlukom — proba od jedne sekunde zamenjena dužom; ishod je reč tima bez brojeva; čitanje u brzini prelazi u task 05 (Deferred, C2) |
| 5 | da — svi ekrani 360×640, štand 1024×768 i 1440×900 |
| 6 | da — `docs/dizajn.md`, odeljak 9 |
| 7 | da, uz rizik — Kodee i logo su zvanični fajlovi; ime „Kodee Jump" zvuči kao „Doodle Jump", a Luka ga je zadržao znajući to |
| 8 | da — Jana i kaludev su videli varijantu C i ime (prenosi Luka) |
