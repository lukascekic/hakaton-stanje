**Mode:** SYNTHESIS

**Research objective:** Build a verified bank of IntelliJ IDEA and WebStorm capabilities that make students say "wait, it can do that?" and that can each be shown as one visible before-and-after moment in under five seconds.

**Context:** We are a three-person team at a 24-hour hackathon building a booth game for a developer-tools company's conference stand. The audience is students, many of whom know only VS Code or no IDE at all. The game must weave real JetBrains IDE features (refactorings, inspections, shortcuts) into its core move, readable on a shared screen from several meters away. We will turn your list into game content today, so every item must be correct for current IDE versions and easy for us to verify in the IDE itself.

**Key questions:**
1. Which IntelliJ IDEA and WebStorm features most reliably surprise newcomers, according to JetBrains' own tips, Feature Trainer lessons, talks by its developer advocates and first-hand accounts from people switching from other editors, and what does each one do in a single sentence?
2. For each feature: what is the exact action name as shown in the IDE, the default shortcut on Windows/Linux and on macOS, and the official documentation page?
3. Which features produce a change that is obvious without reading the code closely (code moves, collapses, is renamed everywhere, turns from red to green), and which need careful reading to appreciate?
4. Which features have a natural "manual way versus IDE way" contrast that can be counted or timed (keystrokes saved, steps removed)?
5. Which commonly cited items should be excluded because they are renamed, removed, plugin-only, limited to a paid tier (for example AI features not included in the free student licence), or dependent on a non-default keymap?

**Scope:** IntelliJ IDEA and WebStorm, versions 2025.x–2026.x, default keymaps for Windows and macOS. Language-agnostic features first, then Java/Kotlin and JavaScript/TypeScript ones. Exclude AI assistant features, third-party plugins, and anything that needs more than a minute of project setup.

**Freshness:** Today is 2026-12-05. For shortcut, version and feature-availability claims, give the source date and flag anything older than 12 months.

**Source guidance:** Official JetBrains documentation (IDE help pages and keymap reference pages), the JetBrains blog and video channel, Feature Trainer lesson lists, and talks or tip series by JetBrains developer advocates; then practitioner posts and discussion threads where newcomers describe what surprised them. Also search broadly beyond these.

**Output format:**
1. One table of 25–40 rows, sorted by expected surprise for a newcomer (state that this ranking is your judgment), with these columns: feature (exact action name) · what it does in one sentence · IDE(s) · Windows/Linux shortcut · macOS shortcut · visible in under 5 s without reading code (yes/partly/no) · manual-versus-IDE contrast · official documentation URL · source date · confidence.
2. A short list of excluded items with the reason for each.

Label every material finding as primary evidence, secondary interpretation, or agent inference, with a confidence level. End with a source list including DOI or URL.

**Keywords (starting point, extend or replace freely):** IntelliJ IDEA tips and tricks, WebStorm hidden features, Feature Trainer, Find Action, Search Everywhere, Extract Method refactoring, postfix completion, multiple cursors, structural search and replace, Local History, live templates, intention actions

**What this cannot answer:** Close with the questions that web research cannot settle, the claims that depend on our specific IDE versions, operating systems and keyboard layouts, and the local check in the IDE that would settle each one.

**Citation & balance:** Cite every material conclusion inline with its date. Weigh the strongest evidence on each side and state which way it actually points; do not favour the incumbent option. Include null results and failed replications where they exist.
