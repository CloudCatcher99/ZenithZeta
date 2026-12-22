> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta PR 1. Edit the original there, not this copy.

# ZenithZeta: Roadmap to First Alpha

Status: **plan only** (15 Dec 2026). No Unity work starts until CCR_Project says go.
Companion to [game-design-outline.md](game-design-outline.md).

---

## 1. What "first alpha" means

The first alpha is a **playable vertical slice**, not a content-complete game. It should prove the pillars in one short loop:

> Start in the hub, take a mission, go through a gate into a besieged suburb, move fast, cut through a horde with gun and sword, earn the shield, and come back stronger. Players who explore can also find an optional map quest that rewards the boomerang.

### In scope

| Area | Alpha target |
|---|---|
| Movement | Third-person controller with strong speed feel, wall run, jet boots, **both** grapple types, **rail grinding and ziplining** |
| Guns | 1 gun (rifle or SMG), solid feel, works against hordes |
| Melee | 1 style: **sword**, light/heavy combo |
| Defence | **Dash** with i-frames from the start; **shield earned** in the tutorial (mainline reward) unlocks **block** (posture bar, stun on break) and **parry** (short, fair timing window) |
| Enemies | 1 melee type + 1 ranged type, up to ~200 active at once, plus **1 miniboss** at the end of waves |
| Weapon upgrades | Upgrade framework + 3 modifiers to prove it (e.g. piercing, fire, ricochet) |
| Hordes toggle | Settings switch that turns hordes off to explore |
| Hub | One compact hub area with the Frutiger Aero / solarpunk look, multilayer terraces, one gate |
| Zone | One gated zone: Japanese suburb under siege |
| Missions | 3 to 5 simple missions (clear area, reach point, defend) |
| Odd item | Boomerang as an **optional map quest** reward (found in the world, not mainline) |
| Art | Toon shader, outlines, wind shader for foliage, first hero props (the keyaki tree, a few buildings) |
| Settings | Graphics presets, sensitivity, FOV, key rebinding, hordes toggle |
| Save | Mission progress and unlocks saved locally |
| Build | Windows build that holds the performance budget on the target laptop |

### Out of scope for alpha (later)

- More melee styles (dual glaives, rapier, heavy longsword, C4 on a stick)
- Attachments on odd items (the boomerang ships plain; attachments are the first post-alpha feature)
- The full weapon modifier list (poison, delayed explosions, combos and more) and extra upgrade slots
- More gated zones and biomes
- Bosses
- Story, cutscenes, voice
- Sound effects pass for everything (basic placeholder sounds only in alpha)
- Clothing and hairstyle customization
- Tech and flesh character upgrades, corruption and mutations (alpha has base stats only, and may show a simple corruption meter in the suburb)
- Large weapon roster, crafting, economy
- Controller polish beyond basic support, accessibility pass, localisation

### Camera
**Third person** (confirmed). It suits the anime look and shows off the melee styles.

---

## 2. Milestones

Each milestone ends with something playable and a clear exit check. Sizes are relative (S, M, L), since pace depends on how much time goes in each week.

### M0. Foundations (S)
Set up the Unity project so everything after it stays clean.
- `ZenithZeta_Alpha`: Unity `.gitignore`, **Git LFS** for `.fbx`, `.png`, `.psd`, `.wav`, `.blend`
- Folder layout: `_Project/{Art,Audio,Prefabs,Scenes,Scripts,Settings,Shaders,UI}`
- URP asset set to **Forward+**, SRP Batcher on, GPU Resident Drawer evaluated
- New Input System with a single action map (keyboard/mouse + gamepad)
- A **perf test scene** and the Profiler / Frame Debugger workflow ready
- **Exit:** empty project builds and runs; LFS is tracking binaries.

### M1. Movement prototype (L), the most important milestone
Greybox only. If moving is not fun here, nothing else matters.
- Character controller: run, sprint, jump, slide, air control, momentum that carries
- **Speed feel kit:** FOV kick with speed, speed lines, camera shake on landing and boosts, wind audio rising with speed, light motion blur, ground FX
- Wall run (with wall jump and chaining)
- Jet boots (fuel or cooldown, boost and hover), two modes: short **push** burst (default) and a **long burn** rocket mode set in settings
- Grapple A, **stretchy:** spring rope, swing, mid-air redirect
- Grapple B, **solid:** fixed-length line, sharp predictable arcs and pull-to-point
- **Rail grinding:** snap onto rails from a jump, keep and build momentum downhill, jump between parallel rails, boost panels, bail-outs; skate-style handrails and ledges plus long Sonic-style speed rails
- **Ziplining:** hang under overhead rails and cables and slide along them; drop, jump off or flip up onto the rail; works with the grapple to catch a cable mid-air
- **Grapple-to-rail:** both grapples can attach to a rail or cable from a distance and pull you into a zipline slide
- **Forgiving rail mounting:** no forced snap-back; mount only on clear intent, with a short buffer and an easy dismount
- **Speed pacing pass:** acceleration with diminishing returns and speed tiers, so top speed is earned through chained moves (all values tunable)
- Movement tuning stored in ScriptableObjects so values can be tweaked live
- A greybox **movement course** to test all of it, including a rail line, a zipline cable and a rail-to-wall-run-to-grapple chain
- **Exit:** a lap of the course feels fast and fluid at 60 fps; both grapples feel different and useful; grinding and ziplining keep speed and chain into the other moves.

### M2. Combat base (L)
- Health and damage system shared by player and enemies
- Gun: hitscan or fast projectile, recoil, muzzle flash, hit markers, ammo or heat
- Sword: light/heavy combo, hit stop, knockback, combat movement that keeps speed
- **Dash:** burst in any direction, ground and air, i-frames in the middle, charges; cancels into and out of attacks, wall runs and rails
- **Shield block:** posture bar that drains on blocked hits, refills over time, and stuns the player when broken
- **Parry:** ~150 ms window (time-based, not frame-based), checked against the attack's active hitbox with a small tolerance and ~1 frame of input buffer; hit stop and sound on success; window setting for accessibility
- **Attack telegraph kit** for enemies: wind-up pose, glint and sound; an "unblockable" marker that means dash
- **Enemy posture** (so parries and heavy hits can break tough enemies)
- Shield earned-unlock flow
- Hit feedback: hit flash, numbers or impact FX, sound
- Built on a weapon framework so new guns and melee styles are data, not new code
- **Weapon upgrade framework:** modifier slots, levels, stacking with diminishing returns; first 3 modifiers (piercing, fire, ricochet)
- **Exit:** fighting 10 dummy enemies with gun, sword and shield feels good; a test dummy with telegraphed attacks can be parried reliably by a new player after a few tries; dash i-frames and posture break read clearly.

### M3. Horde AI (L)
- Enemy pooling (no instantiate/destroy at runtime)
- Simple, cheap brains: chase, surround, attack; NavMesh for pathing, boids-style separation for crowds
- **Melee type** (rusher) and **ranged type** (shooter that keeps distance), each with telegraphed attacks
- **Miniboss** at the end of a wave: scales to player level, has a posture bar, a parryable combo and one unblockable attack
- **AI LOD:** full logic near the player, cheap updates far away, update spread over frames
- Rendering for crowds: GPU instancing, baked vertex animation (VAT) or animation LOD for distant enemies
- Spawner and wave director driven by mission data
- **Hordes toggle** wired to the spawner
- **Exit:** ~200 enemies active in the perf scene at 60 fps on the laptop; turning hordes off removes all spawns; the wave-end miniboss can only be beaten by using dash, block and parry well.

### M4. Art pipeline and shaders (M), can run in parallel with M2/M3
- **Blender to Unity pipeline** written down and tested:
  - Scale 1 unit = 1 m, +Y up / -Z forward export settings, apply transforms
  - Naming: `SM_` static mesh, `SK_` skinned, `_LOD0/_LOD1` suffixes for LOD Groups
  - Vertex colours kept on export; materials remapped to Unity materials on import
  - FBX export preset saved in Blender; import preset in Unity
- **Toon shader** (URP, Shader Graph or HLSL): ramp lighting, shadow colour tint, rim light, specular blob
- **Outlines:** inverted hull for characters/props, or a screen-space edge pass, whichever holds budget
- **Wind/foliage shader** reading the tree's vertex colours: R leaf flutter, G phase, B branch bend, A leaf tint
- Lighting look: colour grading, bloom, sky, to match the slime-sim reference
- **Exit:** the keyaki tree and 2 buildings look right in Unity, wind sways like the Blender preview, all inside budget.

### M5. Hub and one gated zone (L)
- Hub blockout: multilayer terraces built for the movement kit (grapple points, wall-run surfaces)
- Hub art pass to the Frutiger Aero / jazz futurism / solarpunk look, with glass
- Gate: **additive scene loading** with a short transition, so zones load in the background
- Suburb zone under siege: streets, rooftops, alleys, spawn areas, landmarks
- Occlusion culling and LODs set up in both scenes
- **Exit:** walk from the hub through the gate into the suburb and back without hitches.

### M6. Missions and progression (M)
- Data-driven mission system (ScriptableObjects): objectives, rewards, unlocks
- Mission board or NPC in the hub
- 3 to 5 missions in the suburb (clear, reach, defend)
- Tutorial mission whose reward is the **shield** (mainline: the player earns it)
- Optional **map quest** placed in the suburb that rewards the **boomerang** (side content, not mainline)
- Local save of progress, unlocks and settings
- **Base stats** with a cap (the first progression layer); the cap breaks for tech and flesh come after alpha
- Optional: a simple **corruption meter** in the suburb zone, with a threshold that ends the run, to test the idea early (corruption resets in the hub)
- **Exit:** a new player can go from start to earning the shield and finishing the mainline missions without help; the boomerang quest can be found and completed by exploring.

### M7. Settings, UI and alpha build (M)
- Main menu, pause menu, HUD (health, fuel, ammo, objective)
- Settings: graphics presets, resolution, FOV, sensitivity, key rebinding, audio, **hordes on/off**, **jet boots mode (push or long burn)**
- Bug pass, performance pass against the budget below
- Windows build of the slice
- **Exit:** alpha build hits all budgets and plays start to finish.

### Order and overlap

```
M0 ─► M1 ─► M2 ─► M3 ─► M5 ─► M6 ─► M7
              └── M4 (art pipeline, shaders) runs alongside M2/M3 ──┘
```

---

## 3. Performance budget (RTX A3000 6 GB laptop)

Target: **1080p at 60 fps** on the High preset (16.6 ms per frame), with headroom for recording or the editor.

| Budget | Target |
|---|---|
| Frame time | ≤ 16.6 ms; aim for **GPU ≤ 12 ms**, CPU main thread ≤ 10 ms |
| VRAM | ≤ **4 GB** used (leaves room on the 6 GB card) |
| Triangles on screen | ~1.5 to 3 M |
| SetPass calls | ≤ ~300; batches ≤ ~1,500 |
| Active enemies | ~200, with AI LOD and instanced/VAT rendering for distant ones |
| Enemy model | ~3 to 5k tris LOD0, ≤ 1k at range |
| Hero props (trees, landmarks) | ≤ ~8k tris LOD0 with LOD1/LOD2 (the keyaki tree already fits: 7.8k / 2.8k) |
| Textures | 2k max for hero assets, 1k or less for props; use texture atlases and ramps (toon look needs few big textures) |
| Lights | Mostly baked or one main light; few real-time shadow-casting lights |
| Garbage | No per-frame allocations in gameplay code |

Tools: Unity Profiler, Frame Debugger, Memory Profiler, and the perf test scene from M0. Upscaling (STP) is a fallback if GPU time runs over, not a crutch.

---

## 4. Essentials checklist

The systems the alpha cannot ship without, grouped for quick tracking.

**Core**
- [ ] Unity project setup, Git LFS, folder layout (M0)
- [ ] Input system with rebinding (M0, M7)
- [ ] Player controller + speed feel kit (M1)
- [ ] Wall run, jet boots, two grapples, rail grinding and ziplining (M1)
- [ ] Health/damage + weapon framework (M2)
- [ ] Gun, sword, shield (M2)
- [ ] Dash i-frames, block with posture, parry (M2)
- [ ] Weapon upgrade framework + 3 modifiers (M2)

**World and AI**
- [ ] Enemy pooling, horde AI, AI LOD (M3)
- [ ] Spawner / wave director + hordes toggle (M3)
- [ ] Melee + ranged enemy types, wave-end miniboss (M3)
- [ ] Hub, gate with additive loading, suburb zone (M5)

**Art**
- [ ] Blender to Unity export/import pipeline (M4)
- [ ] Toon shader, outlines, wind foliage shader (M4)
- [ ] Lighting and post-processing look (M4)

**Game**
- [ ] Mission system + 3 to 5 missions (M6)
- [ ] Shield earned in tutorial mission; optional boomerang map quest (M6)
- [ ] Save system (M6)
- [ ] Menus, HUD, settings (M7)
- [ ] Alpha build within performance budget (M7)

---

## 5. Risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Movement does not feel fast | It is pillar #1 | M1 comes first, greybox only, tuned before anything else |
| Hordes kill frame rate | 200 enemies on a 6 GB laptop GPU | Pooling, AI LOD, instancing/VAT, budget checked in M3, not at the end |
| Speed outruns zone streaming | Fast movement reaches unloaded areas | Additive loading, sight-line blockers at gates, test at top speed |
| Toon look does not match the reference | Art direction is a key draw | Do M4 early on real assets (the tree), compare side by side with the refs |
| Parry feels unfair | Tight timing plus hitbox mismatch frustrates players | Time-based window, hitbox-based check, clear telegraphs, playtest with new players, accessibility window setting |
| Scope creep (weapons, styles, zones) | Many ideas in the outline | Hold to the in/out lists above; new ideas go to post-alpha |

---

## 6. After alpha (first candidates)

1. Character progression: tech (cybernetics and bionics, corruption filters via RP) and flesh (corruption mutations with downsides and a death threshold)
2. Clothing and hairstyle customization
3. Attachments for odd items (boomerang first)
4. Second melee style (dual glaives or heavy longsword)
5. Second gated zone
6. More guns
7. First boss, for balance
