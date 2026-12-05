# Kostur braindumpa za `init`

**Kako se koristi.** Luka popuni mesta u uglastim zagradama i ceo tekst ispod crte zalepi u chat svom Claude-u u Air-u. Prvi red je `init`. Model tekst doslovno prenosi u `task.md` prvog taska, pa ga u sealed pass-u vide oba modela. Zato tekst ne upućuje na druge fajlove: sve što agent treba da zna stoji u njemu.

**Šta se ne popunjava napamet.** U odeljku „Šta su rekli organizator i mentori" stoji samo ono što su stvarno rekli. Sve ostalo je `unknown`. Naše pretpostavke imaju svoje mesto, u odeljku „Tim".

**Odeljak „Pravila dana" je glavni deo.** Agenti ga prepisuju u svaki task, pa važi kroz ceo rad, i kad niko od nas ne gleda plan.

---

init

## Postavka

[Zadatak, doslovno kako ga je dao organizator.]

## Šta su rekli organizator i mentori

Samo ono što su stvarno rekli. Što nije rečeno, ostaje `unknown`.

- Već rečeno, u mejlu od 4. decembra: JetBrains Air je obavezan, i u završnom demou se pokazuje kako je korišćen. Preporučen je WebStorm; može bilo koji JetBrains IDE koji podržava Air.
- Po čemu se ocenjuje, sa kojim težinama, i ko sudi: [… · unknown]
- Mera (skripta, test skup ili metrika) i njen udeo u oceni: [ima, i nosi … · nema · unknown]
- Koliko je važan Air, šta se računa kao dokaz, i sme li planiranje van njega: [… · unknown]
- Prezentacija, to jest trajanje, jezik, čiji laptop, sme li snimak: [… · unknown]
- Rok predaje, način predaje i kako se potvrđuje prijem: [… · unknown]
- Zadata tehnologija, licence, serveri organizatora: [… · unknown]

## Tim

Troje: [ime, ime, ime]. Svako radi na svom laptopu, u Air-u, i svako može da vodi task i da implementira. [ime] uz to proverava rezultat onako kako bi ga gledao žiri i drži prezentaciju. Radimo 24 sata, pa prezentujemo.

Radni rok se upisuje u pravilo 5, niže, da putuje sa pravilima u svaki task.

## Ako je nešto gore `unknown`

Ne pretpostavljaj odgovor. Šta dalje, zavisi od toga šta nedostaje:

- **Nedostaje nešto što menja izbor šta gradimo** (šta nosi bodove, mera, zadata tehnologija): predloži pitanje koje bi dalo odgovor, i uslovne opcije: „ako A, onda X; ako B, onda Y". Izbor zatvara Luka kad odobri okvir. Ako odgovor do tada ne stigne, bira se po pravilima ispod.
- **Nedostaje logistika** (način predaje, potvrda prijema, čiji laptop, jezik): ne čekaj. Pitanje stavi na karticu, a rad teče.

## Pravila dana

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: [nedelja, 2026-12-06 12:00] · [naša pretpostavka · potvrdio organizator]. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

## Šta tražimo od oba sealed pass-a

Sealed pass ostaje bez razrađenog rešenja, kako traži workflow. Uz ono što on inače sadrži:

- **Pitanja za organizatora i mentore** koja bi promenila šta gradimo. Dok smo na licu mesta, još možemo da ih postavimo.
- **Teme za deep research** koje bi pomogle izboru, svaka u jednoj rečenici; broj nije ograničen. Označi one koje blokiraju. Promptove pišeš tek kad Luka izabere teme.
- **Pravci koje vidiš,** svaki u jednoj rečenici, i šta bi presudilo između njih.

## Šta tražimo kasnije, kad Luka odobri okvir

- **Predlog šta gradimo.** Ako znamo šta nosi najviše bodova: kako do najboljeg rezultata po tome. Ako ne znamo: najviše tri ideje, a za svaku problem, šta se pokazuje u jednom toku i šta je dokaz.
- **Najtanji put od početka do kraja** za izabrani predlog. To je prvi task izrade u grafu.
- **Task za demo i prezentaciju** u grafu od početka. U njega ulazi skupljanje slika Air sesija iz ostalih taskova. Slajdovi, sadržaj i slike su u folderu `prezentacija/` u stanju; u `Dira:` tog taska upiši taj folder. Agent tog taska na kraju svake kapije šalje i fajlove iz `prezentacija/` koje je menjao ili dodao, svaki po imenu, da stignu na ostale laptopove.
- **Pravila dana** u intake-u svakog taska i u `decisions.md`.

## Ideje koje članovi donose

[Ideje članova, po jedna rečenica. Prolaze isti izbor kao i predlozi agenata.]
