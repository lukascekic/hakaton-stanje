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
