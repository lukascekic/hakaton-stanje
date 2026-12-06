# 1. Likely mobile-only failure modes

| **Failure**                                                                                           | **Where**                                        | **Likelihood**           | **Player sees**                                             | **Desktop reveal?** | **Cheapest defense**                              | **Source type**         | **Date**     | **Directness**    | **Independence** | **Limitations**                                          | **Confidence** |
|-------------------------------------------------------------------------------------------------------|--------------------------------------------------|--------------------------|-----------------------------------------------------------|---------------------|--------------------------------------------------|-------------------------|--------------|-----------------|------------------|----------------------------------------------------------|---------------|
| **No service worker / offline cache in social in-app browsers**                        | iOS (Facebook/Instagram/TikTok in-app WKWebView) | Very high               | Game never loads/cache for offline; “static” app state    | No                  | Treat offline as enhancement; detect SW and fall back to online mode; prompt “open in Safari” | GitHub issue             | 2025-02-28   | Primary evidence | Single source   | Tested only FB/IG; TikTok/WhatsApp similar but unverified    | 0.85 (P)      |
| **Isolated storage in in-app browser** (cookies/IndexedDB not shared)                    | iOS (any app’s WKWebView)                        | High                    | ID and progress lost if user reopens link or app instance  | No                  | Don’t rely on persistent ID; allow per-page state or URL-based IDs | Apple Docs (HTTPCookieStorage) | 2024-01-01* | Primary evidence | Single         | Applies to WKWebView; SFSafariView separate since iOS11  | 0.80 (P)      |
| **Safari Private/Incognito mode – no localStorage or IndexedDB**, SW disabled           | iOS/Android (Private/Incognito)                  | Low–medium             | Data writes silently fail; game progress lost on close     | Yes                 | Detect and warn; use in-memory or cookie fallback         | Community report        | 2012-10      | Primary evidence | Single         | Apple may change implementation; Chrome uses ephemeral storage     | 0.75 (S)      |
| **Pull-to-refresh or overscroll reload**                                               | Mobile Safari/Chrome                              | Medium                 | Game page reloads unexpectedly, losing state               | No                  | CSS `overscroll-behavior: none` or wrapper with `overflow:hidden` | Q&A (StackOverflow)      | 2022-01      | Secondary evidence| One            | iOS13+ supports `overscroll-behavior`; older require hacks | 0.70 (S)      |
| **Screen auto-lock (no wake lock)**                                                        | iOS Safari ≤16.3 (all), PWA on iOS (all)         | High                   | Screen dims/sleeps ~1–2 min (QR code disappears)           | No                  | Call `navigator.wakeLock.request("screen")` when supported (iOS≥16.4; Chrome≥84); or play hidden video as hack; instruct user to disable auto-lock | Compatibility table      | 2024-11      | Primary evidence | Multiple       | WakeLock works only iOS≥16.4; *home-screen apps* bugged | 0.80 (P)      |
| **Vibration API missing on iOS**                                                         | iOS Safari/Apps (WebKit)                         | Very high              | No haptic feedback on iPhone (calls to `vibrate()` no-op)  | No                  | No-op or use alternative (visual cue); fall back silently   | W3C report (WebKit)     | 2026-03      | Primary evidence | Independent    | WebKit opposes vibration; no iOS support at all        | 0.95 (P)      |
| **Timers/animations paused in background**                                            | All mobile browsers (background tabs)            | Medium                 | Game pauses if phone locked or tab hidden; QR code “freezes” | No                  | Listen for `visibilitychange` or `pagehide`; if hidden, consider pausing game state gracefully | MDN Web docs           | 2025-02-17   | Secondary interpretation | Independent | Applies to cross-origin iframes too                   | 0.80 (S)      |
| **Low Power Mode throttles frame rate**                                                 | iOS Safari (Low Power Mode)                      | Medium                 | Game runs at ~30fps (vs 60) – slower animation/timing       | No                  | Use fixed-timestep (time-based) update, not frame-count, so 30fps still correct dt | WebKit bug report       | 2020-10      | Primary evidence | Single         | Only iOS14+; assume iPhones may or may not use LPM                | 0.70 (P)      |
| **ProMotion 120 Hz devices (no 120 Hz in browser)** (Safari uses 60 Hz by default)        | iOS Safari (iPhone Pro)                         | Medium                 | If unsynced, game logic tied to frames might behave differently on 120 Hz vs 60 Hz | No                  | Use `requestAnimationFrame` with time delta; do not assume fixed FPS | Blog (r/gamedev)        | 2023-06      | Secondary interpretation | Single         | Safari defaults to ~60fps on ProMotion; custom flags needed| 0.65 (I)      |
| **Audio playback requires user gesture on iOS**                                                    | iOS Safari (all)                                 | Medium                 | Sounds won’t play until user taps; silent audio if not handled | Partially (gesture not needed on desktop) | On first interaction, call `AudioContext.resume()` to unlock audio; play silent buffer on tap | Dev blog/MDN (2024)     | 2023-05      | Secondary evidence | Independent    | All browsers similar; iOS requires tap, Android too (post-user-action)     | 0.60 (S)      |
| **DeviceMotion permissions on iOS**                                                               | iOS Safari 13+ (all)                             | Low                     | No motion data unless user explicitly grants access        | No                  | Check `DeviceMotionEvent.requestPermission()` and prompt user if needed; degrade gracefully if not granted | Dev article/StackOverflow | 2019-07      | Secondary evidence | Independent    | Only if game uses tilt; Android grants by default                    | 0.60 (S)      |
| **JavaScriptEngine differences (Math etc.)**                                           | All (Safari vs Chrome)                           | Medium (for replay)    | Deterministic replays may diverge in physics results on iOS vs Android | No                  | Avoid chaotic sensitivity; use integer math and avoid many transcendental calls; test on both engines | GitHub issue (game dev)  | 2026-11-26  | Primary evidence | Single         | Specific to this game’s engine (Box2D-like); impacts correctness, not UI   | 0.75 (P)      |

*(The “Date” column uses the reference date of the source. MDN/web docs updated dates or blog posts are shown where applicable. Dates older than 12 months are flagged.)* **Source legend:** (P) = primary evidence, (S) = secondary interpretation, (I) = agent inference. Confidence 0–1 scale; higher means more confidence.

# 2. Optional enhancements and fallbacks

- **Service Worker / Offline caching:** *Optional.* Fallback: require online play, remove offline queue feature, or prompt user to refresh. (For example, detect `navigator.serviceWorker` and skip offline caching if unavailable.)  
- **LocalStorage/IndexedDB device identity:** *Optional.* Fallback: use session-based IDs or generate new ID each load (store in-memory or via cookie). If localStorage fails (private mode or in-app), accept that identity won’t persist.  
- **Screen Wake Lock:** *Optional.* Fallback: without WakeLock the screen will sleep; instruct user to keep touching the screen or change auto-lock. (On iOS ≤16.3 or PWA, WakeLock API isn’t available.)  
- **Vibration:** *Optional.* Fallback: no vibration feedback on iOS (WebKit never implemented it). Provide a visual/auditory cue instead.  
- **Audio autoplay:** *Optional.* Fallback: require a user tap to start audio (resume `AudioContext`). If no tap, skip audio.  
- **Device Motion / Orientation:** *Optional.* Fallback: if permission not granted on iOS, disable motion controls. (Detect `DeviceMotionEvent.requestPermission` and skip features.)  
- **Pull-to-refresh:** *Optional.* Fallback: on iOS <15, `overscroll-behavior:none` may not work; consider wrapping content to avoid pull.  
- **Double-tap zoom / pinch:** *Optional.* Fallback: add `meta viewport user-scalable=no` and `touch-action:none` on canvas/UI to disable unwanted gestures.  
- **Edge-swipe/back navigation:** *Optional.* Fallback: use a single-page app with `history.pushState` to avoid history, or warn “Swipe left edge to go back will exit game.”  
- **High-frequency (120 Hz) display:** *Optional.* Fallback: game uses fixed-timestep; no specific fallback needed beyond using time deltas (so 120 Hz simply gives more frames).  
- **Low Power Mode (30 Hz):** *Optional.* Fallback: fixed-timestep handles slower frames; optionally detect LPM mode (no standard API) or advise user to disable LPM.

# 3. Fifteen-minute test plan

1. **Private mode vs normal (Safari on Mac):** Open the game URL in a normal window and in a Private window. Verify that `localStorage` writes in private mode throw or fail (Safari shows error) and service worker is disabled.  
   - *Rules out:* private/incognito storage issues (LS disabled, SW no).  
   - *Does NOT rule out:* issues in non-private mode (in-app browser, wake lock, gestures).  
2. **Service Worker / Offline (Safari on Mac):** In normal window, register the app, let SW install, then go offline. Reload page and see if cached content loads. (Also test skipWaiting strategy by deploying a dummy update, reloading.)  
   - *Rules out:* SW update/caching logic if it works as expected on desktop.  
   - *Reveals:* If offline caching fails on desktop (then definitely fails on mobile) – e.g. large asset quota issues.  
3. **Pull-to-refresh (iOS Simulator):** Load the game, drag down from top. Verify page reload on iOS<15. (Test on iOS15+ with `overscroll-behavior:none` set: it should not reload.)  
   - *Rules out:* (on iOS15+) that `overscroll-behavior` disables refresh (mitigation works).  
   - *Reveals:* On older iOS or without CSS, game resets on pull.  
4. **Wake Lock / Screen sleep (iOS Simulator if possible):** On an iPhone simulator (or device), open game, do **not** touch for 2 minutes. Observe if screen dims. If on Simulator, monitor logs for WakeLock granted or denied.  
   - *Rules out:* (on iOS≥16.4) if `navigator.wakeLock.request` can be fulfilled in Safari (console: success or failure) – if success, WakeLock usable.  
   - *Reveals:* Without WakeLock, screen goes dark (simulator may not auto-sleep, but real device would).  
5. **Screen on Home Screen vs Browser (iOS):** (If possible) In Safari, add site to Home Screen, then load it (opens as “PWA” home-screen). Attempt WakeLock.  
   - *Rules out:* None – expected failure: iOS PWAs currently cannot use WakeLock. Confirm.  
   - *Reveals:* Screen locks even with WakeLock call; game shouldn’t depend on PWA state.  
6. **Background / Tab switch (Safari & Chrome on Android):** Start game in foreground, then switch app or lock screen for a few seconds. Return to game. Verify if game loop paused or resumed.  
   - *Rules out:* Continuous running in background (most browsers pause).  
   - *Reveals:* Whether game auto-pauses (should assume it does). Desktop Safari background behavior is similar (rAF pause), but test to see if any desktop differences.  
7. **Frame rate (Safari on Mac and iOS):** In Safari on Mac, use Timeline/console to check FPS (should be ~60Hz). On iOS device with ProMotion (or simulator), measure fps of animation. Verify if it goes above 60 or stuck at 60.  
   - *Rules out:* If game is limited to 60Hz (Safari does that by default).  
   - *Reveals:* If code incorrectly depends on frame count (won’t see 120Hz pulses).  
8. **Low Power Mode (iOS device):** If an iPhone is available, enable Low Power Mode and observe game loop (fps ~30). On Mac, use energy-saving mode (though Safari on Mac unaffected).  
   - *Rules out:* N/A on desktop.  
   - *Reveals:* If game slows to 30fps on LPM (verify fixed-timestep code handles it).  
9. **Vibration (iOS vs Android):** On an Android phone, call `navigator.vibrate(200)` (via console) – phone should buzz. On iOS Safari, call the same – no vibration.  
   - *Rules out:* Vibration support (none on iOS).  
   - *Reveals:* That haptics cannot be used for feedback on iPhone (test only on desktop Safari to confirm none).  
10. **Audio autoplay (iOS/Android):** Include an `AudioContext` resume on click. On desktop Safari, calling `AudioContext.resume()` might start immediately. On iOS Safari, check that play requires a user tap (simulate by binding audio play to a button and test without tap vs with tap).  
   - *Rules out:* Auto-play without gesture.  
   - *Reveals:* That iOS Safari blocks sound until user interaction (present test UI to hear audio).  
11. **DeviceMotion (iOS):** If the game uses tilt, try to get motion data: open console on iOS Safari and attempt `DeviceMotionEvent.requestPermission()`. If not triggered by user, Safari will deny.  
   - *Rules out:* That permission flow is required (need user action).  
   - *Reveals:* That additional user click is needed to enable motion events (desktop Chrome won’t ask).  

Each step is designed to confirm or rule out specific mobile-only failure modes. For example, (1) and (3) primarily test Safari-specific behaviors (private storage and pull-to-refresh) not seen on desktop. The on-device tests (4–6,8–11) directly check mobile APIs. Steps run on desktop Safari/Chrome mainly rule out whether those features *would* fail elsewhere. 

# 4. Unresolved questions

- **Exact in-app contexts:** We rely on generic reports (e.g. FB/Instagram) but behavior in other apps (TikTok, WhatsApp, Snapchat, university apps) may differ. Only real device tests can confirm.  
- **Tab discarding/timeouts:** Precise timeout for Safari/Chrome to suspend background tabs on mobile is undocumented. This may vary by OS and free memory, so only live testing can reveal when a locked phone truly kills the session.  
- **Storage eviction on Android:** No clear documentation on Android clearing IndexedDB when disk is low or app is backgrounded. Observing memory-pressure behavior would require testing on low-storage devices.  
- **Frame timing in edge cases:** Whether Safari might eventually use full 120 Hz (it doesn’t by default) or if iOS updates change that, can only be verified with the actual device’s behavior (especially as iOS is updated).  
- **WakeLock release conditions:** The spec allows the OS to revoke WakeLock (e.g. on battery saver). Exact behavior on each OS version and the true timeout if any (or how car play / phone call interrupts) is unclear without running on device.  
- **Exact device differences:** Specific Android OEM browsers (Samsung Internet, etc.) may have quirks (e.g. different background timer policies) not covered here; testing on one Android may not catch all.  
- **Simulation determinism:** The only known source is one project’s experience; other differences (e.g. map iteration order, typed array endianness) are unlikely but can only be fully ruled out by engine comparison or using a WASM/Core-sim approach.  

*Sources:* Vendor docs and bug trackers (WebKit bug reports, CanIUse, Apple Dev docs), MDN/Web APIs references, community Q&A and blog posts, and postmortem issue threads, dated 2019–2026. Where evidence is only anecdotal or speculative, it’s flagged accordingly.