# GPT — 03-server

## Sealed pass — 03

Na početku kapije, 6. decembra oko 00.10 po beogradskom vremenu, do predaje u 12.00 ostalo je oko 11 h 50 min, a do granice za 03 u grafu oko 1 h 50 min. Workflow i bootstrap su na verziji `0.4.0`. Lokalna verzija zahteva je `e9fb34d`, a lokalni commit koda `23822cb`. Svežinu stanja na GitHub-u nisam mogao da proverim iz sandboxa.

### Odluke koje vidim

- Kaludev treba da potvrdi koja je javna HTTPS adresa pod njegovom kontrolom, koje delove postojećeg hostinga sme da menja i ko može da vrati prethodno stanje. Pre prve izmene treba zabeležiti koji postojeći servisi rade i kako se svaki proverava preko putanje kojom mu korisnici pristupaju. Javna adresa i SSH pristup su prijava člana tima. Domen, sertifikat, postojeći servisi i granice pristupa su `unknown`.
- Faza 1 može da dokaže HTTPS i oporavak probnog procesa pre izbora stack-a. Faza 2 počinje čim 01 javi odluku o stack-u. Za 04 treba unapred znati šta potvrđuje da je na javnoj adresi baš poslata verzija. Za 06 treba predati lokaciju trajnih podataka i dogovoriti učestalost kopija i proveru vraćanja kopije na odvojenoj lokaciji. Vraćanje verzije i vraćanje podataka imaju različite provere.
- Kaludev i osoba sa telefonom u sali treba da dogovore termin za proveru sa važećim sertifikatom. Za Wi-Fi sale i mobilne podatke treba zabeležiti uspeh, greške i trajanje istog HTTPS zahteva pod uporedivim uslovima. Prihvatljiv prag kašnjenja nije zadat. Proba sa druge mreže može ranije da otkrije problem sa javnom adresom.

### Najvažnija pretpostavka

Kaludev može da dodeli igri javnu HTTPS adresu i pokrene je tako da zamena verzije i restart ostave podatke igre i postojeće servise dostupnim. To treba potvrditi stvarnim stanjem hosta i proverama koje kaludev priznaje kao dokaz da njegovi servisi rade.

### Najverovatniji način na koji ovo pukne

Provera zdravlja nove igre prođe, a promena zajedničkog HTTPS podešavanja prekine jedan ranije hostovan servis. Sa telefona se greška ne vidi ako se proverava samo adresa igre.

### Jedan test ili provera koji bi to razlikovao

Sa uređaja van servera zabeležiti očekivani odgovor svakog postojećeg servisa pre prve izmene. Ponoviti iste provere posle uključivanja HTTPS-a za igru, posle slanja probne verzije i posle njenog vraćanja. Svako odstupanje od početnog stanja zaustavlja objavu dok se raniji servis ne oporavi. Poseban dokaz za samopodizanje je da posle potvrđenog upisa jedinstvenog broja, od gašenja samo probnog procesa do prvog uspešnog HTTPS čitanja tog broja iz novog procesa prođe manje od 5 s.

**Sigurnost** — `med`. Provera razlikuje kvar igre od regresije na zajedničkom hostu ako spisak i početni rezultati pokrivaju postojeće servise. Stvarno podešavanje hosta je `unknown`.

### Deep — okidači i razlog

- **Tajne i bezbednost.** Pristup hostu i ključ operatera uvode mogućnost curenja kroz repo ili zapis sesije. Potrebni su zaseban falsifier, zaseban bezbednosni pregled i kapija objave. U dokazu o pretrazi zabeležiti obuhvat i rezultat bez ispisa vrednosti tajni.
- **Veliki domet greške.** Na hostu već rade drugi servisi. Pregled treba da proveri njihov pristup i stanje podataka kroz objavu i vraćanje verzije, uz proveru pre i posle svake promene koja ih može pogoditi.
- **Kasni signal iz sale.** Stvarnu Wi-Fi mrežu može da proveri samo neko u sali. Potrebne su rana proba sa telefona i prva provera u sali na obe mreže. Dok se druga ne obavi, rezultat za Wi-Fi sale ostaje otvoren.

### Pitanja za Luku

- [GPT] Koju javnu adresu možemo da koristimo i koje zajedničke postavke kaludev sme da menja? Predlažem adresu pod njegovom kontrolom i proveru postojećih servisa pre prve izmene.
- [GPT] Ko može da proveri obe mreže iz sale i kada najranije? Ako sala još nije dostupna do prelaska na 04, predlažem da se rana proba evidentira odmah, a da Luka odluči da li 04 kreće dok je kriterijum za salu još otvoren.

SEALED_READY 03
