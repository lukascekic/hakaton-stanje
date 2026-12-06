# Gemini pass — 08-sadrzaj

**Do roka:** 8 h 42 min (nedelja, 2026-12-06 12:00; granica Faze 1 je 05:30 — za 2 h 12 min).
*Lokalno provereno pre pisanja pass-a:* `docs/ugovor.md` je zatvoren (`0b82a61`, odeljak 9 zaključava format paketa). Task 02 je u krugu 2 pregleda (`origin/task/02-dizajn`, odeljci 3 i 9 su još nacrt). Na ovom računaru je instaliran `IntelliJ IDEA 2026.2.3` sa ugrađenim `kotlinc.bat` i `jbr\bin\java.exe`, ali ni `kotlinc` ni `java` nisu u sistemskom `PATH`-u.

## Sealed pass — 08

Odluke koje vidim:
1. **Jezik tekstova u paketima (`lang`, `why`, `ask`):** U `docs/ugovor.md` primer koristi `"lang": "sr"`, dok `08-sadrzaj` (Non-goals) i `00-init` propisuju da je UI na engleskom (nacrt `docs/dizajn.md`, odeljak 9, predlaže engleski). Potrebna je izričita odluka da ekrani na kraju runde ne mešaju jezike.
2. **Izbor parova i zamki u okviru strogih ograničenja prikaza i tačnosti pred JetBrains-om:**
   - Nacrt 10 Kotlin parova iz `00-init/task.md` ima parove koji krše ograničenja iz `docs/ugovor.md` i nacrta `docs/dizajn.md` (npr. čip `suspend` ima 7 znakova, `fun T.f()` 9 znakova, a granica je 6; `==` se ponavlja kao i neprijatelj i rešenje; zamke koje se razlikuju u jednom znaku, poput `?.` i `?:`, nacrt dizajna ograničava na najviše dva para).
   - Neke formulacije iz nacrta nose rizik tehničke netačnosti pred autorima Kotlina (npr. `val` je read-only referenca, ne duboka nepromenljivost; `suspend` sam po sebi ne odblokira blokirajuću nit bez odgovarajućeg dispatcher-a; nijedna formulacija ne sme tvrditi da Java nešto ne ume — kriterijum 4).
   - Svaki Kotlin par po kriterijumu 1 mora imati tačno 2 zamke (čime zadovoljava i granicu od najmanje 4 para za režim tri kapije).
3. **Način dokazivanja „pre" i „posle" fajlova u `content/kotlin/proof/` (kriterijumi 2 i 3):** Kotlin parovi mešaju runtime bagove (npr. `NullPointerException`, `ClassCastException`, nezatvoren resurs) i compile-time zaštite (npr. iscrpan `when` nad `sealed`, zabrana ponovne dodele `val`, non-null tipovi). Potrebno je odlučiti kako skripta proverava obe vrste (npr. očekivani runtime pad / pogrešan ishod ili compile-time greška u „pre" / na zamci, naspram čistog prevođenja i prolaza u „posle") i kako automatski pronalazi `kotlinc` i `java` iz IntelliJ instalacije kada nisu u `PATH`-u.
4. **Raskorak u vremenu sa taskovima 02 i 05:** Task 02 još nije zatvoren (čeka Lukin izbor izgleda u krugu 2, što može promeniti širinu kapija ili spisak `enemy.icon`), a task 05 još ne postoji dok Faza 1 ima cilj 05:30. Potrebno je odlučiti da li se Faza 1 radi odmah po zaključanom `docs/ugovor.md` i nacrtu `docs/dizajn.md` uz automatski JSON validator, a kriterijum 5 (stvarno učitavanje u igri) potvrđuje čim task 04/05 bude dostupan.
5. **Obim i zavisnosti Faze 2 („agenti i Air"):** U redu sečenja iz `00-init/task.md`, ovaj paket se seče pre sloja za salu. Nacrt `docs/dizajn.md` predviđa čip-sličice za Air (`eye`, `split`, `plan`, `test`, `branch`, `two`) koje još nisu nacrtane i zavise od taska 05, a spisak agenata iz postavke nije potvrđen u zvaničnoj dokumentaciji Air-a. Potrebna je odluka da li Air paket koristi samo kratke reči (≤ 6 znakova) da ne bi blokirao ili čekao crtanje ikona u tasku 05, uz obaveznu proveru svake tvrdnje u zvaničnoj dokumentaciji Air-a.

Najvažnija pretpostavka:
Da će studenti (i članovi žirija) moći da prepoznaju neprijatelja (`enemy.label` + ikona) i razlikuju pravi čip od dve zamke u realnom tempu igre (1–4 s), **i** da će pri tome svaka pojednostavljena 1-sekundna formulacija ostati tehnički neoboriva pred inženjerima iz JetBrains-a (bez netačnih prečica poput „`val` = immutable" ili „`suspend` = non-blocking"). Dodatna operativna pretpostavka: da finalizacija taska 02 (novi IDE izgled / prozirne kapije) neće skratiti maksimalnu dužinu čipa ispod 6 znakova niti promeniti skup `enemy.icon`.

Najverovatniji način na koji ovo pukne:
Na dva mesta (povezana istom napetošću između kratkoće i tačnosti):
1. **Tehnička ili semantička rupa pred žirijem iz JetBrains-a:** zbog pritiska da sve stane u 6 / 12 / 24 znaka i da se uklopi u šablon „pre → posle", u paket uđe par sa nepreciznom tvrdnjom (npr. `val` za mutabilnu listu, `suspend` za blocking poziv, zamka koja se zapravo prevodi i radi ispravno u tom kontekstu, ili neproverena tvrdnja o Air-u), ili proof skripta pokrije samo srećnu putanju umesto da stvarno dokaže bug u „pre" (i NPE kod `!!`).
2. **Nečitljivost u brzini uprkos prolazu `kotlinc`-a:** svi parovi prođu prevođenje i JSON proveru, ali igrači u brzini ne razumeju vezu između `enemy.label` i čipova (ili mešaju vizuelno slične čipove i reči u paketu Air), jer kompilator ne meri čitljivost u jednoj sekundi.

Jedan test ili provera koji bi to razlikovao:
Dvostruka provera pre zaključavanja svakog paketa:
- **Za tačnost (nivo 1 i 2):** automatizovana proof skripta nad svim parovima u `content/kotlin/proof/` (pokrenuta preko IntelliJ-jevog `kotlinc`/`jbr`) koja za svaki par verifikuje i **negativni slučaj** („pre" zaista reprodukuje bag / očekivanu grešku, a kod `null` + `!!` stvarno baca `NullPointerException`) i **pozitivni slučaj** („posle" se prevodi bez greške i prolazi proveru), uz proveru JSON ograničenja prema `docs/ugovor.md` i `docs/dizajn.md`; za Air — tabela svake tvrdnje sa tačnim URL-om i datumom čitanja zvanične dokumentacije (ili citatom postavke).
- **Za čitljivost u brzini (nivo 1/3 umesto pukog mišljenja modela):** brza proba (5 min) nad svim parovima sa jednim članom tima koji ih nije pisao (Luka ili kaludev), pokazivanjem `enemy` + 3 čipa na 1,5–2 s — par na kom čitalac okleva ili meša zamku sa rešenjem odmah se menja ili izbacuje.

Sigurnost (za prethodna dva reda): high

Deep — okidač i razlog, ili "ne":
**Da — Deep.** Aktiviraju se četiri okidača iz mape:
1. **Član koji vodi task ne bi mogao sam da primeti netačan odgovor** — žiri su inženjeri iz JetBrains-a; suptilne greške u Kotlin semantici ili mogućnostima Air-a ruše kredibilitet. Zahteva **teach-back** za svaki par (zašto je tvrdnja tačna i gde su joj granice) i **nezavisan ne-modelski izvor** (stvarno prevođenje/pokretanje u `kotlinc`/IntelliJ IDEA; zvanična dokumentacija za Air).
2. **Više razumnih alternativa** — izbor ≥ 8 Kotlin parova, ≥ 5 Air parova i parova zamki koje su istovremeno poučne, tačne i čitljive. Aktivira nezavisno predlaganje/filtriranje (ili `recommend 08`, ako vreme do 05:30 dozvoli — inače je potrebna izričita odluka o obimu).
3. **Sveže spoljno znanje** — JetBrains Air je nov proizvod, a spisak agenata u postavci nije potvrđen u zvaničnoj dokumentaciji. Aktivira **ciljanu proveru zvanične dokumentacije sa datumom** pre ulaska bilo koje Air tvrdnje u paket (deep research nije potreban ako zvanična dokumentacija i postavka zatvaraju sve tvrdnje).
4. **Slab oracle / kasni signal** — `kotlinc` dokazuje tačnost koda, ali ne i čitljivost za 1 sekundu u igri; pravi signal stiže tek u tasku 05 (C2). Aktivira **checkpoint sa 5 polja** (kratka proba čitljivosti u timu pre predaje Faze 1, i prenos merenja u C2 taska 05).
*(Uz to, `content/kotlin.json` je ulaz u ugovor koji koriste `sim/`, `server/` i `client/src/game/`, pa validacija šeme prema `docs/ugovor.md` i `docs/dizajn.md` čuva granicu između taskova.)*

Pitanja za Luku:
*(Napomena: task 08 vodi Jana, pa su pitanja za Janu.)*
1. [Gemini] Na kom jeziku pišemo `why`, `ask` i `lang` u paketima (`ugovor.md` ima primer na srpskom, dok je UI na engleskom)? Preporuka: engleski (`"lang": "en"`), da ekran na kraju runde ne meša jezike.
2. [Gemini] Krećemo li sa izborom Kotlin parova i proof fajlovima odmah prema zaključanom `docs/ugovor.md` i nacrtu `docs/dizajn.md` (odeljci 3 i 9), ili čekamo zatvaranje taska 02? Preporuka: krenuti odmah po nacrtu (granica Faze 1 je 05:30), pa posle zatvaranja taska 02 samo proveriti da li su se promenila imena ikona ili granice dužine.
3. [Gemini] Ako task 05 još ne postoji do 05:30, da li Fazu 1 proveravamo automatskim JSON validatorom prema ugovoru i dizajnu, a kriterijum 5 (stvarno učitavanje u igri) potvrđujemo čim task 04/05 bude spreman? Preporuka: da, kako Faza 1 ne bi stajala zbog taska 05.
4. [Gemini] Da li radimo pun `recommend 08` na oba modela za izbor parova, ili zbog granice Faze 1 (05:30) idemo direktno na nacrt parova + obaveznu proveru u `kotlinc`-u i strogi review drugog modela? Preporuka: za Kotlin direktno u izradu plana i proof-a uz strogi review (ušteda ~30 min), a listu parova potvrditi kratkom probom čitljivosti od 5 min sa Lukom ili kaludev-om.
5. [Gemini] Da li u Fazi 2 („agenti i Air") čipove pišemo isključivo kao reči do 6 znakova (rade odmah u igri bez novih ikona), ili se oslanjamo na čip-sličice iz nacrta `docs/dizajn.md` koje task 05 tek treba da nacrta? Preporuka: čiste reči do 6 znakova, da Faza 2 ne zavisi od crtanja novih ikona u tasku 05.

SEALED_READY 08

---

## Challenge — 08

*Gemini (Neon), 2026-12-06 06:06, na Janinom računaru. Verzija zahteva (stanje): `324faf7`. Do radnog roka (11:15, `decisions.md`, task `09-demo`) ostalo je **5 h 9 min** (kartica taska 08 još navodi stari rok 12:00 — vidi nalaz C5).*
*Lokalno provereno u repou i alatima:* `origin/main:docs/dizajn.md` (`e9f4f8b`, zatvoren task 02; odeljci 3 i 9 nepromenjeni), `origin/task/04-najtanji-put:contract/src/index.ts` (šema `Pack`) i `docs/ugovor.md` (odeljak 9 nepromenjen), `Node v26.13.0`, `IntelliJ IDEA 2026.2.3` sa `kotlinc-jvm 2.4.0`, `JBR-25.0.4` i `kotlinc/lib/kotlinx-coroutines-core-jvm.jar`.
*Falsifier (Lens 2):* n/a — nije aktiviran u `task.md`.

### Pregled protivprimera za svih 8 parova (16 zamki + 8 pravih čipova)

Po pravilu iz plana (`task.md`, odeljak „Zadatak za `challenge 08`"), svaki par je napadnut na nivou ekrana (naziv do 12 znakova + čipovi) i proveren na `kotlinc-jvm 2.4.0` gde god je imalo šta da se pokrene:

| # | Par (`label`) | Zamka 1 | Zamka 2 | Pravi čip | Ishod |
|---|---|---|---|---|---|
| 1 | `null-user` (`null user`) | `!!` — nema protivprimera (uvek baca NPE nad `null`) | `as` — nema protivprimera pod pravilom (`null as User` baca NPE; `(user as User?)?.name` rešava `?.`, ne `as`) | `?.` — drži (`user?.name` vraća `null` bez pada) | Prolazi |
| 2 | `bad-cast` (`bad cast`) | `as` — nema protivprimera (baca `ClassCastException`) | `!!` — nema protivprimera (ne prevodi se: `unresolved reference 'meow'`) | `is` — drži za lokalnu/nepromenljivu vrednost i konkretan tip (granice: `var` svojstvo je u teach-back-u; dodati i izbrisane generičke tipove npr. `is List<Int>`) | Prolazi |
| 3 | `missed-case` (`missed case`) | `else` — nema protivprimera (guta nove podtipove bez upozorenja) | `open` — nema protivprimera; ali vidi C6 za preciznost `why` (`when` naredba vs izraz) | `sealed` — drži (granica bez `else` je u teach-back-u) | Prolazi uz C6 |
| 4 | `duplicates` (`duplicates`) | `==` — nema protivprimera nad običnom klasom | **`toSet` — VAŽEĆI PROTIVPRIMER (C1)** | **`data` — VAŽEĆI PROTIVPRIMER (C1)** | **Pada (C1, high)** |
| 5 | `leaked-file` (`leaked file`) | `.let` — nema protivprimera pod pravilom | `.apply` — nema protivprimera pod pravilom | `.use` — drži (dodatna granica za teach-back: vraćanje lenje sekvence `lineSequence()` iz `use` zatvara čitač prerano) | Prolazi |
| 6 | `reassigned` (`reassigned`) | `var` — nema protivprimera | `final` — nema protivprimera (ne sprečava ponovnu dodelu), ali vidi C6 (`final var` se prevodi samo u klasi) | `val` — drži za ponovnu dodelu (mutacija liste je u `ask` i teach-back-u) | Prolazi uz C6 |
| 7 | `loop-removal` (`loop removal`) | **`for` — delimičan protivprimer / neprecizan `why` (C3)** | `map` — nema protivprimera (uvek čuva broj elemenata) | `filter` — vraća novu listu, ne menja original (pokriveno u `ask` i teach-back-u) | **Popraviti (C3, medium)** |
| 8 | `stuck-thread` (`stuck thread`) | `sleep` — nema protivprimera (blokira nit) | `while` — nema protivprimera, ali vidi C4 za `why` | `delay` — rešava čekanje u korutini (granica: ne rešava blokirajući I/O/CPU — za to je `Dispatchers.IO`/`Default`); vidi C2 i C4 za dokaz | **Popraviti (C2, C4)** |

*(Napomena za rezervu: ako se ikad povuče rezerva 2 `shared edit` → `copy`, u teach-back dodati granicu da `copy()` pravi plitku kopiju pa `MutableList` svojstvo ostaje deljeno.)*

### Nalazi (Lens 1 + protivprimeri)

#### C1 — Par 4 (`duplicates`): važeći protivprimer za zamku `toSet` i za pravi čip `data`
- **Severity:** high
- **Evidence:** Na ekranu igrač vidi samo naziv neprijatelja `duplicates` i čipove `data`, `==`, `toSet`.
  1. **Protivprimer za zamku `toSet`** (3 linije, pokrenuto na `kotlinc-jvm 2.4.0`, ispis `[1, 2]`):
     ```kotlin
     val ids = listOf(1, 2, 1)
     val unique = ids.toSet()
     println(unique) // [1, 2]
     ```
     Za svaki standardni tip (`Int`, `String`, `data class`, `enum`), `toSet()` jeste doslovno najidiomatskije Kotlin rešenje za `duplicates`. Inženjer iz JetBrains-a koji na ekranu `duplicates` izabere `toSet` dobija „pogrešno" samo zato što skriveni kod već zove `toSet()` nad običnom klasom.
  2. **Protivprimer za pravi čip `data`** (pokrenuto na `kotlinc-jvm 2.4.0`):
     - `data class P(val x: Int); println(listOf(P(1), P(1)).size)` ispisuje `2` — samo `data` ne uklanja duplikate iz liste.
     - Čak i u skupu, `data class Box(val a: IntArray); println(setOf(Box(intArrayOf(1)), Box(intArrayOf(1))).size)` ispisuje `2` jer nizovi koriste identitetno poređenje.
- **Proposed action:** Sužiti naziv neprijatelja tako da jasno označava pokvareno poređenje jednakosti obične klase (npr. `P(1)!=P(1)` — 10 znakova, 1 reč, ili `equal fails` — 11 znakova, 2 reči), i zameniti zamku `toSet` zamkom koja stvarno ne rešava jednakost (npr. `===` ili `open`), uz dopunu teach-back-a granicom za nizove (`Array`/`IntArray`). Alternativno: izbaciti par 4 i ubaciti jednu od dve rezerve iz plana.

#### C2 — `run.mjs`: dva konkretna pada pri pokretanju na Janinom računaru (nivo 1 dokaz)
- **Severity:** high
- **Evidence:** Lokalno isprobano na Janinom računaru (`Node v26.13.0`, `IntelliJ IDEA 2026.2.3`, `kotlinc-jvm 2.4.0`, `JBR-25.0.4`, bez `java` i `kotlinc` u sistemskom `PATH`-u):
  1. Pokretanje `kotlinc.bat -version` bez postavljenog `JAVA_HOME` u okruženju podprocesa odmah pada: `'java' is not recognized as an internal or external command`. Sa `JAVA_HOME=C:\Program Files\JetBrains\IntelliJ IDEA 2026.2.3\jbr` radi čisto (`kotlinc-jvm 2.4.0`). Plan u `run.mjs` opisuje pronalaženje Jave, ali ne navodi da se `JAVA_HOME` mora proslediti u `env` procesa za `kotlinc.bat`.
  2. Prevođenje korutina sa `kotlinc -cp ...\kotlinx-coroutines-core-jvm.jar coro.kt -include-runtime -d coro.jar` prolazi (exit 0), ali pokretanje `java -jar coro.jar` pada sa `NoClassDefFoundError: kotlinx/coroutines/BuildersKt`, jer `-include-runtime` pakuje samo Kotlin stdlib, ne i spoljne jar-ove sa `-cp`. Pokretanje preko `java -cp "coro.jar;...\kotlinx-coroutines-core-jvm.jar" CoroKt` prolazi (exit 0).
- **Proposed action:** U planu i u `run.mjs` izričito uvesti: (a) prosleđivanje `JAVA_HOME` (i dodavanje `<JAVA_HOME>/bin` u `PATH`) u `env` kad se poziva `kotlinc.bat`; (b) pokretanje prevedenog jar-a preko `java -cp <out.jar><path.delimiter><coroutines.jar> <MainClassKt>` umesto `java -jar`. Otvoreni rizik 5 iz plana je ovim zatvoren: Node `v26.13.0`, `kotlinc 2.4.0`, `JBR 25.0.4` i `kotlinx-coroutines-core-jvm.jar` postoje i rade na Janinom računaru.

#### C3 — Par 7 (`loop-removal`): obrnuta `for` petlja ne baca CME, a `why` zamke 1 je preširok
- **Severity:** medium
- **Evidence:** Pokrenuto na `kotlinc-jvm 2.4.0`, ispis `[2, 4]`, bez kopiranja liste i bez izuzetka:
  ```kotlin
  val xs = mutableListOf(-1, 2, -3, 4)
  for (i in xs.lastIndex downTo 0) {
      if (xs[i] <= 0) xs.removeAt(i)
  }
  ```
  Čak i ako se `downTo` + `removeAt` pod strogim pravilom za protivprimer smatra promenom stila iteracije (ne samo čipa), tekst `why` zamke 1 glasi `"Removing while iterating throws ConcurrentModificationException."` — što nije tačno ni za obrnutu indeksnu `for` petlju ni za `MutableIterator.remove()`. Pred ljudima iz JetBrains-a to je nepotrebna nepreciznost.
- **Proposed action:** Sužiti `why` zamke 1 na tačnu tvrdnju za `for-in` petlju, npr. `"Removing inside a for-in loop throws ConcurrentModificationException."` (69 znakova) ili `"Mutating a list in for (x in xs) throws ConcurrentModificationException."` (72 znaka), i u teach-back dodati granicu za obrnutu indeksnu `for` petlju i `MutableIterator.remove()`.

#### C4 — Par 8 (`stuck-thread`): vremenski pragovi su osetljivi na opterećenje, a `why` zamke 2 je preširok
- **Severity:** medium
- **Evidence:**
  1. Plan se oslanja na merenje vremena (`elapsedMin: 550`, `elapsedMax: 500`), što i sam navodi kao rizik 2 na sporijoj mašini. Istovremeno, na `kotlinc-jvm 2.4.0` je provereno da se kooperativno oslobađanje niti dokazuje **determinističkim redosledom izvršavanja**, uz zadržavanje `fixed` (`launch { delay(300) }`) doslovno u `after.kt`:
     ```kotlin
     val log = mutableListOf<String>()
     val j1 = launch { delay(300) }
     j1.invokeOnCompletion { log.add("first-done") }
     val j2 = launch { log.add("second-ran") }
     ```
     Sa `delay(300)` ispis je deterministički `second-ran,first-done`; sa `Thread.sleep(300)` (i zauzetom `while` petljom) ispis je deterministički `first-done,second-ran`. Nema nikakve zavisnosti od brzine procesora ili GC pauze.
  2. `why` zamke 2 (`"A busy loop keeps the thread busy; nothing else runs."`) važi samo na jednonitnom dispečeru (`runBlocking`); na višenitnom dispečeru druge niti normalno rade.
- **Proposed action:** Za par 8 u `expect.json` proveravati deterministički `stdout` redosled (`second-ran,first-done` naspram `first-done,second-ran`) umesto (ili kao primarni uslov ispred) pragova u milisekundama. Sužiti `why` zamke 2 na `"A busy loop pins the thread; other coroutines wait."` (51 znak), usklađeno sa zamkom 1. U teach-back dodati granicu da `delay` rešava čekanje, a ne blokirajući I/O/CPU rad (`Dispatchers.IO`/`Default`).

#### C5 — Lens 1 (usklađenost sa odlukama i stanjem): zastareo radni rok (12:00 umesto 11:15) i status taska 02 u `task.md`
- **Severity:** medium
- **Evidence:**
  1. U `decisions.md` (zapis „Rok predaje 11:15 i predaja kroz Google formu", task `09-demo`, 05:17), radni rok je pomeren sa `12:00` na **`11:15`** (sa tačkom preseka u `08:00`). U `08-sadrzaj/task.md`, Pravilo 5 (red 126) i zaglavlje kartice (red 3: `Do roka: 6 h 35 min`) i dalje računaju rok `12:00`.
  2. U `08-sadrzaj/task.md` (red 147), `docs/dizajn.md` stoji kao nezatvoren nacrt sa grane `task/02-dizajn` (`830c69a`), iako je task 02 zatvoren u 04:41 i spojen u `origin/main` (`e9f4f8b`). Lokalno provereno na `origin/main:docs/dizajn.md`: spisak 9 sličica (odeljak 3) i ograničenja dužine (odeljak 9) nisu menjani, pa plan ostaje usklađen sa konačnim dizajnom.
- **Proposed action:** Pri `continue 08` ažurirati radni rok na `11:15` u kartici i u Pravilu 5 u `08-sadrzaj/task.md`, i osvežiti status ulaza `Ograničenja prikaza` na `verified locally (origin/main, e9f4f8b)`. Voditi računa o granici preseka u `08:00` za Fazu 2.

#### C6 — Sitne preciznosti u parovima 3 i 6 i proveri `check-pack.mjs`
- **Severity:** low
- **Evidence:**
  1. **Par 6 (`reassigned`), `trap-2.kt` (`final`):** Na `kotlinc-jvm 2.4.0`, `final var limit = 3` kao lokalna promenljiva daje grešku prevođenja (`modifier 'final' is not applicable to 'local variable'`). Radi samo kao svojstvo klase (`class C { final var limit = 3 }`). Ako se `before`/`after`/`trap-1` pišu kao lokalna promenljiva, a samo `trap-2` u klasi, fajlovi nemaju isti kontekst.
  2. **Par 3 (`missed-case`), `why` za `open`:** Na `kotlinc-jvm 2.4.0`, `when (s)` kao *naredba* nad `open class` bez `else` prolazi prevođenje bez greške i tiho preskače `Triangle`; `else` je obavezan samo za `when` *izraz*.
  3. **`check-pack.mjs`:** Plan navodi proveru da „svaki par ima prolaz u `REZULTAT.md`" i da reč „Java" ne stoji nigde. Ako se ne proveri prisustvo sva četiri obavezna fajla (`before.kt`, `after.kt`, `trap-1.kt`, `trap-2.kt`) po paru i provera reči `java` bez obzira na velika/mala slova (`/\bjava\b/i`), propušten fajl zamke ili malo slovo `java` mogli bi da prođu nezapaženo.
- **Proposed action:** (1) U paru 6 koristiti svojstvo klase u svih pet fajlova (`val limit = 3` i dalje doslovno stoji u `after.kt`). (2) U paru 3 koristiti `when` izraz u `trap-2.kt` i po želji precizirati `why` na `"Open classes allow new subclasses; when expression needs else."` (62 znaka). (3) U `check-pack.mjs` proveriti da svaki par ima sva 4 obavezna fajla u `expect.json`/`REZULTAT.md` (plus `nocompile.kt` gde postoji) i zabraniti `/\bjava\b/i` u celom JSON-u.

CHALLENGE_READY 08

---

## Review 08 — krug 1

*Gemini (Neon), 2026-12-06 06:41, na Janinom računaru. Task: `08-sadrzaj` · Opseg: `faza 1` · Verzija zahteva (stanje): `fec7017` · Commit koda: `1c4f6fc` (grana `origin/task/08-sadrzaj`). Do radnog roka (11:15) ostalo je **4 h 34 min**.*

Fokus:
1. Tačnost i protivprimeri za svih 8 parova u `content/kotlin.json` (posebno novi par 4 `twins-differ` i otvoreni rizik 6 za `else` kod `sealed`).
2. Nezavisno ponovno pokretanje `run.mjs --out` i `check-pack.mjs` na Janinom računaru (drugi kompajler).
3. Vernost fajlova u `content/kotlin/proof/` tvrdnjama sa ekrana (`why`, `fixed`, razlika od `before.kt` samo za čip).
4. Granice iz `docs/ugovor.md` (odeljak 9), `docs/dizajn.md` (odeljci 3 i 9) i otpornost `check-pack.mjs`.

### Nezavisno pokretanje na Janinom računaru (nivo 1 dokaz)

Commit `1c4f6fc` (`content/`) je izdvojen preko `git archive` u privremeni folder van repoa, pa su pokrenute obe skripte bez ikakvog podešavanja `PATH`/`JAVA_HOME` i bez izmene `REZULTAT.md` u repou:

- **Kompajler i Java:** `kotlinc 2.4.0-release-281` (IntelliJ IDEA 2026.2.3) · `openjdk version "25.0.4" 2026-07-21` (`win32 x64`, `Node v26.13.0`).
- **`node content/kotlin/proof/run.mjs --out <temp>`:** exit `0` · **35/35 fajlova PASS, 8/8 parova PASS** · otisak fajlova za proveru `99df2471912e0f54`.
- **Poređenje sa `REZULTAT.md` lead-a (`kotlinc 2.4.10-release-377`, Temurin 25.0.4 LTS):** `Compare-Object` daje **0 razlika** na svih 35 redova (`Expected`, `Got`, `Result`) i identičan otisak `99df2471912e0f54`. Jedine razlike u celom fajlu su vreme pokretanja i verzije kompajlera/Jave.
- **`node content/check-pack.mjs content/kotlin.json`:** exit `0` (`OK content/kotlin.json`, `8 pairs, 8 with two traps, last-character traps: reassigned`, `proof: hash 99df2471912e0f54 matches REZULTAT.md`).
- **Opseg izmena (`git diff --stat origin/main..1c4f6fc`):** 42 fajla, svi isključivo u `content/`; `content/kotlin.json` ima čiste LF krajeve redova (`content/.gitattributes` drži `eol=lf`).
- **Adversarial provera `check-pack.mjs`:** skripta je odbila (exit `1`) svih 10 ubačenih kvarova: reč `"Java"`, 3 reči u `label`, 13 znakova u `label`, 7 znakova u čipu, 5 znakova u čipu sa sličicom, nepoznata sličica, 3 para sa zamkom na poslednjem znaku, nepoznato JSON polje, CRLF krajevi redova, i izmenjen `.kt` fajl (neslaganje otiska sa `REZULTAT.md`).

### Provera protivprimera i vernosti fajlova (svih 8 parova)

- **Par 4 (`twins-differ` — nov posle C1):** `enemy.label = "twins differ"`, pravi čip `data`, zamke `==` i `===`, `fixed = "data class P(val x: Int)"`. Nema važećeg protivprimera pod pravilom iz plana: nad običnom klasom `class P(val x: Int)`, `==` poziva `Any.equals` (identitet, `trap-1.kt` vraća `false`), a `===` uvek poredi reference dva odvojena objekta (`trap-2.kt` vraća `false`); samo `data` generiše strukturnu jednakost (`after.kt` vraća `true`). Granice (`IntArray`, svojstva van primarnog konstruktora) su zabeležene u teach-back-u.
- **Par 3 (`missed-case`, otvoreni rizik 6):** `why` za `else` glasi `"else swallows new subtypes; the compiler can't warn."` — tačno i ne tvrdi lažno grešku prevođenja; `trap-1.kt` dokazuje tih pad u `"unknown"`, `nocompile.kt` dokazuje grešku prevođenja za izostavljeni `Triangle` uz `sealed`, a `trap-2.kt` dokazuje da `open class` u `when` izrazu traži `else` čak i kad su svi podtipovi pokriveni.
- **Parovi 1, 2, 5, 6, 7, 8:** za svih 35 fajlova provereno je da se `before.kt` i `trap-*.kt` razlikuju samo za čip u prirodnoj sintaksi, da svaki `trap-*.kt` dokazuje baš ono što piše u `why`, i da se svako `fixed`, `right.chip` i `trap.chip` doslovno nalazi u **izvršnom Kotlin kodu** (ne samo u komentaru). Nije nađen nijedan važeći protivprimer.

### Nalazi

**Nema blokirajućih, high ni medium nalaza (0 blocker · 0 high · 0 medium).** Faza 1 ispunjava sve kriterijume opsega (`1`, `2`, `3`, `4`, `7`) i spremna je za prihvatanje i Checkpoint 1.

Dva neblokirajuća zapažanja (`low`):

- **Nalaz L1:** `checkProof` u `content/check-pack.mjs` proverava prisustvo `fixed`, `right.chip` i `trap.chip` pomoću `.includes(...)` nad celim tekstom fajla bez uklanjanja `//` komentara. · **Težina:** `low` · **Dokaz:** Svaki `.kt` fajl počinje komentarom tipa `// Trap "sleep": ...`, pa bi u budućim izmenama komentar mogao da zadovolji proveru čak i ako izvršni kod promaši čip. Za svih 35 trenutnih fajlova u `1c4f6fc` ručno je potvrđeno da su svi čipovi i `fixed` u stvarnom izvršnom kodu. · **Predložena akcija:** Ne blokira Fazu 1; opciono u kasnijem koraku ukloniti `//.*` pre `.includes(...)`.
- **Nalaz L2:** `check-pack.mjs` tiho preskače `checkProof` ako folder `content/<packId>/proof` ne postoji (`if (!fs.existsSync(proofDir)) return;`) i ne zabranjuje dupliran čip unutar istog para (npr. zamka jednaka pravom čipu). · **Težina:** `low` · **Dokaz:** U `content/kotlin.json` svi čipovi unutar svakog para su različiti i folder `content/kotlin/proof/` postoji, pa trenutno nema uticaja. · **Predložena akcija:** Ne blokira Fazu 1; ako se skripta bude menjala za Fazu 2, zahtevati `proof` folder kad je `packId === 'kotlin'` i proveriti jedinstvenost čipova unutar para.

### Objašnjenje za Janu iz stvarnog koda (§8.2, za Checkpoint 1)

1. `content/kotlin.json` nosi 8 Kotlin parova (svaki sa 2 zamke i jedinstvenom sličicom), a svaki ispravljen primer (`fixed`), pravi čip i obe zamke su fizički vezani za 35 Kotlin fajlova u `content/kotlin/proof/`.
2. Skripta `run.mjs` prevodi i pokreće svih 35 fajlova preko ugrađenog IntelliJ kompajlera bez oslanjanja na `PATH`, i na oba računara (`kotlinc 2.4.10` kod Luke i `2.4.0` kod tebe) daje identičan ishod 35/35 — uključujući stvaran `NullPointerException` za `!!` protiv `null`, greške prevođenja za `sealed`/`val`/`null`, i deterministički redosled korutina (`second-ran,first-done`) bez merenja vremena.
3. Ako neko izmeni ijedan `.kt` fajl ili `expect.json` bez ponovnog pokretanja `run.mjs`, `check-pack.mjs` odmah pada jer se SHA-256 otisak fajlova (`99df2471912e0f54`) više ne poklapa sa `REZULTAT.md`.
4. **Šta puca ako pretpostavka padne:** (a) da neki inženjer iz JetBrains-a pomisli da je tvrdnja preširoka (npr. `val` nad `MutableList`, `data` nad `IntArray`, `for` po indeksu unazad ili `delay` nad blokirajućim I/O) — granice za sva takva pitanja su unapred date u `ask` i u teach-back-u plana; (b) da se neki par loše čita u brzini na telefonu (to kompajler ne meri).
5. **Koji signal to pokazuje:** loš procenat tačnih odgovora bez sijalice na prvoj igrivoj verziji u tasku 05 (Checkpoint 2 / C2) ili neuspeh pri učitavanju paketa u igri.
6. **Kako se oporavlja:** izmena teksta ili zamena para rezervom (`swapped args` ili `shared edit`) menja samo `content/`, a zatim `node content/kotlin/proof/run.mjs` i `node content/check-pack.mjs content/kotlin.json` za ~1 minut ponovo dokazuju ceo paket bez diranja koda igre.

### Pitanja za Luku

Nema (nema pitanja za Janu ni Luku).

REVIEW_READY 08 krug 1
---

## Review 08 — faza 2, krug 1

**Task:** `08-sadrzaj` · **Opseg:** faza 2 (`content/air.json`, `content/air/IZVORI.md`, izmene u `content/check-pack.mjs`) · **Review krug:** 1  
**Verzija zahteva:** `9f7a862` (`hakaton-stanje`) · **Verzija koda:** `0e1f77203d400028a8924c6f7d166044082a994c` (`0e1f772`, `origin/task/08-sadrzaj`; dif `1c4f6fc..0e1f772` = 3 fajla)  
**Preostalo do radnog roka:** 4 h 1 min (nedelja, `2026-12-06 11:15`, po `decisions.md` / task `09-demo`; provereno u `07:14`).

### 1. Fokus 1 — Izvori, nezavisno (`content/air/IZVORI.md` i `content/air.json`)

Svih 6 zvaničnih stranica dokumentacije JetBrains Air-a iz `content/air/IZVORI.md` nezavisno je preuzeto preko HTTP-a (`2026-12-06` oko `07:11`) i provereno reč po reč protiv svih 18 citata i svih tvrdnji na ekranu (`right.chip`, `fixed`, `ask`):

| Par | Zvanična stranica (provereno uživo) | Citati u `IZVORI.md` | Podrška tvrdnji na ekranu |
|---|---|---|---|
| `claims-done` | `air-in-ides-review-changes.html`, `air-in-ides-overview.html` | 3/3 doslovno prisutna | Podržano: Air otvara diff izmena agenta u `Code Review` tabu za pregled, izmenu/vraćanje i commit (`Review`, `Review diff, then commit`). |
| `lost-edits` | `air-in-ides-start-a-session.html`, `air-in-ides-interact-with-the-agent.html` | 4/4 doslovno prisutna | Podržano: Git worktree je doslovno opisan kao „separate working copy of a repository" / „its own copy of the repository" koji ne menja fajlove aktivnog checkout-a, dok je podrazumevano `Local` (`Copy`, `New session in worktree`). |
| `acts-unasked` | `air-in-ides-interact-with-the-agent.html` | 2/2 doslovno prisutna (u prvom citatu reč `mode` je link na stranici) | Podržano: režim rada bira koje akcije agent sme bez potvrde, a u suprotnom traži dozvolu i čeka odgovor (`Ask`, `Agent asks before acting`). Napomena: `"Full access"` u zamci `why` nije imenovan Air mod na toj stranici, ali `IZVORI.md` eksplicitno ograđuje da `why` opisuje ponašanje agenata, a ne tvrdnju o Air-u. |
| `self-review` | `air-in-ides-overview.html`, `air-in-ides-interact-with-the-agent.html`, `air-in-ides-manage-agents.html` | 4/4 doslovno prisutna | Podržano: Air otkriva i pokreće više različitih agenata na istoj mašini (Codex, Junie, Claude Code CLI, OpenCode Agent, ACP preko `acp.json`), pa drugi agent može da pregleda izmene (`Other`, `Another agent reviews it`, `ask`). Ne tvrdi se ugrađeno automatsko poređenje dva agenta (`00-init`, Air tabela). |
| `both-waiting` | `air-in-ides-manage-sessions.html` | 2/2 doslovno prisutna | Podržano: Agent Sessions lista/stablo prikazuje sve sesije i da li sesija još radi (`In Progress`) ili čeka tvoj odgovor (`Input Required`), uključujući filtriranje i grupisanje po `Status` (`Status`, `Check the session list`). |
| `wrong-line` | `air-in-ides-review-changes.html` | 3/3 doslovno prisutna | Podržano: beleške se ostavljaju u gutter-u uz liniju ili izbor linija, zakače na sesiju (`Finish & Attach Comments`) i agent odgovara ili menja kod (`Note`, `Attach line comments`); radi i za terminal sesije putem `Attach notes to a terminal session`. |

**Lokalna napomena (Janin laptop):** u `WebStorm 2026.3.0.1` plugin `air-plugin` jeste ugrađen (`plugins\air-plugin`, u skladu sa `air-in-ides-overview.html`: od verzije `2026.3` Air plugin dolazi uz IDE), dok u `IntelliJ IDEA 2026.2.3` nije ugrađen. Sva verifikacija tvrdnji urađena je nezavisno protiv 6 zvaničnih stranica pomoći. **Nema nijedne nepodržane tvrdnje o Air-u.**

### 2. Fokus 2 — Protivprimeri (svih 6 parova, 12 zamki i 6 tačnih čipova)

Provereno je za svaku zamku da li postoji kratak realan slučaj gde tačno taj potez sam rešava neprijatelja prikazanog na ekranu (labela ≤ 12 znakova), i da li tačan čip zataji:

- **`Merge` (`lost-edits`, par 2):** nema protivprimera. Kad paralelne sesije rade u jednom deljenom radnom direktorijumu (podrazumevani `Local` režim), izmene se prepišu direktno na disku pre nego što postoje odvojene grane/commit-i za spajanje; `Merge` ne sprečava prepisivanje niti vraća pregažene fajlove. `Save` takođe ne sprečava drugu sesiju da prepiše fajl.
  - *Napomena za probu (neblokirajuća):* tačan čip `Copy` prati zvaničan izraz iz dokumentacije (*„its own copy of the repository"*), jer `Worktree` (8 znakova) ne staje u granicu od 6 znakova; na prvoj probi (Checkpoint 2/3) vredi pratiti da li igrači u brzini čitaju `Copy` kao „kopija repoa/worktree" ili kao „copy-paste" pre nego što vide `New session in worktree`.
- **`Watch` (`acts-unasked`, par 3):** nema protivprimera. Iako Air ima `Stop` (`Ctrl+F2`), pasivno gledanje je reaktivno — kad agent ne traži dozvolu, komanda ili izmena krene pre ljudske reakcije. `Full` ide u suprotnom smeru (manje pitanja, ne više). `Ask` direktno sprečava neprijatelja `acts unasked`.
- **`Again` (`self-review`, par 4):** nema protivprimera. Čak i ako ponovni prolaz istog agenta u novoj sesiji ponekad uhvati sitan previd, pokretanje istog agenta `Again` po definiciji ostaje `self review` (isti model i slepe tačke), pa ne rešava neprijatelja prikazanog na ekranu. `Skip` potpuno preskače pregled. `Other` neposredno uklanja `self review`.
- **`Wait` (`both-waiting`, par 5):** nema protivprimera. `both waiting` je deadlock: ti čekaš agenta, a sesija je pauzirana dok ne dobije odgovor (`The agent waits until you answer` / `The session pauses until you submit or dismiss the form`). Duže čekanje nikad ne prekida deadlock. `Kill` prekida sesiju i odbacuje rad kome je trebao samo odgovor. `Status` neposredno rešava problem uvidom u listu sesija.
- **`claims-done` (par 1) i `wrong-line` (par 6):** `Commit` čuva nepregledane izmene; `Rerun` daje novu neproverenu tvrdnju (ni ponovno pokretanje postojećih testova ne pregleda diff niti hvata oslabljene/izostavljene testove). `Accept` zadržava pogrešnu liniju; `Redo` na višelinijskoj izmeni rizikuje da pokvari dobre delove, a `why` pošteno kaže *„can break"* bez preterivanja. `Review` i `Note` direktno rešavaju oba neprijatelja.

**Ishod:** 0 važećih protivprimera na svih 12 zamki i svih 6 tačnih čipova.

### 3. Fokus 3 — Granice i provera (`check-pack.mjs` i izmene `31dcc04`, `0e1f772`)

- **Opseg grane (`origin/main..0e1f772`):** menjani su isključivo fajlovi unutar `content/` (44 fajla ukupno; u Fazi 2 samo `content/air.json`, `content/air/IZVORI.md`, `content/check-pack.mjs`). Sva 3 fajla su LF-only bez BOM-a.
- **Nezavisno pokretanje iz čistog `git archive` ekstrakta `0e1f772` (van radnog stabla repoa):**
  ```
  node content/check-pack.mjs content/kotlin.json content/air.json
  OK   content/kotlin.json
       8 pairs, 8 with two traps, last-character traps: reassigned
       proof: hash 99df2471912e0f54 matches REZULTAT.md
  OK   content/air.json
       6 pairs, 6 with two traps, last-character traps: none
       sources: 6 sections in IZVORI.md
  EXIT=0
  ```
- **Granice (`docs/ugovor.md` §9, `docs/dizajn.md` §3 i §9, kriterijum 6):** 6 parova (≥ 5), svih 6 sa 2 zamke (≥ 4), 0 zamki na poslednjem znaku (≤ 2), 6 različitih dozvoljenih `enemy.icon` (`mask`, `clone`, `robot`, `ghost`, `clock`, `bomb`), čipovi bez sličica 3–6 znakova (≤ 6), labele 10–12 znakova / 2 reči (≤ 12), `why` 44–69 znakova (≤ 80), `fixed` 20–24 znaka (≤ 24), `ask` 39–50 znakova (≤ 60), `lang: "en"`, bez pominjanja `java`.
- **Pregled izmena u `content/check-pack.mjs` (`31dcc04` + `0e1f772`) i 9 adversarial testova:**
  - `31dcc04` je uredno rešio Faza 1 nalaze L1 i L2: potvrđeno adversarial testovima da `missing-proof-dir`, `dup-chip` i `chip-only-in-comment` (`//`) sada svi padaju (`EXIT=1`).
  - `0e1f772` (`checkSources`) uredno hvata `missing-izvori`, `missing-section` i `section-no-https` (`EXIT=1`).
  - Dva neblokirajuća propusta pronađena adversarial testovima navedena su ispod kao L1 i L2.

### 4. Fokus 4 — Ton (`00-init`, odeljak „2. Air kao osnova")

Pregledan je svaki tekst u `content/air.json`: svih 6 neprijatelja su greške agenata ili toka rada sa agentima (`claims done`, `lost edits`, `acts unasked`, `self review`, `both waiting`, `wrong line`), a svih 6 rešenja predstavljaju stvarne funkcije i prakse u Air-u. Nijedan tekst ne ismeva JetBrains Air, niti curi interni žargon tima (`sealed pass`, `kapija`).

### Nalazi

**Nema blokirajućih, high ni medium nalaza (0 blocker · 0 high · 0 medium).** Faza 2 ispunjava sve kriterijume opsega (`3`, `4`, `6`, `7`) i spremna je za prihvatanje i Checkpoint 3.

Dva neblokirajuća zapažanja (`low`) u `content/check-pack.mjs`:

- **Nalaz L1:** `MIN_PAIRS` u `content/check-pack.mjs` (linija 19) glasi `{ default: 4, kotlin: 8 }` i ne navodi `air: 5`, iako `SOURCES_REQUIRED = ['air']` već sprovodi kriterijum 6 taska 08 za Air paket. · **Težina:** `low` · **Dokaz:** Adversarial test `air-only-4-pairs` (skraćeni `air.json` sa samo 4 para) prošao je sa `OK content/air.json` (`EXIT=0`), iako kriterijum 6 traži bar 5 parova. Trenutni `content/air.json` ima 6 parova, pa prihvatanje nije ugroženo. · **Predložena akcija:** Ne blokira Fazu 2; ako se `check-pack.mjs` bude dirao u završnom koraku, dodati `air: 5` u `MIN_PAIRS`.
- **Nalaz L2:** `stripComments` u `content/check-pack.mjs` zatvara blok-komentar `/*` na prvom `*/` (`indexOf('*/')`) umesto da prati ugnežđene `/* /* */ */` komentare (koje Kotlin podržava), i tretira raw string `"""..."""` kao jednolinijski `"..."`. · **Težina:** `low` · **Dokaz:** Adversarial test `nested-block-comment` pao je samo zbog hash-a `REZULTAT.md`, a nije prijavio čip ostavljen unutar ugnežđenog blok-komentara. Nijedan od 35 trenutnih `.kt` fajlova u `content/kotlin/proof/` ne koristi ugnežđene blok-komentare niti raw stringove, pa trenutno nema uticaja. · **Predložena akcija:** Ne blokira Fazu 2; ostaviti kako jeste dok proof fajlovi ne koriste takvu sintaksu.

### Objašnjenje za Janu iz stvarnog koda (§8.2, za Checkpoint 3)

1. `content/air.json` nosi 6 parova o radu sa agentima u JetBrains Air-u (svi sa po 2 zamke, jedinstvenom sličicom i čipovima od čistih reči 3–6 znakova), za 1 par iznad minimuma iz kriterijuma 6.
2. Svaka tvrdnja o Air-u (`Review`, `Copy`/worktree, `Ask`/dozvole, `Other`/više agenata, `Status`/lista sesija, `Note`/linijske beleške) vezana je u `content/air/IZVORI.md` za 6 živih stranica zvanične dokumentacije (`jetbrains.com/help/air-ides/`) sa 18 doslovnih citata nezavisno potvrđenih uživo.
3. Skripta `content/check-pack.mjs` automatski proverava sve granice ugovora i dizajna i zahteva da svaki par u `air.json` ima svoj `## <id>` odeljak sa `https://` adresom u `IZVORI.md`, kao i da se čipovi ne ponavljaju i da u Kotlin dokazima stoje u izvršnom kodu, ne samo u komentarima.
4. **Šta puca ako pretpostavka padne:** (a) da neki kratki čip bez sličice (posebno `Copy` za worktree) ne bude dovoljno jasan igraču za 2 sekunde dok ne vidi `fixed` na kraju runde; (b) da se dokumentacija Air-a promeni ako JetBrains preimenuje neki korak UI-ja (zato su uz citate upisani datumi stranica).
5. **Koji signal to pokazuje:** nizak procenat tačnih odgovora na paru `lost-edits` (ili bilo kom drugom paru) pri prvoj probi igre u tasku 05 (Checkpoint 2/3) ili pad `check-pack.mjs` ako se menja par bez ažuriranja `IZVORI.md`.
6. **Kako se oporavlja:** pošto imamo 6 parova (rezerva od 1 iznad minimuma 5), sporan par se može zameniti ili izbaciti izmenom samo `content/air.json` i `content/air/IZVORI.md`, pa ponovnim pokretanjem `node content/check-pack.mjs content/kotlin.json content/air.json` bez diranja koda igre.

### Pitanja za Luku

Nema (nema pitanja za Janu ni Luku).

REVIEW_READY 08 krug 1
