# Priča i demo

*Za onoga ko vodi task za demo i prezentaciju, i za agenta koji mu pomaže. Sve je smernica, osim onoga što traže pravila organizatora. Brojevi u tabeli su raspodela vremena, a ne procena: polaze od toga da pola vremena pokazuje proizvod.*

## Kako se prave slajdovi

1. U `sadrzaj.json` zameni tekst u uglastim zagradama. To može i agent; njemu daj `dizajn-uputstvo.md`.
2. Pokreni `python3 napravi.py`. Nastaje `prezentacija-5min.pptx`. Za kraću verziju: `python3 napravi.py --minutes 3`.
3. Otvori fajl i pogledaj. Šta ne valja, menjaj u `sadrzaj.json`, pa pokreni ponovo.

Ako skripta kaže da je tekst predugačak, skrati tekst. Slika ili grafikon ide na slajd vrste `evidence`: fajl stavi u ovaj folder, na primer u `slike/`, a u polje `image` upiši putanju računatu od ovog foldera. Ako slike nema na toj putanji, skripta staje i kaže koja fali.

Ovaj folder je u repou `hakaton-stanje`. Izmenu sadržaja i svaku novu sliku treba poslati, inače ih drugi laptop nema: reci svom agentu koje fajlove iz `prezentacija/` da pošalje, po imenu. Skripti treba `python-pptx`; instalira se jednom, komandom `python3 -m pip install --user python-pptx`.

U poslednja dva sata pre roka slajdove više ne pravimo skriptom. Poslednje izmene idu ručno, u programu iz kog prezentujemo, jer bi ih novo pokretanje skripte obrisalo.

## Priča za pet minuta, sa oznakom šta ostaje u tri

Slajdovi su u `sadrzaj.json`, istim redom. Skripta `napravi.py` sabira sekunde i odbija verziju koja prelazi vreme.

| Deo | Šta kažemo i pokažemo | 5 minuta | 3 minuta |
|---|---|---|---|
| **Problem** | Jedan čovek, jedan mučan trenutak, jedna rečenica. Šta se danas dešava bez nas | 25 s | 15 s |
| **Šta smo napravili** | „Napravili smo X, koji Y-u omogućava Z." Ako organizator daje meru, ovde kažemo svoj rezultat | 15 s | 10 s |
| **Demo, uživo** | Jedan tok, od problema do rezultata. Jedan priča, drugi vodi. Govorimo zašto je korak važan, a ne šta se klikće | 135 s | 80 s |
| **Rezultat** | Broj koji smo stvarno izmerili na verziji koju pokazujemo. Ako mere nema: slika pre i posle | 20 s | 10 s |
| **Kako smo koristili Air** | Obavezno, traži organizator. Autor na svom laptopu otvara stvarnu sesiju jednog zadatka: zahtev i kontekst, izmena, provera. Ako prebacivanje laptopa nije izvodljivo, iste korake pokazujemo slikama. Šta je uradio agent, a šta smo uhvatili mi | 45 s | 30 s |
| **Kako radi** | Šta je bilo teško · šta smo sami napravili, a šta dolazi iz modela ili biblioteke · šta je u demou pripremljeno | 30 s | 15 s |
| **Granice i šta dalje** | Jedno ograničenje, iskreno. Jedan sledeći korak | 10 s | ispada |
| **Jedna rečenica** | Ko, čime, dobija šta. Kažemo i stanemo | 10 s | 10 s |
| **Rezerva** | Ostaje prazna | 10 s | 10 s |
| | **Ukupno** | **300 s** | **180 s** |

Proizvod koji radi vidi se u 40. sekundi, odnosno u 25. u kraćoj verziji. Cilj iz JetBrains članka je „within about 90 seconds".

**Ako je vreme kraće od tri minuta:** ispada „Kako radi", pa „Rezultat" postaje jedna rečenica u demou. Deo o Air-u ne ispada, jer je obavezan. Demo se ne skraćuje brzim govorom, nego izbacivanjem koraka.

**Ako sude inženjeri:** dvadesetak sekundi iz „Problema" i „Granica" seli se u „Kako radi". Ovo je pretpostavka autora izveštaja `dr-4`, bez merenja.

## Demo scenario

Popunjava onaj ko vodi task za demo, čim put prvi put proradi. Jedan tok, najviše pet koraka.

**Tvrdnja koju demo dokazuje:** ______

**Šta je dokaz:** ______ *(ako organizator daje meru: koji broj, na kojim podacima, kako je izmeren)*

**Gde se vidi Air:** ______ *(koja slika ili koji korak pokazuje kako smo ga koristili; slike hvatamo od prvog sata, jer se naknadno ne mogu napraviti)*

### Šta hvatamo za deo o Air-u

Od prvog sata, jer se posle ne može napraviti. Slike pravi svako na svom laptopu, iz svojih Air sesija, i šalje ih onome ko vodi task za demo. Sesije se ne zatvaraju i ne brišu. Redom po vrednosti:

1. **Jednu celu sesiju:** zadatak, kontekst koji smo dodali, ishod.
2. **Jednu ispravku kroz pregled izmena:** agent uradi nešto nedovoljno dobro, mi ostavimo belešku uz red, vratimo mu, i pokažemo ispravljenu izmenu ili test koji prolazi.
3. **Jednu grešku agenta koju smo uhvatili,** ako je bude: test koji je pao ili pogrešno ponašanje, i popravku.
4. **Kratak dnevnik:** vreme, zadatak, šta je uradio agent, šta smo promenili ili odbili, čime smo proverili.

Paralelne sesije, fajl sa uputstvima i MCP pokazujemo samo ako su stvarno nešto rešili. Umemo da kažemo šta je rađeno u Air-u, a šta drugim alatom, i ništa ne izvodimo ponovo u Air-u samo radi demoa.

| # | Šta radimo | Šta žiri vidi | Stvarno ili pripremljeno | Ako stane |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

**Pravilo za kolonu „stvarno ili pripremljeno".** Pripremljeno sme da bude ono što je sporo ili nepouzdano, a nije ono što tvrdimo: prijava, popunjen obrazac, podaci za primer, odgovor sporog spoljnog servisa. Ono što tvrdimo radi stvarni sistem, pred žirijem. U prezentaciji kažemo šta je pripremljeno; na to pitanje treba imati odgovor i kad ga niko ne postavi.

**Ako demo stane:** jedan pokušaj ponovo, pa rezerva: slike ekrana, a snimak samo ako ga organizator dozvoli. Ne tražimo grešku pred žirijem.

## Rezerva

- **Prvi snimak** pravimo čim put prvi put proradi. Loš snimak koji postoji vredi više od dobrog koji tek treba napraviti.
- **Kad prestane nova izrada,** tri sata pre roka, pravimo nov snimak, sa verzijom koju smo izabrali za prikaz.
- **Dva sata pre roka** rezervu otvaramo na uređaju sa kog prezentujemo. Ako je nema ili ne radi, odmah snimamo tu verziju.
- **Slike ekrana** svakog koraka čuvamo uvek, jer neka pravila ne dozvoljavaju snimak u finalu.

## Pre izlaska

- Isti nalog, isti podaci, isto početno stanje kao na probi.
- Otvoreni samo prozori koji trebaju; obaveštenja isključena.
- Uvećan prikaz: najsitniji tekst koji je važan čita se iz zadnjeg reda.
- Dogovoreno ko priča, ko vodi, i ko odgovara na pitanja o kom delu.
- Prezentacija izgovorena naglas jednom, sa štopericom.

## Izvori

Raspodela vremena i spisak pred izlazak slede `dr-4`, gde su označeni kao zaključak autora izveštaja, bez merenja. Deo o Air-u i spisak šta se hvata slede `dr-5`; i tamo su zaključak autora izveštaja, izveden iz pravila drugog JetBrains hakatona. Problem na početku, jedan tok, 90 sekundi, otvorenost o tome šta radi i proba naglas su iz JetBrains članka (`clanak.txt`). Granica šta sme da bude pripremljeno je iz `challenge 02`, nalaz 3.
