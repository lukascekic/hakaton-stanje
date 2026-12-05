# Patchfall: Kodee-jeva borba protiv tipova koji ne odgovaraju

Najbolji odnos **vidljivosti, takmičarske napetosti, JetBrains veze i izvodljivosti** u ovoj proceni ima „Patchfall”: kratka Tetris-inspirisana arkada u kojoj igrač usmerava padajuće kod-kartice u odgovarajuće tipove, odbacuje očigledno loš predlog i pokušava da zadrži bug-meter na nuli. Lokalni rekord tera na revanš; IntelliJ IDEA demo pokaže kako IDE označava stvaran problem u pripremljenom primeru. U poređenju ispod ovaj spoj dobija **84,5/100** — to je kvalitativna autorska procena, ne rezultat testiranja niti garancija maksimalne ocene žirija.

Ovo je proširenje kandidata „Bug Beat”, ne izbor igre za tim i ne zamena za važeći tok `00-init`. Raniji Claude tekst o plesu nije pronađen u projektnim fajlovima; plesni pravac se ovde razmatra samo na osnovu korisničkog opisa.

## Šta je činjenica, a šta predlog

| Oznaka | Sadržaj |
|---|---|
| **Činjenica iz postavke** | Izazov je igra za štand studentskog hakatona sa približno 500 učesnika. Treba privući prolaznike, imati smisla za oko pet sekundi, raditi uz visok protok i ostaviti igraču nešto novo o JetBrains-u. |
| **Činjenica iz postavke** | Bodovi su Technical Execution 25%, Gameplay & Replayability 25%, Use of JetBrains Air 15%, Operator Experience 15%, Booth Fit & JetBrains Integration 10% i Presentation & Live Demo 10%. Projekat bez Air walkthrough-a u demou se ne boduje. |
| **Činjenica iz postavke** | Dopušteni su ekran/telefon, arkadni ili hibridni format; navedeni tragovi uključuju JetBrains IDE funkcije, poput inspekcija, refaktorisanja i prečica. |
| **Dizajnerski predlog** | „Patchfall” koristi tri lako prepoznatljive kategorije — `String`, `Number` i `Method` — plus traku `REJECT` za očigledno neispravan ili loš predlog. Padajuće pločice i tajming daju arkadni izazov bez dugog čitanja koda. |
| **Nepoznato / proveriti** | Raspoloživ laptop, veći ekran, kamera, prostor, osvetljenje, zvuk, internet/hotspot i tačan IDE nisu potvrđeni. Bodovi, protok i želja za revanšom u ovom dokumentu nisu izmereni. |
| **Ograničenje izvora** | Kaludevove ocene koristim kao stilski primer, ne kao činjenice. Sve ideje i ocene u tabeli ispod predstavljaju moju procenu po istim težinama. |

## Kandidati: mnogo pravaca, ali ne treba ih sve ugurati u jednu igru

| # | Ideja | Osnovna petlja | Zašto bi mogla da radi na štandu | Glavna slabost |
|---|---|---|---|---|
| 1 | **Typefall / Code Tetris** | Usmeri padajuće kartice `String`, `Number`, `Method` u odgovarajuću kolonu; spoji tačne tipove i izbegni bugove. | Tetris je odmah prepoznatljiv, a tipovi i boje mogu se čitati sa distance. | Ako su odgovori očigledni, brzo postaje repetitivno; ako kartice sadrže mnogo koda, usporava prolaznika. |
| 2 | **Clean Code Face-off** | Izaberi bolju od dve kratke verzije koda: jasniji naziv, manje dupliranja ili bezbedniji uslov. | Daje učenje i kratak razgovor o dobrom/lošem kodu; može da se igra na tastaturi. | Čitanje sitnog koda, subjektivni primeri i objašnjavanje posle svakog izbora mogu napraviti red. |
| 3 | **AI Slop Showdown: Fix or Flop** | Odaberi koji od dva unapred pripremljena predloga je ispravan, a koji sadrži uverljivu grešku. | Izaziva raspravu i direktno prati interesovanje za AI; publika može da pogodi pre igrača. | Svaki primer mora stručno da se proveri; bez pažljivo izabranog koda postaje pogađanje ili kviz znanja. |
| 4 | **IDE Myth Beat** | Na ritam odluči „POSTOJI / NE POSTOJI” za kratku tvrdnju o IDE-u; kamera bi mogla da prepozna gest, uz tastaturnu rezervu. | Jednostavan binarni izbor, pokretna grafika i „čekaj, IDE to može?” momenat. | Funkcionalnosti moraju biti proverene; kamera, muzika i tajming mogu otežati rad u buci ili bez prostora. |
| 5 | **Bug Beat: Dance-to-Debug** | Prati jednostavan ritam i poslednjim potezom izaberi vizuelno prikazanu popravku. | Ples privlači pogled i daje publici nešto da gleda. | Kamera i koreografija povećavaju tehnički rizik; nije svima prijatno da plešu, a greška može biti ili trivijalna ili previše tekstualna. |
| 6 | **Breakpoint Blitz** | Posmatraj tri stanja programa, pogodi gde se vrednost promenila pogrešno, pa otkrij trag u debuggeru. | Autentičan IDE trenutak i jasna priča „nađi uzrok”. | Nizak protok ako se objašnjava debugger; ekran s kodom teže se vidi izdaleka. |
| 7 | **Shortcut Hero: Kodee’s Throne** | U ritmu pritisni IDE prečice, pobedi prethodni rezultat i ostani na vrhu liste. | Veza sa JetBrains-om je neposredna, a rekord daje razlog za revanš. | Browser/OS mogu presresti prečice; Kaludevov predlog dodaje mrežu, telefone, tron i nagrade što uvećava obim. |

### Ponderisano bodovanje kandidata

Skala je 1–10 po kriterijumu; zbir se računa na 100 prema ponderima iz postavke. Ocene su **sopstvena, kvalitativna procena pre prototipa**. Tech ocenjuje odnos izvodljivosti i otpornosti; Air ocenjuje koliko se rad prirodno može razdvojiti i prikazati uz ljudski review, a ne pretpostavlja da je Air već korišćen. Sve igre i dalje moraju biti napravljene uz Air i imati walkthrough u demou.

| Ideja | Tech 25% | Gameplay 25% | Air 15% | Operator 15% | Booth fit 10% | Demo 10% | Ukupno / 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Patchfall: Code Tetris + Bug Reveal** | 8 | 9 | 8 | 8 | 9 | 9 | **84,5** |
| Typefall / Code Tetris | 8 | 8 | 7 | 8 | 9 | 8 | 79,5 |
| Breakpoint Blitz | 7 | 8 | 8 | 8 | 8 | 9 | 78,5 |
| Shortcut Hero: Kodee’s Throne | 7 | 8 | 8 | 7 | 9 | 8 | 77,0 |
| AI Slop Showdown | 7 | 8 | 7 | 7 | 8 | 8 | 74,5 |
| Clean Code Face-off | 8 | 7 | 7 | 8 | 7 | 7 | 74,0 |
| IDE Myth Beat | 6 | 8 | 7 | 6 | 9 | 9 | 72,5 |
| Bug Beat: Dance-to-Debug | 5 | 8 | 7 | 6 | 9 | 9 | 70,0 |

Račun za predlog: `8×0,25 + 9×0,25 + 8×0,15 + 8×0,15 + 9×0,10 + 9×0,10 = 8,45/10`, odnosno **84,5/100**. Razlika od Typefall-a dolazi iz vidljivog „REJECT”/bug ishoda, lakše demonstracije IDE veze i jasnijeg rekorda; to su hipoteze koje treba proveriti, ne izmereni bodovi. Ne postoji pouzdan način da se obeća „maksimalan broj poena” samo izborom ideje: izrada, stabilnost, Air walkthrough i prezentacija nose više od samog koncepta.

## Zašto je ovo spoj, a ne sedam igara u jednoj

„Patchfall” uzima **jednu glavnu mehaniku** iz Typefall-a — usmeravanje pločica prema kategoriji — i koristi je za jedan kratak debugging izazov. Pobednik se poredi sa lokalnim rekordom; to pozajmljuje takmičarski motiv iz „Shortcut Hero”, ali ne i neproveren sistem QR-glasanja, hotspota, druge stanice ili nagrada. Neki unapred provereni nivoi mogu imati jednu „AI suggested” pločicu koja je zapravo loš predlog; ona se odbacuje istim pravilom igre, pa „AI slop” nije poseban režim. „IDE Myth Beat” i kamera ostaju zasebne alternative, ne dodatne faze.

## Patchfall: pravilo i jedna runda

**Pravilo za ekran:** **„USMERI KOD U PRAVI TIP. ODBACI LOŠU POPRAVKU. ZAUSTAVI BUG.”**

Jedna runda traje ciljano **30–40 sekundi**; to je dizajnerska pretpostavka, ne izmeren protok. Igrač stoji ili sedi za laptopom. Ekran prikazuje tri velike kolone (`String`, `Number`, `Method`) i jednu crvenu `REJECT` zonu. Padajuće kartice imaju jednostavan simbol, naziv kategorije i najviše jedan kratak primer, npr. `"Kodee"`, `42` ili `save()`. Ovo je Tetris-lite, ne puna rekonstrukcija Tetrisa: nema rotiranja složenih oblika ni dugog tutorijala. Igrač bira kolonu levo/desno i potvrđuje spuštanje; pogodak pravi kombo i čisti deo bug-metra, pogrešan potez puni ga.

1. **Attract mode:** ekran prikazuje padajuću karticu i poruku „Uhvati pravi tip — obori rekord”. Krupan rezultat, boje i animacija objašnjavaju radnju bez tutoriala.
2. **Početak:** igrač pritisne jedan taster. Prve kartice su spore i uče pravilo kroz boju/oblik; nije potrebno poznavanje Java/Kotlin sintakse.
3. **Izazov:** tempo raste. Kartice koje se međusobno ne slažu prave „bug” animaciju; povremena, unapred proverena loša predložena izmena ide u `REJECT`. Ne koristi se generativni AI uživo.
4. **Rezultat:** skor, najbolji kombo, nivo bug-metra i mesto na lokalnoj top-listi. Na kraju se prikaže jedno pitanje „šta je IDE ovde uočio?” i kratak odgovor — ne pokreće se drugi režim.
5. **Revanš:** ekran zadrži rekord i pozove sledećeg izazivača da ga obori. Automatski nadimak izbegava unos ličnih podataka i moderaciju.

Publika može da viče „String!”, „Reject!” ili da pogodi sledeći potez; igra je čitljiva i kao mali nastup, ali ne zahteva telefone, internet ili skupno glasanje. Rekord se čuva lokalno na laptopu. Rang-lista je bonus za vraćanje, ne preduslov da igra radi.

## JetBrains veza: uoči problem, pa pokaži kako IDE pomaže

JetBrains deo je stvaran demo, ne tvrdnja da IDEA automatski popravlja svaki bag. U unapred pripremljenom, kratkom Java ili Kotlin primeru igrač vidi pogrešnu kombinaciju; prezenter otvara istu grešku u IntelliJ IDEA i pokaže inspekciju/editor highlight. Zvanična dokumentacija navodi da inspekcije pronalaze i označavaju probleme, a `Alt+Enter` prikazuje quick-fix/intention actions za one nalaze za koje je popravka podržana. Tačan primer i konkretnu quick-fix akciju treba proveriti uživo u ciljnoj verziji IDE-a pre demo-prezentacije.

- [Code inspections — IntelliJ IDEA documentation](https://www.jetbrains.com/help/idea/code-inspection.html)
- [Get results and fix problems — IntelliJ IDEA documentation](https://www.jetbrains.com/help/idea/resolving-problems.html)

Za učenje koristi se samo jedan proverljiv primer i jedna kratka rečenica objašnjenja, npr. „IDE je označio problem pre pokretanja; `Alt+Enter` nudi moguću akciju za ovaj konkretan nalaz.” Ne tvrditi da svaka inspekcija ima automatski fix, niti da igra koristi JetBrains AI ako to nije implementirano i provereno.

## Tehnički obim, kamera i operater

- **Najtanji prototip:** jedna lokalna web/desktop scena, 3 kolone, 10–15 ručno unetih kartica, tastatura, timer, skor i kraj runde. Bez kamere, telefona, servera i generisanja sadržaja uživo.
- **Otpornost:** jezgro radi na jednom laptopu bez mreže; lokalno sačuvan rekord preživi osvežavanje i ponovno pokretanje. Ako se aplikacija sruši, trenutna runda se resetuje uz jasnu poruku, ali ranije upisani rekordi ostaju. Ovo je predlog implementacije, ne ostvarena osobina.
- **Operator:** jedno pokretanje, jedno dugme `Start/Reset`, podešavanje težine i brisanje/rotacija rekorda po događaju. Minimalna top-lista koristi automatske nadimke; ne prikuplja e-mail ni druge lične podatke.
- **Kamera:** može se testirati kasnije kao izbor kolone pokretom ruke, ali laptop kamera, svetlo, kadar, kašnjenje i saglasnost korisnika nisu potvrđeni. Tastatura ostaje primarni i pristupačniji ulaz; igra i demo ne zavise od kamere.
- **Ekran i zvuk:** grafika treba da funkcioniše bez zvuka; muzika je opcionalna. Veliki ekran nije potvrđen, pa čitljivost sa deset metara mora se proveriti na stvarnoj opremi.

## Air: podela rada i dokaz u demou

Postavka zahteva izradu uz JetBrains Air i Air walkthrough u prezentaciji; bez njega nema bodovanja. Predložena podela, ako raspoloživi Air/agent nalozi to podrže:

| Radni tok | Zadatak agenta | Ljudska kontrola / dokaz |
|---|---|---|
| Igra | Osnovna scena, input, timer, scoring i bug-meter. | Pregledati pravilo i probati ivice: pogrešan input, pauza, restart i kraj runde. |
| Kartice i primeri | Pripremiti malu banku tipova i nekoliko namerno neispravnih predloga. | Ručno proveriti svaki odgovor i izbaciti dvosmislene/jezički netačne primere. |
| Rezultat/operator | Lokalni rekordi, reset i minimalni operatorski prikaz. | Proveriti da reset ne briše neželjeno podatke i da se rekord vraća posle restarta. |

To je **plan rada**, ne tvrdnja da su agenti ili projekat već pokrenuti. U walkthrough-u treba uživo prikazati Air sesije, stvarni zadatak koji je agent završio, diff koji je čovek pregledao i bar jednu odluku koju je čovek promenio ili odbio. Više agenata nije samo ukras: izabrati nezavisne zadatke/worktree-ove da ne menjaju iste fajlove.

## Kratak demo za žiri

| Redosled | Šta se vidi | Kriterijum |
|---|---|---|
| 1 | Attract screen u jednoj rečenici, odmah zatim 30-sekundna igriva runda. | Gameplay, Booth Fit |
| 2 | Pogrešna kartica puni bug-meter; tačan potez pravi kombo; rezultat stiže na lokalnu listu. | Gameplay, Technical Execution |
| 3 | Isti pripremljeni problem prikazan u IntelliJ IDEA; inspekcija i ponuđena akcija proverena unapred. | JetBrains integracija, Presentation |
| 4 | Air walkthrough: sesije, diff, review i primer ljudski izmenjenog/odbijenog izlaza. | Use of JetBrains Air — obavezno |
| 5 | Operater pokreće/resetuje rundu; kratko pokazati da rekord ostaje posle restartovanja. | Operator Experience, Technical Execution |

Vreme za svaku fazu treba uskladiti sa limitom prezentacije organizatora, koji u pregledanim kriterijumima nije preciziran. Air segment ne izostavljati.

## Rizici, najjeftinije provere i izbor rezervne ideje

| Rizik / nepoznanica | Posledica | Provera ili rezerva |
|---|---|---|
| Tipovi i kratki primeri možda nisu jasni početniku. | Igra postaje kviz programiranja umesto arkade. | Prvo koristiti boje/ikone i kratke oznake; proveriti da li novi igrač pogodi cilj bez objašnjenja. |
| Padajuće kartice su prelake ili prebrze. | Nema izazova ili se gube učesnici. | Podesiti brzinu na tri nivoa; tek nakon igrive verzije testirati 3–5 ljudi van tima. |
| Slaba JetBrains veza ili neispravan quick-fix primer. | Izgleda kao generički Tetris ili demo gubi poverenje. | Pokrenuti isti mali primer u izabranoj verziji IDE-a; koristiti samo ono što je stvarno označeno i proveriti predloženu akciju. |
| Kamera ili veći ekran nisu raspoloživi. | Gubitak pokreta ili vidljivosti. | Osnovna igra radi tastaturom na jednom laptopu; kamera i ekran su opcioni dodaci tek posle testa. |
| Loš AI primer je dvosmislen ili pogrešno označen. | Takmičarska igra uči netačnu praksu. | Bez živog generisanja; svaki primer ručno pregledati i povezati sa jasnim pravilom. Ukloniti AI pločice ako ne mogu brzo da se provere. |
| Runda i reset uspore protok. | Red na štandu. | Cilj 30–40 sekundi je pretpostavka; izmeriti stvarnu rundu i reset nakon minimalne implementacije. |
| Lokalna top-lista je zloupotrebljena ili obriše podatke. | Rekord postaje besmislen ili se gubi. | Automatski nadimci, ograničen broj unosa, operatorski reset uz potvrdu i test ponovnog pokretanja. |

Najjeftinija proba je papirni ili klikabilni ekran sa 3 kolone i 6 kartica: pokaže se pet sekundi bez usmenog objašnjenja, pa osoba objasni cilj i odigra jednu kratku rundu. Pošto je provera sa ljudima pre izrade uklonjena iz trenutnog okvira `00-init`, ovaj test je predlog **nakon minimalne igrive verzije**, ne promena tog dogovora. Beležiti razumevanje, trajanje, broj tačnih izbora, želju za revanšom i šta je osoba zapamtila o IDE-u.

Ako Typefall postane previše trivijalan, najjača rezerva je **Breakpoint Blitz**: isti vizuelni rezultat i rekord, ali manje padajućih pločica i jedan kratak „gde se vrednost pokvarila?” izazov. Ako su kartice s kodom presitne, prebaciti se na **IDE Myth Beat** samo uz tastaturni izbor i unapred proverene tvrdnje; kameru ne praviti uslovom.

## Zaključak

„Patchfall” je najperspektivniji **kandidat za dalju diskusiju** u ovom poređenju: Tetris-inspirisana petlja daje brz vizuelni ulaz, lokalni rekord podstiče revanš, a kratki IDEA prikaz povezuje igru sa stvarnim alatom. Najbolji spoj je mali: Typefall kao jedina mehanika, nekoliko proverenih „loših predloga” kao sadržaj, leaderboard i IDE reveal. Ples, obavezna kamera, telefonsko glasanje i više režima bi podigli složenost više nego što bi dokazano podigli bodove.

Ukupno **84,5/100** je poredbena hipoteza, ne obećanje rezultata. Pre bilo kakvog izbora treba potvrditi opremu i način Air walkthrough-a, napraviti najmanji igrivi primer, proveriti JetBrains demo u stvarnom IDE-u i tek onda uporediti kako ljudi razumeju rundu. Ovaj dokument ne proglašava konačnu igru, ne menja odluke u `00-init` i ne zamenjuje važeći tok `recommend 00`.