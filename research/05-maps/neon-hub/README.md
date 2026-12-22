> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 8. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Neon Hub: The Glass Cascade (Gemini Prototype)

**Neon Hub** is an independent, parallel greybox hub prototype for **ZenithZeta** commissioned by **CCR_Project**, built alongside Hub v3 (`HubSlice`) without modifying any shared runtime or Hub v3 files. It is designed to be reviewed, iterated on, and merged with Hub v3's strongest ideas later.

For the full layout concept, ASCII map, district roster, and metrics table, see [`docs/neon-hub.md`](neon-hub.md).
For urban-planning sources and references, see [`research.md`](research.md).
For requirement traceability, rejected alternatives, and tuning knobs, see [`decisions.md`](decisions.md).

---

## 1. How to Build & Play

1. Open the Unity project (`Unity 6.7`, URP `17.7` Forward+).
2. Run **ZenithZeta > Build Neon Hub** from the top menu bar.
   - Generates `Assets/_Project/Scenes/NeonHub.unity` (gitignored like `HubSlice.unity`), runs `NeonHubValidator`, `ZFightFixer`, and `StaticMeshCombiner`, and writes a top-down vector map to `Temp/neon-hub-plan.svg`.
3. Press **Play** (spawn is on Solstice Plaza at `(0, 67.15, 328)` facing the Prism Spire and its primary Pull Orb `37.4 m` ahead).
4. Optional: build **ZenithZeta > Build Suburb Zone** first if you want to run south out of **Gate 1** (`z = -580`) and stream `SuburbZone.unity` additively via `ZoneStreamer`.

---

## 2. File Map

All Neon Hub code is additive (`partial class MovementCourseBuilder`) and lives strictly under `Assets/_Project/Scripts/Editor/NeonHub/` with its 19-material palette under `Assets/_Project/Art/Materials/NeonHub/`:

| File | Responsibility |
|---|---|
| `NeonHubMaterials.cs` | Creates/updates the 19-material anime cel-shaded Frutiger Aero / solarpunk / jazz palette (`NH_*`) in `Art/Materials/NeonHub/`. |
| `NeonHubPlan.cs` | Seeded pure-data layout (~2 km × 2 km irregular non-ring plateau centred at `(0, +380)` / `+66 m`, 5 surging ridges, curved central **Prism Chasm** quarry down to `-54 m`, 8 warped-Voronoi districts, 7 landmark sites). |
| `NeonHubBuilder.cs` | `ZenithZeta > Build Neon Hub` menu item; builds ocean/perimeter, stepped terrain cells, Prism Chasm mining benches, orchestrates all passes, spawns self-contained player/camera/HUD/checkpoints, runs `ValidateNeonHub`, `ZFightFixer`, and `StaticMeshCombiner`. |
| `NeonHubRoads.cs` | Non-ring 4-tier road hierarchy (curved through-arterials, Broadway diagonal, Spine-and-Rib collectors, Quarry Floor Haul Road, 4 chasm road viaducts) sampled every `16 m` with chord-lift clamping and retaining skirts. Registers `neonRoadSplines` and `NeonSurfaceY`. |
| `NeonHubUnderground.cs` | 3 non-ring colour-coded Metro lines (`-24 m`: Cyan Spine, Amber Crosstown, Magenta Chasm Diagonal), planned open-air **Chasm Vista** & chasm Metro bridges, `28 m` glowing Transit Pylons + Lift Pull Orbs, and the Toronto PATH-inspired **Undercroft** (`-12 m`) with 4 underground jazz bars. |
| `NeonHubGate1.cs` | Gate 1 (`ZoneStreamer`, S-bend tunnel `-760..-900`, shutter, ramp to `SuburbZone` at `z = -960, y = -6`, and a Neon Hub skyline stand-in) built at scene root, plus Gates 2–4 (`ZoneGate`). |
| `NeonHubLandmarks.cs` | All 7 signature landmarks: **Prism Spire & Solstice Plaza** (Guild Atrium, Tech Bench, Metro Drop-Shaft, Sky-Ring, Jazz Stage, Reflecting Pool), **Jewel Conservatory Dome** (indoor forest valley + central waterfall), **Grand Banyan Tree & Koi Pond**, **Gatefront Transit Hub** (Liziba monorail bore), **Foundry Smelter Arch**, **Harborlight Cranes**, and **Canopy Funicular**. |
| `NeonHubDistricts.cs` | Dense urban lot infill (`48 m` pitch, `40–150 m` mid/high-rises near Crown & chasm), Chongqing multi-ground-floor sloped & cliff buildings, `221` tower-spanning signature skybridges, usable rooftops (gardens/cafés/courts/shrines), 6 signed groceries, and 5 pocket parks/overlooks. |
| `NeonHubTransit.cs` | 100% dual-mode (grind + zipline) rails resampled every `16 m` with post-Catmull-Rom clearance guarantee (`≥ 3.5 m`): Chongqing Monorail (3 `TrainMover` trains), 4 radial Sonic speed lines, 6 parallel Quarry Express rails + Chasm Plunge, Ore Conveyor Gondola, Canopy Funicular, local rooftop skate loops, Spire Pull Orbs, and `30–40 m` grapple network. |
| `NeonHubProps.cs` | Tidy designed street trees in planters, streetlamps, Solstice Plaza stalls, parked shuttles, `24` minable `ResourceNode` veins in the Prism Chasm, `10` `NpcMarker`s, and `Temp/neon-hub-plan.svg` export. |
| `NeonHubValidator.cs` | Automated Editor validation pass auditing roads vs terrain, rails vs terrain/roads (`≥ 3.5 m`), buried Metro vs terrain/chasm, and buildings vs road corridors. |

---

## 3. Final Metrics & Validator Results

Measured in Unity `6.7` Editor (`2026-12-18`) on `Assets/_Project/Scenes/NeonHub.unity`:

| Metric | Value |
|---|---|
| Build time (`ZenithZeta > Build Neon Hub`) | **`5,977 ms`** (~6.0 s) |
| Pre-combine static renderers | **`11,750`** |
| Static combine output | **`11,472` renderers + `39` rails → `2,377` chunks (`230` detail)** |
| Post-combine scene renderers (`NeonHub` root) | **`2,655`** |
| Z-fighting faces fixed (`ZFightFixer`) | **`9,838`** |
| `NeonHubValidator` intersections | **`TOTAL = 0`** (`roads=0, rails=0, metro=0, bldgsOnRoads=0`) |
| Geometry & gameplay inventory | `1,087` terrain cells, `756` towers (`40–150 m` downtown/chasm), `221` skybridges, `39` dual-mode rails (`39/39` grind + zipline), `130` grapple points (`31` Pull Orbs + `99` anchors), `5` animated `TrainMover`s, `24` `ResourceNode`s, `10` `NpcMarker`s |
| Editor Play-Mode FPS (Crown spawn) | **`132.5 fps` (`7.55 ms`)**, grounded = `true`, `0` console errors, `0` `_Project` warnings |

### Inspection Screenshots

The four screenshots (crown, gatefront, chasm, street) are in the ZenithZeta_Alpha repo, branch `gemini/neon-hub`, under
`docs/neon-hub/screenshots/`. They are stored in Git LFS, so they could not be copied here.

---

## 4. Known Issues & Next Polish Items

1. **Gatefront Transit Hub ("airport-like" block) & Meridian road interface**: In `02_gatefront.png`, Gatefront Transit Hub straddles the Meridian Spine with a wide glass podium/bridge cap that reads somewhat like an airport terminal, and the asphalt Meridian Spine runs directly underneath its lower deck. Future pass: break the podium into narrower street-fronting *shotengai* towers with a dramatic arched portal and cleaner lateral clearances around the roadway.
2. **Roads pinching up at steep terrace transitions**: Because the terrain uses `48 m` stepped `3 m` blocks and `BuildSampledRoad` applies an upward-only chord-lift pass to guarantee `0` terrain clipping, a few steep ridge transitions (visible on the Meridian arrival ramp at Solstice Crown in `01_crown.png` and along `Crosstown_East`) pinch upward into crisp ramp knuckles rather than smoothly graded curves. Future pass: smooth the underlying terrain cells beneath registered road splines before snapping, or blend road elevation over a wider `32–48 m` grade window.
3. **Urban density still lighter than final target in mid/outer blocks**: While pre-combine renderers hit `11,750` with `756` towers, the `48 m` lot pitch plus wide arterial exclusion margins still leaves noticeable open sandstone pads between blocks at street level (`04_street.png`). Tightening mid-city infill to `32–36 m` lots with smaller `12–14 m` local collector streets, ground-floor shopfronts, and tighter *yokocho* alleys will bring street-level density closer to *Yakuza 0* / Tokyo while staying inside the `2,500–3,000` combined-chunk budget.
