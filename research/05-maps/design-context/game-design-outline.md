> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta PR 1. Edit the original there, not this copy.

# ZenithZeta: Game Design Outline

Status: **outline only** (15 Dec 2026). Nothing is being built yet. This captures the vision so the roadmap and later design work have one reference.

Engine: Unity 6.7 (URP). Camera: **third person**. Art made in Blender and brought into Unity. Game files and builds live in `ZenithZeta_Alpha`; this repo holds planning and design docs.

---

## 1. Pillars

1. **Speed.** High-octane movement with a strong sense of speed, the way the best racing games are praised for it.
2. **Horde clearing.** Many weapons to cut through hordes of enemies.
3. **Power fantasy.** The player grows from a gun, a sword and a shield into something absurd. Bosses may be added later for balance.
4. **Freedom to just explore.** Hordes can be turned off in settings so the world can be enjoyed on its own.

## 2. Movement

Movement is the heart of the game. It should feel fast, readable and fun on its own, before any enemies are added.

- **Wall running**
- **Jet boots**, with two modes (the second is a setting): a short **push** burst (default), or a **long burn** like a rocket for sustained thrust
- **Rail grinding:** rails run all over the hub, skate-game style mixed with Sonic-style speed lines
- **Ziplining:** hang under overhead rails and cables and slide along them
  - **Grapple-to-rail:** either grapple can **attach to a rail or cable from a distance** and pull you into a zipline slide, so rails are reachable from below and from the air
- **Grappling hook**, in two kinds:
  - *Stretchy / extensible:* elastic, lets you turn and redirect mid-air.
  - *Solid:* rigid line with sharp, predictable trajectories.

### Speed pacing

Speed must feel **earned**. Early prototype feedback: smooth, but speed builds too fast, and slowing it down too much would feel bad. The target:
- A **fast but clear baseline**, then higher speed tiers reached through **chained moves** (rails, wall runs, boosts, grapples), with **diminishing returns** near the top.
- Top speed is reachable but **costs momentum management**: a mistake or a hit drops you a tier.
- In battle you are **minding your pace**: dashes, blocks and parries trade speed for safety, and good play brings it back.
- All values live in tunable data, so the pacing can be balanced by playtests.

### Rail mounting

Mounting a rail must feel **forgiving, never forced**: no snap-back or pulling the player onto a rail they are not committing to. Mount only on clear intent (jump or grapple onto it, or touch it while grinding input is held), with a short buffer, and always allow an easy dismount.

## 3. Combat

Combat should be **fluid**: moving, shooting, slashing and defending all flow into each other without stopping the player's momentum. Hordes are mowed down; tougher enemies that get close are handled with defence.

### Defence: dash, block, parry

| Move | What it does | Rules |
|---|---|---|
| **Dash** | Quick burst in any direction, on the ground or in the air | Has **i-frames** (invulnerable during the middle of the dash). Starting values: dash ~0.35 s, i-frames ~0.2 s of it, 2 charges that refill. Chains out of and into attacks, wall runs and rails |
| **Block** | Hold to absorb hits in front of you | Each blocked hit drains a **posture bar** instead of health. Posture refills when you are not blocking or getting hit. **If posture breaks, you are stunned** (~1.5 s, open to damage). Heavy and miniboss attacks drain far more posture |
| **Parry** | Press block at the moment an attack lands | **Precise timing** with a short window that is still fair to human reaction time. A parry costs no posture, staggers the attacker and deals heavy **posture damage** to them. Some attacks (marked, e.g. a red flash) cannot be blocked or parried and must be dashed |

**Parry fairness (how to make "frame-perfect" fair):**
- **Window:** ~150 ms (about 9 frames at 60 fps) to start, tuned in playtests. It is measured in **time, not frames**, so it behaves the same at any frame rate.
- **Telegraphs:** every parryable attack has a clear wind-up (~300 to 600 ms) with an animation pose, a glint and a sound cue, because people react to sight and sound in roughly 150 to 250 ms.
- **Hitbox timing:** the parry is checked against the moment the attack's **active hitbox** first overlaps your hurtbox, not the animation, so big weapons and lunges are judged fairly. A tiny tolerance (a slightly larger parry hurtbox, plus ~1 frame of input buffer) covers input and frame-timing noise.
- **Feedback:** a successful parry gets hit stop, a flash and a distinct sound, so players learn the timing.
- **Settings:** an accessibility option can widen the window.

**Unlock flow:** dash is available from the start. Block and parry come with the **shield**, earned in the tutorial, which teaches them right away.

### Guns
Many weapons, built for clearing hordes.

### Melee
Distinct fighting styles, each with its own feel. Examples:
- Dual glaives
- Rapier
- Heavy longsword
- C4 on a stick

### Starting kit
- Start with **a gun and a sword**.
- The **shield** is earned in the tutorial, as a mainline reward.

### Weapon upgrades

Weapons gain **upgrade modifiers**, in the spirit of Vampire Survivors' stacking upgrades but **toned down**: the power fantasy builds over the **long term** (missions, quests, progression), not in one run.

Example modifiers:
- **Ricochet:** shots bounce to nearby enemies
- **Piercing:** shots pass through several enemies
- **Fire:** burn damage over time, spreads in crowds
- **Poison:** stacking damage over time, slows healing of elites
- **Delayed explosions:** hits plant charges that detonate after a moment
- More later: chain lightning, frost slow, split shot, lifesteal, knockback

Rules:
- Each weapon has a **small number of upgrade slots** that grows slowly over the game.
- Modifiers have **levels**; stacking gives diminishing returns so nothing breaks the balance early.
- Some pairs **combine** (for example fire plus delayed explosions) as rare rewards for experimenting.
- Upgrades come from missions and map quests, so every upgrade feels earned.

### Odd items and attachments
- Optional **map quests** found around the world unlock odd items, for example **boomerangs**. These are side content, not the main path.
- You can **attach things to them** for bonus damage.

## 4. Enemies

- Enemy **hordes** are the core opposition.
- **Melee enemies** can only hurt you up close: fast rushers that swarm, and slow brutes that hit hard (posture damage).
- **Ranged enemies** attack from a distance: shooters, and lobbers that force you to move. They keep the player moving instead of standing and blocking.
- **Minibosses** appear **at the end of waves**. They scale to the player's level, so they cannot be wiped out like the horde. They have their own **posture bar**: parries and heavy hits break it, opening them up for big damage. They use the full defence kit test: telegraphed attacks to parry, unblockable attacks to dash.
- Hordes can be **turned off in settings** to explore freely.
- **Bosses** may come later, mainly for balance against the power fantasy.

## 5. World

Open-world-ish map built as a hub with gates.

### The Hub
A futuristic city to start in:
- Frutiger Aero and jazz futurism
- Glass and solarpunk
- Multilayer terraces

### Gated zones
Gates out of the hub load different terrains. These are less developed than the hub. Examples:
- **Residential areas under siege**, in the slime / Japanese-suburb style
- Other kinds to come

## 6. Progression

- Progression is driven by **missions**.
- **Map quests** (optional, found while exploring) unlock odd items (see Combat).
- Overall arc: start modest, become a power fantasy.
- Power grows in **three ways**: **weapon upgrades** (section 3), **character base stats**, and, once stats cap, **tech** or **flesh** upgrades (below).

### The character

- You play **one specific protagonist**. Their **body proportions are fixed**.
- **Customization is cosmetic:** **clothing** and **hairstyle** (plus colours), shown on the third-person camera.

### Character upgrades: stats, tech and flesh

**Base stats** (for example health, posture, damage, speed handling, jet fuel) grow through play, up to a **cap**. After the cap, the player can go beyond it in two ways:

| | **Tech path** | **Flesh path** |
|---|---|---|
| What | Cybernetics and bionics | Mutations from **corruption** |
| Gains | Solid, reliable stat increases | **Larger** stat increases than tech |
| Costs | Research points and installs | **Downsides** on other stats, and a **risk of death** |
| Corruption | Avoided by **filters**, unlocked progressively with **research points (RP)** | Embraced: more corruption means more mutation |

**The miasma and corruption** are the world's primary narrative villain. The environment (zones, enemies, the miasma itself) adds corruption to the player.

**Corruption rules:**
- Each mutation stage unlocks as corruption rises. Mutations raise some stats a lot and lower others.
- There is a **corruption threshold**. If corruption **exceeds the threshold during a match** (a mission in a gated zone), the player **dies**.
- The threshold can be **raised** through progression, so mutation can be pushed further over time.
- Corruption **decays naturally to baseline** when the player is back in the **main city**, so every run starts clean.
- **Tech filters** reduce corruption gain; each filter tier is unlocked with **RP**, so tech-heavy players take less corruption while flesh-heavy players take more and gain more.
- Players can mix both paths, but heavy flesh makes the death threshold more urgent.

**Design intent:** tech is the safe, steady route; flesh is the risky, high-reward route. Choosing between them (or mixing) is a main long-term decision.

## 7. Art direction

- **Look:** anime cel-shaded, with colours and lighting like Asher Zhu's slime simulator videos. Reference images are in the project files.
- **Models:** believable, detailed models (think Yakuza-style trees and the slime-forest reference) with anime-style shading and texturing on top. Simple blobby shapes were rejected as too plain.
- **Current reference asset:** the keyaki/zelkova tree (`YakuzaTree`)
  - LOD0 ~7.8k tris, LOD1 ~2.8k tris
  - Leaf cards are 5-vertex fans with a stem pivot and a bend row
  - Vertex colour channel "Wind": **R** leaf flutter, **G** phase, **B** branch bend weight, **A** leaf tint. The Unity tree shader must read these.
  - Geometry Nodes modifier `YT_WindPreview` previews the sway in Blender

## 8. Tools and hardware

- **Blender 5.3** (Steam), driven through the Blender MCP connector
- **Unity 6.7** (6000.7.0f1), URP, with MCP for Unity 10.3.0
- **Target laptop:** RTX A3000 6 GB, i7-11850H, 32 GB RAM. Keep assets reasonably light.

## 9. Open questions

These are not decided yet and are left for later design passes:
- Story, setting lore and who the hordes are
- How missions are given out and tracked in the hub
- How many gated zones at launch, and what themes beyond the besieged suburb
- How attachments on odd items work (slots, crafting, drops)
- Numbers for the stat cap, the corruption threshold, mutation lists, tech tiers and RP costs
- How corruption is shown (HUD meter, visible body changes on the protagonist) and what mutations look like
- Which stats each mutation raises and lowers, and whether mutations can be reversed in the city
- Sound design: the intent is sound effects for everything (actions, UI, ambience), planned after the prototype
