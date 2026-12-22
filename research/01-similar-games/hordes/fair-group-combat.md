# Fair fights against groups

## Rules shared by most melee games studied (Game Developer survey)
- An enemy attacks about **every 2 to 3 seconds on average, and rarely two at the same moment**.
- A **near group** attacks. A **far group** circles, taunts or waits to rotate in.
- **No attacks from off screen**, or weaker ones. Dead Island 2, in first person, lowers the damage of unseen hits.
- Enemies usually hold back while someone is still staggered from the last hit.
- Every attack has a tell: a pose, a glint or a sound. Stronger attack, bigger tell.

## Tokens
An enemy must hold a token to attack. One example setup: melee 1, ranged 2, heavy 1 per player, scaled 0.5 to 1.5 by an aggression value.
A check every 2 seconds takes back tokens from enemies that died or got stuck.

## Four enemy roles
| Role | Job |
|---|---|
| Smasher | easy and fun to kill |
| Emphasiser | rewards one mechanic, but others work |
| Enforcer | only one mechanic works |
| Challenger | tests everything |

Our addition: one body could fill several roles through a shield or armour variant.

## For ZenithZeta
- **Our enemies do not coordinate.** In `EnemyBrain` each one attacks as soon as its own cooldown ends and it is in range.
  With 40 alive that means overlapping hits no one can parry. **Add tokens before adding more enemies.**
- Hordes need more tokens than a duel game. Start with melee 3, ranged 2, miniboss exempt, and raise it with player speed, since a fast player is harder to hit.
- Our three kinds cover smasher (rusher) and challenger (Warden). An **enforcer** that must be parried or grappled is the obvious next one.

## Sources read
- [Enemy design and AI for melee combat (Game Developer)](https://gamedeveloper.com/design/enemy-design-and-enemy-ai-for-melee-combat-systems)
- [Attack token system (StraySpark)](https://www.strayspark.studio/blog/attack-token-system-ue5-group-combat-that-feels-fair)
## Leads, not read
- [Battle circle AI (Envato Tuts+)](https://code.tutsplus.com/battle-circle-ai-let-your-player-feel-like-theyre-fighting-lots-of-enemies--gamedev-13535t)
