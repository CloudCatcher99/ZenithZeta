# Unity architecture

## Common professional patterns (general knowledge, summarised by us)
- **Data in ScriptableObjects, behaviour in components.** Designers tune assets, not code.
- **Events between systems** so the HUD never reaches into combat.
- One owner per job (one spawner, one pause, one input reader).
- Pool anything that spawns often: bolts, hit effects, popups, enemies.
- Load large areas by addition and unload them behind you.

## Where we stand
`AGENTS.md` in the Alpha repo already follows this: settings assets, an event bus, one input class, one pause class. Keep it.

| Next | Why |
|---|---|
| Pooling for enemies and effects | 200 enemies will otherwise cause hitches |
| Stable text IDs for every quest, character, item and upgrade | saves and translation depend on them |
| One central "world state" store | quests, reactions and the city read the same facts |

## Lead, not read
- [Architect with ScriptableObjects (Unity, links to a free e-book)](https://unity.com/how-to/architect-with-scriptable-objects). Only the landing page was read.
