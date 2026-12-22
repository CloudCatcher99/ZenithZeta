> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 8. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Neon Hub: Urban Planning, Real-City & Traversal Research

Research notes compiled for the **Neon Hub: The Glass Cascade** prototype (commissioned by **CCR_Project**). Every source below is mapped directly to the architectural or gameplay decision it drove in `Assets/_Project/Scripts/Editor/NeonHub/`.

---

## 1. Real High-Density Cities & Urban Surveys

### Chongqing, China — "The Ground Is a Myth"
- **Urban observations**: Built on steep mountain peninsulas at the Yangtze/Jialing confluence, Chongqing's **Liziba Station** runs an elevated monorail straight through floors 6–8 of a residential tower; **Kuixinglou** and **Hongyadong** feature buildings whose Floor 1 opens onto a lower riverside lane while Floor 6–11 opens flush onto an upper plaza or road; contour-hugging switchback roads and multi-level river-gorge viaducts stack transit vertically.
- **How it fed into Neon Hub**:
  - **Gatefront Transit Hub** (`NeonHubLandmarks.cs`): Liziba-style 63 m tower with an open monorail bore (`y = +38..+50 m`) punching straight through floors 4–6.
  - **Multi-Ground-Floor Buildings** (`NeonHubDistricts.cs`): Sloped-ridge buildings and Prism Chasm cliff blocks spawn recessed lower-lane awnings/shopfronts at `lowY` while opening flush onto upper streets/skybridges at `groundY`.
  - **Layered Prism Chasm Crossings** (`NeonHubRoads.cs`, `NeonHubUnderground.cs`, `NeonHubTransit.cs`): Road viaduct (`+36 m`), Monorail Sky-Span (`+48 m`), Chasm Vista open-air Metro bridge (`-18 m`), and parallel Quarry Express rails stacked across the same chasm.

### Tokyo, Japan — Shifted Wards, *Gado-Shita* & *Zakkyo* Towers
- **Urban observations**: Tokyo's districts (Shibuya, Shinjuku, Yurakucho) never conform to one rigid grid; historical ward grids meet curved transit corridors at skewed angles. Elevated rail viaducts host vibrant ***gado-shita*** under-track bars/ramen stalls, while narrow ***zakkyo*** multi-tenant towers stack distinct vertical signage and businesses above narrow *yokocho* alleys.
- **How it fed into Neon Hub**:
  - **Shifted Ward Grids** (`NeonHubDistricts.cs`): Each organic district tilts its building orientation (`-18°` to `+22°`) relative to neighbours instead of aligning to one global grid.
  - ***Gado-Shita* Under-Track Stalls** (`NeonHubTransit.cs`): Cedar ramen/bar stalls with warm amber lanterns tucked directly beneath dry Chongqing Monorail piers.
  - ***Zakkyo* Vertical Neon Signage** (`NeonHubDistricts.cs`): Clustered vertical magenta/cyan/amber signs on mid/high-rises with blank architectural plaster between clusters (CDPR / city-building guide rule G0.9).

### Valparaíso, Chile — Terraced Amphitheatre Hills & Funiculars
- **Sources**: UNESCO World Heritage urban morphology notes; *ArchDaily* (*Valparaíso Público*); *Guiding Architects* & *Moon Travel Guides* studies of *El Plan* vs. *Los Cerros*.
- **Urban observations**: Built on 42 steep terraced hills (*Los Cerros*) overlooking a coastal bay (*El Plan*), Valparaíso uses counterbalanced inclined **funiculars** (*ascensores*, 30–45°) as vertical streets linking busy commercial flatlands to quiet hilltop residential pockets, complemented by horizontal contour avenues (*Avenida Alemania*), pedestrian stairs (*escalas*), and view platforms (*miradores*).
- **How it fed into Neon Hub**:
  - **5 Surging Asymmetric Ridges** (`NeonHubPlan.cs`): Gentle terraced amphitheatre rising to Solstice Crown (`+66 m`), with contour-hugging collector roads (`Col_Canopy_Ridge`, `Col_Glasshouse_Terrace`).
  - **Canopy Funicular** (`NeonHubLandmarks.cs`, `NeonHubTransit.cs`): Inclined glass railway climbing the western ridge (`(-640, 12, 240)` → `(-480, 36, 300)`) with a live `TrainMover` + `MovingPlatform` carriage.
  - **Calm *Miradores*** (`NeonHubDistricts.cs`): Chasm Rim Overlook decks and North Bluff Calm Garden acting as quiet view thresholds.

### Toronto, Canada — PATH Underground City & Urban Ravines
- **Sources**: City of Toronto PATH planning documentation; University of Toronto & *Works in Progress* studies of subterranean pedestrian urbanism; Toronto Ravine Strategy.
- **Urban observations**: Toronto's **PATH** is a 30+ km subterranean pedestrian network linking transit hubs, office towers, and retail concourses beneath downtown. Simultaneously, Toronto's **ravine system** (Don & Humber valleys) weaves deep natural green corridors straight through high-density districts, spanned by monumental viaducts (Bloor Viaduct).
- **How it fed into Neon Hub**:
  - **The PATH Undercroft (`-12 m`)** (`NeonHubUnderground.cs`): Linked subterranean concourses connecting underground jazz bars (*Blue Note Vault*, *Bassline Cellar*, *Lantern Taproom*, *Sunken Vinyl*), malls, and workshops directly to street-level portals and Metro hubs.
  - **Green Ravine / Canopy Commons** (`NeonHubLandmarks.cs`): Lush planted calm pocket surrounding the Grand Banyan Tree & Koi Pond contrasting the surrounding dense glass cityscape.

### New York City, USA — Broadway Diagonal & Pocket Parks
- **Urban observations**: Manhattan's **Broadway** slices diagonally across the 1811 grid, creating wedge-shaped Flatiron lots and dynamic triangular public plazas (Times Square, Herald Square). Between dense towers, human-scale **pocket parks** (Paley Park) provide micro-oases of water, seating, and shade.
- **How it fed into Neon Hub**:
  - **Broadway Diagonal Arterials** (`NeonHubRoads.cs`): `Broadway_Diagonal_S` and `Broadway_Diagonal_N` cut diagonally across the shifted ward grids.
  - **Triangular Broadway Pocket Parks** (`NeonHubDistricts.cs`): `Broadway Pocket Park W/E` tucked right at the diagonal intersections with turquoise micro-fountains, cedar benches, and manicured trees.

### Singapore — Jewel Changi Airport
- **Urban observations**: Jewel Changi concentrates lush tropical vegetation inside a monumental faceted glass toroidal dome featuring a **terraced indoor forest valley**, a **central cascading waterfall** (Rain Vortex) pouring from a roof oculus, walkable sky-trails, and an **elevated Skytrain gliding directly through the lush glass interior** — creating an unforgettable green landmark without making the surrounding city look overgrown.
- **How it fed into Neon Hub**:
  - **The Jewel Conservatory Dome** (`NeonHubLandmarks.cs`, `NeonHubTransit.cs`): Faceted cyan glass dome (`(-160, 30, 880)`) enclosing 4 stepped lush forest terraces, a glowing central waterfall from the `+86 m` oculus, and the **Chongqing Monorail + North Jewel Speed Line** threading right through the interior!
  - **Tidy Urban Greenery Contrast** (`NeonHubProps.cs`): Street-level vegetation stays clean and architectural (manicured trees in stone planters, neat roof beds) so Jewel Conservatory and Canopy Commons pop dramatically.

---

## 2. City-Building Games & Community Planning Guides

### *Cities: Skylines* & *SimCity* Community Guides
- **Sources**: Paradox Wiki road hierarchy guides; *Love Cities: Skylines*, *City Planner Plays* / community tutorials on organic non-ring layouts.
- **Key principles**:
  1. **4-Tier Road Hierarchy** (Highway → Arterial → Collector → Local) and the **"One Job" rule**: never clutter major arterials with tight driveway zoning; step traffic down via collectors.
  2. **Spine-and-Rib Organic Layout**: Curved arterials follow terrain contours while curved collector ribs branch horizontally across slopes (never forcing vehicles straight up steep vertical cliffs).
  3. **No Artificial Hard Rings**: Real cities grow organically along geography and trade corridors rather than concentric ring roads.
- **How it fed into Neon Hub**: Removed all ring roads and ring metros; implemented curved through-arterials (`Meridian`, `Crosstown`, `Broadway`) + horizontal contour collectors (`Col_*`) + exact road-corridor building exclusion (`IsPointOnNeonRoad`).

### *Minecraft* Realistic City-Building Guides
- **Sources**: Community realistic-city guides (*PremiumMinecraft*, WorldPainter terrain-first workflows).
- **Key principles**:
  1. **Terrain & Chasm First**: Sculpt hills and waterways before placing a single road.
  2. **"Missing Middle" Density Gradient**: Transition smoothly from Downtown Glass Skyscrapers → 4–6 storey Mid-Rise Mixed-Use Buffer → Outer Terraced Homes.
  3. **Shared Anchor Palettes & Retaining Walls**: Keep district transitions cohesive with shared materials and step hillside buildings down slopes with retaining walls.
- **How it fed into Neon Hub**: `NeonHubPlan` generates terrain & the Prism Chasm first; `NeonHubDistricts` applies a 3-band height gradient (`40–150 m` downtown/chasm → `24–64 m` mid-city → `12–30 m` outer) using one cohesive 19-material anime palette.

---

## 3. Traversal Games & Fantasy / Anime References

### *Jet Set Radio Future*, *Bomb Rush Cyberfunk* & *Sunset Overdrive*
- **Sources**: *GameSpot*, *Superjump Magazine*, *ZTGD* level-design analyses of momentum-based urban traversal.
- **Key principles**: Continuous momentum chains (grind → jump → wall-run → bounce/grapple → grind), generous rail snapping, multi-tiered "urban half-pipe" fall-safety (dropping off a high line lands you on a lower flow line), and visual flow lines guiding the eye.
- **How it fed into Neon Hub**: **39 100% dual-mode grind+zipline rails** (`NeonHubTransit.cs`), including 2 stacked tiers of 3 parallel Quarry Express rails (`7 m` lateral transfer gap), 4 radial Sonic-style speed lines with `BoostGate`s, and 24 rooftop skate loops.

### *Marvel's Spider-Man* (Insomniac) & *Mirror's Edge Catalyst* (DICE)
- **Sources**: Project city-building guide (`CloudCatcher99/ZenithZeta`, `docs/hub/city-building-guide.md`, rules G0.1–G0.15, G7, G12).
- **Key principles**: Avenue widths and anchor spacing (`30–40 m`, well inside `grappleRange = 75 m`) driven directly by swing metrics; open parks/plazas equipped with overhead anchors (lantern arches, tree limbs, cranes); consistent colour-coded movement readability; zero dead ends.
- **How it fed into Neon Hub**: `22–24 m` wide arterial swing corridors, `≥ 18 m` vertical clearance under all `221` skybridges, `130` grapple points (`31` Pull Orbs + `99` anchors), and Lift Pull Orbs in every metro/Undercroft shaft.

### *Yakuza 0* (Ryu Ga Gotoku Studio)
- **Key principles**: Compact, dense mixed-use blocks where busy neon entertainment strips sit within 30 seconds of calm shrines/pocket parks, underground bars, and everyday groceries.
- **How it fed into Neon Hub**: 4 underground jazz/izakaya bars in the PATH Undercroft, 6 signed supermarkets/groceries (`NH_GroceryMint`), and 10+ calm nooks across all districts.

### Fantasy & Anime Worldbuilding: *Piltover & Zaun* (*Arcane*) & *Tempest* (*Slime Isekai*)
- **Sources**: *80.lv* architectural breakdowns of Piltover/Zaun; *Tempest* town-planning analyses.
- **Key principles**: A monumental multi-tier bridge spanning a deep chasm between a sunlit white-and-gold upper city and a glowing subterranean scaffolding/mining layer, fused with *Tempest*'s warm, welcoming, cooperative market-town plaza and vibrant sunlit anime cel-shaded palette.
- **How it fed into Neon Hub**: **Grand Prism Viaduct + Prism Chasm** (sunlit alabaster/gold/cyan upper towers over glowing turquoise Crystal Sump & Hongyadong cliff scaffolds) paired with **Solstice Plaza**'s open cultural jazz square.
