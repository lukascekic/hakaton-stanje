## Za Luku — 2026-12-04 06:21

**Stanje:** Probni task je spreman i čeka odgovor na jedno pitanje. „Za Luku" ovde znači: za onoga ko vodi task, a to je kaludev.

**Od poslednjeg puta:** task je napravljen iz probnog grafa.

**Pitanja (doslovno):**

1. [priprema] Koju rečenicu hoćeš na svojoj kartici na probnoj strani? Napiši je u `luka.md` ovog taska i sačuvaj fajl (Ctrl+S).

**Odluke:** nema.

**Posle tvog odgovora:** Claude pravi karticu, pokreće test i server, i upisuje adresu ovde.

**Sledeća kapija:** `continue 93` → **Claude**, u tvom worktree-u, pošto upišeš odgovor.

*(Piše samo lead. Kad ništa ne treba: `Nema akcije za Luku`.)*

---

# Task: 93-kartica-kaludev

**Tip:** other
**Status:** intake
**Oznaka:** Fast
**Lead:** Claude · **Reviewer:** GPT
**Sealed:** ne — okvir je zatvoren u `00-init`: cilj, pristup i kriterijum su zapisani; nema Deep okidača; nema otvorenih alternativa
**Graf:** `00-init`
**Radi:** sam
**Vodi:** kaludev
**Otvoren:** 2026-12-04 06:21
**Dira:** `proba/kartice/kaludev.md`
**Next step:** kaludev upisuje rečenicu u `luka.md`, pa šalje `continue 93` → Claude.

### Aktivirani elementi

*Iz mape okidač → element i događaj → element. Element koji nije ovde nije aktiviran — u `outcome.md` se beleži kao `n/a — uslov nije aktiviran`.*

| Element | Aktivirao ga | Gotovo |
|---|---|---|
| | | |

*Falsifier, ako je aktiviran: `isti poziv` (sa challenge-om) ili `zaseban poziv` (okidač novac, bezbednost ili nepovratnost).*

---

## Intake

*Strukturisano. Oba modela ga dobijaju neizmenjenog.*

### Cilj

Na probnoj strani stoji kartica „kaludev", sa rečenicom koju je kaludev sam izabrao, i vidi se u browseru na laptopu.

### Acceptance kriterijumi

1. Postoji `proba/kartice/kaludev.md`. Prvi red je `kaludev`, a drugi rečenica iz `luka.md` ovog taska, doslovno.
2. `python3 -m unittest` u folderu `proba/` prolazi.
3. Server radi iz worktree-a ovog taska na portu `4200`, a adresa `http://localhost:4200/` stoji na kartici na vrhu ovog fajla.
4. Promena je commit-ovana na grani ovog taska.

### Oracle

Test iz kriterijuma 2. Drugi član otvori adresu sa kartice i vidi rečenicu.

### Non-goals

- Izmena `proba/app.py` ili testa. Ako se pokaže potrebnom, stani i reci: to je softver i traži plan i `challenge`.
- Spajanje u `main`. Radi ga kaludev posle zatvaranja, po pravilima u `CLAUDE.md` / `AGENTS.md`.
- Ovaj task je proba postavke: ne upisuje se u registar eksperimenata i ne pravi zapise u `decisions.md`.

### Ograničenja

Radi se u worktree-u onoga ko vodi task, ne u glavnom checkout-u. Port je `4200`. Bez novih zavisnosti.

### Noseći ulazi

| Ulaz | Status |
|---|---|
| Rečenica za karticu | user assertion — `luka.md` ovog taska |
| Probni projekat `proba/` | verified locally — test prolazi na `main` |

---

## Plan

*Samo kad je deliverable softver ili ima više faza; inače se deliverable pravi direktno.*

---

## Checkpoints

*Samo kad je aktiviran (okidač slab oracle, ili plan ima granice rizika).*

---

## Review

Opseg: završni | faza N *(samo završni review zatvara task; krugovi se broje unutar opsega)*
Review krug: 1
Fokus:
Prepravka materijalna: da | ne

---

## Deferred

---

## Relayed human input

*(Odgovori koje je model preneo doslovno, sa vremenom i kanalom. `luka.md` piše samo onaj ko vodi task.)*
