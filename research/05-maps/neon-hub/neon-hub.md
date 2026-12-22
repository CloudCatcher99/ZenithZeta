> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 8. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Neon Hub: The Glass Cascade (v2 Plan — 2 km Non-Ring Layout)

Design document for an independent alternative hub map for **ZenithZeta** (commissioned by **CCR_Project**).

- **Scene**: `Assets/_Project/Scenes/NeonHub.unity` (generated, never hand-edited)
- **Builder**: `Assets/_Project/Scripts/Editor/NeonHub/` → menu **ZenithZeta > Build Neon Hub**
- **Materials**: `Assets/_Project/Art/Materials/NeonHub/` (19-material anime cel-shaded Frutiger Aero / solarpunk palette)
- **Status**: Complete — All 5 passes built, combined, and verified in Play Mode (zero errors, zero `_Project` warnings)

---

## 1. Core Concept & Urban-Planning Philosophy

**Neon Hub ("The Glass Cascade")** is a **~2 km × 2 km** anime cel-shaded, Frutiger Aero / jazz-futurist solarpunk hill city built on **real-world topography and player-proven city-building principles** — with **zero concentric rings and zero hard ring roads**.

Instead of dropping grids onto flat land or wrapping a city in circular rings, Neon Hub is shaped **terrain-first** (the #1 rule of *Cities: Skylines*, *Minecraft* city builders, and real urban geography):

1. **Terrain & Chasm First**: Five asymmetric geological ridges surge gently toward the central summit (**Solstice Crown**, `+66 m` at `(0, +380)`). Slicing right across the heart of the city in a sweeping **S-curve (WSW → Centre → ENE)** is **The Prism Chasm** — a `130–170 m` wide, `-54 m` deep terraced crystal & ore quarry fissure that players **must cross** via multi-tiered bridges, monorail viaducts, open-air subway spans, cable cars, and parallel grind/zipline rails.
2. **Real 4-Tier Road Hierarchy — Curved Roads, NO Rings** (*Cities: Skylines* / *SimCity*):
   - **Curved Through-Arterials (`24–28 m`)** follow natural ridges and contours from Gate to Gate (with central medians and controlled junctions, never cluttered with tight driveway zoning).
   - **Broadway-Style Diagonal Avenue** (*New York City*) slices across shifted neighbourhood grids to create **Flatiron wedge buildings and triangular pocket plazas**.
   - **Spine-and-Rib Collectors (`16–18 m`)** branch organically off the arterials horizontally across slopes (so vehicles never climb sheer grades), feeding **shifted ward-level Local Streets (`12–14 m`)** inspired by **Tokyo's** historical wards and **Chongqing's** switchback hillside streets.
   - **Organic Perimeter**: Irregular coastal quays, terraced hill bluffs, and green ravine overlooks (inspired by **Toronto's ravine system** and **Valparaíso's amphitheatre hills**) — no circular ring road or ring canal.
3. **Chongqing Multi-Ground-Floor Layering ("The Ground Is a Myth")**:
   - On slopes, terraced ridges, and both walls of the Prism Chasm, buildings span **2 to 3 distinct street elevations**: e.g., a lower lane at `+12 m` enters Floor 1 (small shops, bars, stairs, *yokocho* alleys) while an upper road or skybridge at `+30 m` enters Floor 6 flush at street level.
   - Lower floors feel "underground" from the upper street yet open onto lively lower lanes and link directly into the **PATH Undercroft (`-12 m`)** and **Metro mezzanines (`-24 m`)** via lightwells, escalators, and stepped galleries — so the city reads as a **continuous layered stack**, not a flat surface with disconnected tunnels below.
4. **Signature Skybridges, Usable Rooftops & Tidy Designed Vegetation (Jewel Changi Landmark)**:
   - **Skybridges** are a defining silhouette across every district: plentiful walkable, grind+zipline-equipped, and grapple-friendly bridges linking towers at varied heights while preserving clear swing corridors (`≥ 18–24 m` under-clearance, `≥ 45–60 m` longitudinal spacing).
   - **Usable Rooftops**: Rooftops are active, linked spaces — gardens, cafés, half-courts, quiet tea shrines, and rail lines — connected by skybridges and exterior stairs so you can traverse whole districts across the roofscape.
   - **Curated, Tidy Vegetation**: Urban districts use crisp architectural greenery (street trees in planters, terrace beds, manicured green roofs, restrained hanging planters — never overgrown naturo-brutalism). The lushest greenery is concentrated into two standout landmarks — **The Jewel Conservatory Dome** (inspired by **Jewel Changi**: an indoor glass dome with a terraced forest valley and central waterfall) and **Canopy Commons (Grand Banyan Park)** — so they contrast vividly against the clean anime glass-and-plaster city.
5. **Density Gradient, Calm Nooks & Anime Cel-Shaded Palette (200+ FPS Budget)**:
   - Density steps smoothly from **Downtown Glass High-Rises** → **4–6 storey Mid-Rise Mixed-Use Buffers** (*zakkyo* towers, *shotengai* arcades, supermarkets) → **Terraced Solarpunk Homes & Gardens**.
   - Calm micro-nooks (NYC-style **pocket parks**, rooftop shrines, koi ponds, ravine benches, underground vinyl bars) sit within ~30 s of anywhere.
   - Crisp, sunlit anime cel-shaded colours (*Makoto Shinkai* sky-glass, *Jet Set Radio* / *Persona 5* Tokyo neon, *Slime Isekai / Tempest* vibrant warmth) distilled into **19 shared materials** so `StaticMeshCombiner` keeps combined draw calls low even at full 2 km scale.

---

## 2. Top-Down Layout Sketch (~2 km × 2 km, No Rings)

North (`+Z`) is at the top. Total span: **~1,960 m E–W (`x ∈ [-980, +980]`) × ~1,920 m N–S (`z ∈ [-580, +1,340]`)**.
Highest point: **Solstice Crown** at `(0, +380)`, **`y = +66 m`** (average grade from outer gates `~6.9%`, max drivable ramp `≤ 12%`).

```text
                                 N — GATE 3 (Conservatory Viaduct, z = +1,340)
                                                 │
                      .~~~~~ (Irregular North    │   (Curved North Spine Arterial)
                   .-'       Garden Bluffs)      │            ~~~~~.
                 .'   [GHT] Glasshouse Terraces  │ (M-A)            '-.
               .'     (Botanical Dome, Co-op Mkt │  North Gdn          '.   [FND] Foundry
              /        Terraced Solarpunk Homes) │  Station              \  & Smelter Rim
             /                                   │       (M-C)            \ (Ore Arch,
            /   [CAN] Canopy Commons             │      /  ~~~/~~~\~~~~~~~~\ Refinery,
           │    (GRAND BANYAN TREE, Koi Pond,    │     /  // THE PRISM CHASM\\  Quarry
W — GATE 2 ┼═════ Valparaíso Funicular, ═════════┼────┼──//  (Central Quarry  \\═══ GATE 4 — E
(x = -960) │     Canopy Fresh Market)  (M-B)     │   ┌┴──┴┐   Fissure -54m)   //   (x = +960)
           │          (Curved Crosstown Blvd)    │   │SOLSTICE CROWN (+66m)  //
           │                    \                │   │[PRISM SPIRE +240m]   //
            \                    \ (Broadway     │   │Solstice Plaza (Jazz //
             \   ~~~/~~~\~~~~~~~~~\ Diagonal)    │   └────┬──────────────//─┘
              \ //  PRISM CHASM    \\            │  [GRAND PRISM VIADUCT]  (M-B Open-Air
               //  (Terraced Quarry \\    [VJQ]  │  [Monorail Sky-Span]     Chasm Bridge)
              //    Bench & Rails)   \\  Velvet  │  [3-Rail Quarry Lines]
             /   [Pocket Plazas]      \\  Jazz   │            \             [HBM] Harborlight
            /                          \\ Qtr    │             \ (Broadway   Market & Quays
           '.    (M-C)                  \\(Yakuza│  [GTF]       \ Diagonal)  (Cranes, Canal
             '-.  SW Jazz Terminal       \\Alleys│  Gatefront    \            Bazaar, Wholesale
                '-.                       \\     │  Transit Hub   \           Supermarket)
                   '~~~ (Irregular SW     \\     │ (Monorail THRU  '.
                         Bluffs)           ~~~~~~┼  Tower) (M-A)    .' (Irregular East
                                                 │                   ~~~ Harbor Quay)
                                 S — GATE 1 (z = -580, x = 0)
                                                 │
                           [G1 Gate Road + S-Bend Tunnel (-760..-900)]
                                                 │ (ZoneStreamer, ramp to y = -6)
                                  SuburbZone (z = -960..-1,580)
```

### Vertical Layers (Cross-Section)

| Layer | Elevation (`Y`) | Contents |
|---|---:|---|
| **Sky-Ring & Spire** | `+145 m` to `+240 m` | Prism Spire Ward Beacon, Sky-Ring Launch Deck, 6 radial express zipline/grind lines, upper Pull Orbs |
| **Solstice Crown** | `+60 m` to `+66 m` | Prism Spire Guild Atrium (`NPC_01`, Tech Bench), Solstice Plaza (Jazz Stage, Amphitheatre, Reflecting Pool) |
| **Mid-City Ridges, Skybridges & Roofs** | `+18 m` to `+57 m` | 5 surging ridges, Chongqing multi-ground-floor blocks, signature skybridges, usable rooftops (cafés/gardens/courts/shrines), Grand Prism Viaduct (`+36 m`), Monorail Sky-Span (`+48 m`), Jewel Conservatory Dome, Grand Banyan (`+27..+95 m`) |
| **Lower Lanes, Terraces & Quays** | `0 m` to `+15 m` | Gate approaches (`0 m`), lower-level shop/bar lanes beneath upper streets, Harborlight quays, Gatefront Promenade, Broadway pocket plazas |
| **The Undercroft (PATH, L-1)** | `-12 m` | Toronto PATH-inspired concourse seamlessly linked to multi-ground-floor lower lanes, lightwells & stations; **4 underground jazz bars**, arcades, nooks |
| **Metro Network (L-2)** | `-24 m` | 3 colour-coded non-ring Metro lines (Cyan, Amber, Magenta), Central Concourse, **Chasm Vista open-air bridge (`-18 m`)** |
| **Prism Chasm Sump (Quarry)** | `-54 m` | Flooded turquoise crystal floor, stepped mining benches (`+15 / 0 / -18 / -36 m`), Haul Road, `ResourceNode` veins, Ore Gondola |

---

## 3. The Central Quarry Fissure: The Prism Chasm

Instead of an edge pit or a straight canyon, **The Prism Chasm** is a **1.8 km curved S-shaped central quarry fissure** slicing diagonally from WSW `(-940, +80)` → right past the southern flank of Solstice Crown `(0, +160)` → out to ENE `(+940, +580)`. Because it lies directly between **Gate 1 / Gatefront** and **Solstice Crown**, crossing the chasm is the defining traversal moment of the hub.

- **Stepped Mining Benches**: Both walls step down in `15–18 m` wide terraced benches (`+15 m`, `0 m`, `-18 m`, `-36 m`) down to the turquoise **Crystal Sump (`-54 m`)**, lined with **cliffside Hongyadong workhouses**, steel scaffolding, and illuminated mine adits connecting directly into the Undercroft and Metro.
- **Multi-Tier Crossings (Piltover/Zaun + Chongqing inspiration)**:
  1. **Grand Prism Viaduct (`+36 m`)**: Wide curved 4-lane vehicle + pedestrian bridge carrying the South–North Spine Arterial from Gatefront straight into Solstice Crown, with roadside stalls and twin grind/zipline parapet rails.
  2. **Monorail Sky-Span (`+48 m`)**: Curved glass viaduct carrying the Chongqing Monorail directly out of a south-rim tower across the chasm into a north-rim terrace tower.
  3. **Chasm Vista Metro Bridge (`-18 m`)**: Open-air cantilevered subway bridge with a glass station platform suspended over the glowing crystal sump.
  4. **East & West Road Bridges (`+24 m`)**: Carrying the Crosstown Contour Boulevard and Broadway Diagonal across the chasm flanks.
  5. **Pedestrian Skybridges & Zipline Cables (`+12 m`, `-6 m`, `-28 m`)**: Multiple cross-chasm movement lines at every depth.
- **Mining Economy & Speed Rails**:
  - **6 Parallel Quarry Express Rails** (upper tier at `+6 m`, lower tier at `-24 m`; 3 parallel rails per tier, `7 m` lateral transfer gap) sweeping the full curved length of the chasm — every rail is both **grindable and ziplinable**.
  - **The Chasm Plunge**: A continuous Sonic-style speed line dropping from Solstice Crown (`+66 m`) over the chasm lip down to `-48 m`.
  - **Drivable Switchback Haul Roads (`≤ 10%` grade)**: Sweeping curved truck roads descending the benches from both rims to the `-54 m` floor.
  - **Ore Conveyor Gondola (`TrainMover` + `MovingPlatform`)**: Rides a steep rail from the `-54 m` Crystal Sump up to the **Foundry Smelter Arch (`+42 m`)**.
  - **`ResourceNode` Veins**: Ore, Crystal, and Salvage nodes on every bench and inside mine adits, anchoring the resource-to-upgrade loop (mine in Chasm → refine at Foundry → spend at Prism Spire Tech Bench).

---

## 4. Road Hierarchy & Drivable Streets (No Rings)

Built directly on *Cities: Skylines* / *SimCity* road hierarchy + *New York / Tokyo / Chongqing* real street geometry:

| Tier | Width | Layout & Role | Real / Game Reference |
|---|---:|---|---|
| **1. Curved Through-Arterials** | `24–28 m` | **Grand Meridian Spine** (S Gate 1 → Grand Prism Viaduct → Spire → N Gate 3), **Crosstown Contour Blvd** (W Gate 2 → curved ridge → East Chasm Bridge → E Gate 4), **Broadway Diagonal** (SW Jazz → Harborlight → NE Foundry). Central medians, wide swing clearance between tall towers. | *Cities: Skylines* Arterials, NYC Broadway, Chongqing contour highways |
| **2. Spine-and-Rib Collectors** | `16–18 m` | Curved hillside roads branching off arterials horizontally along elevation contours (`≤ 10%` slope), meeting at T-junctions and small district roundabouts (never concentric rings). | *Cities: Skylines* Rib & Spine, Valparaíso *Avenida Alemania* |
| **3. Shifted Local Streets** | `12–14 m` | Drivable 2-lane neighbourhood streets arranged in **locally rotated ward grids** (each ward tilted 12–28° from its neighbour), framing mixed-use blocks and grocery corners. | Tokyo ward grids, *Minecraft* organic broken grids |
| **4. Quarry Haul Roads & Alleys** | `14 m` / `6 m` | Graded switchback haul roads down into the `-54 m` Prism Chasm + dense pedestrian *yokocho* alleys & *escalas* stairways cutting between curved local streets so foot/parkour travel beats driving. | Tokyo *yokocho*, Valparaíso *escalas*, *Cities: Skylines* pedestrian shortcuts |

---

## 5. Districts (8 Organic Blended Neighbourhoods, No Pie Slices)

Districts follow terrain ridges and the Prism Chasm rather than geometric wedges, with mid-rise transition buffers and shared anime architectural accents across borders. Every residential area has a clearly signed **Supermarket / Fresh Grocery** within `≤ 150 m`.

| # | District | Position | Elevation | Identity & Density Gradient | Calm Nooks | Grocery / Market |
|---|---|---|---:|---|---|---|
| 1 | **Solstice Crown** | Centre `(0, +380)` | `+60..+66 m` | Civic summit: Prism Spire, Solstice Plaza (cultural square, jazz stage, amphitheatre), Guild Hall, glass sky-decks | Reflecting Pool & Sky-Garden | Crown Corner Mart |
| 2 | **Gatefront Promenade** | South `(0, -240)` | `0..+30 m` | Grand arrival corridor from Gate 1, wide swing avenues, **Gatefront Transit Hub** (monorail through tower), *shotengai* | Station Roof Garden + Broadway Pocket Park | **Gatefront Supermart** |
| 3 | **Velvet Jazz Quarter** | SW `(-380, -140)` | `+6..+39 m` | Dense *Yakuza 0* / *Persona 5* neon alleys, *gado-shita* under-track bars, multi-tenant *zakkyo* towers with exterior stairs | Alley Rooftop Shrine + Pocket Park | **Velvet Fresh Grocer** |
| 4 | **Canopy Commons** | West `(-560, +360)` | `+9..+42 m` | Lush solarpunk terraces around the **Grand Banyan Tree**, Valparaíso inclined funicular, Toronto-style green ravine | **Banyan Koi Pond & Tea Pavilion** | **Canopy Fresh Market** |
| 5 | **Glasshouse Terraces** | NW–N `(-180, +940)` | `+6..+45 m` | Home of the **Jewel Conservatory Dome** (indoor forest valley + waterfall), stepped sunlit apartments, manicured terrace planters, skybridges | **Jewel Forest Valley** + North Bluff Bench | **Solarpunk Co-op Supermart** |
| 6 | **The Prism Chasm (Quarry)** | Central S-Curve | `-54..+24 m` | Terraced open-pit crystal & ore fissure, cliffside scaffolding, 6 parallel speed rails, Haul Roads, Ore Gondola | **Chasm Rim Overlook Decks (×2)** | Chasm Canteen |
| 7 | **Foundry & Smelter Rim** | NE `(+520, +820)` | `+15..+48 m` | Piltover/Tempest magitech workshops, towering Ore Smelter Arch, Assay Exchange, mid-rise worker housing | Terraced Sky-Courtyard | **Foundry Fresh Mart** |
| 8 | **Harborlight Market** | E–SE `(+540, -140)` | `0..+36 m` | Irregular canal/harborfront bazaar, cargo gantry cranes (grapple playground), Broadway diagonal wedge plazas, night stalls | **Waterfront Pier & Lantern Boardwalk** | **Harbor Wholesale Supermarket** |

---

## 6. Landmark Hierarchy (Lynch's Wayfinding)

1. **Primary Compass (Visible from everywhere in the 2 km city)**:
   - **The Prism Spire** `(0, +66..+240, +380)` — Sunlit glass-and-gold tower with glowing cyan Aether Condenser core. Gameplay roles: (a) Ward Beacon holding back the miasma, (b) Guild Atrium (`NPC_01` + Tech Bench for permanent upgrades), (c) **Vertical Launch Hub** with primary **Pull Orb** on the south glass facade (`+92 m`) + ascending Pull Orbs up to the `+145 m` Sky-Ring launching 6 radial express rails, (d) **Grand Glass Drop-Shaft** into Central Concourse Metro (`-24 m`).
2. **Secondary District Landmarks (Each visible from ≥ 2 neighbours)**:
   - **Grand Prism Viaduct & Monorail Sky-Span** `(0, +36/+48, +160)` — Iconic double-deck crossing over the central quarry fissure directly in front of the Spire.
   - **The Grand Banyan Tree** `(-420, +27..+95, +340)` — Colossal `68 m` solarpunk tree in Canopy Commons with walkable & grindable spiraling branch walkways, grapple anchors on outer boughs, koi pond below, and a hidden treehouse nook.
   - **Gatefront Transit Hub** `(0, +15..+78, -260)` — `63 m` mixed-use tower with the **Chongqing Monorail punching straight through its 4th–6th floors**, framing the Spire behind it on arrival from Gate 1.
   - **Solstice Jazz Amphitheatre** `(-30, +66, +310)` — Open-air cultural town square (`110 × 85 m`) with festival jazz stage, stepped amphitheatre, reflecting pool, and overhead lantern grapple cables.
   - **Foundry Smelter Arch** `(+480, +36..+105, +680)` — Towering gold-steel arch crowning the NE quarry lip where the Ore Conveyor Gondola unloads.
   - **The Jewel Conservatory Dome** `(-160, +30..+88, +880)` — Monumental **Jewel Changi-inspired** faceted cyan glass dome crowning Glasshouse Terraces: encloses a lush **terraced indoor forest valley**, a **central cascading waterfall** pouring through a roof oculus into a glowing turquoise pool, spiraling walkable canopy walkways, indoor grind/zipline rails, and the **Chongqing Monorail gliding directly through the glass dome**!
   - **Harborlight Crane Array** `(+660, +6..+74, -180)` — Three tall anime-gold gantry cranes cantilevered over the irregular east quay, rigged with sky-rails and grapple anchors.
   - **Canopy Funicular Tower** `(-640, +6..+45, +240)` — Valparaíso-style inclined glass railway (`TrainMover` + `MovingPlatform`).

---

## 7. Rail, Grapple & Transit Network (Every Rail = Grind + Zipline, Zero Rings)

### Engineering Invariant: 100% Dual-Mode Rails
Every single `Rail` built in Neon Hub uses the standard bidirectional `Rail` component (grind on top + zipline underneath) and is placed with **`≥ 3.5 m` unobstructed under-clearance** along all elevated/hanging spans so players can smoothly switch between grinding on top and ziplinining underneath anywhere in the city.

### A. Elevated Transit & Speed Lines
- **The Chongqing Monorail (Non-Ring Figure-8 / S-Corridor Shuttle)**: Instead of a circular ring, a sweeping **2.6 km S-curved crosstown & chasm transit line** (`+20 m` to `+54 m`) running from **Gatefront Transit Hub** → punching **through 5 buildings** (Velvet Jazz Arcade, South Rim Tower, Spire Terrace Tower, Foundry Loft, Conservatory Station) → crossing the Prism Chasm on the **Monorail Sky-Span (`+48 m`)** → turning back cleanly on elevated turnback viaducts, with **3 animated `TrainMover` trains** (`MovingPlatform` roofs) and vibrant *gado-shita* under-track bar strips beneath its pillars.
- **4 Radial Sonic-Style Express Lines**:
  - **South Gate Express**: Continuous high-speed rail chain from **Gate 1 (`z = -580`)** → through Gatefront Transit Hub → over the Grand Prism Viaduct → straight into **Solstice Plaza (`+66 m`)**.
  - **West Canopy Glide**: Spire Sky-Ring (`+145 m`) → Grand Banyan boughs → Canopy Funicular → Gate 2.
  - **East Harbor & Foundry Run**: Spire Sky-Ring → Foundry Smelter Arch → Harborlight Crane Array → Gate 4.
  - **North Conservatory Run**: Spire Sky-Ring → Glasshouse Terraces → Botanical Dome → Gate 3.
- **6 Parallel Quarry Express Rails + Chasm Plunge**: Two tiers of 3 parallel rails (`7 m` lateral transfer gap) sweeping the full curved central quarry chasm, plus a plunging speed line from Solstice Crown to `-48 m`.
- **Signature Skybridge Network & Usable Rooftops**:
  - **25+ Walkable Skybridges** spanning avenues, alleys, and chasm edges at varied elevations (`+12 m` to `+54 m` above local streets), including glass concourse bridges, planted sky-walks, and double-deck crossings. Every bridge carries grind+zipline parapet rails and underside grapple anchors, while maintaining **`≥ 18–24 m` vertical clearance** and **`≥ 45–60 m` spacing** along major swing avenues so swinging stays wide open.
  - **Linked Living Rooftops**: Tower and mid-rise roofs host **rooftop gardens, cafés, half-courts, quiet tea shrines, and skatepark rail lines**, tied together by skybridges and exterior *zakkyo* stairs into a continuous elevated playground.
- **Chongqing Multi-Ground-Floor Connectors**:
  - Sloped-ridge and chasm-wall buildings feature **2–3 stacked ground-floor entrances** (e.g., Floor 1 on a `+12 m` shop/bar alley, Floor 6 on a `+30 m` arterial or skybridge), with open stairwells, escalators, and lightwells dropping straight into the **PATH Undercroft (`-12 m`)** and **Metro stations (`-24 m`)**.
- **Local Skatepark Rail Loops**: 2–3 interwoven rooftop/awning/bridge rail loops per district (`6–10 m` transfer gaps), inspired by *Jet Set Radio Future*, *Bomb Rush Cyberfunk*, and *Sunset Overdrive*.

### B. Subways (Non-Ring) & PATH Undercroft — Unmistakably Easy to Find
Every subway entrance sits on an arterial/collector corner under a **28 m glowing Glass Transit Pylon** (colour-coded to its line) with a wide skylight canopy, a walkable sloped escalator ramp, AND a vertical **Lift Pull Orb** shaft.

| Line | Colour | Level | Non-Ring Route & Stations |
|---|---|---:|---|
| **Line A (Meridian Spine)** | Cyan | `-24 m` | Gate 1 ↔ Gatefront ↔ **Chasm Vista (open-air bridge, `-18 m`)** ↔ **Central Concourse (under Spire)** ↔ Glasshouse North ↔ Gate 3 |
| **Line B (Crosstown)** | Amber | `-24 m` | Gate 2 Canopy ↔ Velvet Hollow ↔ **Central Concourse** ↔ Foundry Rim ↔ Gate 4 |
| **Line C (Chasm Diagonal)** | Magenta | `-24 m` | SW Jazz Terminal ↔ Harborlight Pier ↔ **Chasm Vista** ↔ Quarry Smelter ↔ NE Conservatory |

- **The Undercroft (Toronto PATH-inspired, `y = -12 m`)**: Linked subterranean pedestrian concourses connecting subway mezzanines, tower basements, and street alley stairways (marked by warm amber lantern arches). Houses **4 Underground Jazz/Izakaya Bars** (*Blue Note Vault*, *Bassline Cellar*, *Lantern Taproom*, *Sunken Vinyl*), underground shops, tech workshops, and quiet shrine grottos with looping `8 m × 6 m` corridors (zero dead ends).

---

## 8. Metrics Table (Grounded in `MovementSettings.cs` & City Guide)

| Metric | Value | Why (Movement, Urbanism & Perf) |
|---|---:|---|
| City span (E–W × N–S) | `~1,960 m × ~1,920 m` (~2 km) | Full 2 km scale; south edge at `z = -580` aligns seamlessly with `SuburbZone` (`z = -960`) |
| Crown centre & height | `(0, +380)` at `+66 m` | Central highest point; gentle `~6.9%` average grade (`runSpeed = 14`, `sprintSpeed = 22 m/s`) |
| Max drivable ramp slope | `≤ 12%` (`~6.8°`) | Smooth driving & sprinting city-wide; well below `maxSlopeAngle = 50°` |
| Central Quarry Chasm | `130–170 m` W, `-54 m` deep | Major central obstacle you cross on viaducts, rails, monorail & open-air metro |
| Platform height snap | `3 m` (`3–9 m` roof deltas) | Organic stepped terraces; no flat neighbouring roofs (G12) |
| Arterial / Collector / Local width | `24–28 m` / `16–18 m` / `12–14 m` | Real *Cities: Skylines* road hierarchy + generous swing clearance between tall towers |
| Grapple anchor spacing | `30–40 m` | Comfortably inside `grappleRange = 75 m` for continuous swing chains |
| Rail under-clearance & transfer gap | `≥ 3.5 m` clear / `7 m` parallel | Guarantees **every rail** works as both grind + zipline; `6–10 m` lateral transfer gap |
| Skybridge swing clearance | `≥ 18–24 m` H / `≥ 45–60 m` apart | Plentiful signature skybridges while keeping swing avenues completely unobstructed |
| Multi-ground-floor span | `2–3` street levels (`12–18 m` Δ) | Chongqing-style hillside & chasm buildings with stacked shop/bar lanes linked to Undercroft |
| Grocery reach | `≤ 150 m` | Every residential area has a signed supermarket/grocery nearby (6 total) |
| Calm nook reach | `≤ 30 s` walk | 10+ calm nooks (pocket parks, koi pond, shrines, ravine benches, waterfront pier) |
| Anime cel-shaded palette | `19` shared materials | Keeps `StaticMeshCombiner` chunks compact even at 2 km scale (target **200+ fps**) |
| Kill height (`PlayerRespawn`) | `-85 m` | Safely below Prism Chasm Sump (`-54 m`) |

---

## 9. Requirements Coverage Checklist

| Requirement | How Neon Hub Solves It |
|---|---|
| Scale ~2 km across | `1,960 m × 1,920 m` organic non-ring plateau centred at `(0, +380)`, South Gate 1 at `z = -580` |
| Major central quarry fissure you cross | **The Prism Chasm**: curved `1.8 km` central stepped quarry (`130–170 m` W, `-54 m` deep) crossed by Grand Prism Viaduct, Monorail Sky-Span, Chasm Vista Metro Bridge, and 6 parallel speed rails |
| Avoid hard ring layouts (curved roads OK, no rings) | Zero ring roads, zero ring canals, zero ring metro; uses 4-tier *Cities: Skylines* curved arterials, Spine-and-Rib collectors, NYC Broadway diagonal, and Tokyo shifted ward grids |
| Every rail = grind + zipline | 100% of rails use bidirectional dual-mode `Rail` with `≥ 3.5 m` under-clearance |
| Calm nooks | 10+ nooks: Broadway pocket parks, Banyan Koi Pond, Solstice Reflecting Pool, 3 rooftop shrines, 2 chasm rim overlooks, Harborlight pier, Conservatory courtyard, 4 underground lounges |
| Drivable streets city-wide | Connected `≤ 12%` road hierarchy reaching every district, terrace, and quarry floor (`-54 m` switchback haul roads) |
| Anime cel-shaded palette | 19 vibrant Frutiger Aero / anime cel-shaded materials (sunlit alabaster, cerulean sky-glass, coral roofs, emerald foliage, turquoise water, gold trim, vivid jazz neon) |
| Chongqing multi-ground-floor buildings | Sloped & chasm-wall buildings have street-level entrances on 2–3 floors (lower shop/bar lanes + upper roads/skybridges) linked directly into the Undercroft & Metro stations |
| Signature skybridges, usable rooftops & tidy vegetation | 25+ walkable/grindable/grapple-friendly skybridges (with clear swing corridors), usable linked rooftops (gardens, cafés, courts, shrines), clean architectural planters/trees city-wide, and concentrated lush greenery in the **Jewel Conservatory Dome** (indoor forest valley + waterfall) & **Canopy Commons** |
| Central tower purpose + Pull Orb + open square + huge tree | **Prism Spire** (Ward Beacon + Guild Hall + Tech Bench + Sky-Ring Launch Hub with south-face Pull Orb + Metro Drop-Shaft), **Solstice Plaza** (Jazz Stage & Amphitheatre), **Grand Banyan Tree** (`68 m`) |
| Subways + linked underground chambers, easy to find | 3 non-ring colour-coded Metro lines (`-24 m`) + Toronto PATH-style Undercroft (`-12 m`) with 4 jazz bars; every entrance marked by a `28 m` glowing Transit Pylon + ramp + Lift Pull Orb |
| Residential groceries + South Gate 1 → SuburbZone | 6 signed supermarkets/groceries (`≤ 150 m` reach); Gate 1 (`z = -580`) connects to `SuburbZone` (`z = -960, y = -6`) via `ZoneStreamer`, S-bend tunnel, shutter & Neon Hub skyline proxy |
| 1080p60 (target ~200 fps) on RTX A3000 6 GB, no z-fighting | 19-material palette + `ZFightFixer.Fix` + `StaticMeshCombiner.Combine` + lean colliders |

---

## 10. Implementation Plan (5 Incremental Passes)

Strictly **new files only** under `Assets/_Project/Scripts/Editor/NeonHub/` (`NeonHubPlan.cs`, `NeonHubMaterials.cs`, `NeonHubBuilder.cs`, `NeonHubQuarry.cs`, `NeonHubTransit.cs`, `NeonHubLandmarks.cs`, `NeonHubGate1.cs`), compiled after each pass:

1. **Pass 1 — Terrain, 5 Surging Ridges, Central Prism Chasm & Anime Materials**: 19 anime cel-shaded materials, seeded `NeonHubPlan` data model (~2 km irregular footprint, zero rings), 5 ridges rising to Solstice Crown (`+66 m`), curved central Prism Chasm benches (`+15` to `-54 m`), player/camera/HUD/sun/volume scaffold, menu `ZenithZeta/Build Neon Hub`.
2. **Pass 2 — Non-Ring Road Hierarchy, Bridges, Subways, PATH Undercroft & Gate 1**: Curved Spine/Crosstown/Broadway arterials, Spine-and-Rib collectors, shifted local ward streets, Quarry Switchback Haul Roads, Grand Prism Viaduct & chasm bridges, 3 non-ring Metro lines (`-24 m`) with `28 m` Transit Pylons & Lift Orbs + Chasm Vista open-air bridge, PATH Undercroft (`-12 m`) with 4 jazz bars, Gate 1 (`ZoneStreamer` + S-bend tunnel + Neon Hub proxy) + Gates 2–4.
3. **Pass 3 — Landmarks, Multi-Ground-Floor Districts, Skybridges, Rooftops, Groceries & Calm Nooks**: Prism Spire, Solstice Plaza, **Jewel Conservatory Dome (indoor forest valley + waterfall)**, Grand Banyan Tree & Koi Pond, Gatefront Transit Hub (with monorail bore), Foundry Smelter Arch, Harborlight Cranes, Canopy Funicular Tower, Chongqing multi-ground-floor hillside/chasm buildings linked to the Undercroft, **25+ signature skybridges**, usable rooftop gardens/cafés/courts/shrines, density-gradient districts, *zakkyo* towers, 6 signed groceries, tidy street planters, and 10+ calm nooks.
4. **Pass 4 — Dual-Mode Rails, Trains, Funicular, Gondola, Grapple & Pull Orbs**: Chongqing Monorail (through 5 buildings + 3 `TrainMover` trains), 4 radial Sonic speed lines (including South Gate Express from Gate 1 to Solstice Plaza), 6 parallel Quarry Express rails + Chasm Plunge, Ore Gondola, Canopy Funicular, local skatepark loops (all with `≥ 3.5 m` zipline clearance), Spire/shaft Pull Orbs, and `30–40 m` grapple network.
5. **Pass 5 — Props, ResourceNodes, ZFightFixer, StaticMeshCombiner & Verification**: *Gado-shita* stalls, signage clusters, streetlamps, pocket-park benches/trees, parked shuttles, `ResourceNode` veins, `NpcMarker`s, `ZFightFixer.Fix`, `StaticMeshCombiner.Combine`, SVG top-down export (`Temp/neon-hub-plan.svg`), zero-warning compile check, and traversal + perf readout.

---

## 11. Sources & Inspiration

- **Project Docs**: `AGENTS.md`, `docs/hub-two-cones.md`, `docs/suburb-zone.md`, `docs/performance.md`, and `CloudCatcher99/ZenithZeta` (`docs/hub/city-building-guide.md`, rules G0.1–G0.15 & G12).
- **City-Building Game Guides & Player Methodologies**:
  - ***Cities: Skylines* & *SimCity* Community Guides** (road hierarchy: Highway → Arterial → Collector → Local; "One Job" rule; Spine-and-Rib curved contour roads; roundabouts at collector junctions; pedestrian paths cutting across curved road loops; never zoning heavy commercial directly on arterials).
  - ***Minecraft* Realistic City-Building Guides** ("River/Coast/Terrain First" rule; retaining walls & stepped hillside buildings; "Missing Middle" density gradient from downtown core → mid-rise buffer → outer gardens; T-junction focal landmarks; shared anchor palettes for district blending; mixed-era architectural layering).
- **Real High-Density Cities & Urban Surveys**:
  - **Chongqing, China**: Liziba monorail-through-tower transit, Kuixinglou & Hongyadong multi-ground-floor buildings (multiple street-level entrances on different floors), sweeping river-gorge viaducts, contour switchback roads.
  - **Singapore (Jewel Changi)**: Monumental indoor faceted glass dome housing a terraced forest valley, central cascading waterfall, walkable sky-trails, and an indoor transit viaduct — concentrating lush greenery as a dramatic landmark contrasting clean urban architecture.
  - **Tokyo, Japan**: Shifted historical ward grids meeting major transit spines, Shibuya/Shinjuku station-as-city, *gado-shita* under-track bar strips, narrow *yokocho* alleys, multi-tenant *zakkyo* towers.
  - **Toronto, Canada**: **PATH** (30 km subterranean pedestrian network linking transit hubs, plazas, and towers) and the **Toronto Ravine System** (deep green valleys weaving through dense urban districts, bridged by major viaducts like Bloor Viaduct).
  - **New York City, USA**: **Broadway diagonal** cutting across orthogonal grids to create Flatiron wedge buildings and triangular pedestrian plazas (Times/Herald Square), plus **pocket parks** (Paley Park) tucked between dense high-rises.
  - **Valparaíso, Chile**: Amphitheatre terraced hills (*Los Cerros*), counterbalanced inclined funiculars (*ascensores*), pedestrian *escalas*, and view *miradores*.
  - **Kevin Lynch** (*The Image of the City*, 1960) & **Jane Jacobs** (*The Death and Life of Great American Cities*, 1961).
- **Fantasy, Anime & Traversal-Game References**:
  - ***Piltover & Zaun* (*Arcane* / *League of Legends*)**: Monumental multi-tier Progress Bridge spanning a deep vertical chasm, sunlit white-and-gold upper tiers above glowing chasm scaffolding and vertical lifts.
  - ***Tempest* (*That Time I Got Reincarnated as a Slime*)**: Vibrant, warm, cooperative fantasy-modern hub town anchored by a welcoming central plaza, lively markets, and harmonious multi-zone urbanism.
  - ***Jet Set Radio Future*, *Bomb Rush Cyberfunk*, *Sunset Overdrive*, *Marvel's Spider-Man*, *Mirror's Edge Catalyst*, *Yakuza 0***: Continuous momentum loops, dual-mode rail snapping, multi-tiered skatepark fall-safety, swing-metric avenue widths, and compact high-density neighbourhood life.

---

## 12. Build & Performance Metrics *(verified in Unity 6.7 Editor, 2026-12-18)*

| Metric | Measured Value |
|---|---|
| Build time (`ZenithZeta > Build Neon Hub`) | **`5,977 ms`** (~6.0 s) |
| Pre-combine static renderers | **`11,750`** (target 8–12k) |
| Static combine output | **`11,472` renderers + `39` rails → `2,377` chunks (`230` detail)** |
| Post-combine scene renderers (`NeonHub` root) | **`2,655`** |
| Z-fighting faces fixed (`ZFightFixer`) | **`9,838`** |
| Automated terrain/clearance validation (`NeonHubValidator`) | **`TOTAL = 0`** (`roads=0, rails=0, metro=0, bldgsOnRoads=0`) |
| Geometry & Gameplay counts | `1,087` terrain cells, `756` towers (`40–150 m` near Crown & Chasm), `221` tower-spanning skybridges, `39` dual-mode rails (`39/39` grind + zipline, `≥ 3.5 m` clearance), `130` grapple points (`31` Pull Orbs + `99` anchors), `5` animated `TrainMover` trains/funicular/gondola, `24` `ResourceNode`s, `10` `NpcMarker`s |
| Editor FPS (Crown spawn `(0, 67.15, 328)`) | **`132.5 fps` (`7.55 ms`)** in Editor Play Mode *(with `2,377` combined chunks vs Hub v3's `4,105` chunks)* |
| Console errors / `_Project` warnings | **`0` errors / `0` `_Project` warnings** |
| Top-down SVG & MCP verification shots | `Temp/neon-hub-plan.svg`, `Temp/NeonHubShots/01_crown_1.png`, `02_gatefront_1.png`, `03_chasm_1.png`, `04_street_1.png` |
