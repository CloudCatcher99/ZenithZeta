# Drawing and thinking for 200+ enemies

- Animator-driven skinned characters suit **a few dozen**. Baked animation textures (VAT) with instancing reach **thousands**.
- One **manager** updating everyone beats hundreds of separate Update calls.
- Use a spatial grid for "who is near me". Burst jobs cut one author's separation step from 3.34 ms to 0.73 ms.
- A **flow field** gives thousands of agents one shared path to the player, better than a path each.
- Swap detail by distance: real objects near (one author capped them at 300), instanced ones far, with a gap between the swap distances so they do not flip back and forth, and a limit on swaps per frame.
- One animation clip baked to texture is about 1 MB in that example.

The 10,000-agent figures (about 5.2 ms) are from the author's own machine, not ours.

## For ZenithZeta: three tiers
| Tier | Count | Brain | Body |
|---|---|---|---|
| Near | 20 to 30 | full `EnemyBrain`, may hold attack tokens | skinned |
| Middle | up to 70 | move and avoid, no attacks | cheaper skinned or VAT |
| Far | the rest | flow field only | VAT, instanced |

- Attack tokens and tiers fit together: only near enemies can attack.
- Enemies have no pathfinding today (they slide along walls). A flow field around the player solves that for all of them at once.
- The Stacked City already draws its citizens through one manager. Reuse that code.

## Sources read
- [Flow field optimisation, 3K to 10K agents (Epheria)](https://epheria.github.io/en/posts/FlowFieldOptimization3Kto10K.en)
- [Rendering at scale (Unity)](https://unity.com/en/blog/rendering-at-scale-efficient-strategies-for-massive-object-counts)
