# Pet Air sesija za slanje

*Task 09. Šalje se najviše pet logova, kroz Google formu, do 11:15. Tim bira kojih pet, a svaki rad agenta je zasebna sesija. Lead piše, a članovi dopisuju polja označena sa „·".*

## Sesije su u Air-u

Luka, 2026-12-06 oko 07:09: „sve sesije su u air-u (kroz terminale, sto je dozvoljeno i ziri nam je rekao kako cuvamo logove sesija)". Agenti rade u terminalima unutar Air-a, a log se čuva onako kako je rekao žiri.

## Polja forme (K1, Luka, 07:09)

| Polje | Šta traži |
|---|---|
| GitHub | **link na repo** (jedan): `hakaton-jetbrains-2026`; repo stanja je u njegovom README-u |
| Logovi sesija | **do 5 fajlova**, bez ograničenja oblika |

Ostaje da se proveri na formi: **najveća dozvoljena veličina fajla** (log taska 02 ima 25 MB, a log taska 00 11,7 MB) · da li forma šalje potvrdu · da li dozvoljava izmenu posle slanja.

## Pravilo izbora (iz framing diff-a i challenge-a)

Sesija ulazi ako važi sve:
(a) log može da se sačuva onako kako je rekao žiri, sa laptopa na kome je sesija;
(b) agent je radio na igri ili doneo odluku koju igra koristi;
(c) vidi se čovek koji menja smer običnim rečima, a ne samo kapija (`continue 05`). Upisuju se broj i jedan citat;
(d) završava se proverom koja prolazi;
(e) zatvorena je pre 10:15;
(f) prošla je sken tajni (K4);
(g) staje u najveću veličinu fajla koju forma prima.

Svih pet zajedno pokazuju: pregled · usmeravanje · više agenata · poređenje rezultata.

## Kandidati

*Brojevi su iz logova Claude sesija na Lukinom laptopu (`~/.claude/projects/C--Users-Luka-hakaton`, 07:12). „Poruke" su poruke člana u sesiji. „Usmeravanje" su poruke koje posle kapije imaju bar šest reči, pa nisu samo kapija ili „da". To je gruba mera: citat se upisuje pri izboru.*

| Task | Sesija (početak ID-a) | Laptop | Vreme | Veličina | Poruke · usmeravanje | Šta žiri vidi | Zatvorena | Predlog |
|---|---|---|---|---|---|---|---|---|
| 00 | lead, Claude (`3da8f899`) | Luka | 12-05 11:01–00:15 | 11,7 MB | 28 · 23 | Tri modela nezavisno boduju iste ideje, a lead ih spaja; tim kaže „ne sviđaju nam se" i dobija skakač. Najviše usmeravanja. | da | **da** — usmeravanje, poređenje |
| 01 | lead, Claude Fable (`681ddaee`) | Luka | 12-05 23:00–03:02 | 7,6 MB | 13 · 7 | Dva nezavisna pogleda na arhitekturu, pa odluka; GPT je samo iz ugovora napravio lažni server i uhvatio grešku u toku oživljavanja | da | **da** — poređenje dva agenta, uhvaćena greška |
| 02 | lead, Claude Fable, za Janu (`811f7286`) | Luka | 12-05 23:11–04:38 | 25,0 MB | 12 · 9 | Varijante prikaza kapija, poređenje i izbor | da | rezerva (veličina) |
| 04 | lead, Claude (`ab4f5a29`) | Luka | 12-06 01:28–05:25 | 6,7 MB | 8 · 7 | Tri agenta uporedo, svaki na svom delu (nalozi, worktree-i), lead spaja i proverava; `kill -9` na serveru. Merilo izričito daje bonus za „different agents on different parts". | da (06:30) | **da** — više agenata na različitim delovima |
| 05 | lead, Claude Fable (`282da60e`) | Luka | od 12-06 03:47 | 3,6 MB+ | 7 · 4 | Rad na samoj igri; dva modela su uhvatila dve greške u planu; pregled i usmeravanje na osećaju igre | ne (izrada traje) | **da**, ako se zatvori do 10:15 |
| 06 | lead, Claude Fable pa Opus | kaludev | · | · | · | Gašenje servera usred slanja rundi; 78 testova | ne | **da** — otpornost; kaludev izvozi |
| 07 | lead, Claude Opus, za Janu (`85dcaca6`) | Luka | od 12-06 03:48 | 8,2 MB | 5 · 4 | Operater koji igru nije pravio radi start, promenu paketa i reset | ne | rezerva |
| 08 | lead, Claude Opus, za Janu (`46dd0267`) | Luka | od 12-06 02:12 | 5,5 MB | 7 · 4 | Agent proverava svaki Kotlin par prevođenjem; Gemini traži protivprimer | ne | rezerva (prva ako 05 kasni) |

**Privremeni izbor lead-a:** 00 · 01 · 04 · 05 · 06. Zajedno pokrivaju usmeravanje (00), poređenje dva agenta (01), više agenata na različitim delovima (04), rad na igri sa pregledom (05) i otpornost servera (06). Rezerve su 08, pa 02. Konačan izbor je na K4, posle skena; tada se upisuju i citati.

**Ne šalju se:** 03 (radi sa pristupom serveru; zamenjen žeton je ostao u zapisu) · sesije po nalozima u tasku 04 · 09 (ovaj task).

## Šta je rađeno u Air-u, a šta drugim alatom (pravilo 4)

| Posao | Alat | U Air-u? |
|---|---|---|
| Sesije lead-a (Claude) | Claude Code, u terminalu u Air-u | da (Luka, 07:09) |
| Drugi model: sealed, challenge, review (Gemini) | Gemini CLI / Antigravity, u terminalu u Air-u | da (Luka, 07:09) |
| Drugi model (GPT) i `DIRECT nalog 06-1` | Codex, u terminalu u Air-u | da (Luka, 07:09) |
| Deep research DR-1 do DR-9 | veb · | · (potvrditi) |
| Stanje workflow-a: kartice, odluke | git repo `hakaton-stanje` | ne (to su fajlovi, a ne agent) |

## Izabranih pet

| # | Task | Fajl | Sken (izlazni kod) | Bezbednosni pregled | Poslato |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

Potvrda prijema forme (slika ili mejl): ·
