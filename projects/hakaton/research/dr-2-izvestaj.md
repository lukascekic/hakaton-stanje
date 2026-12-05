# Reliable phone-as-controller networking for a crowded offline-capable event

## Executive synthesis

**[Agent inference · High confidence]** For a 24-hour hackathon booth that must survive bad venue Wi‑Fi, loss of internet, repeated players, and a killed/restarted server, the strongest architecture is:

**dedicated dual-band travel router in router mode → laptop connected by Ethernet → browser controllers over the router’s private LAN → authoritative WebSocket server → SQLite-backed durable state.**

Use the venue network only as an **optional WAN uplink**, not as the path between phones and the laptop. Prefer a 5 GHz SSID for gameplay; offer 2.4 GHz only as a compatibility fallback if testing shows you need it. Enterprise Wi‑Fi vendors explicitly document client isolation as a feature that can block peer-to-peer/local-host access, and current high-density guidance continues to describe 2.4 GHz as interference-prone because it has only three non-overlapping channels. citeturn638492search0turn638492search3turn638492search4

**[Primary evidence · High confidence]** Windows 11’s built-in Mobile Hotspot is convenient and now exposes a QR code for joining, but Microsoft’s documented Internet Sharing stack has historically supported a configurable maximum of only 3–10 simultaneous clients. That older limit documentation is **⚠ older than 12 months**, so it should not be assumed to describe every current Windows 11 adapter/driver combination; nevertheless, it makes a laptop hotspot a poor choice for a stated 50-player ceiling without local load testing. citeturn360090search0turn360090search1 macOS Internet Sharing is supported and lets you choose Wi‑Fi channel/security, but Apple does not publish a useful current maximum-client guarantee in the documentation found. citeturn360090search2

**[Primary evidence · High confidence]** A private LAN with no internet is a supported state on both phone platforms, but there is user-visible friction. Current iOS/iPadOS offers **“Without Internet”**, which keeps the device associated with the Wi‑Fi network; current Android explicitly distinguishes internet-validated networks from local/no-internet networks and can retain a network once the user approves using it without internet. citeturn560262search4turn682988search4 The important late-2026 wrinkle is that both ecosystems have mechanisms that can prefer cellular for *internet* traffic when Wi‑Fi is unusable: iOS 27’s Connectivity Assist can combine/use cellular when Wi‑Fi has no internet, and Pixel’s Adaptive Connectivity can auto-switch to mobile data. citeturn560262search1turn560262search3turn682988search1

**[Agent inference · Medium-high confidence]** That cellular fallback does **not necessarily prevent a direct RFC1918 LAN connection**, because local-subnet routes and internet-default routing are separate concerns, but the exact browser/OS interaction is device-dependent enough that you should test it explicitly with cellular left on. A late-2026 Chromium/Android 17 regression makes this especially important: Chromium’s issue tracker documents Chrome builds in which local-IP access could fail with `ERR_TOO_MANY_RETRIES` because Android 17’s new local-network permission state was mishandled; the documented workaround was enabling Chrome’s Nearby devices/local-network permission, and fixes were being merged across M156–M158. citeturn664279search5turn664279search8

**[Primary evidence · High confidence]** Plain HTTP on `192.168.x.x` is viable for basic HTML/JS + `ws://` control traffic, but it is **not a secure context**. Service workers, camera/microphone, Device Motion/Orientation, Screen Wake Lock, and many other APIs are secure-context-only. `http://localhost` is treated as trustworthy, but a phone visiting the laptop’s private IP is not `localhost`. citeturn173318search5turn173318search9turn173318search11 Vibration is different: the current MDN requirement is sticky user activation rather than HTTPS, but support is not universal; Android Chrome supports vibration, whereas Safari remains a poor target for relying on web vibration. citeturn580738search3turn580738search4

**[Agent inference · High confidence]** Therefore, unless your game truly needs motion, camera, service-worker offline installation, or wake lock, the lowest-risk hackathon implementation is **plain HTTP + WebSocket on the isolated LAN**, with all controller assets served by the laptop itself. If you do need secure-context APIs, use a **pre-issued publicly trusted certificate for a DNS name you control plus local DNS on the router mapping that hostname to the laptop**. Do not ask visitors to trust a self-signed CA: Caddy and Apple both document that private/local TLS is trusted only after the CA root is installed on each client, which is unacceptable booth friction. citeturn363743search5turn363743search6

**[Primary evidence · High confidence]** For restart survival, do not equate WebSocket reconnection with state recovery. Socket.IO documents that default delivery is **at most once**, disconnected clients can miss server events, and the socket ID is regenerated after reconnect; it recommends a stable session ID, event IDs/offsets, persistence, acknowledgements, and replay of missed events. citeturn832117search4turn832117search5 SQLite gives you atomic transactions and recovery across application crashes; its documentation states transactions remain durable across an application crash regardless of journal/synchronous mode, while power-loss durability depends on sync settings. citeturn149215search0turn149215search2

The recommended minimum protocol is therefore: **persistent resume token + monotonically increasing action ID + acknowledgement + idempotent server mutation + durable authoritative snapshot/transaction + full snapshot on reconnect**. Treat Socket.IO connection-state recovery as an optimization for brief disconnects, not as restart durability, because its in-memory recovery buffer does not solve a killed server unless the relevant state is separately persisted. citeturn149215search6turn149215search7

## Topology decision matrix

| Topology | Works with no internet | Phone-side friction | Known failure modes | Operator effort | Source type | Source date | Directness | Confidence |
|---|---|---|---|---|---|---|---|---|
| **Dedicated travel router, laptop by Ethernet, local server** | **Yes** | One Wi‑Fi join plus browser URL; OS may say “no internet” | RF congestion; accidental AP/client isolation; router DHCP/DNS misconfig | **Low after preconfiguration**; router powered, launcher starts server/browser | GL.iNet maintained docs; Cisco/Aruba enterprise docs | 2026 current docs; Cisco 2025-03-31 **⚠** | **Primary evidence** for router modes/isolation/RF; **agent inference** for recommendation | **High** |
| **Dedicated router with optional venue-Wi‑Fi WISP/uplink** | **Yes, if game stays on its own LAN** | Same as above | Repeater scans/reconnects can cause packet loss and brief Wi‑Fi drops on some travel routers; upstream captive portal irrelevant if local path remains intact | Low–medium | GL.iNet current docs | 2026-11/current | **Primary evidence** | **High** |
| **Windows 11 laptop Mobile Hotspot** | Usually; test your adapter/OS | Easy QR join; no-internet warning possible | Documented historical 3–10 client ceiling; Wi‑Fi adapter/driver behavior; laptop restart can also remove AP | Low | Microsoft official | Current support + max-client doc ~2023 **⚠** | **Primary evidence**, but client ceiling source is stale | **Medium** for current capacity; **high** for feature existence |
| **macOS Internet Sharing** | Usually; test no-uplink startup behavior | Normal Wi‑Fi join; no-internet UI | No current published client-capacity guarantee found; host reboot/toggle resets network path; laptop radio shares host workload | Low | Apple official | Current docs, accessed 2026-12-05 | **Primary evidence** for configuration; **null result** for capacity | **Medium** |
| **Venue Wi‑Fi + LAN server on laptop** | Only if the venue WLAN still forwards local traffic | Lowest extra join friction if attendees are already on it | **Client isolation, guest VLAN routing, captive portal, ACLs, overloaded APs, roaming, unknown multicast/DNS policy** | Superficially low; troubleshooting can be high | Aruba/Meraki/Cisco official | 2025–2026 current + some older design docs | **Primary evidence** for isolation/high-density risks | **Low-medium** as primary design |
| **Internet relay with local-LAN fallback** | **Yes only if fallback is separately implemented** | Excellent while internet works; bad if users must switch SSID/URL during failure | WAN outage, DNS failure, relay outage; two-path state divergence; fallback join confusion | High for a hackathon | Maintained OSS patterns; WebSocket/WebRTC docs | 2026 current | **Secondary interpretation** | **Medium** |
| **WebRTC DataChannel controllers** | Yes on a LAN *if local signaling also works* | Same Wi‑Fi/URL join, plus browser negotiation | Still needs signaling; ICE complexity; browser/network policy; TURN usually needed across NAT; adds no clear benefit for one laptop + one LAN | High | W3C/MDN/WebRTC official | 2025–2026, W3C updated 2026-11 | **Primary evidence** on signaling/ICE; **agent inference** on suitability | **High** that it is unnecessary here |

The evidence points strongly toward the **dedicated-router topology** rather than venue Wi‑Fi. Aruba documents that client isolation can allow only gateway/configured-server traffic and block peers; Meraki similarly documents guest/client isolation behavior. citeturn638492search0turn638492search5 At a booth where you control neither VLAN policy nor AP load, that is a structural risk rather than a bug you can fix during the event.

The evidence also points against WebRTC as the default transport. WebRTC still requires a signaling channel; typical internet deployments additionally use STUN/TURN, whereas your topology already gives every phone a direct path to one authoritative laptop. citeturn351963search0turn351963search1turn351963search2 **[Agent inference · High confidence]** A normal WebSocket is easier to debug, persists less browser state, and aligns better with restart/replay semantics.

There is useful practitioner convergence around that architecture. Several maintained 2026 open-source party-game/controller projects use a laptop or host process, phone browser, LAN WebSocket, QR join, and no app install; examples include Joinstick, GameNest, Godot Phone Controller, and Rumpus. citeturn141228search4turn141228search5turn141228search8turn141228search10 This is **secondary evidence**, not proof of event-scale robustness: most do not publish 50-client RF/load measurements, and one explicitly keeps rooms only in memory so a restart loses them. citeturn141228search10

## Platform behavior and LAN-browser consequences

| Behaviour | OS and browser version | Consequence for a LAN-served game | Workaround | Source URL | Source date | Confidence |
|---|---|---|---|---|---|---|
| iPhone can remain associated with captive/no-internet Wi‑Fi by choosing **Without Internet** | iOS/iPadOS current, covering iOS 17+ behavior | Offline LAN can remain usable even though public internet validation fails | In booth instructions: “Choose **Without Internet / Keep Using Wi‑Fi** if prompted” | `https://support.apple.com/en-in/102554` | 2026-04-era support article | **Primary evidence · High** |
| iOS 27 Connectivity Assist can use cellular when Wi‑Fi is weak, busy, or has no internet | iOS 27; Safari and other foreground traffic may benefit | Internet requests may leave over cellular; users may still see cellular activity while on booth Wi‑Fi | For deterministic test, disable Connectivity Assist for the booth SSID; otherwise ensure game uses only LAN address/hostname | `https://support.apple.com/guide/iphone/connect-to-the-internet-iphd1cf4268/27/ios/27` | 2026 current | **Primary evidence · High** |
| Connectivity Assist superseded Wi‑Fi Assist in current iOS and can be disabled per network | Current iOS/iPadOS | Provides a clean booth-specific mitigation without globally disabling cellular | Disable it for your event SSID during testing if routing proves problematic | `https://support.apple.com/en-lb/127686` | 2026-09-14 | **Primary evidence · High** |
| Android distinguishes internet capability from actual validated public internet | Android 13+ | Your LAN may show “no internet” while local TCP/WebSocket still works | Let user explicitly keep/use the network; never gate app behavior on “internet available” | `https://developer.android.com/develop/connectivity/network-ops/reading-network-state` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Android can regard a network as acceptable when it is **user-approved for use without internet** | Android 13+ AOSP selection logic | Prevents endless switching away from the booth WLAN after user approval | Manually select/join the booth SSID during first connection | `https://source.android.com/docs/core/connect/wifi-network-selection` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Pixel can automatically switch to mobile network when Wi‑Fi has no internet | Current Pixel/Android | Public URLs may silently use cellular instead of your WLAN | Disable “Auto-switch to mobile network” during deterministic testing; use direct LAN route for game | `https://support.google.com/pixelphone/answer/6183600` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Android resolver supports `.local` mDNS resolution | Android resolver since Nov 2021; present in Android 13+ | `game.local` can work without unicast DNS on many Android devices | Useful convenience, but keep QR with numeric IP fallback | `https://source.android.com/docs/core/ota/modular-system/dns-resolver` | Maintained docs; underlying capability 2021 **⚠** | **Primary evidence · High** |
| Apple uses `.local` for Bonjour/mDNS | iOS/iPadOS/macOS current | A Mac can advertise `hostname.local`; Safari traffic itself is exempt from iOS local-network privacy permission | Use `.local` only as convenience, not your sole join path | `https://support.apple.com/en-us/101903`; `https://developer.apple.com/documentation/Technotes/tn3179-understanding-local-network-privacy` | 2025 support article **⚠ by a few months**; maintained developer doc | **Primary evidence · High** |
| Chrome now has a Local Network Access site permission for requests crossing from a less-private origin to local/loopback space | Chrome 142+ evolution, current Chrome 2026 | A **public web page that fetches your LAN server** can trigger permission; insecure public origins are blocked | Avoid cloud page → LAN fetch architecture; serve controller directly from LAN origin, or use HTTPS and explicit permission flow | `https://developer.chrome.com/docs/modern-web-guidance/guides/security/local-network-access` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Android 17 introduces OS-level `ACCESS_LOCAL_NETWORK` for apps targeting API 37 | Android 17 | Browser implementation can now interact with an OS-level local-network permission | Test Android 17 specifically; keep Firefox/another browser as diagnostic fallback, not required user flow | `https://developer.android.com/privacy-and-security/local-network-permission` | 2026 current | **Primary evidence · High** |
| Late-2026 Chrome/Android 17 regression broke some direct local-IP loads | Android 17 + affected Chrome M155–M158 upgrade states | A phone may fail to open `http://192.168.x.x` despite correct LAN | Ensure Chrome is fully updated; if failure appears, inspect Android Chrome Nearby devices/local-network permission | Chromium issue `https://issues.chromium.org/issues/579403238` | 2026-11 | **Primary evidence · Medium-high** because it is a live bug tracker |
| Plain HTTP private-LAN origin is not a secure context | Safari/Chrome current | No service worker, camera/mic, motion/orientation, Wake Lock, etc. | Use basic touch controls only, or deploy trusted HTTPS | `https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Service workers require secure context; localhost exception does not help a phone reaching another machine | Safari/Chrome current | Cannot rely on PWA cache/offline worker from `http://192.168.x.x` | HTTPS, or simply serve all assets locally from laptop and reconnect page after restart | `https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Device Motion/Orientation require secure context; Safari additionally requires permission/user gesture | Current WebKit/Safari | Tilt controls will fail on plain HTTP LAN | HTTPS + a visible “Enable motion” button initiated by user gesture | `https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events`; Apple Safari 26.4 release notes | 2026-04-era Safari 26.4 | **Primary evidence · High** |
| Camera/microphone `getUserMedia()` requires secure context | Safari/Chrome current | QR scanning *inside your page*, camera games, etc. unavailable over LAN HTTP | Use the phone’s native Camera app for the booth QR; use HTTPS if game itself needs camera | `https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia` | Maintained docs, accessed 2026-12-05 | **Primary evidence · High** |
| Screen Wake Lock requires secure context | Current Safari/Chrome; broad availability since 2025 | Plain HTTP cannot keep controller screen awake through API | Design for quick wake/reconnect; HTTPS if wake lock is important | `https://developer.mozilla.org/en-US/docs/Web/API/WakeLock` | Maintained 2026 docs; API baseline 2025-03 | **Primary evidence · High** |
| Vibration requires user activation but MDN does not list it as secure-context-only | Chrome Android; inconsistent elsewhere | Haptics can be best-effort on Android even on HTTP, but should not be core feedback | Feature-detect `navigator.vibrate`; provide visual feedback always | `https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate` | Maintained docs, accessed 2026-12-05 | **Primary evidence · Medium-high** |
| A local/private CA is not automatically trusted by visitor phones | iOS/Android browsers | Self-signed/internal HTTPS creates certificate warnings or requires CA installation | Use a public CA certificate obtained before event, or stay HTTP | `https://caddyserver.com/docs/automatic-https`; `https://developer.apple.com/documentation/network/creating-an-identity-for-local-network-tls` | Maintained docs, 2026 access | **Primary evidence · High** |

**[Secondary interpretation · High confidence]** Do not use `.local` as the only printed address. Android’s resolver has supported mDNS `.local` for years, and Apple’s Bonjour ecosystem strongly supports it, but multicast can be filtered by Wi‑Fi infrastructure and host firewalls. citeturn908131search0turn908131search5 A QR containing the literal private IP is ugly but robust against DNS failure; a locally overridden DNS name is better UX if you control the router.

**[Agent inference · High confidence]** The safest join page should have **zero external dependencies**: no CDN JavaScript, Google Fonts, analytics, cloud favicon, or external CSS. Otherwise a phone that correctly joins the offline WLAN can render a blank or partially broken controller while waiting on unreachable internet resources.

## Secure context and join-flow choice

**[Primary evidence · High confidence]** The simplest secure-context route that does not require internet during gameplay is to obtain a normal publicly trusted certificate **before the event** and serve that certificate from the laptop while the router’s DNS resolves the chosen hostname to the laptop’s private address. Let’s Encrypt’s default “classic” certificates are still 90 days as of December 2026; an optional `tlsserver` profile began issuing 45-day certificates in May 2026, while the default profile is scheduled to shorten in 2027. citeturn363743search1turn363743search2turn363743search3

**[Agent inference · Medium confidence]** This “public cert + private DNS answer” pattern is the most practical secure offline web origin for arbitrary visitor phones because trust is already in their OS/browser root store and no online CA contact is required for each page load. However, you must test it on your target iOS/Android versions before committing to it; browser certificate/revocation behavior, DNS-over-HTTPS settings, and any Chrome local-network policy changes are exactly the sort of late-breaking detail that can vary by build.

For a two-hour implementation decision, the evidence points to this split:

| Need | Recommended origin |
|---|---|
| Touch buttons, text, normal WebSocket, audio already bundled in page | **`http://<LAN-IP>`** |
| Service worker, camera, motion/orientation, Wake Lock | **Trusted `https://game.example` resolving locally** |
| Self-signed HTTPS on visitor phones | **Avoid** |
| Cloud HTTPS page that calls `http://192.168.x.x` | **Avoid**: mixed-content/LNA permission complexity |
| `http://hostname.local` | Fine as convenience, but keep numeric-IP fallback |

**[Primary evidence · High confidence]** Chrome’s current Local Network Access model specifically treats requests that cross from a less-private address space into a more-private one as permission-sensitive and requires a secure context for such access. citeturn664279search2 That makes “public controller shell on the internet → local WebSocket server” a worse architecture than directly serving the controller from the local server.

### Join flow

**[Primary evidence · High confidence]** Both Android and current iPhone software expose Wi‑Fi credentials as QR codes, and current Windows 11 Mobile Hotspot can display a Wi‑Fi QR. citeturn123449search0turn123449search1turn123449search2

**[Secondary interpretation · High confidence]** For a network the visitor is **not already joined to**, the lowest-friction robust flow is **two large QR codes side by side**:

1. **JOIN WI‑FI** — standard Wi‑Fi credential QR.
2. **PLAY** — `http://192.168.8.2/` or your trusted HTTPS hostname.

A single URL QR cannot also perform a cross-platform Wi‑Fi association in the normal browser flow. A single Wi‑Fi QR gets them onto the network but does not reliably launch your arbitrary game URL afterward. Thus two QR codes are more deterministic than trying to create a clever one-code flow.

**[Null result · High confidence]** I did **not** find high-quality 2023–2026 controlled measurements giving median join time or abandonment/drop-off specifically for **Wi‑Fi QR → local browser game** at public events. The available current platform documentation proves that QR joining is supported, but not that it produces a particular seconds-to-play metric. Therefore any claimed “X-second join” target would be fabricated without your own measurement.

**[Agent inference · High confidence]** Your own useful metric is easy to collect: time from “visitor raises phone” to “first acknowledged controller input.” Record median and worst case on all three phones. For a booth, that measurement is more decision-relevant than generic QR studies because it includes your actual OS prompts, camera behavior, no-internet warning, browser launch, and page startup.

## Reconnect, idempotency, and restart survival

**[Primary evidence · High confidence]** Socket.IO explicitly states that a client is not always connected, that missed server events can be lost, that default delivery is at-most-once, and that additional guarantees have to be implemented by the application. citeturn149215search7turn832117search5

**[Primary evidence · High confidence]** Socket.IO also warns not to use the transient `socket.id` as the player identity because it changes after reconnection and no durable message queue is attached to it; it recommends a normal session identifier sent in a cookie, local storage, or handshake auth. citeturn832117search4

**[Agent inference · High confidence]** A robust controller protocol for your game should therefore use this shape:

`resumeToken`, `playerId`, `clientActionSeq`, `serverStateVersion`, `actionType`, `payload`.

On every controller action, the client increments `clientActionSeq`; the server stores the highest accepted sequence for that player in the same durable transaction as the resulting game-state mutation. If an acknowledgement is lost and the phone retries the same action, the server returns the prior acknowledgement without applying the mutation twice. That makes “buzz,” “submit answer,” “spend point,” and “ready” operations idempotent.

**[Primary evidence · High confidence]** Socket.IO’s own delivery-guarantee guidance recommends unique event IDs, persistent events, a last-received offset on the client, and replay after reconnect. citeturn832117search5

For your use case, a **snapshot-first** recovery model is simpler than a full event-sourcing system:

- **[Agent inference · High]** Persist the authoritative game snapshot plus player/session records in SQLite after every meaningful state change.
- **[Agent inference · High]** On reconnect, authenticate `resumeToken`, ignore stale socket identity, and send one complete current snapshot with `serverStateVersion`.
- **[Agent inference · High]** Let transient animation/audio events remain ephemeral; only persist facts required to reconstruct play.
- **[Agent inference · High]** Keep a tiny client outbox in `localStorage` for unacknowledged *discrete* actions. Do **not** queue joystick/move events indefinitely; stale continuous-control input should be dropped.
- **[Agent inference · High]** On server startup, open SQLite, load the latest committed state, bind the same port, and accept existing phones’ reconnect attempts without generating a new room code.
- **[Agent inference · High]** Use exponential reconnect with jitter but cap it aggressively for a booth, for example roughly 250 ms → 500 ms → 1 s → 2 s, then periodic retry; show “Reconnecting…” rather than requiring a reload.

**[Primary evidence · High confidence]** SQLite documents that transactions are atomic across process/OS interruption and that a hot rollback journal is automatically recovered when the database is reopened. citeturn149215search0turn149215search3 For a laptop event server, a file-backed SQLite database is a far stronger choice than writing ad-hoc JSON files after each action.

**[Secondary interpretation · High confidence]** `WAL + synchronous=NORMAL` is generally sufficient to survive a **server-process kill**; SQLite explicitly says transactions are durable across application crashes under all synchronous modes, while `NORMAL` WAL may lose the latest commit after **power loss or OS crash**. If judging includes pulling power from the laptop, use `synchronous=FULL` for the tiny amount of event state you write. citeturn149215search1turn149215search2

**[Primary evidence · Medium-high confidence]** Maintained local-party-game projects show both sides of this design choice. Joinstick advertises automatic reconnect and room-code survival across server restart, whereas Rumpus explicitly says its rooms are in-memory and a restart clears them. citeturn141228search4turn141228search10 That is useful practitioner evidence that “LAN WebSocket game” alone says nothing about restart resilience; persistence is a separate design decision.

## Twenty-minute three-phone test checklist

Run this on the exact laptop/router combination you intend to demo. The objective is not broad QA; it is to falsify the highest-risk assumptions fast.

1. **Cold offline join — 3 minutes. [Primary-evidence target · High]** Unplug the router’s WAN/internet uplink. Forget the SSID on all three phones. Scan the Wi‑Fi QR, accept any iOS **Without Internet** or Android “use anyway” prompt, then scan the game URL. Pass if all three reach the page with cellular still enabled. This directly tests the documented no-internet behaviors. citeturn560262search4turn682988search4

2. **Cellular fallback — 2 minutes. [Agent inference · High]** Leave mobile data on. On each phone, perform 20 controller presses while watching the server. Pass only if every press reaches the LAN server and no browser stalls despite iOS Connectivity Assist/Android auto-switch behavior. citeturn560262search3turn682988search1

3. **Android 17/Chrome local-IP check — 2 minutes. [Primary-evidence target · High if you own Android 17]** Open the literal LAN IP in Chrome. If it fails while other devices work, inspect Chrome’s local-network/Nearby devices permission and Chrome version. This catches the late-2026 regression class. citeturn664279search5

4. **Server kill and automatic recovery — 2 minutes. [Agent inference · High]** Put the game mid-round, kill the server process from Task Manager/Activity Monitor, restart through the same launcher. Do not reload phones. Pass if clients reconnect, keep player identity, and receive the exact pre-kill score/round snapshot.

5. **Duplicate-action test — 2 minutes. [Primary-evidence-derived · High]** Simulate an acknowledgement loss or tap “submit” repeatedly during a disconnect. Pass if exactly one logical action is committed. This validates the idempotency needed because default Socket.IO delivery does not give exactly-once semantics. citeturn832117search5

6. **Phone sleep/background test — 2 minutes. [Primary-evidence-derived · High]** Lock one iPhone and one Android phone for 30–45 seconds while a round continues; unlock them. Pass if they reconnect to the same session and receive a fresh snapshot without page reload. Socket.IO explicitly treats transient disconnection as normal. citeturn149215search7

7. **Router-path failure — 2 minutes. [Agent inference · High]** Disconnect and reconnect the laptop’s Ethernet cable while phones remain on Wi‑Fi. Pass if pages show reconnecting state and recover automatically when the path returns; no player duplication.

8. **DNS independence — 1 minute. [Agent inference · High]** If using a hostname, also load the numeric-IP fallback. Pass if at least one path works with upstream internet absent. If `.local` is part of your plan, test it on all three phones; do not infer from one platform. Android and Apple both support mDNS, but infrastructure policy can still interfere. citeturn908131search0turn908131search5

9. **Secure-feature gate — 2 minutes. [Primary-evidence target · High]** In your controller diagnostics page print `isSecureContext`, service-worker availability, motion permission result, Wake Lock availability, and `navigator.vibrate`. Pass if your required features match the origin you chose. Plain LAN HTTP should be expected to fail the secure-context-only features. citeturn173318search9turn173318search7

10. **Join-time measurement — 2 minutes. [Null-result replacement · High]** Have each of three people start from camera/lock screen and join from scratch. Record **time-to-first-server-ACK**, number of taps, and any prompt text. Pass if the slowest path is acceptable to you. This is the measurement the web literature does not provide for your exact workflow.

If you have five extra minutes after those twenty, **[agent inference · very high value]** put all three phones on a continuous 10–20 Hz synthetic input loop while repeatedly killing/restarting the server and toggling WAN connectivity. That will expose queue growth, duplicate state mutation, reconnect storms, and any accidental cloud dependency faster than ordinary gameplay.

## What web research cannot settle

**Your actual RF environment. [Agent inference · High confidence]** No source can tell you whether your booth’s 5 GHz channel will be clean when 500 students arrive. Cisco and Meraki’s high-density material confirms that channel utilization, overlapping APs, client count, and channel width materially affect performance, but only an on-site scan/test settles your room. citeturn638492search4turn638492search8 **Local experiment:** at venue load-in, inspect channel utilization and packet loss on 5 GHz; if possible select a less-used 20 MHz channel, then run your three-phone spam test.

**Whether your chosen travel router really handles 50 active controllers well. [Secondary interpretation · Medium confidence]** Router marketing/client-count claims are not equivalent to 50 low-latency WebSockets in a crowded RF environment, and I found no independent late-2026 benchmark matching your exact workload. **Local experiment:** before the event, emulate 50 WebSocket clients from the other two laptops while the three physical phones generate real Wi‑Fi traffic; watch p95 round-trip latency, disconnect rate, CPU, and memory.

**Whether your Windows laptop hotspot can exceed the historically documented 10-client ceiling on your specific adapter. [Null result · Medium confidence]** Microsoft’s current user-facing page no longer states a useful universal limit, while an older official Internet Sharing document says 3–10 configurable clients. citeturn360090search0turn360090search1 **Local experiment:** if you are considering Windows Hotspot anyway, create 12+ simulated/physical associations before choosing it.

**Whether macOS Internet Sharing behaves acceptably with no upstream interface on your exact macOS build. [Null result · Medium confidence]** Apple documents Internet Sharing configuration but not a booth-relevant concurrency or no-uplink reliability guarantee. citeturn360090search2 **Local experiment:** boot the Mac fully offline, enable your one-click launcher, and verify three phones can associate and reach the host five times in a row.

**Whether current iOS/Android keep your local route while their “assist” features use cellular for public internet. [Agent inference · Medium-high confidence]** The platform docs establish that cellular assistance exists, but they do not promise behavior for your specific browser socket to your RFC1918 host. citeturn560262search3turn682988search1 **Local experiment:** leave cellular enabled and WAN unplugged; log every socket’s source IP and send periodic pings for five minutes.

**Whether `.local` is reliable enough at your event. [Agent inference · Medium confidence]** Both major platforms support mDNS, but multicast filtering, router configuration, VPNs, and browser behavior can still break it. citeturn908131search0turn908131search7 **Local experiment:** test `.local` on each phone with internet off and repeat after sleeping/waking the device. Keep numeric-IP QR fallback regardless.

**Whether public-certificate/private-DNS HTTPS behaves cleanly on every visitor browser. [Agent inference · Medium confidence]** The standards pieces support the design, but late-2026 local-network permission changes make browser-build testing important. **Local experiment:** resolve your public hostname locally, unplug WAN, and test certificate trust, WebSocket `wss://`, service worker, motion, and Wake Lock on every available iOS/Android browser.

**Join-time/drop-off. [Null result · High confidence]** I found no strong 2023–2026 study that measures the exact “scan Wi‑Fi QR → accept no-internet prompt → scan URL QR → first controller input” funnel. **Local measurement:** instrument `pageLoaded`, `socketConnected`, and `firstInputAck`; measure all three test phones and use the worst-case path as your signage design constraint.

The architecture decision is therefore comparatively clear even though several venue-specific facts are not: **control the WLAN, keep the laptop-server path local, avoid reliance on secure-context APIs unless needed, persist state transactionally, make every client resumable, and treat the venue internet as optional.**

## Sources

Apple Support, **About Connectivity Assist**, published September 14, 2026. `https://support.apple.com/en-lb/127686` citeturn560262search3

Apple Support, **Connect iPhone to the internet**, current iOS 27 guide. `https://support.apple.com/guide/iphone/connect-to-the-internet-iphd1cf4268/27/ios/27` citeturn560262search1

Apple Support, **Use captive Wi‑Fi networks on your iPhone or iPad**, 2026. `https://support.apple.com/en-in/102554` citeturn560262search4

Apple Developer, **TN3179: Understanding local network privacy**, maintained documentation. `https://developer.apple.com/documentation/Technotes/tn3179-understanding-local-network-privacy` citeturn908131search7

Apple Support, **Apple devices might not open your internal network’s .local domain**, 2025 **⚠ older than 12 months**. `https://support.apple.com/en-us/101903` citeturn908131search4

Apple Support, **Share the internet connection on Mac with other network users**, current macOS guide. `https://support.apple.com/en-euro/guide/mac-help/mchlp1540/27/mac/27` citeturn360090search2

Apple Developer, **Creating an Identity for Local Network TLS**, maintained documentation. `https://developer.apple.com/documentation/network/creating-an-identity-for-local-network-tls` citeturn363743search6

Android Developers, **Read network state**, maintained documentation. `https://developer.android.com/develop/connectivity/network-ops/reading-network-state` citeturn682988search3

Android Open Source Project, **Wi‑Fi network selection**, maintained documentation. `https://source.android.com/docs/core/connect/wifi-network-selection` citeturn682988search4

Android Open Source Project, **DNS Resolver — mDNS .local resolution**, maintained documentation. `https://source.android.com/docs/core/ota/modular-system/dns-resolver` citeturn908131search0

Android Developers, **Local network permission**, Android 17 guidance, 2026. `https://developer.android.com/privacy-and-security/local-network-permission` citeturn664279search1

Google Pixel Help, **How to fix Wi‑Fi connection problems**, current documentation. `https://support.google.com/pixelphone/answer/6183600` citeturn682988search1

Google Chrome Help, **Change site settings permissions — Local network access**, current documentation. `https://support.google.com/chrome/answer/114662` citeturn664279search0

Chromium Issue Tracker, **Chrome fails to load local router admin pages / Android 17 local network permission**, November 2026. `https://issues.chromium.org/issues/579403238` citeturn664279search5

Chrome for Developers, **Local Network Access**, maintained 2026 guidance. `https://developer.chrome.com/docs/modern-web-guidance/guides/security/local-network-access` citeturn664279search2

MDN, **Secure contexts**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts` citeturn832117search1

MDN, **Features restricted to secure contexts**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts/features_restricted_to_secure_contexts` citeturn173318search9

MDN, **Service Worker API**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API` citeturn173318search12

MDN, **Device orientation events**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events` citeturn173318search8

MDN, **Screen Wake Lock**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/API/WakeLock` citeturn173318search7

MDN, **MediaDevices.getUserMedia()**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia` citeturn173318search11

MDN, **Navigator.vibrate()**, maintained documentation. `https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate` citeturn580738search3

Microsoft Support, **Use your Windows device as a mobile hotspot**, current Windows 11 documentation. `https://support.microsoft.com/en-us/windows/experience/connectivity-networking/use-your-windows-device-as-a-mobile-hotspot` citeturn360090search0

Microsoft Learn, **Creating and Configuring Internet Sharing Experiences**, ~2023 **⚠ older than 12 months**. `https://learn.microsoft.com/en-us/windows-hardware/drivers/mobilebroadband/creating-and-configuring-internet-sharing-experiences` citeturn360090search1

Cisco, **Catalyst 9800 Band Selection**, updated March 31, 2025 **⚠ older than 12 months**. `https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-17/config-guide/b_wl_17_17_cg/m_config_band_select_ewlc.html` citeturn638492search3

Cisco Meraki, **Troubleshoot Wireless Client Connections and Performance Issues**, updated 2026. `https://documentation.meraki.com/Wireless/Troubleshooting_and_Support/Troubleshooting/Troubleshoot_Wireless_Client_Connection_and_Performance_Issues` citeturn638492search4

Aruba, **Configuring Client Isolation**, maintained documentation. `https://help.centralon-prem.arubanetworks.com/2.5.4/documentation/online_help/content/nms-on-prem/access-points/cfg/networks/client-isolation.htm` citeturn638492search0

GL.iNet, **Network Mode**, updated 2026. `https://docs.gl-inet.com/router/en/4/interface_guide/network_mode/` citeturn141228search0

GL.iNet, **Repeater**, maintained documentation. `https://docs.gl-inet.com/router/en/4/interface_guide/internet_repeater/` citeturn141228search1

Socket.IO, **Delivery guarantees**, maintained v4 documentation. `https://socket.io/docs/v4/delivery-guarantees/` citeturn832117search5

Socket.IO, **Handling disconnections**, maintained v4 tutorial. `https://socket.io/docs/v4/tutorial/handling-disconnections` citeturn149215search7

Socket.IO, **Client API**, maintained v4 documentation. `https://socket.io/docs/v4/client-api/` citeturn832117search4

Socket.IO, **Connection state recovery / server options**, maintained v4 documentation. `https://socket.io/docs/v4/server-options` citeturn149215search6

SQLite, **Atomic Commit In SQLite**, updated 2026. `https://sqlite.org/atomiccommit.html` citeturn149215search3

SQLite, **Write-Ahead Logging**, maintained documentation. `https://www.sqlite.org/wal.html` citeturn149215search1

SQLite, **PRAGMA synchronous**, maintained documentation. `https://www3.sqlite.org/pragma.html` citeturn149215search2

W3C, **WebRTC: Real-Time Communication in Browsers**, updated November 2026. `https://w3c.github.io/webrtc-pc/` citeturn351963search3

WebRTC project, **Getting started with peer connections**, 2025 **⚠ around/over 12 months**. `https://webrtc.org/getting-started/peer-connections` citeturn351963search1

Let’s Encrypt, **Certificate Lifetime Rationale and Plans**, current documentation. `https://letsencrypt.org/docs/cert-lifetimes/` citeturn363743search1

Let’s Encrypt, **Decreasing Certificate Lifetimes to 45 Days**, December 2, 2025 **⚠ just over 12 months**. `https://letsencrypt.org/2025/12/02/from-90-to-45.html` citeturn363743search2

Caddy, **Automatic HTTPS / Local HTTPS**, maintained documentation. `https://caddyserver.com/docs/automatic-https` citeturn363743search5

Joinstick, open-source phone-as-browser-controller project, accessed December 5, 2026. `https://github.com/raprav/joinstick` citeturn141228search4

GameNest, offline LAN browser game project, accessed December 5, 2026. `https://github.com/absswds/GameNest` citeturn141228search5

Rumpus, self-hosted LAN party-game platform, accessed December 5, 2026. `https://github.com/rodwilco/rumpus` citeturn141228search10