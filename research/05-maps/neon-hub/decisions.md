> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 8. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Neon Hub: Requirements Traceability, Rejected Alternatives & Tuning Guide

Design decision log for **Neon Hub: The Glass Cascade** (commissioned by **CCR_Project**).

---

## 1. Requirements Traceability Matrix

| Owner Requirement | How Neon Hub Meets It | Implementing File(s) |
|---|---|---|
| **~2 km across, highest point at centre, gentle uneven elevation** | `1,960 m × 1,920 m` irregular plateau centred at Solstice Crown `(0, +380)` (`+66 m`, `~6.9%` average grade) with 5 asymmetric surging ridges snapped to `3 m`. | `NeonHubPlan.cs`, `NeonHubBuilder.cs` |
| **Major central quarry fissure you cross** | **The Prism Chasm**: `1.8 km` curved S-fissure (`136–172 m` W, `-54 m` turquoise Crystal Sump) slicing right between Gatefront and Solstice Crown, crossed by 4 road viaducts, Monorail Sky-Span, open-air Chasm Vista Metro, and 6 parallel speed rails. | `NeonHubPlan.cs`, `NeonHubBuilder.cs`, `NeonHubRoads.cs` |
| **No hard ring layouts (curved roads OK)** | Zero outer ring road, zero crown ring, zero ring metro. Uses 4-tier *Cities: Skylines* curved through-arterials, NYC Broadway diagonal, Spine-and-Rib contour collectors, and 3 non-ring Metro lines. | `NeonHubRoads.cs`, `NeonHubUnderground.cs` |
| **Every rail = grind + zipline (`≥ 3.5 m` clearance)** | `NeonRail()` sets `grindable = true, hangable = true` on all `39/39` rails, resamples every `16 m`, and runs a post-Catmull-Rom clearance pass verified by `NeonHubValidator` (`rails = 0`). | `NeonHubTransit.cs`, `NeonHubValidator.cs` |
| **Chongqing monorail through buildings + multi-ground-floor blocks** | Chongqing Monorail (`3` animated `TrainMover` trains) punches through **Gatefront Transit Hub** and **Jewel Conservatory Dome**; sloped & chasm-wall buildings feature lower-lane shop/bar awnings + upper-street entrances. | `NeonHubLandmarks.cs`, `NeonHubDistricts.cs`, `NeonHubTransit.cs` |
| **Signature skybridges, usable rooftops & tidy designed vegetation (Jewel Changi)** | `221` walkable tower-spanning skybridges (`≥ 18 m` swing clearance); rooftops host gardens, cafés, half-courts & tea shrines; tidy street planters city-wide with lush greenery concentrated in **Jewel Conservatory Dome** (indoor forest valley + waterfall) & **Canopy Commons**. | `NeonHubLandmarks.cs`, `NeonHubDistricts.cs`, `NeonHubProps.cs` |
| **Central tower purpose + Pull Orb + open square + huge tree** | **Prism Spire** (Ward Beacon + Guild Hall `NPC_01` + Tech Bench + Metro Drop-Shaft + Sky-Ring Launch Hub with south-face & 4-face **Pull Orbs**); **Solstice Plaza** (Jazz Stage, Amphitheatre, Reflecting Pool); **Grand Banyan Tree** (`68 m`) + Koi Pond. | `NeonHubLandmarks.cs`, `NeonHubTransit.cs` |
| **Subways & linked underground chambers, easy to find** | 3 non-ring Metro lines (`-24 m`, open-air **Chasm Vista** at `-18 m`) + Toronto PATH **Undercroft** (`-12 m`, 4 jazz bars). Every station has a `28 m` glowing colour-coded Transit Pylon + Lift Pull Orb; buried tunnels verified `0` terrain clips. | `NeonHubUnderground.cs`, `NeonHubValidator.cs` |
| **Drivable streets city-wide, calm nooks & residential groceries** | Connected terrain-sampled road hierarchy (`roads = 0` clips) + Quarry Floor Haul Road; 10+ calm nooks (pocket parks, koi pond, reflecting pool, chasm overlooks, rooftop shrines); 6 signed mint-green groceries (`≤ 150 m` reach). | `NeonHubRoads.cs`, `NeonHubDistricts.cs` |
| **Gates out; South Gate 1 → `SuburbZone`** | Gate 1 (`z = -580`) built at scene root with exact `SuburbZone` S-bend tunnel (`-760..-900`), shutter, ramp to `(0, -6, -960)`, `ZoneStreamer`, and Neon Hub skyline proxy; Gates 2–4 use `ZoneGate`. | `NeonHubGate1.cs` |
| **Anime cel-shaded palette & 200+ fps perf budget** | 19-material sunlit anime palette (`Art/Materials/NeonHub/`) → `11,750` pre-combine renderers merge into **`2,377` chunks** (vs Hub v3's `4,105`), `132.5 fps` in Editor Play Mode, `0` z-fight/validation errors. | `NeonHubMaterials.cs`, `NeonHubBuilder.cs` |

---

## 2. Rejected Alternatives

| Alternative Considered | Why It Was Rejected |
|---|---|
| **Compact `r = 580 m` (`1.16 km`) single-hill city with NE corner helical quarry pit** *(v1 plan)* | Owner feedback asked for full **`~2 km` scale** and a **major central quarry fissure you must cross** so the mining economy is an unavoidable spatial centerpiece rather than a corner excursion. |
| **Outer Ring Road + Crown Ring Road + Magenta Ring Metro** *(v1 plan)* | Owner explicitly ruled out hard ring layouts. Replaced with curved through-arterials, NYC Broadway diagonal, Spine-and-Rib contour collectors, and 3 non-ring Metro lines. |
| **Two-cone capsule layout** *(Hub v3 approach)* | Intentionally avoided so Neon Hub explores a genuinely independent single-summit asymmetric 5-ridge amphitheatre with a diagonal S-curved chasm. |
| **Per-district unique material sets (~72 materials)** | `docs/performance.md` showed 72 materials exploded `StaticMeshCombiner` into `4,105–7,356` chunks on the CPU. Distilling the anime palette to **19 shared materials** cut chunk count nearly in half (`2,377` chunks) even at `11,750` pre-combine renderers. |
| **Overgrown "naturo-brutalism" vegetation across all towers** | Owner asked for tidy, architectural street trees/planters city-wide and concentrated lush greenery in a few standout landmarks (**Jewel Conservatory Dome** & **Grand Banyan Park**) so they contrast vividly against clean urban glass/plaster. |

---

## 3. Parameters Worth Tuning (Merge / Iteration Knobs)

| Parameter | Location | Current Value | Tuning Guidance |
|---|---|---|---|
| **Crown Height & Radius** | `NeonHubPlan.CrownY`, `CrownFlatRadius` | `66 m` / `96 m` | Lowering `CrownY` to `54 m` makes arterial ramps even gentler; raising to `78 m` increases downhill slide speed. |
| **Prism Chasm Width & Sump Depth** | `NeonHubPlan.ChasmHalfWidth`, `SumpY` | `68–86 m` half-width / `-54 m` | Narrowing half-width to `55–65 m` makes cross-chasm grapples doable without touching viaducts; deepening to `-66 m` adds another cliff-building tier. |
| **Urban Lot Pitch** | `NeonHubDistricts.cs` (`x += 48f; z += 48f`) | `48 m` (`756` towers, `11.7k` renderers) | Reducing to `36–40 m` fills street-level gaps for tighter *Yakuza 0* density (watch combined chunk count & `ZFightFixer` time). |
| **Tower Height Bands** | `NeonHubDistricts.cs` (`hMin`/`hMax`) | `54–150 m` (core), `40–112 m` (chasm), `24–64 m` (mid), `12–30 m` (outer) | Increasing height variance (`±25%`) breaks up skyline uniformity around Solstice Crown. |
| **Skybridge Cap & Clearance** | `NeonHubDistricts.cs` (`BuildSignatureSkybridges`) | `220` cap, `42–104 m` span, `≥ 20 m` min height | Raising `minGround + 22f` to `+26f` gives even taller swing arcs over wide avenues; adding double-deck bridges creates vertical combat chokepoints. |
| **Road Sampling & Smoothing** | `NeonHubRoads.cs` (`BuildSampledRoad`) | `16 m` step, `2` smooth passes + `3` chord-lift passes | Flattening terrain cells beneath `neonRoadSplines` *before* snapping will eliminate the steep ramp "pinches" noted in `README.md`. |
| **Rail Minimum Clearance** | `NeonHubTransit.cs` (`NeonRail` / `NeonHubValidator`) | `4.6 m` build / `4.4 m` spline post-lift / `3.5 m` validator floor | Keep validator floor at `3.5 m` (player hangs ~2.6 m below rail when ziplinining); `4.5 m` gives comfortable camera margin. |
