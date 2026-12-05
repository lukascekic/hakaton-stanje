# Claude — 03-server

Sealed pass, framing diff (ako je Claude lead), argumentacija i review krugovi.

## Sealed pass — 03

*Napisao Claude (Fable 5.2), 2026-12-06 00:15. Na kartici je kao lead upisan Opus; član je za ovu kapiju izabrao Fable. Do roka (nedelja 12:00) ostaje oko 11 h 45 min. `gpt-pass.md` nisam otvarao. `git pull` stanja pre kapije nije izvršen (alat ga je odbio), pa je kartica čitana iz lokalne kopije, commit `e9fb34d`.*

*Pass je solution-light, jer okidači važe (red „Deep" niže).*

Odluke koje vidim:

1. **Adresa i sertifikat.** Poddomen na domenu koji kaludev već ima, ili adresa bez svog domena. Od ovoga zavisi sve ostalo u fazi 1, i jedino ovo ne možemo da rešimo sami.
2. **Ulaz na 80/443.** Naš proces staje iza onoga što na serveru već prima HTTPS, ili dobija svoj ulaz. Ovo je odluka sa najvećim dometom greške: jedan pogrešan red u zajedničkom podešavanju obara tuđe sajtove.
3. **Odvajanje od ostalog na serveru.** Poseban korisnik bez sudo prava, poseban folder, poseban port samo na `localhost`. Šta sme da se instalira na nivou sistema, a šta samo kod našeg korisnika.
4. **Ko drži proces živim.** Mehanizam koji server već koristi ima prednost nad novim. Kriterijum 2 (ispod 5 s) zavisi i od toga koliko se stack iz taska 01 dugo diže, a ne samo od nadzora.
5. **Oblik verzije.** Folder po verziji i jedan pokazivač na aktivnu, tako da je vraćanje ista radnja kao slanje. Podaci su van tog foldera (kriterijum 7).
6. **Podaci i kopije.** Gde na disku, koliko često, koliko kopija se čuva, i da li se kopija pravi dok proces piše. Format podataka bira task 01, pa se ovo zatvara u fazi 2.
7. **Gde žive tajne i kako sesija prilazi serveru.** Tajne samo na serveru, u fajlu koji čita samo naš korisnik. Agent se povezuje preko ssh naziva iz `~/.ssh/config`; ključ je u ssh-agentu i agent ga nikad ne čita ni ne ispisuje.
8. **Šta proksi mora da propusti.** Ako task 01 izabere WebSocket ili SSE, ulaz mora da ih propusti i da ne prekida duge veze. Faza 1 to treba da proveri probnom aplikacijom, da se ne otkrije tek u tasku 04.
9. **Šta je „spisak servisa" iz kriterijuma 4.** Predlog: sve što sluša na portu, svi aktivni servisi i kontejneri, i HTTP status svake adrese koju kaludev hostuje. Isti skript pre i posle.
10. **Kako se meri kašnjenje (kriterijum 6).** Predlog: vreme povratnog puta jedne male poruke kroz isti transport koji će igra koristiti, 50 uzoraka, medijana i 95. percentil, posebno za Wi-Fi sale i za mobilne podatke.

Najvažnija pretpostavka: na serveru već postoji jedan ulaz za HTTPS (nginx, Caddy, Traefik ili slično) kojim kaludev upravlja, i postoji domen čiji DNS može odmah da promeni. Tada je faza 1 jedan novi zapis u DNS-u, jedan novi blok u podešavanju ulaza i jedan servis. Ako domena nema, ili ako port 443 drži nešto što se ne sme dirati, faza 1 traje više sati umesto jednog.

Najverovatniji način na koji ovo pukne: izmena zajedničkog ulaza na 80/443 obori ili promeni ono što kaludev već hostuje. Dva konkretna puta: (a) ponovno učitavanje podešavanja sa greškom, ili alat za sertifikat koji sam prepiše podešavanje ili zauzme port 80; (b) naš proces zauzme port ili memoriju koju koristi postojeći servis. Kriterijum 4 to hvata tek ako spisak postoji **pre** prve izmene.

Drugi po verovatnoći, u jednom redu: Wi-Fi sale ne pušta saobraćaj ka našoj adresi ili portu, ili prekida duge veze. Zato se kriterijumi 1 i 6 proveravaju iz sale čim adresa odgovori, a ne na kraju.

Jedan test ili provera koji bi to razlikovao: pre bilo kakve izmene na serveru, skript samo za čitanje upiše polazno stanje (portovi koji slušaju, aktivni servisi i kontejneri, HTTP status i otisak sertifikata svake hostovane adrese, slobodna memorija i disk). Posle svake izmene ulaza: prvo provera ispravnosti podešavanja, pa učitavanje, pa isti skript. Razlika sme da sadrži samo naš novi red. Ako sadrži bilo šta drugo, izmena se vraća iz kopije podešavanja napravljene pre nje.

Sigurnost (za prethodna dva reda): med. Ne znam šta je na serveru; to zna kaludev.

Deep — okidač i razlog, ili "ne": **da, Deep.**
- *Tajne ili bezbednost:* sesija radi sa ssh pristupom serveru; na serveru nastaju ključ operatera i možda drugi ključevi; kriterijum 5 traži da ništa od toga ne uđe u repo ni u zapis sesije. → falsifier u zasebnom pozivu, bezbednosni fokus review-a u zasebnom pozivu, kapija pre puštanja.
- *Veliki domet greške:* server je zajednički i na njemu rade tuđe stvari. → fokus review-a na invarijantu „ništa postojeće nije promenjeno", kapija pre puštanja.
- *Jaka zavisnost od korisnika:* šta je na serveru i šta se sme dirati zna samo kaludev, a proveru iz sale može da uradi samo čovek sa telefonom. → checkpoint sa kaludev-om pre prve izmene na serveru, i checkpoint „prva stvarna upotreba" sa telefona u sali.

Deep research ne predlažem: sve otvoreno rešava se čitanjem servera i zvaničnom dokumentacijom alata koji je tamo već instaliran.

Predložena kapija pre puštanja (za `reveal`): nijedna komanda koja menja server ne ide dok (1) polazno stanje nije upisano, (2) kaludev nije potvrdio spisak onoga što se ne dira, i (3) ne postoji kopija svakog fajla podešavanja koji se menja.

Pitanja za Luku: *(task vodi kaludev; pitanja su za njega)*

1. Imaš li domen čiji DNS možeš odmah da promeniš, i koji poddomen da uzmemo? Preporuka: novi poddomen na postojećem domenu, samo za ovaj vikend.
2. Šta na serveru sada prima saobraćaj na portovima 80 i 443 (nginx, Caddy, Traefik, Docker, nešto drugo), i kako se tamo izdaju sertifikati? Preporuka: dodajemo jedan blok u postojeći ulaz i ne instaliramo drugi.
3. Smemo li da napravimo posebnog korisnika bez sudo prava i da sve naše držimo kod njega; i šta na serveru ne sme da se dira ni restartuje? Preporuka: da, poseban korisnik; ti nabroj šta je nedodirljivo.
4. Ko kuca komande koje traže sudo: agent preko tvoje ssh veze, ili ti ručno po spisku koji agent pripremi? Preporuka: agent radi sve kao naš novi korisnik, a komande sa sudo pravima kucaš ti, da lozinka i tuđa podešavanja ne uđu u zapis sesije.

SEALED_READY 03
