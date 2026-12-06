# hakaton-stanje

Stanje workflow-a za igru **Kodee Jump**. Kod je u repou [`hakaton-jetbrains-2026`](https://github.com/lukascekic/hakaton-jetbrains-2026).

Ovde nema koda. Ovde se vidi kako smo vodili agente: šta je koji model predložio, šta je drugi model našao i šta je tim odlučio.

## Odakle krenuti

| Šta | Gde |
|---|---|
| Svi taskovi i njihovo stanje | `projects/hakaton/TASKS.md` |
| Odluke tima, sa razlozima i alternativama | `projects/hakaton/decisions.md` |
| Jedan task od početka do kraja | `projects/hakaton/tasks/01-arhitektura/` |
| Pet predatih Air sesija: Claude 00, Claude 01, Claude 06, Codex 06 i Gemini 05 | `projects/hakaton/prezentacija/sesije.md` |
| Workflow po kome smo radili | `workflow.md` |

## Folder jednog taska

- `task.md`: kartica taska. Sadrži cilj, kriterijume, plan, checkpoint-e i preglede, i doslovne reči člana tima.
- `claude-pass.md`, `gpt-pass.md`, `gemini-pass.md`: rad svakog modela. Prvo nezavisan pogled na task, bez uvida u drugi model (sealed pass), zatim provera tuđeg plana i isporuke.
- `luka.md`: beleške člana tima. Agenti u njih ne pišu.
- `outcome.md`: kako se task završio.
