# Cancels and combos: why melee feels crisp or laggy

## The idea
A **cancel** ends one animation early by starting another. Whether a move can be cancelled before the hit, after the hit or always is
the biggest single choice in how melee feels.

| Game | Rule | Result |
|---|---|---|
| Ninja Gaiden | no cancels before the hit | strict and committed |
| Devil May Cry | cancel after the hit | expressive combos |
| God of War | most moves cancel before the hit, some specials only after | friendly, with some risk |

- **Buffer inputs**: store a press and use it when the window opens. A newer press should replace an older one.
- Worked example: a 60-frame attack that hits on frames 15 to 20 can accept a buffered next attack from frame 0 and cancel at once from frame 21.
- God of War 2 reportedly had about 4,000 cancel branches. **Cancels need tools and data, not code.**

## Advice from four combat leads (GamesRadar)
- **Itsuno (DMC 5)**: an action-first approach: refine combat before investing heavily elsewhere. Tone down off-screen attacks. Spread tutorials out.
- **De Heras (Jedi: Fallen Order)**: rules that connect, i-frames that forgive without making enemies pointless, a short slow-down on parry.
- **Glover (AC Valhalla)**: quietly manage how many enemies attack and when.
- **Taura (Nier: Automata)**: sync boss attacks to music.

## For ZenithZeta
- Decide our rule now, before glaives, rapier and longsword exist. Suggested: **dash, grapple and rail always cancel; attacks cancel after the hit.**
- Give each weapon a different window. That is a cheap way to make a rapier and a longsword feel different.
- Store windows per attack as data (start, hit start, hit end, cancel start, end).

## Sources read
- [Combat canceled (Game Developer)](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)
- [Four combat designers on memorable battle systems (GamesRadar)](https://gamesradar.com/four-veteran-combat-designers-on-how-to-make-a-battle-system-memorable)
## Leads, not read
- [Seven combat systems every designer should study (Game Developer)](https://gamedeveloper.com/design/7-combat-systems-that-every-game-designer-should-study)
