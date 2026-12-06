# GPT — 10

Sealed pass, framing diff (ako je GPT lead), argumentacija i review krugovi.

## Sealed pass — 10

Do predaje u 11:15 ostalo je 2 h 03 min (provera u 09:12 CET). Ponovljenu kapiju tumačim kao zahtev za ovaj prolaz. Termin izrade, vođenje zadatka i Janina saglasnost još su otvoreni.

**Predlog cilja**

Član štanda može da koristi panel preko naloga u bazi igre bez pristupa konfiguraciji servera. Ovlašćena osoba može da uspostavi prvi pristup i promeni lozinku tokom rada štanda. Otvoreno je koliko naloga treba i ko obavlja prvo podešavanje.

**Kriterijum uspeha**

Član štanda na čistom uređaju prati uputstvo, prijavi se i izvrši dozvoljenu komandu. Prijava preživi restart, nalog preživi reset događaja, a promena lozinke poništi prethodne prijave, uključujući pristup sačuvanom ishodu komande. Alati za proveru rade svojim putem, a dnevnik i izvoz ne otkrivaju podatke za prijavu.

**Van opsega**

Promena pristupa iPad prikazu, prijava preko spoljnih servisa i uvođenje različitih uloga. Ugovor v4 i zavisnost od taska 07 su polazni uslovi. Odluka o izradi pre predaje zavisi od dogovora sa vlasnikom panela i zamrznute verzije za demo.

**Odluke koje vidim**

1. Da li štand ima jedan zajednički nalog ili nalog po osobi? Razlika određuje da li se pristup pojedincu može ukinuti bez ponovne prijave cele ekipe.
2. Ko prvi uspostavlja nalog i ko vraća pristup ako operater zaboravi lozinku usred smene? Uputstvo mora da odgovara pravima koja te osobe stvarno imaju.
3. Koliko dugo ovlašćenje treba da traje i šta se sa njim dešava pri restartu, resetu događaja i promeni lozinke? Odeljak 8 treba da opiše i granicu između radnji za prijavu i zaštićenih operaterskih komandi.
4. Kako ljudi i alati dobijaju i gube pristup i koji je redosled prelaska servera, panela i alata na novi ugovor? Zadržavanje starog pristupa u prelaznom periodu zahteva jasan uslov za gašenje.

**Najvažnija pretpostavka**

Osoba koja podiže štand može da uspostavi prvi nalog kroz postupak dostupan samo ovlašćenim osobama. Operater koji se kasnije prijavljuje može da završi svoj deo samo sa pristupom koji dobija kao član štanda. Intake opisuje sadašnji način postavljanja ključa, ali ne utvrđuje ko će imati koja prava u novom toku.

**Najverovatniji način na koji ovo pukne**

Prijava i nove komande rade na čistoj lokalnoj instalaciji, ali stara prijava posle promene lozinke i restarta i dalje dobije sačuvani ishod ranije prihvaćene komande. Provera prijave pri ponovljenom zahtevu deo je postojećeg ugovora i lako se izostavi ako se testira samo nova komanda iz panela.

**Jedan test ili provera koji bi to razlikovao**

Na testnom događaju prijavi dva operatera na odvojenim uređajima i sačuvaj ishod jedne dozvoljene komande. Promeni lozinku, restartuj server i sa starom prijavom proveri da i ponavljanje iste komande i nova komanda vraćaju 401. Zatim se prijavi novom lozinkom i proveri da ponavljanje originalne komande vraća isti ishod bez drugog upisa. Ponovi proveru sa istim klijentskim putem koji koristi panel.

**Sigurnost (za prethodna dva reda)**

med

**Deep — okidači i razlozi**

- **Tajne i bezbednost.** Uvode se pravila za nastanak naloga, prijavu, promenu lozinke i ukidanje pristupa. Pogrešno pravilo može da ostavi pristup nakon promene lozinke ili da zaključa ekipu tokom smene.
- **Ugovor u upotrebi.** Panel i alati zavise od odeljka 8. Provera ovlašćenja pre vraćanja sačuvanog ishoda je postojeća invarijanta.
- **Migracija.** Predloženi prelazak menja način pristupa postojećem događaju. Potreban je dokaz da pristup i raniji događaji prežive prelazak i restart.
- **Zavisnost od stvarnog korisnika.** Integracioni test ne pokazuje da osoba na štandu može sama da se prijavi na čistom uređaju. Prva upotreba treba da uključi člana koji ima samo prava predviđena uputstvom.
- **Više razumnih alternativa.** Zajednički nalog i pojedinačni nalozi imaju različite posledice za predaju smene i ukidanje pristupa. Postupak za prvi nalog zavisi od toga ko stvarno podešava događaj.

**Pitanja za Luku**

1. [GPT] Može li se sačekati predaja? Ako se radi pre predaje, ko preuzima zadatak i da li je Jana potvrdila izmenu panela posle taska 07?
2. [GPT] Da li moraš da možeš da ukineš pristup jednoj osobi dok ostatak ekipe ostaje prijavljen?
3. [GPT] Ko ima pristup serveru pri prvom postavljanju i može li ta osoba da vrati operateru pristup tokom smene?

SEALED_READY 10
