# Risk of Rain 2: scaling a power fantasy

## The formula (community wiki)
`coeff = (playerFactor + minutes x timeFactor) x 1.15^stagesCleared`

- timeFactor = 0.0506 x difficulty (1 easy, 2 normal, 3 hard) x players^0.2
- Enemy level = 1 + (coeff - playerFactor) / 0.33. Each level adds **30% health and 20% damage**.
- Spawn budgets, rewards and chest prices follow the same number.

**The lesson: one number drives everything**, so balance is a matter of tuning one curve.

## Design notes from Hopoo Games
- Fully generated levels were too hard in 3D for a small team. They used **fixed stages with parts that switch on and off**.
- Items should give choices, not flat bonuses (heals drop as orbs you collect when you want).
- With no player-versus-player, balance only has to **feel** rewarding.
- Time pressure creates tension: waiting to heal costs you difficulty.
- **Show items on the character's body.** Seeing your build was a main reason to go 3D.

## For ZenithZeta
- `HordeDirector` adds +4 enemies and +15% strength per endless wave (linear). Move to one difficulty number that feeds enemy count, strength and rewards.
- Reuse a suburb block many ways: open and closed gates, moved cars, different spawn sides.
- Tech and flesh upgrades should be **visible on the protagonist**. That fits the fixed body plus cosmetics rule.

## Sources read
- [Difficulty (Risk of Rain 2 wiki)](https://riskofrain2.wiki.gg/wiki/Difficulty), most of the page
- [Moving from 2D to 3D (Game Developer)](https://www.gamedeveloper.com/disciplines/how-moving-from-2d-to-3d-shaped-the-design-of-i-risk-of-rain-2-i-)
