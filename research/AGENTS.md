# Research library: guide for AI agents

**This is the main file.** Read it first, then open only the files you need. People start at [README.md](README.md).

## What this is
Research for **ZenithZeta**, a third-person high-speed movement and horde-combat game (Unity 6.7, URP). It is reference material, **not a specification**.
Order of trust: the project owner's own words, then the code and its `AGENTS.md`, then the design docs, then this library.

## Where to look
| Your task | Open |
|---|---|
| Not sure what matters | [recommendations](00-start-here/recommendations.md) |
| Player movement, camera | [01 movement](01-similar-games/_index.md), [game-feel](02-game-development/design/game-feel.md) |
| Weapons, parry, melee | [cancels](01-similar-games/combat/cancels-and-combos.md), [parry](01-similar-games/combat/parry-and-posture.md), [doom](01-similar-games/combat/doom.md) |
| Enemies, waves, bosses | [group combat](01-similar-games/hordes/fair-group-combat.md), [director](01-similar-games/hordes/left-4-dead-director.md), [bosses](02-game-development/design/bosses.md), [crowds](02-game-development/tech/crowds-and-hordes.md) |
| Upgrades, balance | [vampire survivors](01-similar-games/hordes/vampire-survivors.md), [risk of rain 2](01-similar-games/hordes/risk-of-rain-2.md), [economy](02-game-development/design/progression-and-economy.md) |
| City or level layout | [city-building guide](05-maps/city-building-guide.md) (**always consult for hub work**), [pacing](02-game-development/design/level-design-and-pacing.md) |
| Models, shaders, light | [style guide draft](03-art-direction/cohesion/style-guide-draft.md), [anime rendering](03-art-direction/cohesion/anime-rendering.md), [light and colour](03-art-direction/cohesion/light-and-colour.md) |
| Quests, characters | [quests](02-game-development/story/quests.md), [04 worlds](04-worlds-and-stories/_index.md) |
| Performance, saves, tests | [02 tech](02-game-development/_index.md) |
| Shop page, legal, money | [02 release](02-game-development/_index.md) |

Every folder has an `_index.md`. Files are short: findings, then **For ZenithZeta**, then sources.

## How to read the claims
- **Sources read**: opened, usually through a page summariser. Check the page itself before quoting a number in public.
- **Leads, not read**: found only. Never cite them as evidence.
- **"For ZenithZeta"** is our own opinion.
- Statements about our code were true on 22 December 2026. **Check the code again.**
- Maps in `05-maps/` are copies. Originals are in the pull requests listed in its [index](05-maps/_index.md).
- City layout, plotlines and characters are drafts the owner is rewriting. Do not treat them as final.

## How to add research
1. Look for an existing file first. One subject, one file. Add to it rather than starting a second.
2. File shape: title, findings, `## For ZenithZeta`, `## Sources read`, `## Leads, not read`.
3. Add a row to that folder's `_index.md`, and to the table above if agents need it.
4. Write plain, short English. Give numbers with their source.
5. Use relative links, lower-case file names and hyphens.
6. If you remove a gap, update [gaps.md](00-start-here/gaps.md).

## Rules
- **Do not copy other people's art, stories or articles.** Link, credit, and describe in your own words. Photos need a licence that allows it, a row in [CREDITS.md](03-art-direction/pictures/CREDITS.md), and a width near 400 px.
- No game asset may be taken from this folder.
- Keep images as small JPGs. The ZenithZeta repo has no Git LFS.
- Credit the owner as **CCR_Project**. Never write their personal name or email.
- Keep the PC copy **outside** Unity's `Assets/` folder, or Unity will import it.

## Where it lives
- Original: the `ZenithZeta` repo, folder `research/`.
- Copies: `Research/` in the Unity project folder on the owner's PC, and `research/` in the project's shared files.
- Change the repo first, then refresh the copies.
