# Claude — 04-najtanji-put

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 04

*Claude (Fable) · kapija primljena 2026-12-06 02:29 · verzija zahteva `bfd6e6e`.*

**Do roka: 9 h 31 min** (rok je 12:00, mereno u 02:29). Do 09:00, kad nova izrada po pravilu 5 traži Lukinu reč, ostaje 6 h 31 min, i to za izradu u taskovima 04, 05, 06 i 07 zajedno. Pravilo 5 traži da ovo stoji na vrhu kartice; u sealed kapiji pišem samo u svoj fajl, pa na karticu prelazi u `reveal 04`.

**Zavisnosti nisu zatvorene, a kapija je stigla.** Kartica traži da taskovi 01 i 03 budu zatvoreni. Task 01 je u `confirm`: krug 3 je obrađen i čeka Lukinu odluku F. Task 03 je u fazi 2: K1 je prošao osim jednog merenja. Luka je odlučio da `sealed 04` teče uporedo (kartica taska 01, oko 02:28). Posledica: oba noseća ulaza su nacrti, pa plan mora da navede commit ugovora po kom se radi.

**Šta sam čitao.** `task.md` i `luka.md` ovog taska (`luka.md` je prazan) · iz `00-init/task.md` odeljke koje intake navodi i checkpoint C1 · kartice taskova 01 i 03, i fazu 2 iz plana taska 03 · `docs/arhitektura.md` i `docs/ugovor.md` sa grane `task/01-arhitektura`, nacrt 4, `8fab0e2`. Grana je dok sam pisao prešla na nacrt 5, `0b82a61`; njega nisam ponovo čitao, a kartica taska 01 kaže da su izmene van najtanjeg puta · `deploy/` sa grane `task/03-server`, `21cb741`. `gpt-pass.md` nisam otvarao.

**Odluke koje vidim:**

1. **Spajanje na početku ili na kraju.** Intake spaja na kraju: nalozi, uporedni rad, pa spajanje. Naginjem obrnutom redu: lead prvo pravi kostur koji prolazi ceo put sa primerima odgovora iz ugovora i koji je objavljen na javnoj adresi; tri naloga zatim zamenjuju lažne delove pravim. Razlog: faza 2 taska 03 (`deploy/Dockerfile` za pravi stack) ne može da se napiše bez korena repoa koji pravi task 04, a kriterijumi 1, 2, 3 i 6 ne mogu da se provere bez te objave. Dva taska čekaju jedan drugog, i kostur odblokira oba.

2. **Gde je rez.** Ugovor ima dvadesetak putanja. Najtanjem putu trebaju četiri i provera zdravlja: opis runde, runda, položaj, stranica za iPad. Ostalo se seče onako kako ugovor sam dozvoljava (odeljak 13): `reviveEnabled: false`, `bankRequired: false`, prazan `recruiters`. Uz `bankRequired: false` runda ulazi na tabelu bez štanda, pa je iPad prikazuje. Unutar te četiri putanje se ne seče ništa što nose kriterijumi 2 i 3: potpisan opis runde, potvrda tek posle trajnog upisa, isti ključ najviše jednom (I1, I2, I3). Plan treba da za svaki odeljak ugovora kaže jedno od tri: urađeno · isečeno po odeljku 13 · još nije urađeno, i koji task to radi. „Još nije urađeno" nije odstupanje. „Urađeno drugačije" jeste, i po kriterijumu 4 ide tasku 01.

3. **Ko pravi ono što je zajedničko.** Koren repoa (`package.json`, lockfile, `tsconfig`), `contract/` i `tools/` nisu u redu „Dira" ovog taska, a `contract/` treba svima pre prve linije koda. Troje ljudi na jednoj grani menja isti lockfile čim neko doda zavisnost. Naginjem: koren i `contract/` pravi lead uz kostur, sa svim zavisnostima već upisanim, pa nijedan nalog ne dira koren.

4. **Šta su provere 2 i 3 u ovom tasku.** Arhitektura kaže da su P5 (isti ishod u Node-u, Chromium-u i WebKit-u) i P3 (pet gašenja pod opterećenjem, pa nezavisno čitanje događaja) prvi koraci taska 04. Intake traži manje: 20 rundi i jedno gašenje. Naginjem: task se zatvara po intake-u; iz P5 se uzima ono bez čega test ne može da padne (niže); pun P3 ostaje tasku 06. Provere piše model koji nije pisao server. Kartica taska 01 kaže da se rezervni režim provere ne pravi dok P5 prolazi. Zato provera jednakosti mora da stigne rano: ako padne kasno, rezerve nema.

5. **Privremena pravila skakača, i snimač poteza.** Brojevi fizike i značenje poteza pripadaju taskovima 02 i 05, a C1 traži igru koja se već vodi palcem. Naginjem: task 04 bira privremene brojeve, kao podatke u `config.sim`, pod `SIM_VERSION = 1`; task 05 ih menja i povećava verziju. Snimač poteza nije privremen. Račun: granica je 6000 poteza. Ako snimač upiše potez u svakom koraku u kom se palac pomerio, to je do 60 u sekundi, pa je granica dostignuta posle 100 s neprekidnog vođenja i runda se sama završava. Da cela dozvoljena runda od 36.000 koraka stane u 6000 poteza, snimač sme da upiše najviše jedan potez na šest koraka, to jest deset u sekundi. To pogađa najbolje igrače, one koji jure rekord sata, i menja osećaj vođenja. Granica ide tasku 01 kao pitanje. C1 mora da se igra sa snimačem koji granicu poštuje; inače meri osećaj koji ugovor ne može da isporuči.

6. **Kada C1 meri.** C1 je na kraju taska, posle spajanja. Njegovo pitanje, da li se igra razume za 5 s i da li se dobro vodi palcem, traži samo `sim/` i `client/` na telefonu, bez servera i iPad-a. Naginjem: to se meri čim klijent proradi na telefonu, a za kraj ostaje samo proba tri telefona preko javne adrese. C1 predviđa sat vremena za popravku vođenja; taj sat postoji samo ako signal stigne ranije.

7. **Šta je na javnoj adresi dok task traje.** Kriterijumi 1, 2, 3 i 6 se proveravaju na javnoj adresi pre spajanja u `main`, a dopuna grafa R7 kaže da kaludev objavljuje `main` posle svakog spajanja. Znači da se objavljuje grana taska. Svaka objava čeka kaludev-a.

8. **Šta blokira taskove 05, 06 i 07.** Po grafu njihova izrada čeka da se task 04 zatvori, to jest čist završni pregled i spajanje. Task 01 je imao tri kruga pregleda. Naginjem: izrada kreće kad provere 2 i 3 prođu na javnoj adresi, a pregled taska 04 tada teče uporedo. Odlučuje Luka (pitanje 3).

**Neslaganja i rupe među ulazima** (pročitano, nije zaključeno; po kriterijumu 4 idu tasku 01 i ne rešavaju se u hodu):

- **Provera zdravlja.** Task 03 očekuje `/health` koji vraća commit verzije; na to se oslanjaju njegova skripta za objavu i provera u kontejneru. Ugovor propisuje `/healthz`, bez commit-a.
- **Keš statičkih fajlova.** Task 03 traži `Cache-Control: no-cache` za `index.html` i `sw.js` i imena sa hešom za ostale fajlove, jer Cloudflare kešira `.js`. Ugovor govori samo o odgovorima pod `/api`.
- **SQLite u kontejneru nije proban.** Kill test taska 03 je prošao sa probnom aplikacijom koja piše običan fajl. `node:sqlite` u kontejneru sa korenom samo za čitanje, pod korisnikom bez administratorskih prava i na Alpine-u još niko nije pokrenuo. Probni image je Node 22.23.5, a arhitektura kaže Node 24.
- **Ključ prikaza.** Adresu za iPad sa ključem daje panel operatera (`tabletUrl`), a panel je u ovom tasku samo kostur. Plan mora da kaže odakle ta adresa dolazi dok panela nema.
- **Paket.** Opis runde nosi paket, i server pre izdavanja upisuje `pack_seen`. Goli skakač nema kapije, a `content/` pripada tasku 08. Plan mora da kaže koji paket task 04 izdaje i gde taj fajl stoji.
- **Granica poteza i vođenje palcem** (račun u odluci 5).

**Najvažnija pretpostavka:** Da se tri dela, pisana uporedo na tri računara po nalogu, i objava iz taska 03 uklope iz prve. Ugovor opisuje poruke. Ne opisuje koren repoa, komande za gradnju i pokretanje, odakle se služe stranice, zaglavlja za keš ni proveru zdravlja, a taskovi 03 i 04 se dodiruju baš tu. Samo čitanjem sam našao šest rupa (lista iznad); prve tri su na tom spoju.

**Najverovatniji način na koji ovo pukne:** Svaki deo radi na svom računaru, a put na javnoj adresi ne radi, jer spajanje, gradnja image-a i prva objava padaju na stvarima koje nijedan nalog nije pokrio. Task 04 se tada zatvara posle 06:00 umesto u 04:00, a kapijama sa Kotlin parovima, koje nose ideju, ostaje manje od tri sata do 09:00. Tvrdnja koja može da se obori: ako spajanje dođe na kraju, prvi zahtev telefona koji prođe ceo put na javnoj adresi stiže više od 90 minuta posle slanja naloga. Vremena su procena, nisu merena.

Drugi po redu: visina na telefonu i na serveru se razlikuju, ali ne zbog računa sa celim brojevima, nego zbog snimanja. Potez je upisan na drugom koraku od onog na kom je primenjen, `steps` je pomeren za jedan, ili stranica pauzira kad se sakrije. Test sa rundama koje skripta napravi u Node-u to ne vidi.

**Jedan test ili provera koji bi to razlikovao:** Pre nego što nalozi odu, kostur je na javnoj adresi, objavljen komandom taska 03, i tamo važe tri stvari: telefon i stranica za iPad dobiju po jedan odgovor našeg servera, sa zaglavljem `X-Contract-Version` · jedan upis u SQLite na volumenu preživi `kill -9` · provera zdravlja pokaže commit kostura. Rok: 45 minuta od `continue 04`. Ako prođe, spoj je čist i rizik ostaje unutar svakog dela. Ako ne prođe, znamo to 45 minuta posle početka, a ne na spajanju, i radimo samo to.

Za drugi način pucanja: 20 rundi za kriterijum 2 snima pravi klijent, na javnoj adresi, iz bar dva engine-a. Chrome na našim telefonima i Node na serveru su isti engine (V8), pa 20 rundi sa telefona drži engine stalnim. Drugi engine je WebKit, kroz Playwright ili Safari na Mac mini-ju, jer iPhone nemamo. Test ima i dve kontrole koje moraju da padnu: jedan promenjen potez menja ishod, a lažna visina diže brojač neslaganja. Bez toga „20 od 20" prolazi i kad ništa ne dokazuje.

**Sigurnost (za prethodna dva reda):** med. Da spoj nije opisan, to je pročitano, pa je tu sigurnost visoka. Da je baš to najverovatniji lom, a ne vođenje palcem ili razilaženje simulacije, srednja.

**Deep — okidač i razlog, ili "ne":** Da. Četiri okidača i jedan događaj.

- **Ugovor u upotrebi, veliki domet.** Prvi kod koji sprovodi ugovor. `contract/`, interfejs simulacije, oblik tabele događaja i koren repoa nasleđuju taskovi 05, 06 i 07, a nalozi idu na tri računara.
- **Istovremeni zahtevi i stanje koje preživljava restart.** `POST /api/run` mora da drži I1 i I2: dva ista zahteva u istom trenutku, i gašenje između upisa i odgovora. To je kriterijum 3. Obim je uzak: jedna komanda.
- **Slab oracle i kasni signal.** C1 je proba sa ljudima i po intake-u stiže na kraju. Kriterijum 2 može da prođe uz engine koji se ne menja. iPhone nemamo.
- **Bezbednost, u uskom obliku.** Tri tačke: nadimak iz javnog zahteva se prikazuje na stranici za iPad, koja je na istoj adresi kao panel operatera i njegov sačuvan ključ (I8) · kod prvi put čita `EVENT_SECRET`, a podrazumevana vrednost za lokalni rad ne sme da prođe na javnoj adresi · granice veličine i broja koraka moraju da se provere pre ponavljanja runde, jer kontejner ima pola jezgra. Pravila poverenja su iz taska 01 i tamo su već napadnuta; ovde se proverava samo da ih kod sprovodi. Falsifier može da teče dok lead pravi kostur, kao u tasku 01.
- **Događaj: isporuka sadrži uputstva za ljude i agente** (tri naloga). Traži proveru da čitalac može da ih izvrši doslovno. Agent koji radi po nalogu ne čita stanje, pa nalog sam mora da nosi commit ugovora, svoje foldere, komandu za pokretanje i proveru koju izvršilac sam pokreće.

Nije okidač: više razumnih alternativa. Arhitektura je odlučena u tasku 01.

**Pitanja za Luku:**

1. Da li prvo ide kostur koji prolazi ceo put sa primerima iz ugovora, objavljen na javnoj adresi, pa tek onda tri naloga? Preporuka: da. Košta oko 45 minuta pre uporednog rada (procena), a isti kostur treba tasku 03 za fazu 2.
2. Da li „razume se za 5 s" i vođenje palcem iz C1 smeju da se mere čim klijent proradi na telefonu, bez servera, a da za kraj taska ostane samo proba tri telefona preko javne adrese? Preporuka: da.
3. Da li izrada taskova 05, 06 i 07 sme da krene sa grane taska 04 čim provere 2 i 3 prođu na javnoj adresi, dok završni pregled taska 04 još traje? Preporuka: da. To je odstupanje od pravila da se grana pravi od `origin/main`; bez njega svaki krug pregleda taska 04 skida vreme sa kapija.
4. Da li koren repoa i `contract/` piše lead taska 04, provere za kriterijume 2 i 3 GPT u `tools/`, a pun P3 pod opterećenjem ostaje tasku 06? Preporuka: da.
5. Da li kaludev sme da objavljuje granu taska 04 na javnu adresu pre spajanja u `main`? Preporuka: da. Bez toga kriterijumi 1, 2, 3 i 6 ne mogu da se provere pre zatvaranja.

SEALED_READY 04
