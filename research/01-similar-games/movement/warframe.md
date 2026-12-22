# Warframe: chaining moves

Third person, hordes, guns, melee and parkour: mechanically the nearest big game to ours.

## Numbers from the official wiki
| Move | Value |
|---|---|
| Bullet jump (crouch + jump) | starts at 14.5 m/s |
| Aim glide (slow fall while aiming) | 3 s |
| Wall latch (cling to a wall) | 6 s, shares its timer with aim glide |
| Hard landing | at 20 m/s or more, cancelled by a jump, roll or glide just before touching down |
| Roll | 75% less damage |
| Zipline | base speed rises from 6 to 7.5 m/s |

## How the chain works
- Double jump recharges on **any** surface contact. Bullet jump needs the ground or a wall.
- Each move has a clear "recharged by" rule, so players can plan long chains.

## For ZenithZeta
- Write our own table like this: each move, its speed, and **what recharges it**. Put it in the design docs and keep it true.
- A **slow fall while aiming** would let guns work in the air at our speeds. Cheap to prototype.
- A cancel for hard landings rewards skill without punishing new players.

## Sources read
- [Movement (official Warframe wiki)](https://wiki.warframe.com/w/Movement), most of the page

The wiki page is marked as being edited, so values may change.
