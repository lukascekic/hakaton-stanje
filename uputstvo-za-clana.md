# Uputstvo za člana tima

Radiš na svom laptopu, u JetBrains IDE-u sa Air-om. Kod i taskovi se dele preko dva privatna repoa na GitHub-u.

## Jednom, pre početka

1. Prihvati pozive za oba repoa: `hakaton-jetbrains-2026` (kod) i `hakaton-stanje` (taskovi).
2. Kloniraj oba, baš na ove putanje.

   macOS:
   ```bash
   git clone https://github.com/lukascekic/hakaton-stanje ~/hakaton-stanje
   git clone https://github.com/lukascekic/hakaton-jetbrains-2026 ~/hakaton
   ```
   Windows, u PowerShell-u:
   ```powershell
   git clone https://github.com/lukascekic/hakaton-stanje $HOME\hakaton-stanje
   git clone https://github.com/lukascekic/hakaton-jetbrains-2026 $HOME\hakaton
   ```
3. Otvori folder `hakaton` u IDE-u. U Air-u pokreni Claude Code u terminalskoj površini.
4. Proveri pristup. Pošalji agentu:

   ```
   DIRECT proba pristupa: pročitaj fajl projects/hakaton/TASKS.md u folderu hakaton-stanje i reci mi njegov prvi red. Zatim u tom folderu napravi fajl proba.txt i odmah ga obriši. Ne šalji ništa na GitHub.
   ```

   Ako ne može da piše, vidi tabelu na dnu.

## Kako radiš task

1. Otvori `hakaton-stanje/projects/hakaton/TASKS.md` i nađi svoj task. Njegova kartica je na vrhu fajla `tasks/broj-…/task.md`. „Za Luku" na kartici znači: za onoga ko vodi task, dakle za tebe.
2. Ako kartica nešto pita, odgovor upiši u `luka.md` u istom folderu i sačuvaj.
3. Svom Claude-u u Air-u pošalji tačno onu komandu koja piše u redu „Sledeća kapija", na primer `continue 03`.
4. Agent sam povuče najnovije taskove, radi na grani tog taska i, kad stane, sam pošalje i kod i taskove.
5. Kad stane, ponovo pročitaj karticu. Na njoj piše šta je sledeće i kome ide.
6. Review radi drugi model: kapiju `review broj` šalješ Codex-u ili Gemini-ju, ne Claude-u.
7. Kad `apply` zatvori task, agent sam spaja granu u `main`.

Sitnicu koja se lako vraća pokreni bez taska: `DIRECT opis`. Izbor ideje i ključne tehničke odluke nikad ne idu tako.

## Četiri pravila

1. U `luka.md` nekog taska piše samo onaj ko taj task vodi. Komentar na tuđi task reci vlasniku.
2. Fajlove u `hakaton-stanje` ne menjaj na GitHub-u u browseru. Menjaj ih kod sebe; agent ih šalje.
3. Ne koristi `git push --force`, ni za kod ni za taskove.
4. Za demo: sesiju iz Air-a pokazuješ ti, na svom laptopu, kroz „Agent Sessions". Ne zatvaraj i ne briši sesije važnih taskova.

## Kad zapne

| Šta vidiš | Šta radiš |
|---|---|
| Agent ne može da piše u `hakaton-stanje` | u Claude Code-u otkucaj `/add-dir` i putanju tog foldera |
| Codex je u režimu samo za čitanje | otkucaj `/permissions` i izaberi režim u kom sme da menja fajlove |
| Agent pita da li veruješ folderu, ili traži dozvolu za `git push` | potvrdi |
| Agent javi konflikt u `TASKS.md` | tvoj red ostaje tvoj, tuđi ostaju kakvi jesu; agent to ume sam, ti samo potvrdi |
| Limit je potrošen | pročitaj karticu: piše ko sme da nastavi. Ako niko ne sme, javi Luki |
| Nema mreže ili GitHub ne radi | radi dalje; agent commit-uje lokalno i šalje kad se veza vrati |
| Ne znaš šta je sledeće | pitaj svog agenta; on čita iste fajlove |
