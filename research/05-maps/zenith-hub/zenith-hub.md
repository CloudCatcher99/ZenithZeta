> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 9. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Zenith Hub (final hub iteration)

Requested by CCR_Project, 2026-12-18. Menu: **ZenithZeta > Build Zenith Hub (final)** writes
`Assets/_Project/Scenes/ZenithHub.unity` (generated and gitignored, like HubSlice and NeonHub; build it locally).
Code: `Assets/_Project/Scripts/Editor/ZenithHub/` (one partial class `MovementCourseBuilder` plus the data class
`ZenithHubPlan`). Build time about 12 s.

It merges the two hub prototypes:

| From | Kept |
|---|---|
| **Neon Hub** (Gemini, PR 8, `Editor/NeonHub/`) | The base: one summit with the Prism Spire and Solstice Plaza at +66 m, five ridges, the S-curved Prism Chasm you must cross, the 19-colour anime palette, Chongqing multi-ground-floor buildings, signature skybridges, usable rooftops, the Jewel Conservatory, the Grand Banyan, the Smelter Arch, the Harborlight cranes, every rail grind + zipline, no ring roads. Its landmark builders and materials are called as they are; Neon Hub itself stays buildable. |
| **Hub v3** (Claude, PR 6, `HubSliceBuilder`) | The second cone: the **Ember Cone** (+45 m) with the **Assay Tower** and the Assay Commons ore fair, SOUTH of the chasm; the **Warrens** chamber web (L-1); the **Ore Line** mine carts and the Ore Gondola; station totems; Rift-style express rails along the chasm. |

## What was fixed from the owner's Neon Hub review

1. **Not dense enough.** Every ward has its own rotated street grid (Tokyo-style, 76-100 m blocks), every street gets
   continuous frontage lots (12-22 m wide, 8-15 m in the Velvet Jazz Quarter) with yokocho alleys every 3-5 lots, and
   the block interiors are filled with back lots and pocket parks. Towers (66-150 m near the crown) stand on main
   roads and in the tower zones, at least 48 m apart so there is room to swing between them. Result: ~1,530 buildings,
   ~57 towers, ~100 skybridges, ~66 groceries (one within 150 m of every street, city-building guide rule).
2. **The airport-like terminal roads ran into.** Gatefront Central is now a slim station tower BESIDE the Meridian
   avenue (x 36-90); the Zenith Line runs through its bore, and the avenue never ends at a building.
3. **Pinching roads.** Roads are planned first and the ground is shaped to them:
   - main roads are Catmull-Rom curves sampled every 4 m, heights from the ground, smoothed, then grade-limited
     (arterials 8.5 %, collectors 11 %) with junctions and both ends pinned; an interval that cannot meet the limit
     spreads its extra slope evenly instead of piling it up at one end;
   - the 2 m ground raster is stamped flat under the road + sidewalk and blends back to the hill over a 20 m shoulder;
   - ward streets are capped at 12 %; a step steeper than 15 % (two junctions too far apart in height) cuts the
     street into two dead ends instead of forcing a ramp;
   - the Crosstown East avenue follows the chasm's north lip (a straight line ran 780 m INSIDE the chasm in the first
     draft) and a new East Gate road reaches Gate 4.

## Layout

- **Solstice Crown** (0, 380), +66 m: Prism Spire, Solstice Plaza (spawn), Central Concourse metro station under the
  Spire drop shaft. Avenues: Meridian (Gate 1 south to Gate 3 north, over the Grand Prism Viaduct), Crosstown West /
  East, Broadway South / North diagonals, contour collectors (Velvet Rib, Canopy Ridge, Glasshouse Terrace, Foundry
  Rim, Harbor Quay, East Gate), two more chasm bridges (West, NE Foundry).
- **Prism Chasm** (Neon's S-curve, 136-172 m wide): mid bench -15, low bench -36, floor -54; quarry haul road, six
  express rails in two tiers, the Chasm and Ember plunges, the Ore Line trestle loop with carts, the Ore Gondola up to
  the Smelter Arch, Chasm Vista open-air metro station, resource nodes (ore, crystal, salvage).
  The chasm is NOT part of the terrain grid: `ZhChasmMesh` sweeps one cross-section (`ZhChasmProfile`: floor, low
  bench, mid bench, cliff, lip) every 4 m along its curved centre line, so the walls are clean bands with no
  saw-tooth and no gaps (every station has the same point count). The floor carries ~25 quarry spots
  (`ZhChasmFloorDressing`: spoil heaps, ore piles with skips, floodlight masts with grapple points), kept clear of
  the Ore Line, the haul road and the chasm checkpoint.
- **Ember Cone** (230, -150), +45 m: Assay Tower (sky deck +136 m, four ziplines: north over the chasm to the crown,
  west, east, south), Assay Commons ore fair, Assay Station (metro line C). Ember Rise roads wind round its flanks.
- **Underground**: metro L-2 (-24 m), three lines (A cyan Meridian, B amber Crosstown, C magenta diagonal through the
  Ember Cone), 14 stations, each with a street shaft, a totem and a lift orb; the Warrens L-1 (-12 m), ~30 chambers
  (bars, markets, workshops, shrines, nooks) linked by corridors, each with its own street shaft and a ceiling rail.
- **Transit**: Zenith Line monorail loop (through Gatefront Central, over the Meridian, Sky-Span over the chasm, past
  the crown, through the Jewel Conservatory, by the Smelter Arch, back over the chasm), three trains; Canopy cable car;
  speed lines from the Spire to each gate; rooftop skate loops.
- **Gates**: G1 south streams the SuburbZone exactly like HubSlice (same ZoneStreamer numbers, root
  `ZenithHub_G1_GateRoad (to SuburbZone)`, a causeway carries the road over the sea). G2-G4 are Neon portals on flat
  0 m pads (G4 stands in the chasm's eastern mouth).

## Validation (runs at the end of every build)

`ValidateZenithHub` (file `ZenithHubValidator.cs`) checks against the plan data AND the real colliders (edit-mode
physics after `Physics.SyncTransforms`), before the static combine, and logs every problem with its position:

| Check | Rule |
|---|---|
| roads | terrain never above the asphalt (0.25 m kerb tolerance); steepest main-road grade reported |
| rails | a player capsule on top of and hanging 2.8 m under every rail touches nothing (own piers excepted); 3.5 m clearance over the surface |
| rail crossings | no two rails pass within 2.5 m vertically (ends that join are allowed) |
| underground | 1.5 m of ground over every tunnel, station and chamber roof (shafts and the open chasm excepted) |
| buildings | no footprint on asphalt |
| spawns | spawn and checkpoints free for the player capsule |

Before validation, `ZhClearRailEnvelopes` removes small supports and props that ended up inside another rail's
riding envelope (a bridge pier in an express lane, a stall under the gondola). Current build: **total 0**, steepest
main road 11.6 % (Ember Rise East, a collector up the second cone).

## Performance

Same pipeline as the other hubs: `ZFightFixer` then `StaticMeshCombiner` (about 16k renderers before, ~4.7k after).
The terrain is flat-shaded mesh chunks (128 m, 4 m step, MeshColliders); the sea outside the shore is row-merged strips
so the chasm stays dry.

Benchmark 2026-12-18 (development build, 1920x1080, RTX A3000 laptop, standing at the spawn on Solstice Plaza
looking at the Spire, `zz-perf-autotest.txt`): **Authored preset 296 fps** (3.38 ms; CPU main 2.52 ms, render
1.44 ms, GPU 1.00 ms; ~3,150 draw calls), Fast preset 313 fps. CPU-bound, like the other hubs. Only the spawn view
is measured so far; the chasm and the Ember Cone views still need a run with the F2 readout.

## Known limits / next steps

- The chasm is deliberately simple for now (owner, 2026-12-18): clean benches and walls plus quarry spots on the floor.
  It can be fleshed out later (cliff art, more mining set pieces).
- Steep hill streets: 13 of 163 ward streets still have a short stretch between 13 and 15 %.
- NPCs NPC_01-11 are placeholders (NPC_11 = the Assay broker); quests are not written yet.
