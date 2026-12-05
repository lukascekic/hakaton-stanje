# Gemini pass — 02

**Do roka:** 11 h 48 min (nedelja, 2026-12-06 12:00; granica grafa za task 02: 02:00 — 1 h 48 min). *(Zabeleženo: 2026-12-06 00:12)*

*(Zamena za GPT na kapiji `sealed 02`; `claude-pass.md` i `gpt-pass.md` nisu otvarani.)*

## Sealed pass — 02

Odluke koje vidim:
1. **Upravljanje jednim palcem i ergonomija ekrana (360×640):** kako igrač vodi Kodee-ja levo-desno (relativno prevlačenje u donjoj zoni vs dodir leve/desne polovine) i gde stoji zona za palac da prst ne zaklanja donje platforme, kapije ni roj koji se penje odozdo.
2. **Prikaz problema i rešenja u brzini (glavno pitanje, min. 2 varijante u `design/`):** raspored najave neprijatelja (2–3 s unapred), 2 pa 3 kapije sa čipovima, sijalice za pomoć/IDE moć, povratne slike za pogodak (0,5 s ispravljen kod) i promašaj (približavanje roja + kratak bljesak tačnog rešenja), tako da čitanje stane u ≤ 1 s bez zaklanjanja putanje skoka.
3. **Pravila sa brojevima i ugovor fajla podešavanja (veza sa 01 i 05):** parametri skoka, razmaka platformi, krive ubrzanja (cilj: srednja runda 40–90 s, početnik preživi prvih 15 s), učestalosti kapija, prelaza sa 2 na 3 kapije, ponašanja roja/života, bodovanja i pragova/trajanja IDE i Air moći — zapisani i kao mašinski čitljiv fajl podešavanja čije jedinice (npr. logička mreža i ms/tikovi) odgovaraju determinističkom `sim/` iz taska `01-arhitektura`.
4. **Tvrdi budžeti za sadržaj (ugovor za task 08):** maksimalan broj znakova/reči za naziv neprijatelja, čip na kapiji (posebno pri 3 kapije na širini od 360 px — ~105 px po kapiji), ispravljen primer koji stoji 0,5 s, i pitanje za čoveka sa štanda na kraju runde — tako da rade i za kratke Kotlin simbole (`?.`, `!!`) i za paket „agenti i Air" (reči/ikonice).
5. **Vizuelni jezik, pristupačnost i sredstva (Kodee + oblik uz boju):** paleta, tipografija (JetBrains Mono za čipove/kod + čitljiv UI font), prepoznatljivi oblici nezavisni od boje (obična platforma, kapija, žuta „izmišljena" Air stepenica, neprijatelj, roj), i status grafike (zvanični fajlovi Kodee/logo vs geometrijski SVG crtež u Canvas-u).
6. **Informaciona hijerarhija ekrana i graciozno sečenje (ugovor za 05 i 07):**
   - Telefon (360×640): ulaz bez forme, HUD u igri, kraj runde (visina, učinak po činovima, bug koji je mučio + pitanje za štand, brz restart), oživljavanje (QR, 10 min tajmer, 3-2-1 nastavak), upis (3 sličice dodirom).
   - iPad (1024×768, čitljiv sa 3 m): kako rasporediti kulu sa aktivnim igračima, tabelu sata, tabelu regruta, kod od 3 sličice i QR bez gužve — i kako ekran izgleda kada operater isključi oživljavanje ili upis (ili ako se te opcije iseku po redu sečenja iz `00-init`).
   - Panel operatera: start jednim dodirom, reset sata, izbor paketa, podešavanja iz postavke (ime događaja, težina, nagrade), prekidači (oživljavanje, obavezan upis) i statistika uživo.
7. **Osećaj igre (DR-9, odeljak 5):** koje stavke osećaja (nulto kašnjenje dodira, trenutni restart, popustljivost kolizije, krive ubrzanja, bljesak/potres/kratki zastoj na pogotku i promašaju — bez zvuka u bučnoj sali) ulaze obavezno u prvu izradu taska 05, a koje se ostavljaju za kraj.
8. **Ime igre:** kratko, originalno englesko ime (bez preuzimanja iz postojećih igara) koje pokriva sve pakete sadržaja i o kome se slaže ceo tim.

Najvažnija pretpostavka:
Da igrač na telefonu od 360×640 u pokretnom skakaču koji ubrzava može istovremeno da upravlja skokom jednim palcem, poveže najavu neprijatelja na vrhu sa 2–3 čipa na kapijama i pogodi pravu kapiju za ≤ 1 s — i da će statična proba čitanja (slika pokazana 1 s) pouzdano izdvojiti dizajn koji opstaje i u pokretu, uključujući 3 kapije u redu i tekstualne pojmove iz paketa „agenti i Air", a ne samo dvoslovne Kotlin simbole.

Najverovatniji način na koji ovo pukne:
1. **Kolizija čitljivosti i prostora na 360 px (primarni kvar):** dizajn prođe mirnu statičnu probu na monitoru sa kratkim Kotlin čipovima (`?.` vs `!!`), ali na pravom telefonu palac zaklanja donju zonu, 3 kapije jedna pored druge (~105 px svaka) budu preuske za čitljiv tekst iz paketa „agenti i Air" i za sigurno sletanje, pa igrači počnu da ignorišu problem i skaču naslepo — čime propadaju JetBrains mehanika (M5) i povod za razgovor (M4).
2. **Raskorak ugovora i pretrpan iPad (sekundarni kvar):** brojevi u fajlu podešavanja ne odgovaraju jedinicama/šemi `sim/` iz taska 01 pa 05 mora da ih preračunava, ili skica iPad-a (1024×768) sabije svih 5 blokova odjednom tako da se sa 3 m ne čitaju ni kula ni kod od 3 sličice.
3. **Probijanje granice 02:00:** previše vremena ode na vizuelno doterivanje desetak ekrana umesto čvrstih žičanih/SVG skica u stvarnoj razmeri i budžeta za 05, 07 i 08, čime se zakasnelo otključava drugi talas izrade.

Jedan test ili provera koji bi to razlikovao:
**Proba čitanja od 1 s na pravom telefonu (360×640, ne na monitoru) u najtežem slučaju:** ispitanik (poželjno 3 osobe van tima, ili članovi koji nisu crtali varijantu) drži telefon jednom rukom sa palcem na predviđenoj zoni upravljanja; za svaku varijantu prikaza vidi 1 s kadar najave neprijatelja, pa tačno 1 s kadar sa **3 kapije** — jednom sa Kotlin simbolima i jednom sa rečima/sličicama za paket „agenti i Air" — zatim se slika sakrije i ispitanik odmah pokazuje prstom koju kapiju bira i kaže šta je problem. U istoj sesiji proveriti skicu iPad-a (1024×768 u stvarnoj razmeri) sa tačno 3 m da se potvrdi čitljivost kule, rekorda i koda od 3 sličice. Uspeh: ≥ 2/3 ispitanika tačno prepozna problem i kapiju bez zaklanjanja palcem na oba tipa čipa, i svi elementi iPad-a namenjeni daljini čitaju se sa 3 m.

Sigurnost (za prethodna dva reda): med — statična 1 s proba na telefonu sa palcem u položaju igranja najjeftinije hvata probleme čitljivosti i ergonomije pre pisanja koda, ali ne meri pun kognitivni teret u pokretu (to konačno dokazuje tek prvi pokretni prototip u tasku 05, checkpoint C1).

Deep — okidač i razlog, ili "ne":
**Da — Deep.** Aktiviraju se dva okidača rizika i jedan događaj iz mape u `.workflow/bootstrap.md`:
1. **Slab oracle i jaka zavisnost od korisnika:** čitljivost kapija za 1 s, čitljivost iPad-a sa 3 m, prirodnost kontrole palcem i utisak tima nemaju automatsku proveru. *Aktivira:* checkpoint-e sa pet polja, ranu proveru sa timom/ispitanicima (proba od 1 s na telefonu i 3 m na iPad-u) i prenos „prve stvarne upotrebe" na prvi pokretni prototip u 05.
2. **Više razumnih alternativa:** prikaz problema i kapija (obavezno min. 2 varijante), šema upravljanja jednim palcem, raspored 5 elemenata na iPad-u i ime igre. *Aktivira:* `recommend 02` (nezavisne preporuke oba modela, pa sinteza lead-a) — preporuka je da ga suzimo na najrizičnije izbore zbog granice 02:00 (pitanje 6 ispod).
3. **Događaj — deliverable je specifikacija/handoff za ljude i naredne taskove (05, 07, 08):** *Aktivira:* doslovnu proveru izvodljivosti u `review 02` za sva tri potrošača specifikacije (05 igra, 07 iPad/operater, 08 sadržaj), kao i usklađenost formata fajla podešavanja sa ugovorom iz taska 01.

*(Napomena: deep research u ovom tasku ne predlažem jer je granica 02:00 blizu, DR-6 i DR-9 su već tu, a otvoreno pitanje čitljivosti u 1 s je empirijsko i rešava se probom na telefonu.)*

Pitanja za Luku:
1. **[Gemini] Upravljanje jednim palcem:** Da li igrač vodi Kodee-ja relativnim prevlačenjem palca u donjoj zoni ekrana ili dodirom leve/desne polovine ekrana? *Preporuka:* relativno prevlačenje u donjoj traci ispod linije roja — daje preciznije ciljanje između 3 kapije bez zaklanjanja platformi i bez traženja dozvola za senzore.
2. **[Gemini] Sredstva za Kodee-ja i logo:** Da li već imamo zvanične SVG/PNG fajlove za Kodee-ja i JetBrains logo, ili dizajn treba da predvidi čiste geometrijske SVG siluete koje se lako crtaju u Canvas-u/HTML-u? *Preporuka:* ako zvanični fajlovi nisu već spremni, predvideti geometrijski SVG izgled sa jasnim slotom za zamenu zvaničnim fajlom ako stigne, da 02 i 05 ne čekaju.
3. **[Gemini] Jedinice u fajlu podešavanja (veza sa taskom 01):** Da li `02-dizajn` zadaje JSON podešavanja u logičkim/relativnim jedinicama i milisekundama (npr. širina polja `1000`, trajanja u `ms`) koje 01/05 čitaju direktno, ili čekamo da 01 prvo zada tačnu šemu za `sim/`? *Preporuka:* odmah zadati JSON sa celim brojevima u logičkim jedinicama (širina `1000`, vreme u `ms`) da 02 ne čeka 01, uz belešku da 01 samo potvrdi putanju fajla i konverziju u tikove od 1/60 s.
4. **[Gemini] Raspored iPad-a (1024×768) sa 3 m:** Da li svih pet elemenata (kula, tabela sata, tabela regruta, kod od 3 sličice, QR) moraju biti vidljivi istovremeno, ili kula + QR + kod stoje stalno dok se tabela sata i tabela regruta smenjuju svakih ~10 s? *Preporuka:* kula (levo), QR i krupni kod od 3 sličice (desno gore) stalno na ekranu radi čitljivosti sa 3 m, a dve tabele se smenjuju ili staju kompaktno desno dole — uz predviđen izgled kad su regruti/upis isključeni.
5. **[Gemini] Pravac za ime igre:** Da li ime igre treba da naglasi Kodee-ja/akciju skakanja (da radi i za paket Kotlin i za paket „agenti i Air"), ili konkretno Kotlin/Air? *Preporuka:* kratko akciono ime na engleskom (2–3 reči, lako za „Have you tried …?") vezano za Kodee-ja ili penjanje kroz kod, a JetBrains/Air u kratkom podnaslovu, da ime ostane tačno za sve pakete.
6. **[Gemini] Opseg `recommend 02` zbog granice 02:00:** S obzirom na to da je granica taska 02 u 02:00 (~1 h 45 min), da li `recommend 02` sužavamo samo na najrizičnije odluke (varijante prikaza kapija, upravljanje palcem, iPad raspored i predlozi imena), dok ostala pitanja i skice odmah razrađuje lead u `continue 02`? *Preporuka:* da — suženi `recommend 02` daje nezavisna rešenja tamo gde je najveći rizik, a čuva vreme da 05, 07 i 08 krenu na vreme.

SEALED_READY 02
