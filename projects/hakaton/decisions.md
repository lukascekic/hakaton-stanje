# Odluke — hakaton

Odluke **ovog projekta**. Format i kriterijum kad se odluka uopšte zapisuje: `.workflow/bootstrap.md` u repou, sekcija „Recording".

Odluke o samom workflow-u ne idu ovde — one žive u development folderu na laptopu:

```
C:\Users\L\Desktop\Workflow\Agents\discussion\decisions.md
```

Ovde takođe ide jedan red kad Luka svesno bira Fast uprkos Deep okidaču (D28).

---

## 2026-12-05 — Šta gradimo (task 00-init)

**Odluka:** Gradimo skakača naviše sa kapijama. Sadržaj je princip „neprijatelj i oružje": problem je najavljen, a rešenja su platforme sa čipom. Paket Kotlin ide prvi; Air je moć u igri od prvog dana; paket „agenti i Air" je drugi. Sloj za salu: oživljavanje regrutom, pa upis rezultata na štandu. Server je na kaludev-ovom serveru sa javnom adresom. · **Zašto:** tim je rekao da mu se raniji predlozi ne sviđaju mnogo i da je prvo zarazna igra, a zatim JetBrains elementi. Skakač ima visok plafon veštine, prostu fiziku i brz povratak u igru. Kapija ne traži čitanje pitanja ni drugi potez. · **Alternative i zašto ne:** loptice koje se odbijaju (prve po DR-9): niži plafon veštine, teža fizika. „Air Swarm" i „Don't Ship That!" (prvi po bodovima tri modela): tim ih nije hteo. Bug koji silazi i čip: po DR-9 samo padanje liči na reklamnu igricu. Igra u realnom vremenu: odbacuju je sva tri modela i DR-7.
**Osnov:** H — Lukin izbor u chatu, 2026-12-05 oko 22:45 (`00-init/task.md`, `Relayed human input`) · A — organizatori: jedan iPad, bez reda, igra na telefonima, svrha je pažnja i razgovor, tema Air · 3 — DR-6, DR-7, DR-9 · 5 — ocene lead-a (83 za skakača; nisu slepe).
**Nedokazano:** niko ništa nije igrao. Ne zna se da li se kapije čitaju u brzini, koliko traje runda, ni da li će ljudi tražiti nekoga da ih oživi. To proveravaju checkpoint-i C1, C2 i C3 u `00-init/task.md`. · **Confidence:** med · **Reverzibilnost:** skupa (posle taska 01 povratak na drugu igru košta više sati).

## 2026-12-05 — Pravila dana (task 00-init)

**Odluka:** Pravila dana ispod važe za svaki task ovog projekta i prepisana su u intake svakog taska, pod „Ograničenja". · **Zašto:** traži ih intake taska 00. · **Alternative i zašto ne:** nema.
**Osnov:** H — Luka, intake taska 00.
**Nedokazano:** — · **Confidence:** high · **Reverzibilnost:** trivijalna

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

## 2026-12-05 — Sealed pass na svakom tasku (task 00-init)

**Odluka:** Svaki task iz grafa ima sealed pass; može i Deep kad okidač okine. Tempo se proverava u 02:00; ako tada zaostajemo, Luka odlučuje o bržem pristupu. · **Zašto:** vremena ima, a kvalitet se ne žrtvuje, jer „Technical Execution" nosi 25%. · **Alternative i zašto ne:** `Sealed: ne` na svim taskovima izrade (predlog lead-a u verziji 1 grafa): Luka ga je odbio.
**Osnov:** H — Luka, chat, 2026-12-05 oko 23:05 (`00-init/task.md`, `Relayed human input`).
**Nedokazano:** koliko sealed pass i `reveal` stvarno traju po tasku; procena lead-a je 30 do 45 minuta. · **Confidence:** med · **Reverzibilnost:** trivijalna

## 2026-12-06 — Stack: TypeScript svuda (task 01-arhitektura)

**Odluka:** TypeScript na telefonu i na serveru; Node u Docker kontejneru; jedna deljena simulacija u `sim/`. Kotlin ne ulazi u kritični put. · **Zašto:** ponavljanje runde na serveru traži jednu simulaciju koja radi na oba mesta; sa jednim jezikom to je isti prevedeni kod, jedan build i najkraći put do prve verzije koja radi. · **Alternative i zašto ne:** Kotlin Multiplatform za simulaciju i server: na serveru jednako dobar, ali dva prevoda iste simulacije i teži alat na početku taska 04. Kotlin na telefonu: Kotlin/Wasm traži WasmGC, koji Safari ima tek od decembra 2024.
**Osnov:** H — Luka, chat, 2026-12-06 00:50: „Biram typescript" (`01-arhitektura/task.md`, `Relayed human input`) · 4 — oba modela su nezavisno preporučila isto · 2 — dokumentacija JetBrains-a za tvrdnju o WasmGC · 5 — procena vremena.
**Nedokazano:** koliko bi Kotlin stvarno koštao vremena; da li bi žiri više cenio Kotlin u kodu. · **Confidence:** med · **Reverzibilnost:** skupa (posle taska 04 jednosmerna do roka)

## 2026-12-06 — Rezultat računa server, ponavljanjem runde (task 01-arhitektura)

**Odluka:** Server iz semena, paketa, podešavanja i zapisa poteza sam ponovi rundu, i njegova visina je rezultat. Paket i podešavanja su podaci i server čuva svaku verziju koju je izdao. Runda sa drugom verzijom koda simulacije se odbija sa razlogom. `VERIFY_MODE=lenient` je rezerva, uz užu tvrdnju. Simulacija je čist TypeScript sa celim brojevima, bez sata i slučajnosti. · **Zašto:** ništa se ne veruje telefonu na reč, a ista simulacija daje i nastavak zamrznute runde iz zapisa. · **Alternative i zašto ne:** samo provera mogućeg: prolazi lažan zahtev sa najvećom mogućom visinom. Čuvanje starih verzija koda simulacije: nijedan slučaj koji se ocenjuje ga ne traži.
**Osnov:** 4 — obe nezavisne preporuke · A — celobrojne operacije su određene standardom jezika · 5 — ostalo. Stanje: nacrt, pre falsifier-a i pregleda; ako ga oni promene, dopisuje se nov zapis.
**Nedokazano:** da naš kod daje isto u Chrome-u, Safari-ju i Node-u; pokazuje provera P5, prvi korak taska 04. Na iPhone-u se ne proverava, jer uređaja nema. · **Confidence:** med · **Reverzibilnost:** skupa

## 2026-12-06 — Stanje: jedna SQLite tabela događaja (task 01-arhitektura)

**Odluka:** Server čuva jednu tabelu događaja u koju se samo dodaje, u trajnom Docker volumenu. Stanje u memoriji se pri startu izračuna iz nje. Potvrda ide tek posle `COMMIT`; ID radnje je jedinstven u tabeli. Položaji za kulu se ne čuvaju. Kod za upis se računa iz tajne i minuta. · **Zašto:** SQLite daje dokazano atomski upis i sam odbija dupli ID; oblik „samo dodaj" ne prepisuje istinu i ne traži izmene šeme dok taskovi rade uporedo. · **Alternative i zašto ne:** dnevnik u fajlu (prvi predlog lead-a): sami bismo pisali oporavak nedovršenog reda i prepoznavanje duplikata; ostaje kao rezerva iza iste tri operacije. Tabele stanja koje se menjaju na mestu (GPT-ov predlog): šema bi se menjala tokom izrade.
**Osnov:** 1 — GPT-ova proba sa `node:sqlite` na Node 22.23.4: proces ubijen pre `COMMIT` ne ostavlja ništa, ubijen posle ostavlja jedan red, ponovljen ključ ne dodaje red (`01-arhitektura/gpt-pass.md`) · 2 — `node:sqlite` je u Node-u 24 „release candidate" · 5 — izbor oblika tabele. Lead je promenio stav sa dnevnika u fajlu; razlog je u `claude-pass.md`, „Sinteza — 01". Stanje: nacrt, pre falsifier-a i pregleda.
**Nedokazano:** ista proba u pravom kontejneru sa volumenom (P3); brzina trajnog upisa na disku servera. Nestanak struje se ne tvrdi. · **Confidence:** med · **Reverzibilnost:** skupa posle taska 06; do tada laka, jer je mesto čuvanja iza tri operacije

## 2026-12-06 — Isporuka poruka i granice tvrdnji (task 01-arhitektura)

**Odluka:** Obični HTTP zahtevi i JSON, bez stalne veze, sve na jednoj adresi. Svaku komandu telefon čuva do odgovora i šalje ponovo pod istim ID-jem; server isti ID prima najviše jednom i vraća isti ishod. Tvrdimo: pad procesa i restart kontejnera bez gubitka potvrđenog; rad bez mreže za telefon koji je igru već otvorio. Ne tvrdimo: nestanak struje; ponašanje na iPhone-u i iPad-u van onoga što piše u zvaničnoj dokumentaciji. · **Zašto:** loš Wi-Fi, pad servera i rad bez mreže su za telefon isti događaj, pa ih pokriva jedan mehanizam. · **Alternative i zašto ne:** WebSocket ili SSE: stalna veza na telefonima puca pri zaključavanju i promeni mreže (DR-7, DR-8).
**Osnov:** H — Luka, 2026-12-06 00:38: obim rada bez mreže, bez iPhone-a i iPad-a, proba u Safari-ju na Mac mini-ju · 3 — DR-7, DR-8 · 2 — zvanična dokumentacija za Safari, sa datumima, u `docs/arhitektura.md` · 5 — ostalo. Stanje: nacrt, pre falsifier-a i pregleda.
**Nedokazano:** provere P1 do P4 još nisu izvršene. · **Confidence:** med · **Reverzibilnost:** skupa

## 2026-12-06 — Izmena posle falsifier-a: potvrda i tabela su odvojene (task 01-arhitektura)

**Odluka:** Menja zapis „Rezultat računa server" u jednoj tački: runda sa drugom verzijom koda simulacije se više ne odbija. Svaka ispravno poslata runda se potvrđuje i zapisuje; runda sa starom verzijom, od pre reseta ili zakasnela ne ulazi na tabelu, i igrač vidi zašto. Uz svaki rezultat se pamti kako je proveren (`replay` ili `bounds`). U režimu `replay` na tabeli su samo ponovljene runde; u rezervnom režimu `lenient` svi, uz oznaku da tabela nije proverena. Sačuvan ishod se vraća pre svake provere po trenutnim pravilima. · **Zašto:** telefon bi inače posle objave izgubio rundu za koju je već prikazao „sačuvano"; rezultati različitog porekla ne smeju neoznačeni da odlučuju o nagradi. · **Alternative i zašto ne:** odbijanje stare verzije (prvi nacrt): gubi rundu. Čuvanje starih verzija koda na serveru: runda se ne gubi ni bez toga. Prazna tabela u rezervnom režimu (preporuka falsifier-a): rezerva tada ne služi ničemu.
**Osnov:** 4 — falsifier drugog modela, nalazi 1 i 6 (`01-arhitektura/gpt-pass.md`); odgovor lead-a u `claude-pass.md`, „Odgovor na falsifier — 01" · 5 — pravilo za tabelu u rezervnom režimu je izbor lead-a i čeka pregled.
**Nedokazano:** provere P6 i P7 nisu izvršene. · **Confidence:** med · **Reverzibilnost:** skupa posle taska 06

## 2026-12-06 — Upravljanje i potez MOVE (task 02-dizajn)

**Odluka:** Igrač vodi Kodee-ja relativnim prevlačenjem palca u donjoj polovini ekrana. Potez MOVE nosi cilj po širini, 0 do 1023; u simulaciji je to `vrednost × 90` jedinica od 1/256 px, u svetu širokom 360 px. Na ivicama je zid. · **Zašto:** palac ne zaklanja Kodee-ja ni kapije i ne traži dozvolu za senzor; 360 × 256 / 1024 je ceo broj. · **Alternative i zašto ne:** dodir leve ili desne polovine ekrana: grublje ciljanje između tri kapije. Naginjanje telefona: iOS traži dozvolu.
**Osnov:** H — Luka, 2026-12-06 oko 01:05, odgovor 6 uz `continue 02` · 4 — predlog iz Gemini-jevog sealed pass-a · 5 — brojevi pretvaranja su izbor lead-a; čekaju pregled i potvrdu taska 01.
**Nedokazano:** da je prevlačenje prirodno u igri; meri checkpoint C2, u tasku 05. · **Confidence:** med · **Reverzibilnost:** skupa posle taska 05, jer menja zapis poteza

## 2026-12-06 — Ime i Kodee (task 02-dizajn)

**Odluka:** Radni naziv igre je „Kodee Jump". Kodee je zvanična slika, koja se pomera i naginje kao celina; dok fajlovi ne stignu, stoji geometrijska zamena. Ekran štanda se u demou prikazuje na MacBook-u, jer iPad-a nema. · **Zašto:** Lukina reč. · **Alternative i zašto ne:** svoj crtež Kodee-ja: nije izabran. Ime sa drugom rečju umesto „Jump", na primer „Kodee Climb": predlog lead-a, vidi „Nedokazano".
**Osnov:** H — Luka, 2026-12-06 oko 01:05, odgovori 3, 4, 5, 7 i 10 uz `continue 02` · 2, slabo — pretraga istog dana nije našla igru tog imena; Kodee je po sažetku pravila Kotlin Foundation pod licencom CC BY 4.0, uz navođenje autora. Cele stranice nisu čitane.
**Nedokazano:** ime zvuči kao „Doodle Jump", a kriterijum 7 taska 02 traži da ime bude naše; Jana i kaludev ga još nisu videli (kriterijum 8). To je pitanje 1 na kartici taska 02. · **Confidence:** low za ime, high za ostalo · **Reverzibilnost:** trivijalna do predaje

## 2026-12-06 — Posle prvog kruga pregleda: tabela, ključ radnje, dozvole (task 01-arhitektura)

**Odluka:** Dopunjuje dva prethodna zapisa taska 01. (1) Ključ radnje je vrsta komande i ID; isti ključ koriste telefon i tabela događaja. (2) Da li je runda na tabeli svog sata odlučuje se pri prihvatanju i ne menja se: redom važe događaj, sat, verzija simulacije, dozvola, upis na štandu. Runda druge verzije simulacije nikad nije na tabeli i prima se bez provere visine (`verify: "none"`). U rezervnom režimu runda iste verzije jeste na tabeli, a red nosi svoj način provere; ko tada dobija nagradu odlučuje operater. (3) Dozvola za nastavak koja je stigla do `ready` ne ističe. Jedna runda se upisuje jednom i donosi najviše jedan život. (4) Pristup panelu se proverava pre vraćanja sačuvanog ishoda. (5) Javna adresa je poddomen, nikad goli domen; tajna servera se ne menja dok događaj traje. · **Zašto:** u nacrtu 2 je redovan tok oživljavanja završavao greškom, promena režima je mogla da promeni dobitnika prošlog sata, a nova verzija je mogla da odbije ispravnu staru rundu. · **Alternative i zašto ne:** odlaganje nagrade dok server ponovo ne proveri runde (drugi put iz nalaza B6): odloženo, u `Deferred` taska 01. Prepoznavanje uređaja umesto sačuvanog identiteta: iPhone-i istog modela daju skoro isti otisak, pa bi odbijalo poštene regrute.
**Osnov:** 4 — pregled drugog modela, krug 1, pozivi A i B (`01-arhitektura/gpt-pass.md`); odgovor lead-a u `claude-pass.md`, „Apply — 01, krug 1" · H — Luka, chat, 2026-12-06 oko 01:40: pravilo o domenu · 2 — dokumentacija WebKit-a i Apple-a o zaštiti od prepoznavanja uređaja u Safari-ju. Stanje: čeka krug 2 pregleda; Lukin odgovor na pitanje 10 (uža tvrdnja o identitetu) još nije dat.
**Nedokazano:** provere P1 do P7 nisu izvršene; izbor za nagradu u rezervnom režimu nije potvrđen. · **Confidence:** med · **Reverzibilnost:** skupa posle taska 04, jer po ugovoru tada rade tri laptopa

## 2026-12-06 — Posle drugog kruga pregleda: dobitnik sata i identitet (task 01-arhitektura)

**Odluka:** Ispravlja prethodni zapis u dve tačke i dodaje jednu. (1) Netačno je bilo da se mesto na tabeli zaključava pri prihvatanju runde. Zaključava se ocena runde: visina, način provere, da li je stigla na vreme i da li je dozvola važila. Mesto na tabeli zavisi od ocene i od dva kasnija događaja, upisa na štandu i sakrivanja igrača. (2) Dobitnika sata više ne bira operater. Dobitnik se bira samo među rundama koje je server ponovio, tabela je konačna 120 s posle kraja sata, i tada se dobitnik upisuje kao događaj i više se ne menja. (3) Oživljavanje važi „jednom po sačuvanom browseru"; identitet se pravi pod bravom browsera, a browser bez nje u jednom retkom slučaju daje dva identiteta, što se ponaša kao dva uređaja. · **Zašto:** dve istorije sa istim prvim redom tabele mogu imati različitu najbolju ponovljenu rundu, pa mešovita tabela ne daje proveren poredak; upis na štandu po definiciji menja tabelu posle prihvatanja. · **Alternative i zašto ne:** ručna dodela nagrade (izbor lead-a iz kruga 1): tražila bi još pravila o tome šta operater vidi i gde se izbor pamti. Prepoznavanje uređaja: odbijalo bi poštene regrute sa istim modelom telefona.
**Osnov:** 4 — pregled drugog modela, krug 2, nalazi A2.2 i B6 sa dve izračunate istorije (`01-arhitektura/gpt-pass.md`) · H — Luka, chat, 2026-12-06 oko 02:00: „prihvatam predlog, jednom po sacuvanom browseru". Stanje: čeka krug 3 pregleda.
**Nedokazano:** provere P4, P6 i P7 nisu izvršene. · **Confidence:** med · **Reverzibilnost:** skupa posle taska 04

## 2026-12-06 — Prikaz kapija: varijanta C (task 02-dizajn)

**Odluka:** Problem i rešenja se prikazuju po varijanti C: traka pri vrhu ekrana najavljuje problem i nosi malu kopiju čipova, istim redom kao kapije. Čim red kapija uđe u kadar, traka se skupi na jedan red sa problemom. · **Zašto:** izbor tima; Luka, 2026-12-06 oko 02:25: „Najviše nam se sviđa C". Odluka pada ranije nego kod druge dve varijante, jer se čipovi vide pre kapija. · **Alternative i zašto ne:** A, samo problem u traci: odluka tek kad se vide kapije. B, problem na pločici ispod kapija (uslovna preporuka lead-a): tim je izabrao C.
**Osnov:** H — Luka u ime tima, chat uz `apply 02` · 5 — utisak tima da se sve tri varijante vide jasno, bez merenja.
**Nedokazano:** da se C čita pri tempu sa kraja runde, oko 1 do 1,5 s. Proba čitanja to nije merila: po Lukinoj odluci trajala je 4 s i duže, a pitala je posle nestanka slike, pa je merila pamćenje. Meri igriva verzija u tasku 05. Ko je od tima osim Luke gledao varijante nije zapisano. · **Confidence:** med · **Reverzibilnost:** trivijalna do izrade kapija u tasku 05, posle toga skupa

## 2026-12-06 — Ime je potvrđeno, tim se slaže (task 02-dizajn)

**Odluka:** Ime igre ostaje „Kodee Jump". Jana i kaludev su videli varijantu C i ime, i slažu se. · **Zašto:** Lukina reč, pošto je na kartici video da ime zvuči kao „Doodle Jump". · **Alternative i zašto ne:** „Kodee Climb" i slična imena (predlog lead-a): Luka je zadržao „Kodee Jump".
**Osnov:** H — Luka, 2026-12-06 oko 02:55, odgovori 2 i 3 uz `continue 02`. Saglasnost Jane i kaludev-a prenosi Luka; nije stigla od njih.
**Nedokazano:** kako će žiri pročitati ime. · **Confidence:** high da je to odluka tima · **Reverzibilnost:** trivijalna do predaje

## 2026-12-06 — Izgled JetBrains IDE-a i kapije kroz koje se prolazi (task 02-dizajn)

**Odluka:** Igra izgleda kao Kotlin fajl otvoren u JetBrains IDE-u: visina je broj linije, najava problema je prozorčić inspekcije, kapije su ponuđene ispravke, roj je panel Problems, PLAY je dugme Run. Kodee i logo su zvanični fajlovi. Platforme su komadi koda, uz prekidač za obične trake. Kapija nije platforma: to je traka od 92 px kroz koju Kodee proleti, a bira ploča u kojoj je njegov centar kad pređe liniju okidanja. · **Zašto:** Lukine primedbe na prvi izgled (pravi Kodee, JetBrains boje i logo, prozirne kapije, možda izgled IDE-a, dizajn izgleda generisano), pa njegovo „prihvatam sve preporuke" na makete. · **Alternative i zašto ne:** prvi izgled, tamna pozadina sa ljubičastim karticama i nacrtanom zamenom za Kodee-ja: tim ga je odbio. Platforme kao obične trake: ostaju kao rezerva. Kapije kao platforme: Luka je predložio prolazak.
**Osnov:** H — Luka, 2026-12-06 oko 02:55 i 03:10, chat uz `continue 02` · 1 — doslednost brojeva za traku kapije, `design/check-tuning.mjs` · 5 — ostalo; brojevi trake su izbor lead-a i čekaju pregled.
**Nedokazano:** da li kod na platformama u pokretu smeta čitanju ploča; da li je prolazak kroz ploču prirodan u igri; pravila za upotrebu logoa nisu pročitana. · **Confidence:** med · **Reverzibilnost:** trivijalna do izrade u taskovima 05 i 07, posle toga skupa

## 2026-12-06 — Okidač „tajne i bezbednost" je sužen (task 06-server-i-sala)

**Odluka:** U tasku 06 okidač „tajne i bezbednost" ne dobija falsifier u zasebnom pozivu ni svoj poziv pregleda. Falsifier ide u istom pozivu sa `challenge 06`. Četiri provere ulaze u pregled ispravnosti podataka: ključ na svakoj putanji panela, ključ pre sačuvanog ishoda, potpis opisa runde, ključevi van adrese i dnevnika. · **Zašto:** nagrada je mala, pravila pristupa su u tasku 01 prošla falsifier i tri kruga pregleda, a za izradu po računu ostaje oko tri sata. · **Alternative i zašto ne:** puna mera po mapi okidača, koju traži Gemini-jev sealed pass: jedan poziv reviewer-a više, u tasku koji po računu jedva staje.
**Osnov:** H — kaludev, koji vodi task; chat, 2026-12-06 oko 04:00: „sve po preporuki", kao odgovor na karticu sa odlukom B (`06-server-i-sala/task.md`, `Relayed human input`). Preporuka je bila iz Claude-ovog sealed pass-a i lead-a.
**Nedokazano:** da pregled ispravnosti podataka stvarno pokrije sve četiri provere; vidi se u `review 06`. · **Confidence:** med · **Reverzibilnost:** trivijalna do `review 06`

## 2026-12-06 — Bez dodatnog života; kod za upis su cifre (task 02-dizajn)

**Odluka:** (1) Upis koda na štandu ne donosi dodatni život. Runda se posle pada nastavlja najviše jednom, i samo oživljavanjem regrutom. Upis donosi mesto na tabeli sata. (2) Kod za upis su tri cifre od 0 do 9, `bankSymbols: 10`, umesto osam simbola. · **Zašto:** Lukina reč: plan je bio samo oživljavanje regrutom, a cifre su jednostavnije. Život je stigao iz razrade taska 00 (`00-init/task.md`, red 909, predlog lead-a, nivo 5) i ugovora taska 01, a ne iz izbora tima. · **Alternative i zašto ne:** zadržati život, koji radi bez mreže i daje razlog da se dođe ponovo: ekran pada ima tri izbora, a server jednu vrstu dozvole više.
**Osnov:** H — Luka, 2026-12-06 oko 04:05 (chat) i 04:08 (odgovor na pitanje).
**Nedokazano:** da li ljudi dolaze na štand radi mesta na tabeli i bez života. · **Confidence:** high da je to odluka tima · **Reverzibilnost:** trivijalna u dizajnu; u ugovoru je to izmena za task 04, koji je sada vlasnik `docs/ugovor.md`


## 2026-12-06 — Igra na kaludev-ovom serveru, iza postojećeg Caddy-ja (task 03-server)

**Odluka:** Igra radi na `https://hakaton.autoservisx.rs`: Cloudflare (režim Full) → Caddy koji već služi AutoServisX → kontejner `hakaton-game` na mreži `hakaton-edge`, na kojoj su samo Caddy i igra. U tuđem je promenjeno tačno dvoje: Caddy je priključen na `hakaton-edge`, i na kraj `/root/AutoServisX/infra/Caddyfile` je dopisano pet redova. Objavljuje se samo sa `node deploy/deploy.mjs`; dok igra radi, AutoServisX se ne objavljuje. Podaci igre su u volumenu `hakaton-data`, ne u Postgres-u AutoServisX-a. · **Zašto:** isti put već radi za postojeći sajt, i iz sale; tuđi servisi se ne restartuju; igra ne vidi bazu, keš ni aplikaciju. · **Alternative i zašto ne:** zapis u DNS-u mimo Cloudflare-a — otkriva adresu servera i traži novi sertifikat; drugi ulaz na 80/443 — sudara se sa postojećim Caddy-jem; tabela u postojećoj bazi — širi domet greške na produkcionu bazu.
**Osnov:** 1 — K0 do K3 na serveru (`03-server/task.md`, dnevnik izrade): vremena pokretanja svih pet postojećih kontejnera ista kao pre, 0 restarta, tri spoljne provere prolaze, `diff` Caddyfile-a pokazuje samo naš blok. H — kaludev: okvir (00:38), ime (02:00).
**Nedokazano:** ponašanje kad se Caddy kontejner ponovo napravi (gubi `hakaton-edge`; komanda je u README-u) · obnova sertifikata za ime igre posle 2027-03-06. · **Confidence:** high · **Reverzibilnost:** trivijalna (`deploy/teardown.md`)

## 2026-12-06 — Prihvaćeni rizici pri zatvaranju (task 03-server)

**Odluka:** (1) `krug 3: stani`: task se zatvara posle trećeg kruga potvrde, a ispravke nalaza D1, D2 i D3 (`03-server/claude-pass.md`, „Apply — 03, krug 3") nije nezavisno proverio niko osim lead-a. (2) Odstupanje od kriterijuma 5: zamenjeni žeton probe ostaje u zapisu sesije taska 03, na pet mesta; žeton je zamenjen u 02:28 i stari vraća 401, a sesija se ne šalje. · **Zašto:** (1) vreme; sva tri slučaja su retka i pokrivena probom na suvo (56 od 56). (2) žeton više ništa ne otvara. · **Alternative i zašto ne:** (1) još jedan krug potvrde, oko 30 minuta — preporuka lead-a, član je izabrao drugačije; (2) brisanje vrednosti iz fajla zapisa posle zatvaranja sesije — nije izabrano.
**Osnov:** H — kaludev, koji vodi task: „apply 03 krug 3 stani" (chat, 2026-12-06 04:15) i „prihvatam" (chat, 03:38); oba doslovno u `03-server/task.md`, `Relayed human input`.
**Nedokazano:** da ispravke D1 do D3 nemaju grešku koju bi nezavisna provera našla; u krugovima 2 i 3 prepravka lead-a je četiri puta unela novu grešku. · **Confidence:** med · **Reverzibilnost:** trivijalna (novi krug potvrde može da se pokrene kad god)

## 2026-12-06 — Paket sadržaja: bez `recommend`, tekstovi na engleskom (task 08-sadrzaj)

**Odluka:** (1) Okidač „više razumnih alternativa" (koji Kotlin parovi) ne dobija `recommend`. Umesto toga Gemini traži protivprimer za svaku zamku: u `challenge 08`, nad tabelom parova, i u `review 08`, nad gotovim fajlovima. (2) Tekstovi u paketima sadržaja (`label`, `why`, `fixed`, `ask`) su na engleskom, `lang: "en"`. Primer u `docs/ugovor.md`, odeljak 9, ima srpski; oblik paketa se ne menja. · **Zašto:** (1) parove ne bira ukus nego dokaz: par čiji fajl ne prođe prevođenje i pokretanje ne ulazi. Ušteda je oko 20 do 30 minuta. (2) UI je na engleskom, pa ekran ne meša jezike. · **Alternative i zašto ne:** (1) `recommend` na oba modela, pa sinteza: dva nezavisna spiska parova, ali za 20 do 30 minuta, a izbor bi i posle toga prolazio istu proveru; (2) srpski, kao u primeru iz ugovora: ekran na kraju runde bi mešao jezike.
**Osnov:** H — Jana, koja vodi task, 2026-12-06 04:25, preko Luke u chatu: „5. radi po preporuci" i „1. tekst je na engleskom" (`08-sadrzaj/task.md`, `Relayed human input`). Preporuke su iz Claude-ovog i Gemini-jevog sealed pass-a.
**Nedokazano:** da traženje protivprimera nađe ono što bi našla nezavisna preporuka drugog modela. · **Confidence:** med · **Reverzibilnost:** trivijalna (`recommend 08` može da se pokrene pre izrade; jezik se menja u fajlu paketa)

## 2026-12-06 — Rok predaje 11:15 i predaja kroz Google formu (task 09-demo)

**Odluka:** Radni rok je 2026-12-06 u 11:15, umesto u 12:00. Predaja ide kroz Google formu i ima dve stavke: link na javan GitHub i logove Air sesija, najviše pet. Rokovi taskova („najkasnije do" iz grafa) se ne menjaju i ništa se još ne seče; ako bude tesno, odlučuje se u 08:00. · **Zašto:** organizator je pomerio rok ranije; rokovi taskova i sečenje su Lukina reč. · **Alternative i zašto ne:** pomeriti sve rokove taskova 45 minuta ranije: Luka to nije izabrao, jer izrada ide po planu.
**Osnov:** A — organizator, preko Luke (`user assertion`), 2026-12-06 05:17 · H — Luka, za rokove taskova i sečenje (doslovno u `09-demo/task.md`, `Relayed human input`).
**Nedokazano:** da forma prima i drugi link; kako se potvrđuje prijem; kada žiri počinje obilazak stolova. · **Confidence:** high · **Reverzibilnost:** jednosmerna (rok je spoljni)

## 2026-12-06 — Demo: sužen okidač „nepovratno i tajne" i predaja dva javna repoa (task 09-demo)

**Odluka:** (1) Task 09 je Deep, a okidač „nepovratno i tajne" je sužen. Falsifier ide u istom pozivu sa `challenge 09`. Bezbednost je jedan zaseban Gemini pregled, samo nad onim što se objavljuje: pet logova sesija, istorija oba repoa i komanda za gašenje servera u demou. Luka odobrava pre nego što repo postane javan i pre slanja forme. (2) Predaju se dva odvojena javna repoa. U formu ide repo koda, `hakaton-jetbrains-2026`. Njegov README dobija odeljak sa linkom na `hakaton-stanje`, i oba repoa dobijaju tag `predaja`. Uslovi za objavu su sken tajni nad celom istorijom oba repoa (`deploy/scan-secrets.mjs`) i saglasnost Jane i kaludev-a za njihove reči, imena i imejl adrese iz commit-a. · **Zašto:** (1) pun opseg po mapi traži dva poziva više, a uži pokriva iste stvarne rizike: tajnu u onome što se objavljuje i gašenje tuđeg servisa. (2) Organizator kaže da kod sigurno gleda, pa je pravi repo sa istorijom jači dokaz. Kartice i pregledi u repou stanja pokazuju usmeravanje agenata, koje se u logu sesije vođene kapijama slabo vidi. · **Alternative i zašto ne:** (1) zaseban falsifier i zaseban bezbednosni pregled: više vremena, a isti obim. (2) Git submodule: daje isto što i link i tag, a dodaje `.gitmodules` u `main` dok tim radi. Novi repo samo za predaju: veštačka istorija i nije repo u kome smo radili. GitHub organizacija: prenos repoa i promena adrese na tri računara.
**Osnov:** H — Luka, 2026-12-06 05:37, „po preporuci: 1, 2" (doslovno u `09-demo/task.md`, `Relayed human input`). Preporuke su iz `reveal 09` (Claude) i Gemini-jevog sealed pass-a (pitanje 2).
**Nedokazano:** da sken nađe svaku tajnu u istoriji (skripta nalazi samo svoje obrasce); da Jana i kaludev pristanu. · **Confidence:** med · **Reverzibilnost:** jednosmerna (objava repoa)

## 2026-12-06 — Igra: nastavak posle pada u simulaciji, nova definicija C2, mesto prave kapije (task 05-igra)

**Odluka:** (1) Potez CONTINUE (nastavak posle oživljavanja) u `sim/` piše task 05, a ne task 06. Task 06 ne dira `sim/`. (2) Checkpoint C2 iz `00-init` se menja: na redovima bez sijalice, sa dve kapije, traži se bar 21 tačan izbor od bar 30. Redovi sa tri kapije i sa sijalicom se vode odvojeno. Rok je odmah posle faze 1 taska 05. Pravilo za stop ostaje isto. (3) Mesto prave kapije meša i korak u kome je red nastao, ako bot koji pamti mesta iz prethodne runde istog semena pogađa preko 90%. Platforme ostaju iste za sve u satu. · **Zašto:** (1) Po ugovoru je `sim/` Lukin folder, a „Dira" taska 06 ga nema; kostur taska 04 je u komentaru dao CONTINUE tasku 06. (2) Na redu sa dve kapije nasumičan izbor pogađa 50%, pa stari prag „bar polovina" na 30 susreta propušta i igrača koji ne čita, u 57% slučajeva; novi prag ga propušta u 2%, a igrača koji stvarno pogađa 75% u 80%. (3) Svi u istom satu imaju isto seme, a seme određuje mesto prave kapije, pa igrač koji se vraća može da prolazi kapije napamet, bez čitanja. · **Alternative i zašto ne:** (1) CONTINUE u tasku 06: task 06 bi menjao `SIM_VERSION` i tuđi folder. (2) Prag 50%: ne razlikuje čitanje od slučaja. (3) Više staza po satu preko `variant`: traži izmenu izdavanja opisa runde na serveru (task 06), a mesto se i dalje pamti po stazi.
**Osnov:** H — Luka, 2026-12-06 oko 06:00, „okvir odobren, sve po preporuci osim 8" (doslovno u `05-igra/task.md`, `Relayed human input`); preporuke iz sealed pass-ova Claude-a i Gemini-ja, framing diff u `05-igra/claude-pass.md`. Za (1) i A: `docs/ugovor.md`, tabela „Šta kome treba"; kostur `sim/src/index.ts` na `origin/task/04-najtanji-put` (`97512ad`), redovi 173 i 252. Za (2) račun binomne raspodele (nivo 1). Za (3) A: `docs/arhitektura.md` i `docs/dizajn.md` §1; da se mesto stvarno pamti, pokazuje tek bot-test.
**Nedokazano:** da će igrači birati nasumično ili napamet; da li izrada uopšte pravi pamtljivo mesto. · **Confidence:** med · **Reverzibilnost:** trivijalna za (2); skupa za (1) i (3) posle objave, jer menjaju `SIM_VERSION`
