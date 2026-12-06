# Pet predatih Air sesija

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

## Predato (konačno)

**Luka, 2026-12-06, posle predaje:** „Konacne air sesije koje smo predali su claude 00, claude 01, claude 06, codex 06, i gemini 05".

| # | Task | Agent | Laptop | Šta se vidi |
|---|---|---|---|---|
| 1 | 00, izbor igre | Claude, lead | Luka | Tri modela nezavisno boduju iste ideje, a lead ih spaja. Tim kaže „ne sviđaju nam se", pa dobija skakača. U ovoj sesiji je najviše usmeravanja. |
| 2 | 01, arhitektura | Claude, lead | Luka | Lead poredi dva nezavisna pogleda na arhitekturu i nalaze drugog modela, a tim odlučuje. |
| 3 | 06, server i sala | Claude, lead (Fable 5.2, pa Opus 5.5 u istoj sesiji) | kaludev | Server koji izdrži gašenje usred slanja rundi; lead obrađuje nalaze drugog modela. |
| 4 | 06, server i sala | Codex (GPT Sol), drugi model | kaludev | Proverava server koji nije pisao. |
| 5 | 05, igra | Gemini (Neon), `review 05` | Luka | U prvom krugu pregleda nalazi 2 high, 2 medium, 2 low i 4 pala adversarial testa; lead sve primenjuje. |

Sesije 3 i 4 su dve strane istog taska: agent koji gradi i agent koji proverava.

Sken tajni (10:20, Lukin laptop): sesije 1, 2 i 5 su bez nalaza. Sesije 3 i 4 su sa kaludev-ovog laptopa, i lead ih nije skenirao.

Plan pre predaje (10:25) bio je 00 Claude, 01 Claude, 01 GPT, 05 Claude i 05 Gemini. Tim je na predaji zamenio 01 GPT i 05 Claude sesijama taska 06.

Potvrda prijema forme (slika ili mejl): ·
