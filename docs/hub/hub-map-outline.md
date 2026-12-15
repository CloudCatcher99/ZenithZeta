# Zenith Hub: Map Outline

Status: **planning only** (15 Dec 2026). No Unity building yet. This is the setup for the primary hub: its shape, districts, layers, routes, gates, landmarks and where the 35 quest NPCs stand. Quest content comes later.

Companion to [game-design-outline.md](../game-design-outline.md) and [alpha-roadmap.md](../alpha-roadmap.md). Working name for the hub: **Zenith**.

![Top-down layout](hub-topdown.svg)

![Cross-section](hub-section.svg)

Both diagrams are generated plans, not art. Numbers are greybox starting values that get tuned once the M1 movement prototype tells us real speeds.

---

## 1. What we learned from guides and real maps

### Level design and world building rules we are using

| Rule | Source idea | How Zenith applies it |
|---|---|---|
| A readable city is built from **paths, edges, districts, nodes and landmarks** | Kevin Lynch, *The Image of the City* (1960) | Spokes and Loops are paths; terrace walls, the lagoon and the rim are edges; 8 wedge districts; plazas where Spokes cross Loops are nodes; 9 landmarks |
| A tall landmark visible from everywhere acts as a **compass** ("weenie") | Disney park design, common GDC wayfinding advice | The Zenith Spire is seen from every street and roof; each district also has its own skyline silhouette |
| **Colour-coded flow** tells a fast player where to go without UI | Mirror's Edge Catalyst "Runner Vision" | District colour trim on grapple anchors and wall-run panels; one shared "flow cyan" for all movement surfaces |
| Lay the city out for the **player's movement**, not for cars | Mirror's Edge Catalyst world design (built for Faith's perspective) | Street widths, gaps and roof heights are set by jump, wall-run and grapple distances (section 6) |
| Bigger is not better; **density of things to do** matters more than size | 80.lv interviews on open-world scale | ~1.2 km across, but stacked into 7 layers, so every 60 to 100 m holds something |

### Real maps: efficient layouts we borrow from

| Real place | Why it works | What we take |
|---|---|---|
| **Paris / Moscow** ring-and-radial plan | Many routes between any two points; centre is always "downhill" in the mind | Rings (Loops) + radials (Spokes) around the Spire |
| **Barcelona Eixample** with chamfered corners, and the newer **Superblocks** | Cut corners give sightlines and room to turn; superblocks free inner streets for people | Every block corner is chamfered so you can carve a fast turn; district interiors are pedestrian "superblock" courtyards |
| **Hong Kong Central–Mid-Levels Escalator** and the Central Elevated Walkway | Moves people up a steep hill and keeps them above traffic | "Cascade Escalators" and skybridges that link terraces vertically |
| **Chongqing** (ground floor on many levels, roads on roofs) | Buildings have street entrances on several floors | Every terrace-edge building has doors on two levels, so interiors double as shortcuts between terraces |
| **Medieval hill towns, Santorini** | Terraces, stairs and viewpoints make climbing rewarding | Terraces step up 20 to 30 m each, with lookouts at every Spoke end |

### Real maps: inefficient layouts we avoid (and one we use on purpose)

| Real place | What goes wrong | Our rule |
|---|---|---|
| **Brasília** monumental axis and superquadras | Huge empty distances, few reasons to stop, walking feels pointless | No stretch longer than ~100 m without a node, NPC, collectible or movement toy. Long straights only where they are speed runways on purpose |
| **Cul-de-sac suburbs** | Poor connectivity, long detours, dead ends | No true dead end. Every pocket has a way **up** (wall run, grapple, updraft) or **down** (drop, hatch) |
| **Pre-plan Boston / tangled old cores** | Disorienting, no clear hierarchy | Clear road hierarchy: Spoke > Loop > lane. One maze-like area only (Jazz Quarter back alleys), with the Spire always visible |
| **Kowloon Walled City** (used on purpose) | Fascinating density, but you get lost | Inspires the Undercity (L-2): dense and twisting, but with lit Tube line and signposted exits every 80 m |

Sources are listed at the end.

---

## 2. Overall shape

Zenith is a **terraced bowl**, like an amphitheatre around a lagoon.

- **Centre:** a lagoon with the glass **Zenith Spire** on an island, ringed by the **Halo Bridge**.
- **Three terrace rings** step up from the water: Lower (+20 m), Middle (+45 m), Upper (+75 m). The rim wall at +75 m holds the gates.
- **8 districts** are wedges around the bowl, each running from the lagoon up to the rim.
- Diameter **~1.2 km**, lagoon radius 150 m, each terrace ring 150 m deep.

Why a bowl: going toward the centre is always downhill (speed), going out is a climb (use grapple and jet boots). Players can see across the bowl from any terrace, so the whole city is its own map.

### Vertical layers

| Layer | Height | What is there |
|---|---|---|
| **L4 Summit** | up to +220 m | Spire top, airship mast, highest grapple points |
| **L3 Rooftops** | +95 to +130 m | Roof gardens, pads, antennas, the Skyline Line grapple route |
| **L1 Terraces** (Lower, Middle, Upper) | +20, +45, +75 m | Streets, plazas, Loops, shops, most NPCs |
| **L0 Lagoon** | 0 m | Water, Halo Bridge, Spire base, mission board |
| **L-1 Underground** | -15 m | Metro concourse, cisterns, vaults, service tunnels |
| **L-2 Undercity** | -40 m | The Tube loop, Old City ruins, the Deep Gate |

---

## 3. Districts

Bearings are compass degrees from the Spire (0° = north). Each district owns one colour for its trim and flow markers.

| Code | District | Bearing | Colour | Feel | Main movement toy |
|---|---|---|---|---|---|
| `SPR` | **Spire Lagoon** | centre | white / aqua | Frutiger Aero glass, water, sky reflections; the "home" plaza | Halo Bridge ring, Spire wall run |
| `GTF` | **Gatefront Concourse** | 180° S | sky blue | Arrival hall, transit, wide boulevards; Gate 1 | South Spoke speed runway, downhill to the lagoon |
| `JZQ` | **Jazz Quarter** | 225° SW | violet | Jazz futurism: chrome curves, neon, rain-glass arcades, clubs | Tight alleys for wall-run chains |
| `GDN` | **Glasshouse Gardens** | 270° W | green | Solarpunk biodomes, vertical farms, the Great Keyaki | Canopy walks, vine grapple points |
| `AER` | **Aero Heights** | 315° NW | pale cyan | Frutiger Aero bubble towers, sky pools, homes | Tall towers for long swings |
| `FND` | **Foundry Row** | 0° N | orange | Workshops, cranes, forges (weapons and attachments later) | Crane arms and cables as anchors |
| `ACD` | **Academy & Observatory** | 45° NE | gold | Libraries, labs, the observatory dish | Dome roofs for slides |
| `HRB` | **Cascade Harbor** | 90° E | teal | Terraced waterfall into the lagoon, markets, teahouses | The Cascade water slide |
| `SKY` | **Skyport** | 135° SE | pink | Airship pads, control tower, couriers | Landing pads, the Sky Gate |

### District contents (blockout checklist)

Each district gets, at minimum:
- **1 hub plaza** (node) where its Spoke crosses the Middle Loop
- **1 landmark** with a unique silhouette
- **2 to 3 enterable interiors**
- **1 underground entrance** (stairs, hatch or lift)
- **1 rooftop route** that joins the Skyline Line
- **3 to 5 NPC markers** across different layers

---

## 4. Interiors, underground and rooftops

### Enterable interiors (~20, first pass)

| District | Interiors |
|---|---|
| Spire Lagoon | Spire lobby atrium; Spire observation ring (lift and outer wall run) |
| Gatefront | Transit Hall (also links Metro Central); gate control room |
| Jazz Quarter | Bluenote Dome club; speakeasy (hidden); record arcade |
| Gardens | Biodome 1 (tropical); Biodome 2 (hydroponics lab) |
| Aero Heights | Bubble Tower 3 lobby; one open apartment floor |
| Foundry | Main forge workshop; crane maintenance shed |
| Academy | Library atrium; observatory control room |
| Harbor | Teahouse behind the waterfall; fish market hall |
| Skyport | Control tower pilot lounge; cargo hangar |

Interior rules: two exits minimum, on **different levels** (Chongqing rule), so interiors work as shortcuts. Big windows face the Spire to keep orientation.

### Underground (L-1 and L-2)

| Space | Layer | Notes |
|---|---|---|
| **Metro Central** | L-1 | Under Gatefront; fast-travel feel, links to the Tube |
| **Irrigation cisterns** | L-1 | Under the Gardens; pump galleries, water light |
| **Server vault** | L-1 | Under the Academy; cold blue, cable runs |
| **Service tunnels** | L-1 | Ring under the Lower Loop; maintenance hatches up into every district |
| **The Tube** | L-2 | Circular tunnel at r ≈ 225 m plus 4 spokes to the Spire; a speed loop for jet boots |
| **Old City ruins** | L-2 | Flooded older city under the lagoon; lore hook; hidden NPC |
| **Deep Gate (G6)** | L-2 | Under Foundry Row; gate to an underground zone |

### Rooftops (L3 and L4)

- **Skyline Line:** a zig-zag ring of rooftops, masts and towers where grapple anchors are spaced for a non-stop lap.
- **Roof gardens** in the Gardens and Aero Heights (solarpunk planters, solar sails).
- **Landing pads** in Skyport; billboard gantries in Gatefront; crane arms in Foundry.
- **Updraft fountains** (two first pass, Gardens and Harbor Middle terraces) lift players from the terraces to roof height without fuel.

---

## 5. Gates

| Gate | Where | Layer | Leads to |
|---|---|---|---|
| **G1** | Gatefront, south rim | Upper terrace | **Besieged Japanese suburb** (alpha zone) |
| **G2** | Gardens, west rim | Upper terrace | Zone TBD (forest / slime woods candidate) |
| **G3** | Foundry, north rim | Upper terrace | Zone TBD (industrial candidate) |
| **G4** | Harbor, east rim | Upper terrace, top of the Cascade | Zone TBD (coast candidate) |
| **G5 Sky Gate** | Skyport mast | L4 | Zone TBD (sky / floating islands candidate) |
| **G6 Deep Gate** | Under Foundry | L-2 | Zone TBD (underground candidate) |

Gate rules (from the alpha roadmap risks):
- Each gate is a **lit arch with its own colour beacon** visible across the bowl.
- A short **sight-line blocker** (curved approach, tunnel or arch hall) sits before each gate, so the zone can load additively while the player runs through.
- Gates sit at Spoke ends, so the fastest route from the mission board to any gate is a straight run.

---

## 6. Traversal routes

| Route | Type | Use |
|---|---|---|
| **8 Spokes** | Radial avenues, lagoon to rim | Downhill = speed runway; uphill = grapple and jet boost practice |
| **3 Loops** (Lagoon, Lower, Middle) | Ring roads at r = 150, 300, 450 m | Natural race circuits; time trials later |
| **Halo Bridge** | Ring bridge over the lagoon, +12 m | Quick hop between districts at the centre |
| **Skyline Line** | Rooftop grapple ring | Expert route, never touch the ground |
| **The Tube** | L-2 tunnel loop | Fast, enclosed jet boot route; good for horde-off exploration |
| **The Cascade** | Waterfall slide, Harbor rim to lagoon | One-way 75 m drop as a speed boost |
| **Cascade Escalators** | Covered escalators + skybridges | Slow, walk-friendly vertical links for players who are not using movement tech |
| **Updraft fountains** | Vertical lifts | Free height, combo starters |

### Greybox metrics (starting values, tune in M1)

| Metric | Start value |
|---|---|
| Sprint speed (assumed) | ~14 m/s; boost/grapple peak 30 to 40 m/s |
| Grapple anchor spacing on routes | 25 to 40 m |
| Wall-run panels | 15 to 40 m long, 4 to 8 m off the ground |
| Street width: Spoke / Loop / lane | 30 m / 18 m / 6 to 10 m |
| Terrace step | 20 to 30 m (one jet boost + one wall run, or one grapple) |
| Max distance without something to do | ~100 m |
| Corner chamfer | 8 to 12 m cut on every block corner |
| Safe landings on rooftop routes | every ~60 m |

Crossing the bowl at sprint takes ~85 s; with grapple and boost ~35 to 40 s. If M1 movement is faster than assumed, scale the whole layout up evenly rather than adding empty space.

---

## 7. Landmarks

| ID | Landmark | District | Purpose |
|---|---|---|---|
| L1 | **Zenith Spire** | Spire Lagoon | Global compass; L4 summit; mission hub at its base |
| L2 | **Great Keyaki** | Gardens | Giant zelkova (scaled-up `YakuzaTree`), solarpunk heart |
| L3 | **Bluenote Dome** | Jazz Quarter | Chrome dome club, jazz futurism centrepiece |
| L4 | **Bubble Towers** | Aero Heights | Frutiger Aero glass towers with sky pools |
| L5 | **Big Crane** | Foundry Row | Moving arm, grapple anchor, north marker |
| L6 | **Observatory Dish** | Academy | Big white dish on the rim, catwalk |
| L7 | **The Cascade** | Harbor | Terraced waterfall into the lagoon |
| L8 | **Airship Mast** | Skyport | Tallest thing after the Spire; Sky Gate |
| L9 | **Halo Bridge** | Spire Lagoon | Glowing ring over the water |

---

## 8. NPC markers (35)

Placeholder IDs and locations only; quests are designed later. Markers are spread across layers so finding them rewards exploring every height: **10 street, 9 interior, 9 rooftop, 5 underground, 2 hidden**.

Marker position = compass bearing from the Spire and distance from it, matching the numbers on the top-down diagram.

| ID | District | Layer | Marker (bearing°, radius m) | Location |
|---|---|---|---|---|
| `NPC_01` | Spire Lagoon (`SPR`) | Street / terrace | 200°, 62 m | Mission board plaza at the foot of the Spire |
| `NPC_02` | Spire Lagoon (`SPR`) | Interior | 300°, 24 m | Spire lobby atrium, ground floor |
| `NPC_03` | Spire Lagoon (`SPR`) | Rooftop / high | 60°, 24 m | Spire summit observation ring (+220 m) |
| `NPC_04` | Spire Lagoon (`SPR`) | Street / terrace | 115°, 105 m | Halo Bridge, east span, beside the music kiosk |
| `NPC_05` | Gatefront Concourse (`GTF`) | Street / terrace | 180°, 555 m | Gate 1 arch plaza, next to the gate console |
| `NPC_06` | Gatefront Concourse (`GTF`) | Interior | 168°, 420 m | Transit Hall ticket lounge |
| `NPC_07` | Gatefront Concourse (`GTF`) | Rooftop / high | 195°, 360 m | Billboard gantry above the South Spoke |
| `NPC_08` | Gatefront Concourse (`GTF`) | Underground | 186°, 250 m | Metro Central, platform 2 |
| `NPC_09` | Jazz Quarter (`JZQ`) | Interior | 225°, 330 m | Bluenote Dome club, stage-side booth |
| `NPC_10` | Jazz Quarter (`JZQ`) | Street / terrace | 242°, 470 m | Rain-glass arcade, record stall |
| `NPC_11` | Jazz Quarter (`JZQ`) | Rooftop / high | 213°, 410 m | Rooftop bandstand on the Saxophone Tower |
| `NPC_12` | Jazz Quarter (`JZQ`) | Hidden | 232°, 195 m | Speakeasy behind a door under the Lower Loop stairs |
| `NPC_13` | Glasshouse Gardens (`GDN`) | Street / terrace | 270°, 255 m | Great Keyaki root plaza |
| `NPC_14` | Glasshouse Gardens (`GDN`) | Interior | 286°, 380 m | Biodome 2 hydroponics lab |
| `NPC_15` | Glasshouse Gardens (`GDN`) | Rooftop / high | 258°, 520 m | Canopy walk on top of the vertical farm stack |
| `NPC_16` | Glasshouse Gardens (`GDN`) | Underground | 274°, 330 m | Irrigation cistern, pump gallery |
| `NPC_17` | Aero Heights (`AER`) | Interior | 315°, 340 m | Bubble Tower 3 apartment lobby |
| `NPC_18` | Aero Heights (`AER`) | Rooftop / high | 304°, 470 m | Sky pool deck on Bubble Tower 1 |
| `NPC_19` | Aero Heights (`AER`) | Street / terrace | 326°, 205 m | Lower Loop tram stop |
| `NPC_20` | Aero Heights (`AER`) | Hidden | 332°, 575 m | Maintenance ledge outside the rim wall (grapple only) |
| `NPC_21` | Foundry Row (`FND`) | Interior | 0°, 380 m | Main forge workshop |
| `NPC_22` | Foundry Row (`FND`) | Street / terrace | 348°, 250 m | Loading yard under the Big Crane |
| `NPC_23` | Foundry Row (`FND`) | Rooftop / high | 12°, 485 m | Cab of the Big Crane |
| `NPC_24` | Foundry Row (`FND`) | Underground | 6°, 315 m | Checkpoint in the Deep Gate access tunnel |
| `NPC_25` | Academy &amp; Observatory (`ACD`) | Interior | 45°, 350 m | Library atrium mezzanine |
| `NPC_26` | Academy &amp; Observatory (`ACD`) | Rooftop / high | 56°, 525 m | Observatory dish catwalk |
| `NPC_27` | Academy &amp; Observatory (`ACD`) | Street / terrace | 34°, 225 m | Lecture garden amphitheatre |
| `NPC_28` | Academy &amp; Observatory (`ACD`) | Underground | 50°, 290 m | Server vault, cold aisle |
| `NPC_29` | Cascade Harbor (`HRB`) | Street / terrace | 90°, 225 m | Fish market pier at the foot of the cascade |
| `NPC_30` | Cascade Harbor (`HRB`) | Rooftop / high | 80°, 455 m | Lookout on the waterfall lip |
| `NPC_31` | Cascade Harbor (`HRB`) | Interior | 100°, 340 m | Teahouse behind the waterfall |
| `NPC_32` | Cascade Harbor (`HRB`) | Underground | 96°, 160 m | Old City ruins under the lagoon (flooded vault) |
| `NPC_33` | Skyport (`SKY`) | Rooftop / high | 135°, 560 m | Airship mast mooring ring, beside Gate 5 |
| `NPC_34` | Skyport (`SKY`) | Interior | 142°, 400 m | Pilot lounge in the control tower |
| `NPC_35` | Skyport (`SKY`) | Street / terrace | 124°, 270 m | Courier depot ramp on the Middle Loop |

Placement rules:
- NPCs stand at **nodes or landmarks**, never in the middle of a featureless street.
- Each NPC gets a soft **beacon** (a coloured light or sound) readable from ~60 m, so players notice them while moving fast.
- Hidden NPCs (`NPC_12`, `NPC_20`) need movement skill to reach and should not be required for mainline progress.
- The tutorial / mission-board NPC (`NPC_01`) is the only one planned for the alpha mainline; the boomerang map quest giver is chosen from this list later.

---

## 9. Streaming and performance plan

- Each district is its own **streaming cell** (additive scene); the lagoon and Spire stay loaded.
- L-1 and L-2 spaces load through **portals** (stairs, hatches, lifts) and unload when you leave.
- **Terrace walls block sight lines** between rings, which helps occlusion culling.
- Distant districts use **impostors / HLODs** for the skyline across the bowl.
- Budget targets are the ones in the alpha roadmap (1080p60, VRAM ≤ 4 GB).

## 10. Alpha slice vs full hub

The alpha roadmap asks for a compact hub with one gate. For alpha, build only:
- **Spire Lagoon** (centre, mission board, `NPC_01` to `NPC_04`)
- **Gatefront Concourse** (`NPC_05` to `NPC_08`) and **Gate G1** to the suburb
- One stretch of the Lower Loop and the South Spoke, as the movement playground

Everything else stays on paper and is blocked out after alpha.

## 11. Next steps

1. Lock the district list and names.
2. After M1, re-measure the greybox metrics and rescale the plan.
3. Greybox the alpha slice in Unity (M5).
4. Write quests for the 35 NPCs, one district at a time.

---

## Sources

- [The Image of the City (Kevin Lynch)](https://en.wikipedia.org/wiki/The_Image_of_the_City)
- [Level design basics: Guiding players without telling them (Unity)](https://unity.com/blog/level-design-basics)
- [Runner's Vision in Mirror's Edge Catalyst (EA)](https://ea.com/news/runners-vision-in-mirrors-edge-catalyst)
- [How Battlefield devs learned to build an open world for Mirror's Edge Catalyst (Game Developer)](https://gamedeveloper.com/design/how-i-battlefield-i-devs-learned-to-build-an-open-world-for-i-mirror-s-edge-catalyst-i-)
- [Veteran game world designer on why bigger worlds aren't always better (80.lv)](https://80.lv/articles/veteran-game-world-designer-explains-why-bigger-game-worlds-aren-t-always-better)
- [Hidden design decisions behind believable open-world cities (80.lv)](https://80.lv/articles/hidden-design-decisions-behind-believable-open-world-cities)
- [Redesigning the Grid: Barcelona's Superblocks (ULI)](https://urbanland.uli.org/planning-design/barcelonas-experiment-superblocks?p=8)
- [Central–Mid-Levels escalator (Wikipedia)](https://en.wikipedia.org/wiki/Central%E2%80%93Mid-Levels_escalator)
- [Why Hong Kong needs multilevel planning (SCMP)](https://www.scmp.com/special-reports/property/topics/weekend-property/article/2067736/why-hong-kong-needs-multilevel)
- [Modernist architecture and the failures of place-making in Brasília (UT Austin)](https://sites.utexas.edu/internationalplanning/case-studies/modernist-architecture-and-the-failures-of-place-making-in-brasilia/)
- [Permeability in spatial and transport planning (Wikipedia)](https://en.wikipedia.org/wiki/Permeability_(spatial_and_transport_planning))

## Regenerating the diagrams

The SVGs come from small Python scripts kept in `docs/hub/tools/`. Edit the NPC list or districts there and re-run:

```
python3 docs/hub/tools/hubmap.py docs/hub/hub-topdown.svg
python3 docs/hub/tools/hubmap.py table      # prints the NPC table
python3 docs/hub/tools/section.py docs/hub/hub-section.svg
```
