**Mode:** SYNTHESIS

**Research objective:** Determine the most reliable architecture for a multiplayer browser game where the only booth device is an iPad run by non-technical staff, players join on their own phones by QR code, and the game should survive bad connectivity, restarts and, ideally, loss of internet.

**Context:** We are a three-person student team at a 24-hour hackathon building a browser game for a company booth at a 500-student event. The judges score robustness ("many players in a row, bad Wi-Fi, crashes and restarts without losing state", with a bonus for working without internet) and operator experience (one-tap start, easy reset). We have laptops for development and for the demo, but we must assume the real booth has only an iPad and whatever network the venue or the visitors' phones provide. We will use your findings today to choose between a hosted server, a local server and offline-first clients, and to judge how risky a real-time multiplayer format is compared with an asynchronous one.

**Key questions:**
1. What can an iPad running Safari, or a web app added to its home screen, do reliably as a kiosk on the current iPadOS: start offline through a service worker, keep stored data (persistence and eviction rules), hold the screen awake, run full screen or under Guided Access, play audio, use the camera to scan QR codes, and recover after sleep or an app switch? Give versions and dates.
2. Without internet, which options exist for phones and the iPad to exchange game state: none (solo play, sync later), a local network with a laptop or travel router as the server, WebRTC with out-of-band signalling such as QR codes, Web Bluetooth or Web NFC, or handing over a score by showing a QR code on the phone to the iPad's camera? Which are proven in practice on iOS and Android browsers?
3. For a hosted server reached over venue Wi-Fi or mobile data: realistic latency and loss, and what happens to WebSocket connections on iOS Safari and Android Chrome when the phone locks, switches network or puts the tab in the background. Which reconnect and resume patterns are proven, and what does this imply for real-time shared-arena games (20–30 updates per second) compared with tick-based or asynchronous score-attack games?
4. Which patterns are proven for deterministic, seed-based simulation on the client with replay verification of scores on the server (against cheating and for crash recovery), and what are the pitfalls in JavaScript (floating point, timers, frame-rate independence)?
5. Which hosting choices suit a 24-hour build and a one-day event: a single small virtual machine or a serverless or edge platform with WebSocket support, considering cold starts, sleeping free tiers, state persistence (SQLite on disk or a managed store) and a region close to South-East Europe? How do teams run the identical server locally on a laptop as a fallback?

**Scope:** 2023–2026. iPadOS and iOS Safari, Android Chrome. Browser only: no native app and no app-store install. Small scale, up to about 100 concurrent players. Exclude netcode for native game engines unless the pattern transfers to browsers.

**Freshness:** Today is 2026-12-05. For claims about versions, browser APIs, platform limits, hosting behaviour and pricing, give the source date and flag anything older than 12 months.

**Source guidance:** WebKit and Apple release notes and documentation, MDN and web standards, browser bug trackers, official documentation of hosting platforms, engineering write-ups with measurements by teams that shipped browser multiplayer or kiosk web apps. Also search broadly beyond these.

**Output format:**
1. A decision matrix with one row per architecture (hosted only · hosted with offline-first clients · local laptop server on a LAN · the same code hosted and local) and these columns: works with an iPad-only booth · what exactly still works without internet · operator effort · failure modes · build effort · evidence · source date · confidence.
2. A capability table for iPad and iOS: capability · supported since version · known limits or bugs · source · date.
3. A recommended reconnect and resume protocol in at most ten steps.
4. A verdict on real-time versus asynchronous formats under these conditions, with numbers where they exist.
5. A twenty-minute test checklist for three phones and one tablet against a public server.

Label every material finding as primary evidence, secondary interpretation, or agent inference, with a confidence level. End with a source list including DOI or URL.

**Keywords (starting point, extend or replace freely):** iPadOS Safari PWA service worker offline, Screen Wake Lock Safari, Guided Access kiosk web app, storage eviction WebKit ITP, WebSocket background tab iOS Safari, reconnect resume idempotent client sequence, deterministic lockstep replay verification JavaScript, WebRTC QR code signalling offline, SQLite WAL single server game, edge WebSocket hosting cold start

**What this cannot answer:** Close with the questions that web research cannot settle, the claims that depend on this specific venue's network and on our devices, and the local experiment or measurement that would settle each one.

**Citation & balance:** Cite every material conclusion inline with its date. Weigh the strongest evidence on each side and state which way it actually points; do not favour the incumbent option. Include null results and failed replications where they exist.
