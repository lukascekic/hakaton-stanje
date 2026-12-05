**Mode:** DISCONFIRM

**Claim under attack:** A browser game opened from a QR code — HTML5 canvas, a fixed-timestep simulation, a service worker for offline play, and local storage holding a device identity and a queue of unsent results — will work on the phones of 500 students (iPhone Safari and Android browsers) without testing on physical devices, as long as it works in desktop Safari and desktop Chrome.

**Research objective:** Find the documented ways such a game fails on real phones in 2024–2026 that desktop-browser testing does not reveal, ranked by how likely each is at a one-day student event, with the cheapest defensive design for each.

**Context:** We are a three-person student team at a 24-hour hackathon building a booth game for a 500-student event. Players scan a QR code and play on their own phones; a finished round stays on the phone until the server confirms it, and one screen must show a QR code for up to ten minutes while the player looks for someone to scan it. We have no iPhone or iPad to test on: we test in Safari on an Apple-silicon Mac, in Playwright WebKit and Chromium, and on whatever Android phones are in the room. We will use your findings today to decide which features must be optional enhancements rather than requirements, and to write a short test list.

**Key questions:**
1. Where does a link from a QR code actually open on iOS and Android — the system camera, Google Lens, and the in-app browsers of apps such as Instagram, TikTok, Telegram, WhatsApp or WeChat — and in each of those contexts do service workers register, is storage (localStorage, IndexedDB, Cache Storage) available, persistent and shared with the default browser, and what else breaks?
2. Over a one-day horizon, what makes a phone browser lose stored data or serve stale code: private browsing, storage eviction and partitioning rules, quota, tab discarding, and service-worker update behaviour after the site is redeployed? Which update strategy is the simplest one documented to be safe?
3. Frame timing and input on phones: requestAnimationFrame rates on iOS (60 and 120 Hz, Low Power Mode) and on high-refresh Android devices, timer and animation suspension when the screen locks or the tab is backgrounded, and touch quirks that interrupt a game (pull-to-refresh, edge-swipe navigation, double-tap zoom, text selection, address-bar resize). What mitigations are proven for a fixed-timestep canvas game?
4. Screen Wake Lock, vibration, audio unlock and device-motion permission: exact support by iOS and Android version, the conditions under which each is released or denied, and the differences between a browser tab and a site added to the home screen.
5. Differences between JavaScriptCore and V8 that can make a deterministic, integer-only simulation diverge between a phone and a server replay (number semantics, Math functions, sort stability, typed arrays, iteration order), and documented cases of replay desynchronisation in browser games.

**Scope:** 2024–2026. iOS 16 through the current release, Android 11 through the current release; Safari, Chrome, Samsung Internet, Firefox for Android and common in-app browsers. Browser only: no native app, no app-store install. Exclude desktop-only issues and anything that needs more than a day of uptime to appear.

**Freshness:** Today is 2026-12-06. For claims about versions, browser APIs and platform limits, give the source date and flag anything older than 12 months.

**Source guidance:** WebKit and Apple release notes and documentation, Chromium documentation and bug trackers, MDN and web standards, browser-vendor engineering blogs, postmortems and write-ups by teams that shipped progressive web apps, web games or QR-code campaigns to the public. Also search broadly beyond these.

**Output format:**
1. A ranked table, most likely failure first, with these columns: failure · where it occurs (browser, context, version) · how likely at a student event · what the player sees · would desktop Safari or Chrome testing reveal it (yes or no) · cheapest defence · source type · source date · directness · independence · limitations · confidence.
2. A list of features that must be treated as optional enhancements, each with the fallback behaviour when it is missing.
3. A fifteen-minute test list that can be run in Safari on macOS, in the iOS Simulator if available, and on one Android phone, stating for each step which real-phone failure it does and does not rule out.

Label every material finding as primary evidence, secondary interpretation, or agent inference, with a confidence level. End with a source list including DOI or URL.

**Keywords (starting point, extend or replace freely):** in-app browser service worker WKWebView SFSafariViewController, QR code opens in-app browser storage, Safari private browsing localStorage IndexedDB, WebKit storage eviction ITP 7 days, service worker stale cache update skipWaiting, requestAnimationFrame Low Power Mode 30fps iOS, ProMotion 120Hz Safari rAF, Screen Wake Lock iOS Safari home screen, JavaScriptCore V8 determinism Math differences, Android Chrome tab discard background timers

**What this cannot answer:** Close with the questions that web research cannot settle, the claims that depend on the specific phones at this event and on our own code, and the local experiment or measurement that would settle each one.

**Citation & balance:** Cite every material conclusion inline with its date. Concentrate on the strongest available case against the claim above, including null results, failed replications, postmortems and abandoned approaches. Do not restate the supporting case. If the disconfirming evidence is weak, say it is weak rather than inflate it.
