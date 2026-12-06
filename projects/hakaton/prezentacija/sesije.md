# Pet Air sesija za slanje

*Task 09. Šalje se najviše pet logova, kroz Google formu, do 11:15. Tim bira kojih pet, a svaki rad agenta je zasebna sesija. Lead piše, a članovi dopisuju polja označena sa „·".*

## Sesije su u Air-u

Luka, 2026-12-06 oko 07:09: „sve sesije su u air-u (kroz terminale, sto je dozvoljeno i ziri nam je rekao kako cuvamo logove sesija)". Agenti rade u terminalima unutar Air-a, a log se čuva onako kako je rekao žiri.

## Polja forme (K1, Luka, 07:09)

| Polje | Šta traži |
|---|---|
| GitHub | **link na repo** (jedan): `hakaton-jetbrains-2026`; repo stanja je u njegovom README-u |
| Logovi sesija | **do 5 fajlova**, bez ograničenja oblika |

**Najviše 100 MB po fajlu** (Luka, 07:19), pa svi kandidati staju; najveći je 02, sa 25 MB. Ostaje da se vidi pri slanju: da li forma šalje potvrdu i da li dozvoljava izmenu.

**Jedna sesija je jedan agent** (Luka, 07:19). Sesija taska 04 je zato 3 fajla, pa troši 3 od 5 mesta.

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

**Dva načina da se popuni pet mesta** (posle Lukine reči da je 04 tri fajla):

| | Fajlovi | Šta dobijamo | Šta gubimo |
|---|---|---|---|
| **A (preporuka)** | 04 (3) · 05 · 00 | Bonus za „different agents on different parts" stoji u tri fajla koja se vide; 05 je rad na samoj igri sa pregledom; 00 ima najviše usmeravanja (23 poruke) i poređenje tri modela | 01 (poređenje dva agenta) i 06 (server). Otpornost servera se ionako vidi uživo, u segmentu 5 |
| B | 00 · 01 · 05 · 06 · 08 | Pet različitih taskova; pregled i usmeravanje u svakom | Bonus za više agenata se vidi samo kao poređenje unutar sesije lead-a, a ne kao zasebni agenti |

Zašto A: osnovica merila je „agenti su radili stvaran posao na igri, a mi smo ih pregledali i usmeravali", i to pokrivaju 05, 00 i lead 04. Dodatak su „multi-agent workflows", i njega A pokazuje sa tri fajla, a B ne pokazuje nijednim. Konačan izbor je na K4, posle skena; tada se upisuju i citati.

**Ne šalju se:** 03 (radi sa pristupom serveru; zamenjen žeton je ostao u zapisu) · sesije po nalozima u tasku 04 · 09 (ovaj task).

## Šta je rađeno u Air-u, a šta drugim alatom (pravilo 4)

| Posao | Alat | U Air-u? |
|---|---|---|
| Sesije lead-a (Claude) | Claude Code, u terminalu u Air-u | da (Luka, 07:09) |
| Drugi model: sealed, challenge, review (Gemini) | Gemini CLI / Antigravity, u terminalu u Air-u | da (Luka, 07:09) |
| Drugi model (GPT) i `DIRECT nalog 06-1` | Codex, u terminalu u Air-u | da (Luka, 07:09) |
| Deep research DR-1 do DR-9 | veb · | · (potvrditi) |
| Stanje workflow-a: kartice, odluke | git repo `hakaton-stanje` | ne (to su fajlovi, a ne agent) |

## Komande za K4 (sken onoga što se šalje)

1. **Pet fajlova u jedan folder** na Lukinom laptopu, na primer `predaja-logovi/`, van oba repoa.
2. **Sken** (iz repoa koda, na `main`): `node deploy/scan-secrets.mjs --repo <putanja do hakaton-stanje> <putanja do predaja-logovi>`. Prolaz je izlazni kod 0. Skripta ne ispisuje vrednosti.
3. **Dopunska pretraga** (ispisuje samo imena fajlova): `grep -rlE "HAKATON_SSH=|X-Display-Key|#k=" predaja-logovi/`. Prolaz je kad ništa ne ispiše.
4. **Stvarne vrednosti, kod kaludev-a** (on je vlasnik servera; vrednosti ostaju u cevi, a ispisuju se samo imena fajlova):
   `grep -rlF -f <( { ssh <server> "sed -n 's/^[A-Z_]*=//p' /srv/hakaton/.env"; sed -n 's/^HAKATON_SSH=//p' deploy/local.env; } | grep -v '^$' ) <folder sa pet fajlova>`
   Prolaz je kad ništa ne ispiše. Isto se pušta i nad oba repoa (`git log --all -p | grep -cF -f …` treba da da 0).
5. Ishod svakog koraka ide u tabelu ispod i na K4 u `task.md`.

## Izabranih pet

**Izbor (Luka, pre 08:00):** „obavezno ide task 00 claude, task 01 claude i gpt (ovde se donose odluke vezane za arhitekturu i pokazuje se rad agenata zajedno) i ostaju nam jos dve sesije, tu moze jedan task." To menja preporuku A iz tabele iznad. Za preostala dva mesta lead predlaže task 05 (kartica, 10:25); 4 i 5 važe tek kad Luka potvrdi.

Folder: `C:\Users\Luka\predaja-logovi\`, na Lukinom laptopu, van oba repoa. Fajl taska 05 se kopira ponovo neposredno pre slanja, jer sesija još raste.

| # | Task | Fajl u folderu | Izvor | Veličina | Sken, 10:20 | Bezbednosni pregled | Poslato |
|---|---|---|---|---|---|---|---|
| 1 | 00, Claude lead | `00-claude-lead.jsonl` | `~/.claude/projects/C--Users-Luka-hakaton/3da8f899-….jsonl` | 12,0 MB | bez nalaza | · | |
| 2 | 01, Claude lead | `01-claude-lead.jsonl` | `~/.claude/projects/C--Users-Luka-hakaton/681ddaee-….jsonl` | 7,8 MB | bez nalaza | · | |
| 3 | 01, GPT (Codex) | `01-gpt-codex.jsonl` | `~/.codex/sessions/2026/12/06/rollout-2026-12-06T00-00-53-01a24870-….jsonl`: sealed, recommend, falsify, review A i confirm A | 2,8 MB | bez nalaza | · | |
| 4 | 05, Claude lead *(predlog)* | `05-claude-lead.jsonl` | `~/.claude/projects/C--Users-Luka-hakaton/282da60e-….jsonl` | 10,5 MB (10:19) | bez nalaza | · | |
| 5 | 05, Gemini `review 05` *(predlog)* | `05-gemini-review.jsonl` | `~/.gemini/antigravity-acp/brain/f8e6d443-…/.system_generated/logs/transcript_full.jsonl`, od 07:34 | 0,45 MB | bez nalaza | · | |

Rezerva za mesto 5: Gemini `DIRECT nalog 05-4` (`brain/6e3ce9f7-…`, od 07:33).

Potvrda prijema forme (slika ili mejl): ·
