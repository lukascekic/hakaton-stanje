# Shortcut duel za Kodee-jev tron pobeđuje

Najviše poena po zadatim kriterijumima donosi kombinacija, a ne pojedinačna ideja: **"Shortcut Hero: Kodee's Throne"**, ritmička igra od 45 sekundi u kojoj igrač na fizičkoj tastaturi "hvata" prave IntelliJ prečice dok padaju niz veliki ekran, pobednik seda na tron ("king of the hill"), publika se preko QR koda kladi telefonom na ishod, a Kodee plišanac ide šampionu svakog sata. U mojoj ponderisanoj proceni ta kombinacija dobija **87/100**, naspram 76 za najbolju pojedinačnu ideju (Beat the Kodee Champion) i 75,5 za čist Shortcut Hero; ocene su moja procena izvedena iz beleški, ne izmereni podaci. Kombinacija pobeđuje zato što jedina istovremeno puni dva kriterijuma od po 25%: lokalni autoritativni server na laptopu sa event log-om daje priču o otpornosti i offline radu, a dvoboj za tron sa publikom koja se kladi daje "drugu rundu", "dovedi druga" i "zabavno za gledanje". JetBrains sadržaj je sama mehanika igre, a JetBrains je i sam već radio kviz prečica na štandu, pa je uklapanje u brend prirodno. Softver se čisto deli na četiri celine (server, igra na ekranu, telefon publike, operatorski panel), što omogućava paralelne Air agente u odvojenim Git worktree-ovima, bake-off i cross-agent review. Preporučeni stack je Kotlin + Ktor + SQLite na serveru i lagan TypeScript na klijentima, bez ikakve zavisnosti od interneta. Tri stvari ostaju nepotvrđene i moraju se proveriti pre starta: pravila samog BoothBait izazova nisu javno dostupna, Air je i dalje preview/EAP softver sa nepoznatim kvotama za studente, a hvatanje IDE prečica u browseru ima zamke koje treba testirati u prvom satu.

## Dvadeset šest ideja prolazi sito, ali samo kombinacija puni svih šest kriterijuma

Beleške daju 26 izvodljivih koncepata raspoređenih po tri track-a (T1 = Out of the Screen, T2 = Dev Tools in 5 Years, T3 = sopstvena ideja). Svi su sinteza istraživača, a ne postojeće igre, osim gde je navedeno. Dokazi iza njih su kvalitativni: Wasp je na štandu imao arkadnu igru sa dnevnim top 3 plasmanom za plišanu maskotu, oko koje su se ljudi okupljali da obore rekord i time privlačili nove posmatrače, ali bez objavljenih brojki ([dev.to/wasp](https://dev.to/wasp/how-to-have-the-coolest-booth-at-a-tech-conference-5eoh)). PVS-Studio je izmerio da sam merch zadržava ljude **oko 24 sekunde**, dok je dvoboj protiv člana tima terao gubitnike da se vrate i dovedu prijatelje, motivisani pobedom a ne nagradom ([PVS-Studio](https://pvs-studio.com/en/blog/posts/1088/)). Jackbox model pokazuje kako se posmatrači pretvaraju u učesnike: ulazak preko web stranice bez aplikacije, jedan zadatak u jednom trenutku i publika koja glasa ili predviđa ishod ([Built In](https://builtin.com/media-gaming/jackbox-games-design-party-pack); [Jackbox](https://www.jackboxgames.com/how-audience-play-along-differs-in-each-jackbox-game)). Nijedan izvor ne daje tvrde brojke o protoku ili konverziji na štandovima, niti kvantitativno poređenje "dovedi druga" mehanika, pa sve procene protoka u ovom izveštaju treba čitati kao inženjersku procenu.

### Katalog svih izvodljivih ideja

| # | Ideja | Track | Mehanika | Glavna slabost |
|---|---|---|---|---|
| 1 | Kodee Runner Arcade | T3 | Endless runner, Kodee beži od "Bug Monster-a", runde od 60 s, plišanac na sat | Generično, ne uči ništa o JetBrains-u |
| 2 | Refactor Rush / Find the bug | T3 | 10 isečaka koda za 60 s, pogodi liniju sa bagom, nivoi težine | Kod se ne čita sa 10 m |
| 3 | Shortcut Hero | T3/T1 | Guitar Hero sa IDE prečicama, "pesme" od 45 s | Razlike u keymap-u po OS-u |
| 4 | Beat the Kodee Champion | T3 | 1v1 dvoboj, pobednik ostaje dok ga ne svrgnu | Traži dve stanice za igru uživo |
| 5 | Kodee Says | T1 | MediaPipe poze, skelet igrača na velikom ekranu | Svetlo i gužva kvare praćenje; malo JetBrains sadržaja |
| 6 | Gesture Refactor | T1 | Refaktorisanje pokretima ruke na ogromnom prikazu koda | Preciznost gestova |
| 7 | Pair Programming Body Game | T1 | Dvoje igrača zajedno upravljaju telom | Niži protok, rizik kamere |
| 8 | 24-h QR Hunt "Lost Kodees" | T1 | QR nalepnice po prostoru, poeni samo za prvo skeniranje, novi "drop" na 4 h | Nevidljivo na samom štandu; deljenje kodova |
| 9 | Badge Bingo / Meet-a-Dev | T3/T1 | Skeniraj ljude koji odgovaraju bingo poljima | Slab spektakl |
| 10 | Quiplash 2031 | T2 | 2-3 igrača pišu odgovore o alatima 2031, publika glasa | Traži moderaciju i više igrača za start |
| 11 | Shark Tank 2031 / Tool Stock Market | T2 | 100 KodeeCoins za ulaganje u ideje, live ticker | Prednost ranih igrača; pravila nisu jasna na prvi pogled |
| 12 | Hype or Flop | T2 | Klađenje žetonima na tvrdnje o 2031 | Treba neko ko "presuđuje" |
| 13 | Invent-a-Tool Gacha | T2 | Slot mašina zada temu, 60 s pitch pred publikom | Stidljivi igrači |
| 14 | 2031 Tool Sketch-off | T2 | Crtanje UI-ja budućeg alata na telefonu | Moderacija crteža |
| 15 | Wheel of Kodee | T3 | Publika se telefonom kladi na polje točka | Sreća umesto veštine |
| 16 | Physical Code Claw | T1 | Kandža ili kapsule sa zadacima | Hardver |
| 17 | Kotlin Golf Live | T3 | Najkraće Kotlin rešenje za 3 min | Sporo za početnike |
| 18 | Debug Relay | T3 | Timovi u štafeti popravljaju bagove u IDE-u | Srednji protok, reset IDE-a između timova |
| 19 | Human Debugger | T1 | Igrači stoje na pločama kao linije koda | Prostor i voditelj |
| 20 | Reaction Duel "Spot the AI suggestion" | T2/T3 | 1v1: ko prvi tačno oceni da li je AI predlog ispravan | Zahteva čitanje koda |
| 21 | Midnight Boss | T3/T2 | Zakazan kooperativni događaj, svi telefoni "udaraju" bossa | Nula aktivnosti između termina |
| 22 | Plushie Photo Quest | T1 | Fotografije sa Kodee-jem, publika glasa | Moderacija |
| 23 | Emoji/Object Hunt | T1 | Kamera telefona traži zadate predmete | Bez veze sa JetBrains-om |
| 24 | "Remember Me" Business Card Battle | T3 | Dev karte iz kviza se bore 1v1 | Srednji spektakl |
| 25 | Tower of Undo | T1 | Jenga sa IDE prečicama na blokovima | Skoro bez softvera |
| 26 | Live Merge Conflict | T3 | Dvoje rešavaju merge konflikt na dve tastature | Uska publika |

### Ponderisano bodovanje

Ocene su od 1 do 10 po kriterijumu, zbir je ponderisan na skalu do 100. To je moja procena na osnovu beleški, sa dve ugrađene pretpostavke. Prvo, Technical Execution ocenjuje koliko ideja omogućava da se otpornost zaista *pokaže* (mnogo igrača, loš Wi-Fi, restart), umanjeno za tehnički rizik u 24 sata; zato igre sa kamerom i hardverom padaju. Drugo, ocena za Air najviše zavisi od procesa rada, a ne od ideje; razlike u toj koloni odražavaju samo koliko se softver prirodno deli na paralelne zadatke za agente.

| # | Ideja | Tech 25% | Gameplay 25% | Air 15% | Operator 15% | Booth fit 10% | Demo 10% | Ukupno |
|---|---|---|---|---|---|---|---|---|
| K | **Shortcut Hero: Kodee's Throne** (3 + 4 + klađenje publike iz 15/11 + satni plišanac) | 9 | 9 | 8 | 8 | 9 | 9 | **87,0** |
| 4 | Beat the Kodee Champion | 7 | 9 | 7 | 7 | 7 | 8 | 76,0 |
| 3 | Shortcut Hero | 7 | 8 | 7 | 7 | 9 | 8 | 75,5 |
| 20 | Reaction Duel "Spot the AI suggestion" | 7 | 7 | 7 | 7 | 7 | 8 | 71,0 |
| 15 | Wheel of Kodee | 8 | 6 | 7 | 8 | 6 | 7 | 70,5 |
| 10 | Quiplash 2031 | 8 | 7 | 7 | 5 | 6 | 7 | 68,5 |
| 21 | Midnight Boss | 8 | 6 | 7 | 6 | 6 | 7 | 67,5 |
| 11 | Shark Tank 2031 | 8 | 6 | 7 | 5 | 6 | 6 | 65,0 |
| 12 | Hype or Flop | 7 | 6 | 7 | 6 | 7 | 6 | 65,0 |
| 2 | Refactor Rush / Find the bug | 6 | 6 | 6 | 7 | 8 | 6 | 63,5 |
| 1 | Kodee Runner Arcade | 6 | 7 | 6 | 7 | 5 | 6 | 63,0 |
| 5 | Kodee Says | 5 | 8 | 6 | 6 | 5 | 7 | 62,5 |
| 13 | Invent-a-Tool Gacha | 6 | 7 | 6 | 5 | 6 | 7 | 62,0 |
| 14 | 2031 Tool Sketch-off | 6 | 7 | 7 | 5 | 5 | 6 | 61,5 |
| 26 | Live Merge Conflict | 6 | 6 | 6 | 6 | 7 | 6 | 61,0 |
| 24 | Business Card Battle | 6 | 6 | 7 | 6 | 5 | 6 | 60,5 |
| 17 | Kotlin Golf Live | 6 | 5 | 6 | 6 | 9 | 5 | 59,5 |
| 8 | 24-h QR Hunt | 6 | 5 | 7 | 6 | 6 | 4 | 57,0 |
| 9 | Badge Bingo | 6 | 5 | 7 | 6 | 5 | 4 | 56,0 |
| 18 | Debug Relay | 5 | 6 | 5 | 5 | 8 | 5 | 55,5 |
| 7 | Pair Programming Body Game | 4 | 7 | 6 | 5 | 5 | 6 | 55,0 |
| 6 | Gesture Refactor | 4 | 6 | 6 | 5 | 7 | 6 | 54,5 |
| 22 | Plushie Photo Quest | 5 | 5 | 6 | 4 | 6 | 5 | 51,0 |
| 23 | Emoji/Object Hunt | 5 | 5 | 6 | 6 | 3 | 5 | 51,0 |
| 16 | Physical Code Claw | 3 | 7 | 3 | 4 | 6 | 6 | 47,5 |
| 25 | Tower of Undo | 2 | 7 | 2 | 3 | 8 | 5 | 43,0 |
| 19 | Human Debugger | 3 | 6 | 3 | 3 | 6 | 5 | 42,5 |

Obrazac u tabeli je jasan. Ideje sa telefonima (Quiplash, Shark Tank, Wheel) dobro pokazuju otpornost, ali gube na operatoru zbog moderacije ili na gameplay-u zbog pravila koja se ne čitaju u prolazu. Ideje sa jakim spektaklom (poze, kandža, Jenga) gube na tehnici ili gotovo nemaju softver koji bi agenti gradili. Shortcut Hero i Champion su komplementarni: prvi nosi JetBrains sadržaj i čitljivost, drugi nosi rivalstvo i povratak igrača. Sloj klađenja publike pozajmljen iz Wheel of Twilio modela, gde se publika telefonom kladi na ishod prikazan na velikom ekranu ([wheel-of-twilio](https://github.com/twilio-samples/wheel-of-twilio)), dodaje jedino što toj dvojci nedostaje: mnogo istovremenih telefona kao dokaz za "many players" i "bad Wi-Fi". Zato kombinacija preskače obe za više od deset poena.

## Prečica pada, šampion pada, publika se kladi

**Pravilo u jednoj rečenici, čitljivo sa 10 metara: "PRITISNI PREČICU PRE NEGO ŠTO PADNE. SVRGNI ŠAMPIONA. OSVOJI KODEE-JA."** Ekran nosi jedan veliki broj (skor), ime šampiona na tronu, QR za publiku i odbrojavanje do sledećeg plišanca; to su dizajnerski zaključci iz arkadnih principa (attract mode, kratak onboarding, vidljiva tabela rekorda), jer beleške nisu našle kvantitativna pravila o čitljivosti sa daljine ([Game Developer](https://gamedeveloper.com/design/4-gamification-lessons-from-the-arcades)). Preporučujem prijavu na **Track 3** (sopstvena ideja koja rešava pravi problem štanda): problem je to što merch zadržava posetioce oko 24 sekunde i što osoblje ne može da započne razgovor o IDE-u bez "pitch-a", a Wasp-ovo iskustvo pokazuje da igra sama otvara razgovor ([PVS-Studio](https://pvs-studio.com/en/blog/posts/1088/); [dev.to/wasp](https://dev.to/wasp/how-to-have-the-coolest-booth-at-a-tech-conference-5eoh)). Fizička tastatura, plišanac na "tronu" pored ekrana i telefoni publike daju i hibridni karakter Track-a 1; pošto pravila track-ova nisu javno dostupna, izbor treba potvrditi sa organizatorima.

### Tok runde i tajming

Kada niko ne igra, ekran vrti attract mode: ponovljeni snimak najbolje runde, tabela, QR i "IGRAJ ODMAH". Igrač priđe, dobije automatski nadimak (na primer "Kotlin Koala #42") i odmah kreće; prve tri note su spore i služe kao uputstvo usred igre. Runda traje **45 sekundi**: niz ekran padaju kartice sa nazivom akcije i kombinacijom tastera, uz kratku animaciju šta ta akcija radi u kodu, a pogodak u pravom trenutku gradi kombo množilac. Nivo "Junior" prikazuje tastere; nivo "Senior" prikazuje samo naziv akcije ("Extract Method") i donosi dvostruke poene, što je direktan mamac za drugu rundu po uzoru na kartice sa stepenovanom težinom koje su kod PVS-Studio-a držale ljude i kad je merch nestao ([PVS-Studio](https://pvs-studio.com/en/blog/posts/1088/)). Na kraju ide ekran sa skorom, plasmanom i karticom "3 prečice koje si upravo naučio". Sa smenom igrača, ciklus traje oko 90 sekundi, što daje oko 40 igrača na sat; to je moja procena, namerno opreznija od procene iz beleški od 50-60 rundi na sat za arkadnu igru sa rundama od 60 sekundi.

Tron radi ovako: najbolji skor u tekućem satu je šampion. Izazivač po pravilu igra protiv šampionovog **"duha"**, snimljene runde koja se prikazuje uporedo, pa šampion ne mora da stoji na štandu (važno na hakatonu, gde svi imaju svoj projekat) i dovoljna je jedna tastatura. Kada dvoje dođu zajedno, biraju "Duel" i igraju uživo na dve stanice sa istim nizom nota. Trenutak svrgavanja dobija animaciju preko celog ekrana. Rešenje sa "duhom" je moj inženjerski predlog, ne nalaz iz izvora.

### Kako publika gleda i ulazi

Veliki QR vodi na web stranicu bez instalacije, kao kod sobnog koda u Jackbox-u ([Built In](https://builtin.com/media-gaming/jackbox-games-design-party-pack)). Pre svake runde otvara se prozor od 10 sekundi: "Hoće li izazivač svrgnuti šampiona? DA / NE", sa ulogom u KodeeCoins. Akcije na telefonu su isključivo potezne ("pošalji u roku od N sekundi"), pa kašnjenje mreže od nekoliko sekundi ne smeta; Jackbox izbegava problem latencije upravo tako što ne traži brze reflekse preko telefona, a tamo gde je tajming bitan uvodi korak sinhronizacije ([Jackbox Dodo Re Mi FAQ](https://www.jackboxgames.com/blog/dodo-re-mi-latency-faq)). Sve što je u realnom vremenu ostaje na hardveru štanda. Između rundi telefoni dobijaju pitanje "pogodi procenat" iz JetBrains Developer Ecosystem 2025 istraživanja, na primer koliko developera programira iz zabave i posle celog radnog dana (**52%**) ili koliko redovno koristi AI alate za kodiranje (**85%**) ([JetBrains Research](https://blog.jetbrains.com/research/2025/10/state-of-developer-ecosystem-2025/)). Podaci za 2026. nisu provereni, pa treba koristiti brojke iz 2025.

### Dovedi druga i nagrade

Tri mehanike guraju igrače da dovedu nekoga. Duel uživo zahteva dvoje i oboma donosi nalepnicu. Timska tabela sabira skorove članova istog hakaton tima, pa svaki igrač postaje regruter. Svaki igrač ostavlja "duha", pa prijatelj može da izabere "igraj protiv duha igrača X". Nalepnice su nagrada za dostižan prag (svako ima ostvariv cilj) i za najboljeg prognozera sata među publikom. **Plišani Kodee je vidljiv trofej, ne nasumičan poklon**: stoji na tronu pored ekrana, a dobija ga šampion u trenutku kada satno odbrojavanje dođe do nule ("Kodee of the Hour"). Tabela se resetuje svakog sata da i oni koji dođu kasnije mogu da pobede, a pobednik prelazi u Hall of Fame i ne može ponovo da osvoji plišanca. Broj plišanaca nije poznat, pa su raspored i broj nagrada podesivi u operatorskom panelu (na primer na svaka dva sata, sa pauzom noću). Za igru je dovoljan nadimak; e-mail se traži samo pri preuzimanju nagrade i uz izričit pristanak, po uzoru na odvojene režime prikupljanja kontakata kod Wheel of Twilio ([wheel-of-twilio](https://github.com/twilio-samples/wheel-of-twilio)).

### JetBrains kao mehanika, ne kao dekor

Banka nota koristi samo prečice proverene u zvaničnim keymap stranicama: Search Everywhere (dupli Shift), Show Context Actions (Alt+Enter | ⌥⏎), Extend Selection (Ctrl+W | ⌥↑), Reformat Code (Ctrl+Alt+L | ⌘⌥L), Rename (Shift+F6), Extract Variable/Method i Inline (Ctrl+Alt+V/M/N | ⌘⌥V/M/N), Add Selection for Next Occurrence (Alt+J | ⌃G), Complete Current Statement (Ctrl+Shift+Enter | ⌘⇧⏎), Find Action (Ctrl+Shift+A | ⌘⇧A) i Run Anything (dupli Ctrl) ([Windows keymap](https://www.jetbrains.com/help/idea/reference-keymap-win-default.html); [macOS keymap](https://www.jetbrains.com/help/idea/reference-keymap-mac-default.html); [Mastering keyboard shortcuts](https://www.jetbrains.com/help/idea/mastering-keyboard-shortcuts.html)). Prečice za Local History, Scratch files, Live Templates, Optimize Imports, hijerarhije i Kotlin-specifične funkcije beleške označavaju kao neproverene; njih ne treba stavljati u igru dok se ne potvrde u IDE-u. Kodee je avatar koji reaguje na pogodak i promašaj; maskota ima zvanične smernice i materijale za preuzimanje, a adaptacije zajednice se podstiču ([Kotlin blog](https://blog.jetbrains.com/kotlin/2023/04/the-kotlin-mascot-returns/)).

Format ima presedan u samom JetBrains-u: na GDC 2025 štand je imao kviz Rider prečica i zid za glasanje ([JetBrains blog](https://blog.jetbrains.com/blog/2025/03/14/jetbrains-meets-gdc-2025/)), a IDE ima ugrađen Features Trainer sa interaktivnim lekcijama ([IntelliJ IDEA help](https://www.jetbrains.com/help/idea/2026.3/feature-trainer.html)). Završni ekran zato nosi poziv na akciju: QR ka besplatnom Student Pack-u i uputstvo "Help | Learn IDE Features". Besplatni studentski paketi uključuju sve JetBrains IDE-ove, ali **JetBrains AI Pro nije uključen**, pa tekst ne sme da obećava AI funkcije ([JetBrains Sales FAQ](https://sales.jetbrains.com/hc/en-gb/articles/207241195)). Dupli Shift i Ctrl+Shift+A su prirodan most za studente koji znaju samo VS Code; to je zaključak istraživača, ne izmeren efekat.

## Laptop na štandu je server, pa igra preživljava kill -9 i radi bez interneta

Arhitektura sledi jedno pravilo: **laptop na štandu je autoritativni server** koji preko sopstvenog hotspot-a ili putnog rutera služi veliki ekran, stanice za igru, telefone publike i admin panel, tako da Wi-Fi hale nikada nije potreban. Cloud backend bi svaku akciju telefona slao kroz najslabiju kariku na prepunom događaju i ne bi doneo bonus za offline režim; to je inženjerska procena iz beleški. Puni PWA na telefonima ne dolazi u obzir, jer service worker radi samo u secure context-u, a LAN adresa tipa `http://192.168.x.x` to nije; `localhost` jeste, pa kiosk ekran i admin na samom laptopu mogu da koriste sve ([MDN Secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Secure_contexts)). Na telefonima zato radi običan JavaScript outbox u localStorage-u sa ponovnim slanjem po povratku veze.

### Stack

Preporuka je **Kotlin + Ktor (WebSockets) + SQLite** na serveru, sa zajedničkim `kotlinx.serialization` modelom poruka i malim TypeScript stranicama za `/screen`, `/station`, `/play` (telefon, ispod 100 KB) i `/admin`. Ktor dokumentacija pokazuje broadcast kroz `MutableSharedFlow` sa kolektorom po sesiji, ali Ktor nema ugrađen oporavak sesije, pa se protokol za nastavak piše ručno ([Ktor WebSockets](https://ktor.io/docs/server-websockets.html)). To nije stvarni nedostatak: Socket.IO-ov oporavak stanja drži podatke u memoriji i dokumentacija sama kaže da "nije garantovan", dakle ne preživljava restart servera, pa je snapshot pri ponovnom povezivanju potreban u svakom slučaju ([Socket.IO](https://socket.io/docs/v4/connection-state-recovery)). Ako tim nije siguran u Kotlin, rezervna opcija je Bun + TypeScript, koji server i front-end pakuje u jednu izvršnu datoteku ([Bun docs](https://bun.com/docs/compiler/executables)); ta opcija se brže gradi, ali nosi manje naklonosti JetBrains žirija. Telefonski klijent ne treba pisati u Compose for Web: bio je Beta od verzije 1.9 ([JetBrains blog](https://blog.jetbrains.com/kotlin/2025/09/compose-multiplatform-1-9-0-compose-for-web-beta/)), a beleške nisu mogle da potvrde da je u međuvremenu postao Stable.

### Otpornost i offline dizajn

Stanje igre je `state = fold(events)`. Server svaku prihvaćenu akciju prvo upiše u SQLite, pa je tek onda emituje; tabela `events` ima `UNIQUE(player_token, client_seq)`, što uz `INSERT OR IGNORE` daje idempotentnost bez dodatnog koda. Periodični snapshot i ponovno puštanje događaja posle njega vraćaju istu rundu posle pada ili `kill -9`. Baza radi u WAL režimu sa `synchronous=FULL`, koji čini transakcije trajnim i pri nestanku struje ([SQLite durability, A. Ayer](https://www.agwa.name/blog/post/sqlite_durability); [SQLite WAL](https://www.sqlite.org/wal.html)); tvrdnja da `NORMAL` ne gubi potvrđene transakcije pri padu samog procesa nije proverena u izvoru, pa treba ostati na `FULL`, tim pre što je obim upisa na štandu zanemarljiv. Klijent čuva `playerToken` u localStorage-u, svakoj akciji daje rastući `clientSeq`, drži neposlate akcije u outbox-u i ponovo se povezuje sa eksponencijalnim čekanjem ograničenim na oko 5 sekundi, uz vidljiv natpis "Reconnecting…". Nadzorni proces restartuje server za oko sekundu. Sve brojke u ovom pasusu osim SQLite ponašanja su inženjerska procena iz beleški.

Ključna odluka za ovu igru: **ritmički deo se izvršava lokalno na stanici**, iz niza nota izvedenog iz seed-a koji je upisan u događaj početka runde. Server prima samo rezultate. Posledice su tri: latencija mreže ne utiče na igru; runda se dovršava i kada je server oboren, a rezultat stiže iz outbox-a posle restarta; dve stanice u duelu ne zahtevaju usku sinhronizaciju. Uz to ceo sistem radi bez interneta, što pokriva bonus za offline režim. Mrežni put je putni ruter sa sopstvenim SSID-om, dva QR koda (prvi za Wi-Fi, drugi za URL sa sirovom IP adresom) i mDNS samo kao dodatak. Ponašanje iOS i Android telefona na hotspot-u bez interneta (upozorenje "nema interneta", prelazak na mobilne podatke) nije provereno i mora se testirati na pravim telefonima; ako sloj za telefone zakaže, jezgro igre na tastaturi radi i bez njega.

### Operatorski panel i start jednim klikom

Operater dobija jednu ikonicu: launcher pokreće server, nalazi LAN IP, otvara `http://localhost:PORT/screen` u kiosk režimu i prikazuje QR. Za Kotlin je put jpackage ili Compose Desktop distribucija sa ugrađenim runtime-om; jpackage dokumentacija nije proveravana u beleškama, pa pakovanje treba probati rano. Docker Compose nije "jedan klik" za netehničko osoblje. Admin stranica na `/admin` zaštićena je PIN-om i gradi se ovim redom, jer su prve tri stavke doslovno u kriterijumu: kontrole Start/Pause/Reset (reset arhivira rundu, ne briše je, pa statistika i kontakti preživljavaju grešku), konfiguracija (naziv događaja, težina, trajanje runde, pragovi za nalepnice, raspored plišanaca, keymap), statistika uživo (igrači danas, odigrane runde, prosečan skor, aktivne konekcije, uptime, broj restarta uz "stanje vraćeno: da"), zatim CSV izvoz, moderacija tabele i izvlačenje nagrada. Automatski nadimci uklanjaju potrebu za moderacijom. Svaka admin akcija je događaj u istom logu, što daje trag i čini sam panel otpornim na pad. Dugme **"Add 50 bots"** služi i kao test opterećenja i kao deo demoa. Beleške nisu našle izvor o tome šta osoblje štanda zaista traži; lista je izvedena iz teksta kriterijuma.

## Četiri agenta, dva bake-offa i dnevnik dokaza u 24 sata

Air danas označava tri stvari: samostalnu aplikaciju (public preview od marta 2026, macOS pa Windows pa Linux), Air in IDEs (plugin i tool window, EAP od oktobra 2026, ugrađen u 2026.3 EAP) i Air Teams u browseru ([Air public preview](https://blog.jetbrains.com/air/2026/03/air-launches-as-public-preview-a-new-wave-of-dev-tooling-built-on-26-years-of-experience/); [Air in IDEs EAP](https://blog.jetbrains.com/ai/2026/10/air-in-ides-eap/); [Introducing JetBrains Air](https://blog.jetbrains.com/blog/2026/09/22/introducing-jetbrains-air/)). Tim treba da pita organizatore koju varijantu očekuju. Za Kotlin projekat Air in IDEs u IntelliJ IDEA daje prave inspekcije pri pregledu, ali dozvoljava samo jednu sesiju u review-u istovremeno ([Air in IDEs: review](https://www.jetbrains.com/help/air-ides/air-review-agent-changes.html)); samostalna aplikacija ima pregledniji prikaz više zadataka i ugrađen web preview, a Kotlin code intelligence joj je Beta ([July 2026 update](https://blog.jetbrains.com/air/2026/07/what-s-new-air-gets-more-agents-local-models-and-java-kotlin-code-intelligence/)).

JetBrains dokumentuje upravo ono što kriterijum nagrađuje: više agenata u odvojenim Git worktree-ovima, svaki na svojoj grani; Plan mode koji plan čuva kao markdown datoteku koju čovek menja; cross-agent review u kome jedan agent implementira, a drugi ostavlja inline komentare ([Air lands on Windows](https://blog.jetbrains.com/air/2026/06/jetbrains-air-lands-on-windows/)). **Ugrađena funkcija za uporedno poređenje dva agenta nije pronađena**; bake-off se radi ručno, istim promptom u dve worktree sesije, uz poređenje diff-a i cene po sesiji, koju dokumentacija i preporučuje za poređenje pokretanja ([Air in IDEs: manage sessions](https://www.jetbrains.com/help/air-ides/air-manage-agent-sessions.html)). Ugrađeni agenti su Claude Agent, Codex, Gemini CLI i Junie; Junie Lite je besplatan posle prijave JetBrains nalogom, a ostali traže JetBrains AI pretplatu ili sopstveni ključ ([Air in IDEs EAP](https://blog.jetbrains.com/ai/2026/10/air-in-ides-eap/)). Tačna Junie Lite kvota, studentske cene i to da li organizatori daju kredite nisu potvrđeni; besplatan put (Junie Lite, Gemini CLI na besplatnom nivou, Copilot iz GitHub Student paketa) počiva na spoljnim pravima koja treba proveriti pre događaja.

Pre starta: instalirati Air, prijaviti se, autentifikovati svaki CLI agent, napraviti Git repo od nulte minute (worktree i review zavise od njega) i probati jedan worktree zadatak od početka do vraćanja u main. Raspodela agenata po celinama u tabeli je predlog, ne rezultat merenja; zameniti ih prema tome šta tim ima na raspolaganju.

| Sati | Čovek odlučuje | Agenti u Air-u (svaki u svom worktree-u) | Dokaz koji se snima |
|---|---|---|---|
| 0-1 | Piše AGENTS.md (pravila igre, stack, struktura, "bez novih zavisnosti bez pitanja"), protokol poruka i šemu baze | Jedan agent u Plan mode-u pravi plan; čovek ga ručno prepravlja | Plan datoteka pre i posle izmene |
| 1-2 | Proverava prečice u kiosk browseru; odlučuje o banci nota | Jedan agent pravi "walking skeleton": Ktor + WebSocket + SQLite + prazan `/screen`; test sa isključenom mrežom | Prvi commit, prvi unos u AIR_LOG.md |
| 2-8 | Pregleda diff-ove, šalje inline komentare, spaja grane često | Claude Agent: event log, fold, protokol nastavka. Codex: igra na `/screen` i `/station`. Gemini CLI ili Copilot: `/play` i klađenje. Junie: testovi, botovi, JSON banka prečica | Snimak liste sesija sa 3+ agenta istovremeno |
| 6-8 | Bira pobednika i zapisuje zašto | **Bake-off 1:** isti prompt za "autoput nota" i bodovanje, dva agenta, dva worktree-a | Uporedni diff, cena po sesiji, obrazloženje |
| 8-10 | Prvi test sa stvarnim ljudima; seče višak | Integracija; "Resolve with Agent" za konflikte | Jedna odbačena izmena sa razlogom |
| 10-14 | Postavlja kriterijum: testovi presuđuju | **Bake-off 2:** outbox i reconnect, dva agenta; sudija je automatski replay i idempotency test. Zatim cross-agent review: agent B pregleda granu agenta A komandom `/review` | Inline komentari agenta i čoveka, commit sa ispravkom |
| 14-18 | Testira kao operater bez uputstva | Admin panel, launcher i pakovanje, attract mode, satni plišanac, CSV | Druga odbačena izmena |
| 18-20 | Test sa nepoznatim ljudima, podešavanje težine, provera čitljivosti sa 10 m; **zamrzavanje funkcija u 20. satu** | Samo ispravke | Snimak "Add 50 bots" i restarta |
| 20-24 | Tri probe demoa naglas sa štopericom; rezervni video | Junie: README, soak test od 200 rundi | Slajd sa podelom rada i cenama |

`AIR_LOG.md` u repou dobija jedan red po sesiji: agent, zadatak, okruženje, ishod (zadržano, izmenjeno, odbačeno) i cena. Air sam čuva većinu dokaza: stablo sesija sa ikonama agenata, statusom i cenom, pretragu arhiviranih sesija i izvoz loga preko "Copy Session Info" ([Air in IDEs: manage sessions](https://www.jetbrains.com/help/air-ides/air-manage-agent-sessions.html)). Dva svesno odbačena rezultata agenta vrede koliko i prihvaćeni, jer pokazuju "reviewed and steered". JetBrains i sam upozorava da složene baze koda još nisu spremne za čisto agentsko kodiranje ([Air public preview](https://blog.jetbrains.com/air/2026/03/air-launches-as-public-preview-a-new-wave-of-dev-tooling-built-on-26-years-of-experience/)), pa arhitekturu, protokol i šemu donosi čovek.

## Demo ispod pet minuta: igra u prvih 90 sekundi, haos u sredini, Air na kraju

Sudije sa JetBrains x Codex hakatona savetuju da se radno rešenje pokaže u prvih 90 sekundi, da demo prati jedan tok od početka do kraja, da podaci budu unapred popunjeni i da se nastup vežba naglas, uz upozorenje da jak projekat sa zbunjujućim demoom gubi od jednostavnijeg koji žiri razume ([JetBrains blog](https://blog.jetbrains.com/ai/2026/06/how-to-win-a-hackathon-notes-from-the-judging-table/)). Zvanično uputstvo o tome kako se ocenjuje "Use of Air" nije pronađeno, pa scenario prati tekst kriterijuma.

| Vreme | Šta se dešava | Kriterijum koji se puni |
|---|---|---|
| 0:00-0:20 | Ekran je u attract mode-u. Jedna rečenica: "Merch drži studenta 24 sekunde. Ovo ga drži dok ne svrgne šampiona." | Booth fit |
| 0:20-1:30 | Član žirija igra skraćenu rundu od 30 s. Ostali skeniraju QR i klade se. Svrgavanje, animacija, kartica "3 prečice" i Student Pack QR | Gameplay |
| 1:30-2:30 | **Haos uživo.** "Add 50 bots" usred runde. `kill -9` na server: natpis "Reconnecting…", povratak za oko dve sekunde, skorovi netaknuti. Telefon u airplane mode: opklada čeka u outbox-u i stiže jednom, bez duplog brojanja. Napomena da laptop nema internet od početka | Technical Execution |
| 2:30-3:00 | Operater: jedna ikonica za start, promena naziva događaja i težine, reset koji arhivira, statistika, brojač restarta, CSV | Operator Experience |
| 3:00-4:30 | **Air walkthrough uživo u Air-u:** stablo sesija grupisano po worktree-u; plan datoteka sa ručnim izmenama; diff iz bake-offa i zašto je pobednik izabran; inline komentar i commit kojim ga je agent ispravio; jedna odbačena izmena; AIR_LOG sa cenama | Use of Air |
| 4:30-4:50 | Iskreno šta ne radi, šta bi bilo sledeće, poziv žiriju na revanš | Presentation |

Za limit od tri minuta: igra 50 s, haos 40 s, operater 15 s, Air 60 s, završetak 15 s. Air segment se ne skraćuje ispod jednog minuta jer je walkthrough obavezan. Rezervni video svakog segmenta mora biti spreman za slučaj otkaza opreme.

## Kada izabrati drugoplasirane i šta može da pođe po zlu

**Reaction Duel "Spot the AI suggestion" (71,0)** je plan B na istom motoru: ako hvatanje prečica u browseru ne prođe test u prvom satu, sadržaj se menja u binarne odluke sa dva tastera ("pravi ili izmišljeni IntelliJ feature", "ispravan ili halucinirani AI predlog"), a tron, klađenje, server i panel ostaju isti. **Quiplash 2031 ili Shark Tank 2031 (68,5 i 65,0)** treba izabrati ako tim želi Track 2 i jači je u web-u nego u dizajnu igara; najbolje pokazuju mnogo telefona odjednom, ali traže red za odobravanje odgovora pred 500 studenata i više igrača za početak runde. **Kodee Says (62,5)** je izbor samo ako tim već ima iskustvo sa MediaPipe-om i kontroliše svetlo: spektakl sa 10 metara je najjači, ali beleške nisu našle podatke o robusnosti u gužvi, a kamera radi samo na kiosk laptopu ([MediaPipe Hand Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/web_js)). **QR Hunt ili Badge Bingo (57,0 i 56,0)** imaju smisla ako štand nema veliki ekran ili je cilj prisustvo van štanda i "ko je koga upoznao"; format je proveren još na Google I/O 2009, gde ga je jedan developer napravio za manje od dana ([Google Developers Blog](https://developers.googleblog.com/google-io-scavenger-hunt-winners/)), ali se loše demonstrira uživo. **Midnight Boss (67,5)** nije zamena već dodatak: zakazan događaj u ponoć nad istim serverom, samo ako je sve ostalo gotovo do 18. sata. IntelliJ plugin koji sluša prave akcije u IDE-u, kao Key Promoter X ([plugin](https://plugins.jetbrains.com/plugin/9792-key-promoter-x)), bio bi najautentičnija verzija, ali naziv API-ja (`AnActionListener`) nije proveren u SDK dokumentaciji, pa ostaje za posle hakatona.

| Rizik | Status | Ublažavanje |
|---|---|---|
| Browser ili OS presreće prečice (Ctrl+W zatvara tab; pet pritisaka na Shift pali Sticky Keys na Windows-u; Ctrl+Alt+L zaključava ekran na nekim Linux okruženjima) | Moja inženjerska procena, nije iz beleški; proveriti u prvom satu | Testirati svaku prečicu u kiosk režimu, izbaciti presretnute, izabrati jedan keymap; u krajnjem slučaju plan B sa dva tastera |
| Browser ne razlikuje dve tastature na istom računaru | Moja procena, proveriti | "Duh" kao podrazumevani protivnik; duel uživo preko drugog laptopa na `/station` |
| Telefoni odbijaju hotspot bez interneta | Nepotvrđeno u beleškama | Test na pravim iOS i Android uređajima prvog dana; jezgro igre radi bez telefona |
| Air je preview/EAP; krediti nestanu za 24 sata | Potvrđeno da je preview/EAP; kvote nepoznate | Proba pre starta, praćenje cene po sesiji, Junie Lite za rutinske zadatke |
| Paralelni agenti u Local režimu gaze iste datoteke | Dokumentovano ([recca0120](https://recca0120.github.io/en/2026/05/06/jetbrains-air-agentic-ide/)) | Isključivo worktree režim, često spajanje |
| Laptop zaspi kad se zatvori poklopac i prekine sesije | Dokumentovano za Air in IDEs | Poklopac ostaje otvoren; napajanje na štandu |
| Širenje obima | Tipično za 24 sata | Zamrzavanje u 20. satu; Midnight Boss i plugin su izričito van jezgra |
| Nepristojni nadimci na velikom ekranu | Procena | Automatski nadimci kao podrazumevano; admin sakriva unos |
| Hardver štanda (veliki ekran, drugi laptop, broj plišanaca) nije poznat | Nepoznato | Igra radi sa jednim laptopom i jednom tastaturom; nagrade podesive |

## Zaključak

Izbor ideje je manji deo rezultata nego što izgleda: 55% ocene (tehnika, Air, operater) dolazi od načina gradnje, a taj deo je gotovo isti za svaku igru sa lokalnim serverom. Zato pobednička ideja mora da zadovolji dva uslova: da bude dovoljno jednostavna da ostavi vreme za otpornost i panel, i da ima telefone publike kao dokaz te otpornosti. Shortcut Hero sa tronom ispunjava oba, a pri tom jedina ima plan B koji menja sadržaj bez diranja arhitekture.

Tri provere u prvom satu odlučuju sve ostalo: da li odabrane prečice prolaze kroz kiosk browser, da li se telefoni drže hotspot-a bez interneta i da li worktree tok u Air-u radi od početka do kraja na mašinama tima. Ako prva padne, prelazi se na Reaction Duel; ako druga padne, publika se kladi sa jednog tableta na stolu; ako treća padne, to treba znati pre nego što sat počne da otkucava. Otvoreno ostaje pitanje koje samo organizatori mogu da reše: koja varijanta Air-a se računa, koliko traje demo i koliko plišanaca stoji na stolu.
