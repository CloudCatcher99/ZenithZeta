# Left 4 Dead: the AI Director

The best documented system for pacing a horde. It changes **how often** threats come, not how strong they are.

## How it works (Mike Booth, Valve, 2009)
1. Each player has an **intensity** value. It rises with damage taken and with enemies dying close by. It decays when nobody is attacking.
2. **Build up**: full spawns until intensity passes a peak.
3. **Sustain peak**: keep going 3 to 5 seconds.
4. **Peak fade**: stop adding threats and let the fight finish.
5. **Relax**: 30 to 45 seconds of quiet, or until players move on. Then start again.

- Mobs of 20 to 30 arrive every 90 to 180 seconds on Normal, and 75% come from behind.
- Bosses ignore the pacing, because skipping them would hurt the rhythm more.
- Valve called the intensity estimate crude. It still works.

## For ZenithZeta
- `HordeDirector` runs on fixed timers: 3 s between groups, 6 s between waves. **Add an intensity value** and hold the next group while it is high.
  It is a small change to one script, and in our view the best value change for horde feel.
- Six seconds between waves is much shorter than 30 to 45. Our upgrade cards pause the game, which gives some rest, but the player has no time to **move**.
  Try 15 to 20 s after miniboss waves.
- Keep hordes-off mode working: no director, no spawns.

## Sources read
- [The AI Systems of Left 4 Dead (Valve, PDF)](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)
## Leads, not read
- [Replayable Cooperative Game Design (Valve, PDF)](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ReplayableCooperativeGameDesign_Left4Dead.pdf)
- [How Evolve learned from the AI Director (Shacknews)](https://shacknews.com/article/82787/how-evolve-assures-action-peaks-and-valleys)
