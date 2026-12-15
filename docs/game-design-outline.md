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
- **Jet boots**
- **Rail grinding:** rails run all over the hub, skate-game style mixed with Sonic-style speed lines
- **Ziplining:** hang under overhead rails and cables and slide along them
- **Grappling hook**, in two kinds:
  - *Stretchy / extensible:* elastic, lets you turn and redirect mid-air.
  - *Solid:* rigid line with sharp, predictable trajectories.

## 3. Combat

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

### Odd items and attachments
- Optional **map quests** found around the world unlock odd items, for example **boomerangs**. These are side content, not the main path.
- You can **attach things to them** for bonus damage.

## 4. Enemies

- Enemy **hordes** are the core opposition.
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
