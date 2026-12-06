## Za Luku — 2026-12-06 03:00 (task vodi kaludev)

**Do roka: 9 h.**

Stanje: `sealed` — oba pass-a su u repou stanja i čekaju `reveal 06`. Task 01 je zatvoren (02:40).
Od poslednjeg puta: Sealed pass-ovi nisu pisani kod kaludev-a. Claude-ov je Luka greškom pokrenuo na svom računaru (Fable 5.2, `claude-pass.md`, commit stanja `2af5825`). Drugi je pokrenula Jana u Antigravity-ju (Gemini, `gemini-pass.md`, commit stanja `30231d9`); `gpt-pass.md` je prazan. · Lukina reč je doslovno u `Relayed human input`: task ipak radi kaludev, kod sebe, sa Opus-om i Sol-om.
Pitanja (doslovno): nema. Pitanja iz oba pass-a spaja `reveal 06`.
Odluke: nema.
Posle tvog odgovora: —
Sledeća kapija: `reveal 06` → Claude (Opus), na kaludev-ovom računaru. Za `reveal` su „oba pass fajla" `claude-pass.md` i `gemini-pass.md`.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 06-server-i-sala

**Tip:** software
**Status:** sealed
**Oznaka:** *(upisuje `reveal 06`)* — očekivani okidači: istovremeni zahtevi i stanje koje mora da preživi restart
**Lead:** Claude (Opus) · **Reviewer:** GPT (Sol)
**Zamena:** Gemini za GPT — sealed, pass je pokrenut u Antigravity-ju umesto kod kaludev-a (Lukina reč, `Relayed human input`), 2026-12-06. Važi samo za sealed; nastavak rade Opus i Sol.
**Autor sealed pass-a u `claude-pass.md`:** Claude Fable 5.2, na Lukinom računaru; lead od `reveal 06` je Claude (Opus) kod kaludev-a.
**Sealed:** da — Lukina odluka, 2026-12-05 oko 23:05: sealed pass se koristi, može i Deep
**Graf:** 00-init
**Radi:** sam
**Vodi:** kaludev
**Otvoren:** 2026-12-05 23:38
**Dira:** `server/`, `client/src/hall/`, `client/src/net/`, `client/public/sw.js`
**Zavisi od:** 01 (ugovor) za sealed pass; 04 (najtanji put) za izradu
**Sesija za slanje:** kandidat — proba gašenja servera usred slanja rundi
**Next step:** `reveal 06` → Claude (Opus), na kaludev-ovom računaru; čita `claude-pass.md` i `gemini-pass.md`.

### Aktivirani elementi

*Popunjava `reveal 06`, iz okidača koje imenuju sealed pass-ovi.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Oba modela dobijaju ovaj intake neizmenjen. Nepoznato = `unknown`. Šta gradimo piše u `00-init/task.md`: odeljci „Odluka i graf", „Skakač sa kapijama i sloj „igra se u sali"" i „DR-9, tri Lukina pravca i izbor mehanike".*

### Cilj

Server koji izdrži salu i gašenje, i sloj za salu od kraja do kraja: oživljavanje regrutom i upis rezultata na štandu. Ugovor se u ovom tasku ne menja; ako mora, to se vraća tasku 01.

### Acceptance kriterijumi

1. Skripta pošalje 200 rundi, usred slanja proces dobije `kill -9`, pa se podigne. Nijedna potvrđena runda nije izgubljena ni udvojena.
2. Runda sa izmenjenim rezultatom ili izmenjenim potezima biva odbijena, onako kako je odlučio task 01 (test).
3. Skripta sa 30 klijenata uporedo: 95% odgovora stiže za manje od 300 ms, mereno na serveru. Broj je na kartici.
4. Tabela sata: seme i tabela se menjaju na pun sat. U tabelu ulaze samo upisani rezultati.
5. Loša mreža: telefon rundu sačuva kod sebe i pošalje je kad se mreža vrati. Ista runda poslata dvaput upisuje se jednom. Test sa isključenom mrežom.
6. Bez mreže: već otvorena igra se pokreće i igra. Oživljavanje i upis tada čekaju mrežu, i to piše na ekranu.
7. Oživljavanje, na dva telefona: pad → QR → drugi telefon odigra bar 15 s → prvi nastavlja sa iste visine. Kod važi 10 minuta. Jedno oživljavanje po rundi. Isti uređaj ne može da oživi dvaput. Zamrznuta runda preživljava restart servera.
8. Upis: kod od tri sličice se menja na 60 s; važe tekući i prethodni. Pogrešan kod je odbijen. Pravi kod upisuje rezultat, koji se pojavi u podacima za iPad, i daje jedan život za sledeću rundu.
9. Putanje operatera, uz ključ: izbor paketa, prekidači za oživljavanje i obavezan upis, reset sata, statistika (igrači, runde, regruti, upisi po satu). Bez restarta servera.

### Non-goals

Izazov i „duh" (seče se prvi) · nalozi i lozinke igrača · podešavanje servera (task 03) · potpuna zaštita od igrača koji sam sebe oživi iz drugog browsera.

### Provera (oracle)

Automatski testovi za 1, 2, 4, 5, 8 i 9 · skripta opterećenja za 3 · ručna proba na dva telefona za 6 i 7.

### Faze

1. Server: tabela sata, odbijanje lažnih rundi, restart, loša mreža, putanje operatera. Checkpoint: kriterijumi 1 do 5 i 9.
2. Sala: oživljavanje, pa upis; ekrani u `client/src/hall/`. Checkpoint: kriterijumi 7 i 8 na dva telefona.

### Ograničenja

**Pravila dana** — doslovno iz `00-init/task.md`:

Važe za svaki task. Kad praviš graf, prepiši ovaj odeljak doslovno, zajedno sa upisanim rokom, u intake svakog taska, pod „Ograničenja", i upiši ga u `decisions.md`. Sva pravila su podrazumevano ponašanje: odstupi kad postavka to traži, i reci zašto. Kad član tima kaže drugačije, važi njegova reč; pravila ne menjaš, samo zapišeš šta je rekao.

1. **Bodovi.** Najviše rada ide onome što nosi najviše bodova. Dok težine ne znamo: ako organizator daje meru, glavni zahtev je ona; ako je ne daje, biramo usko, najbolje jednu stvar koju možemo da pokažemo kako radi.
2. **Najtanji put.** Prvo put koji radi od početka do kraja, pa tek onda dubina. Polazimo od problema koji nervira, a ne od alata. Ono što tim već zna ima prednost.
3. **Dokaz.** Uz ono što tvrdimo piše šta je dokaz. „Radi na primeru" nije „izmereno". U demou sme da bude pripremljeno ono što je sporo ili nepouzdano, ali ne ono što tvrdimo; na kartici piše šta je pripremljeno.
4. **Demo i Air.** Demo je cela prezentacija: problem, pa rešenje koje radi u prvih 90 sekundi, pa kako smo koristili Air. Za deo o Air-u treba stvarna sesija jednog zadatka: zahtev, izmena, provera. Kad u tvom tasku nastane takav trenutak, na primer greška koju ste ti ili član uhvatili pri pregledu izmena, reci članu da sačuva sliku i zabeleži to na kartici. Ništa ne izvodi ponovo samo radi demoa, i tačno navedi šta je rađeno u Air-u, a šta drugim alatom.
5. **Vreme.** Radni rok: nedelja, 2026-12-06 12:00 · potvrdio organizator. Kad se rok promeni, onaj ko vodi prvi task ispravlja ga ovde, u `decisions.md` i u intake-u svakog otvorenog taska. Na početku svake kapije proveri koliko je ostalo do roka i reci to: na vrhu kartice ako vodiš task, a u svom pass fajlu ako ga ne vodiš. Ako je manje od tri sata, a kapija traži novu izradu: reci da je vreme za novu izradu prošlo, predloži umesto nje popravku na putu koji se pokazuje, dovršavanje provere te verzije ili sužavanje tvrdnje na dokazano, i pitaj člana da li ipak želi da nastavi. Ako želi, nastavi bez odbijanja; zapiši da je tako rekao, i u tom tasku ne pitaj ponovo. Ako je manje od dva sata: podseti da rezerva za demo, slike ili snimak, treba da postoji, da se prezentacija jednom izgovori naglas, i da neko preda rad i proveri da je primljen.
6. **Kratko za ljude.** Kartica staje na jedan ekran. Pitanje postavi tako da se na njega može odgovoriti jednom rečenicom, i uvek daj preporuku. Tehničku odluku koja se lako vraća donesi sam. Svaku takvu odluku zapiši, sa razlogom. Ako vodiš task: jedan red na vrhu kartice, šta si odlučio, a niže u fajlu detalje i zašto. Ako ga ne vodiš: u svom pass fajlu. Ako radiš po nalogu: u primopredaji. Onaj ko vodi task prenosi tuđe odluke na vrh kartice. To čita član kad hoće, i model koji radi review.
7. **Deep research.** Predlaži ga slobodno, kad god bi odluka bila bolja uz znanje koje nije u kodu ni u zvaničnoj dokumentaciji; do sada nam je bio vrlo koristan, a tokena ima dovoljno. Prompt piši po meta-promptu. Temu koja blokira Luka šalje na GPT; za važnu odluku Gemini u isto vreme dobija isti problem sa nalogom da obori ono što se sprema. Traži izlaz koji vodi odluci. Dva ista prompta se ne šalju. Dok izveštaj ne stigne, rad koji od njega ne zavisi teče dalje.
8. **Šta se seče prvo.** Drugi primer u demou, pa funkcije koje nisu na putu koji pokazujemo, pa doterivanje izgleda. Put koji pokazujemo seče se poslednji.

### Noseći ulazi

| Ulaz | Status |
|---|---|
| `docs/arhitektura.md` i `docs/ugovor.md` | referenced but unavailable — nastaju u tasku 01 |
| Server sa HTTPS-om i slanjem verzije | referenced but unavailable — nastaje u tasku 03 |
| Razrada sloja za salu | `00-init/task.md`, odeljak „Sloj „igra se u sali""; predlog lead-a taska 00, nivo 5 |
| Kašnjenje od sale do servera | unknown — meri task 03, pa kriterijum 3 |
| Igra radi u Safari-ju na iPhone-u i iPad-u | unknown — nemamo uređaj; Playwright WebKit, pa pozajmljen iPhone |

---

## Plan

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

*Faze: posle svake faze checkpoint. Ako reviewer ne može da pregleda celinu u jednom pozivu, review ide po fazi (`Opseg: faza N`) — ta faza i njeni ugovori sa već prihvaćenim fazama. Završni review (`Opseg: završni`) pokriva ugovore između svih faza i završni acceptance, i samo on zatvara task.*

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

```
Granica rizika:
Šta mora da važi:
Oracle / provera:
Uslov za stop ili rollback:
Ishod:
```

---

## Review

Opseg: završni | faza N *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 1
Fokus:
Prepravka materijalna: da | ne

*(Od trećeg kruga, ako treba još jedan krug, lead ovde piše izveštaj o konvergenciji i staje za Luku. Lukina odluka se vezuje za krug:)*

Odluka za krug N (opseg): *(nastavi · promeni pristup · stani — prihvata rizik samo za ovaj opseg · stani ceo task — lead doslovno prepisuje Lukin odgovor `krug N: …` iz `luka.md` ili `Relayed human input`, sa izvorom i vremenom)*

---

## Deferred

*(Samo research/decision. Svaka stavka mora imati revisit trigger.)*

```
Nalaz:
Zašto sada ne blokira:
Revisit trigger:
```

---

## Relayed human input

*(Lukini odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo Luka.)*

**Luka, 2026-12-06 03:00, chat u Claude Code sesiji na Lukinom laptopu, posle `sealed 06`:**

> Ja sam greskom pokrenuo task ovde, a Jana u antigravity drugi sealed. Ipak ce kaludev da ga radi. Zapisi ovo negde, pa ce kaludev da pokrene reveal 06 kod sebe, a nastavak rade opus i sol kod njega.

*Šta je preneto na karticu (čitanje modela koji je zapisao, nije Lukina reč):* sealed pass-ovi ostaju kakvi jesu, `claude-pass.md` (Fable 5.2) i `gemini-pass.md` (Gemini); `reveal 06` pokreće kaludev na svom računaru; lead je od tada Claude (Opus), reviewer GPT (Sol).
