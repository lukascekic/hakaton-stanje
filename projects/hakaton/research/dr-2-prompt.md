**Mode:** SYNTHESIS

**Research objective:** Determine the most reliable way, as of late 2026, to connect 2–50 visitors' phones as web controllers to a game server running on a single laptop at a crowded event, so that play survives bad or absent venue Wi-Fi, no internet, and a server restart.

**Context:** We are a three-person team at a 24-hour hackathon building a booth game for a 500-student event. It is judged on surviving many players in a row, bad Wi-Fi, crashes and restarts without losing state, with a bonus for an offline mode. The operator is non-technical and must start everything with one click on a Windows 11 or macOS laptop. We have three laptops and three phones for testing today, and we will use your findings in the next two hours to choose the network topology and client design and to write our own test checklist.

**Key questions:**
1. How do current iOS and Android versions behave when joined to a Wi-Fi network or laptop hotspot that has no internet (captive-portal detection, "no internet" prompts, silent fallback to mobile data, DNS behaviour), and what configuration keeps a browser page on a local IP address reachable?
2. Which browser features does a page served from a plain-HTTP LAN address lose (secure-context restrictions such as service workers, device motion and orientation, camera, wake lock, vibration), and what are the practical ways to get a secure context without internet?
3. Which topologies do shipped products and practitioners use (laptop hotspot, travel router, venue Wi-Fi with a LAN server, internet relay with offline fallback, WebRTC), and what are their documented failure modes at crowded events (client isolation, access-point client limits, 2.4 GHz congestion)?
4. What are the proven patterns for reconnect and state recovery in WebSocket-based controller games (resume tokens, idempotent actions, server snapshot on reconnect, client outbox), including recovery after the server process is killed?
5. What is the lowest-friction join flow (one QR code for Wi-Fi plus one for the URL, a single QR code, a short code), with any measured join times or drop-off?

**Scope:** 2023–2026. iOS 17 and later, Android 13 and later, mobile Safari and Chrome, Windows 11 and macOS hosts. Web clients only, no native app installs. Exclude cloud-only architectures that cannot run without internet.

**Freshness:** Today is 2026-12-05. For version, API or best-practice claims, give the source date and flag anything older than 12 months.

**Source guidance:** Official platform documentation (Apple, Android, MDN, Chromium), captive-portal and Wi-Fi standards notes, engineering blogs and postmortems from party-game or event-technology makers, maintained open-source projects that solve this problem, and practitioner threads with reproducible detail. Also search broadly beyond these.

**Output format:**
1. A decision matrix of topologies with these columns: topology · works with no internet · phone-side friction · known failure modes · operator effort · source type · source date · directness · confidence.
2. A table of platform behaviours with these columns: behaviour · OS and browser version · consequence for a LAN-served game · workaround · source URL · source date · confidence.
3. A ten-item test checklist that we can run with three phones in twenty minutes.

Label every material finding as primary evidence, secondary interpretation, or agent inference, with a confidence level. End with a source list including DOI or URL.

**Keywords (starting point, extend or replace freely):** captive portal detection iOS Android no internet, local network web app secure context, WebSocket reconnect state recovery, laptop hotspot client isolation, travel router offline event, Wi-Fi QR code join, mDNS .local Android, LAN party game phone controller, service worker insecure origin, offline-first event app

**What this cannot answer:** Close with the questions that web research cannot settle, the claims that depend on our specific venue, devices and network, and the local experiment or measurement that would settle each one.

**Citation & balance:** Cite every material conclusion inline with its date. Weigh the strongest evidence on each side and state which way it actually points; do not favour the incumbent option. Include null results and failed replications where they exist.
