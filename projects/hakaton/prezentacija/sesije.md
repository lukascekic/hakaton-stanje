# Pet Air sesija za slanje

*Task 09. Šalje se najviše pet logova, kroz Google formu, do 11:15. Tim bira kojih pet, a svaki rad agenta je zasebna sesija. Lead piše, a članovi dopisuju polja označena sa „·".*

## Prvo: koje naše sesije su stvarno Air sesije?

Na kartici taska 05 piše: provera planova je „rađena u Claude Code-u i u Gemini CLI-ju, a ne u Air-u". Na kartici taska 06 piše da je Gemini-jev sealed pass pokrenut u Antigravity-ju. **Ako veći deo rada nije tekao u Air-u, pet logova može da dođe samo iz onih sesija koje jesu.** Zato svako na svom laptopu (K1) upisuje u tabelu ispod da li je sesija u Air-u. Pravilo 4: tačno kažemo šta je rađeno u Air-u, a šta drugim alatom.

## Polja forme (K1 — Luka prepisuje sa forme)

| Polje | Tip (link, fajl, tekst) | Oblik i veličina fajla | Obavezno | Beleška |
|---|---|---|---|---|
| Link na GitHub | · | — | · | profil ili repo? · |
| Logovi Air sesija | · | · | · | jedan fajl po sesiji ili jedan za sve? · |
| ostala polja | · | · | · | |

Da li forma šalje potvrdu (ekran, mejl): · · Da li dozvoljava izmenu posle slanja: ·

## Pravilo izbora (iz framing diff-a i challenge-a)

Sesija ulazi ako važi sve:
(a) vođena je u Air-u i može da se izveze sa laptopa na kome je;
(b) agent je radio na igri ili doneo odluku koju igra koristi;
(c) vidi se čovek koji menja smer običnim rečima, a ne samo kapija (`continue 05`). Upisuju se broj i jedan citat;
(d) završava se proverom koja prolazi;
(e) zatvorena je pre 10:15;
(f) prošla je sken tajni (K4).

Svih pet zajedno pokazuju: pregled · usmeravanje · više agenata · poređenje rezultata.

## Kandidati

| Task | Sesija | Laptop | U Air-u? | Šta žiri vidi | Usmeravanje: broj · citat | Zatvorena | Izvezena | Sken | Bira se |
|---|---|---|---|---|---|---|---|---|---|
| 00 | lead (Claude) | Luka · | · | Tri modela nezavisno boduju iste ideje, lead spaja; tim kaže „ne sviđaju nam se" i dobija skakač | · | da | · | · | · |
| 01 | lead (Claude Fable) | Luka · | · | Dva nezavisna pogleda na arhitekturu pa odluka; GPT je samo iz ugovora napravio lažni server i uhvatio grešku u toku oživljavanja (`01` kartica, „Za demo") | · | da | · | · | · |
| 02 | lead (Claude Fable), za Janu | Luka · | · | Varijante prikaza kapija, poređenje i izbor | · | da | · | · | · |
| 04 | lead (Claude) — rezerva | Luka · | · | Tri agenta uporedo po nalozima, lead spaja; `kill -9` na serveru | · | · | · | · | · |
| 05 | lead (Claude Fable) | Luka · | · *(kartica kaže: Claude Code i Gemini CLI)* | Pregled i usmeravanje na osećaju igre; dva modela su uhvatila dve greške u planu | · | · | · | · | · |
| 06 | lead (Claude Fable, pa Opus) | kaludev · | · | Gašenje servera usred slanja rundi; 78 testova | · | · | · | · | · |
| 07 | lead (Claude Opus), za Janu | Luka · | · | Operater koji igru nije pravio radi start, promenu paketa i reset | · | · | · | · | · |
| 08 | lead (Claude Opus), za Janu | Luka · | · | Agent proverava svaki Kotlin par prevođenjem; Gemini traži protivprimer | · | · | · | · | · |

**Ne šalju se:** 03 (radi sa pristupom serveru; zamenjen žeton je ostao u zapisu) · sesije po nalozima u tasku 04 · 09 (ovaj task).

## Šta je rađeno u Air-u, a šta drugim alatom (pravilo 4) — nacrt, članovi potvrđuju

| Posao | Alat | U Air-u? |
|---|---|---|
| Sesije lead-a (Claude) | Claude Code · | · |
| Drugi model: sealed, challenge, review (Gemini) | Gemini CLI / Antigravity (kartice 05 i 06) | verovatno ne · |
| Drugi model (GPT) | Codex · | · |
| Nalozi u tasku 04 i `DIRECT nalog 06-1` | Claude Opus, Codex (Sol) · | · |
| Deep research DR-1 do DR-9 | · (veb) | ne · |
| Stanje workflow-a: kartice, odluke | git repo `hakaton-stanje` | ne |

## Izabranih pet

| # | Task | Fajl | Sken (izlazni kod) | Bezbednosni pregled | Poslato |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

Potvrda prijema forme (slika ili mejl): ·
