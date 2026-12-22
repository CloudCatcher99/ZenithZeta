# Recommendations for ZenithZeta

What the research suggests we do, best value first. Code facts were checked against the Alpha branch of PR 10 on **22 December 2026**. Nothing here has been built yet.
Everything is written to survive changes to the city map and story.

## Do soon
| # | Do this | Why | Read |
|---|---|---|---|
| 1 | **Limit how many enemies attack at once** (attack tokens) and stop off-screen attacks | Each enemy now decides alone. With 40 alive, hits overlap and cannot be parried | [fair-group-combat](../01-similar-games/hordes/fair-group-combat.md) |
| 2 | **Let wave pacing react to the player** with an intensity value and real rests | Waves run on fixed timers, with 6 s between them. Left 4 Dead rests 30 to 45 s. The same value can drive music | [left-4-dead-director](../01-similar-games/hordes/left-4-dead-director.md) |
| 3 | **Reserve one colour** for things you can ride or grapple | A neon city hides its own routes | [neon-white-and-ghostrunner](../01-similar-games/movement/neon-white-and-ghostrunner.md) |
| 4 | **Finish one street corner** at final quality: shader, person, enemy, sound, interface | Proves the style and tells us what everything else will cost | [style-guide-draft](../03-art-direction/cohesion/style-guide-draft.md), [process-and-scope](../02-game-development/production/process-and-scope.md) |
| 5 | **Playtest with 3 people**, one question per test | Cheap, and finds problems we no longer see | [playtesting](../02-game-development/production/playtesting.md) |

## Do before adding a lot of content
| # | Do this | Why | Read |
|---|---|---|---|
| 6 | **Decide cancel rules** before new melee weapons | They define how every weapon feels | [cancels-and-combos](../01-similar-games/combat/cancels-and-combos.md) |
| 7 | **Three enemy detail levels** and one crowd manager | 200 full enemies will not fit the laptop budget | [crowds-and-hordes](../02-game-development/tech/crowds-and-hordes.md) |
| 8 | **Agree IDs and safe saves** before missions | Cheap now, painful later | [save-systems](../02-game-development/tech/save-systems.md) |
| 9 | **Comfort options**: shake, blur, FOV, roll, rebinding, parry window | High speed can cause motion sickness | [accessibility](../02-game-development/design/accessibility.md) |
| 10 | **Add a shape and sound** to the yellow and red attack warnings | Colour alone fails colour-blind players | [parry-and-posture](../01-similar-games/combat/parry-and-posture.md) |
| 11 | **A few automated tests** for damage, upgrades and quest data | None exist yet | [testing](../02-game-development/tech/testing.md) |

## Keep an eye on
- **Record AI-made content now**, for Steam's disclosure form. [money-and-legal](../02-game-development/release/money-and-legal.md)
- **Treat the 210 draft quests as a pool.** [quests](../02-game-development/story/quests.md)
- **Camera whiskers** in a city full of poles and signs. [sense-of-speed](../01-similar-games/movement/sense-of-speed.md)
- **Glass, bloom and fog** are our look and our biggest graphics cost. [rendering-performance](../02-game-development/tech/rendering-performance.md)

## What we already do well
Coyote time and jump buffering, late parries that still block, clear parry and dash warnings, posture, hordes-off mode, data-driven tuning, and rendering settings that match Unity's advice.
