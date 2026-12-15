# Zenith Hub: Map Outline

Status: **planning only** (15 Dec 2026, revised: raised centre and grind rails). No Unity building yet. This is the setup for the primary hub: its shape, districts, layers, routes, gates, landmarks and where the 35 quest NPCs stand. Quest content comes later.

Companion to [game-design-outline.md](../game-design-outline.md) and [alpha-roadmap.md](../alpha-roadmap.md). Working name for the hub: **Zenith**.

![Top-down layout](hub-topdown.svg)

![Cross-section](hub-section.svg)

Both diagrams are generated plans, not art. Numbers are greybox starting values that get tuned once the M1 movement prototype tells us real speeds.

---

## 1. What we learned from guides and real maps

### Level design and world building rules we are using

| Rule | Source idea | How Zenith applies it |
|---|---|---|
| A readable city is built from **paths, edges, districts, nodes and landmarks** | Kevin Lynch, *The Image of the City* (1960) | Spokes and Loops are paths; terrace walls, the Crown edge and the canal are edges; 8 wedge districts; plazas where Spokes cross Loops are nodes; 9 landmarks |
| A tall landmark visible from everywhere acts as a **compass** ("weenie") | Disney park design, common GDC wayfinding advice | The Zenith Spire crowns the highest point and is seen from every street and roof; "up" always means "toward the centre" |
| **Colour-coded flow** tells a fast player where to go without UI | Mirror's Edge Catalyst "Runner Vision" | District colour trim on grapple anchors and wall-run panels; one shared "flow cyan" for all movement surfaces |
| Lay the city out for the **player's movement**, not for cars | Mirror's Edge Catalyst world design (built for Faith's perspective) | Street widths, gaps and roof heights are set by jump, wall-run and grapple distances (section 6) |
| Bigger is not better; **density of things to do** matters more than size | 80.lv interviews on open-world scale | ~1.2 km across, but stacked into 7 layers, so every 60 to 100 m holds something |
| A city can be a **skatepark**: rails, ledges, stairs and gaps are the level | Skate games and Sonic-style speed stages | Grind rails run across the whole town, from handrails on every stair to Sonic-style Spiral Rails (section 6) |

### Real maps: efficient layouts we borrow from

| Real place | Why it works | What we take |
|---|---|---|
| **Paris / Moscow** ring-and-radial plan | Many routes between any two points; the centre is the obvious goal | Rings (Loops) + radials (Spokes) around the Spire |
| **Mont-Saint-Michel, Italian hill towns** | The town climbs to a crown with the most important building at the top; every street leads up | The city rises to the Crown and the Spire; the edge is the low ground |
| **Barcelona Eixample** with chamfered corners, and the newer **Superblocks** | Cut corners give sightlines and room to turn; superblocks free inner streets for people | Every block corner is chamfered so you can carve a fast turn; district interiors are pedestrian "superblock" courtyards |
| **Hong Kong Central–Mid-Levels Escalator** and the Central Elevated Walkway | Moves people up a steep hill and keeps them above traffic | "Cascade Escalators" and skybridges that link terraces vertically |
| **Chongqing** (ground floor on many levels, roads on roofs) | Buildings have street entrances on several floors | Every terrace-edge building has doors on two levels, so interiors double as shortcuts between terraces |
| **Santorini, Machu Picchu terraces** | Terraces, stairs and viewpoints make climbing rewarding | Terraces step 30 to 40 m each, with lookouts and stair handrails at every Spoke |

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

Zenith is a **raised city**: a terraced hill with the **centre as the highest point**.

- **Centre (the Crown):** a plateau at +120 m holding the glass **Zenith Spire** (+320 m), ringed by the reflective **Crown Pool** and the **Halo Bridge**.
- **Three terrace rings** step down from the Crown: Upper (+80 m), Middle (+45 m), Outer (+15 m).
- **The canal** runs around the base at 0 m. All ground gates sit on the canal edge.
- **8 districts** are wedges around the hill, each running from the Crown down to the canal.
- Diameter **~1.2 km**, Crown radius 150 m, each terrace ring 150 m deep.

Why a raised city: the Spire is the compass and the summit, so the goal is always "up and in". Leaving the centre is **downhill**, which turns every trip out to a gate into a speed run on rails and slopes. Climbing back is the movement challenge: grapple, jet boots, wall runs and boost rails.

### Vertical layers

| Layer | Height | What is there |
|---|---|---|
| **L4 Summit** | up to +320 m | Spire top, highest grapple points, Spiral Rail start |
| **L3 Crown and high roofs** | +120 to +170 m | Crown plateau, Crown Pool, Halo Bridge, the tallest rooftops |
| **L2 Terraces** | +15, +45, +80 m | Streets, plazas, Loops, shops, most NPCs and most rails |
| **L1 Canal** | 0 m | Canal ring, piers, the gates |
| **L-1 Underground** | -15 m | Metro concourse, cisterns, vaults, service tunnels |
| **L-2 Undercity** | -40 m | The Tube loop, the Deep Gate; Old City ruins inside the hill core |

---

## 3. Districts

Bearings are compass degrees from the Spire (0° = north). Each district owns one colour for its trim and flow markers.

| Code | District | Bearing | Colour | Feel | Main movement toy |
|---|---|---|---|---|---|
| `SPR` | **Spire Crown** | centre | white / aqua | Frutiger Aero glass, Crown Pool, sky reflections; the "home" plaza on the summit | Spiral Rail starts, Halo Bridge ring, Spire wall run |
| `GTF` | **Gatefront Concourse** | 180° S | sky blue | Arrival hall, transit, wide boulevards; Gate 1 | South Spoke: a long downhill rail run to Gate 1 |
| `JZQ` | **Jazz Quarter** | 225° SW | violet | Jazz futurism: chrome curves, neon, rain-glass arcades, clubs | Chrome rails, ledges and alley wall-run chains (the skate playground) |
| `GDN` | **Glasshouse Gardens** | 270° W | green | Solarpunk biodomes, vertical farms, the Great Keyaki | Canopy walks, vine grapple points |
| `AER` | **Aero Heights** | 315° NW | pale cyan | Frutiger Aero bubble towers, sky pools, homes | Tall towers for long swings; an empty sky-pool bowl to skate |
| `FND` | **Foundry Row** | 0° N | orange | Workshops, cranes, forges (weapons and attachments later) | Crane arms and cables as anchors |
| `ACD` | **Academy & Observatory** | 45° NE | gold | Libraries, labs, the observatory dish | Dome roofs for slides |
| `HRB` | **Cascade Harbor** | 90° E | teal | Terraced waterfall from the Crown down to the canal, markets, teahouses | The Cascade water slide |
| `SKY` | **Skyport** | 135° SE | pink | Airship pads, control tower, couriers | Landing pads, the Sky Gate |

### District contents (blockout checklist)

Each district gets, at minimum:
- **1 hub plaza** (node) where its Spoke crosses the Middle Loop
- **1 landmark** with a unique silhouette
- **2 to 3 enterable interiors**
- **1 underground entrance** (stairs, hatch or lift)
- **1 rooftop route** that joins the Skyline Line
- **1 rail line** that links its Spoke to the Spiral Rails, plus handrails on every stair
- **3 to 5 NPC markers** across different layers

---

## 4. Interiors, underground and rooftops

### Enterable interiors (~20, first pass)

| District | Interiors |
|---|---|
| Spire Crown | Spire lobby atrium; Spire observation ring (lift and outer wall run) |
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
| **Service tunnels** | L-1 | Ring under the outer terraces; maintenance hatches up into every district |
| **The Tube** | L-2 | Circular tunnel at r ≈ 225 m plus 4 spokes to the Spire; a speed loop for jet boots |
| **Old City ruins** | L-2 / core | The older city the hill was built over, inside the hill under the Crown; lore hook |
| **Deep Gate (G6)** | L-2 | Under Foundry Row; gate to an underground zone |

### Rooftops (L3 and L4)

- **Skyline Line:** a zig-zag ring of rooftops, masts and towers where grapple anchors are spaced for a non-stop lap.
- **Roof gardens** in the Gardens and Aero Heights (solarpunk planters, solar sails).
- **Landing pads** in Skyport; billboard gantries in Gatefront; crane arms in Foundry.
- **Updraft fountains** on the Middle and Upper terraces lift players a full terrace without fuel, which helps the climb toward the Crown.

---

## 5. Gates

| Gate | Where | Layer | Leads to |
|---|---|---|---|
| **G1** | Gatefront, south canal edge | Canal (0 m) | **Besieged Japanese suburb** (alpha zone) |
| **G2** | Gardens, west canal edge | Canal (0 m) | Zone TBD (forest / slime woods candidate) |
| **G3** | Foundry, north canal edge | Canal (0 m) | Zone TBD (industrial candidate) |
| **G4** | Harbor, east canal edge | Canal (0 m), foot of the Cascade | Zone TBD (coast candidate) |
| **G5 Sky Gate** | Skyport mast | L4 | Zone TBD (sky / floating islands candidate) |
| **G6 Deep Gate** | Under Foundry | L-2 | Zone TBD (underground candidate) |

Gate rules (from the alpha roadmap risks):
- Each gate is a **lit arch with its own colour beacon** visible from the Crown and across the hub.
- A short **sight-line blocker** (curved approach, tunnel or arch hall) sits before each gate, so the zone can load additively while the player runs through.
- Gates sit at Spoke ends at the bottom of the hill, so leaving the hub from the mission board is a straight downhill run, ideally on rails all the way.

---

## 6. Traversal routes

### Grind rails (the signature system)

Rails run **across the whole town**. Think of a skate game's city, but with Sonic-style speed lines threaded through it. Every rail can be used two ways: **grind** on top, or **zipline** hanging underneath.

| Rail type | Where | Feel |
|---|---|---|
| **Spiral Rails** (2) | Start at the Crown edge and spiral down 1.5 turns around the hill to the canal, crossing every district | Sonic-style: long, fast, banked, with boost panels, loops and launch ramps. The fastest way out to the gates |
| **Spoke rails** | Along each Spoke's stairs and ramps, Crown to canal | Straight downhill speed lines; uphill they need boost panels |
| **Edge rails** | Along the lip of every terrace ring | Long curved grinds that circle the hill at one height; jump off to drop a terrace |
| **Handrails and ledges** | Every stair, planter, bench and balcony in district streets | Skate-style: short, many, chainable into combos |
| **Cable rails / ziplines** | Foundry crane cables, Skyport mooring lines, Aero tower bridges, Spire guy-wires down to the terraces | Hang and slide underneath; high and fast; link rooftops to the rail network |
| **Overhead rails** | Above streets and plazas (tram wires, light gantries, arcade canopies) | Zipline-first: catch them from a jump, wall run or grapple, then drop onto a lower rail |
| **Lift rails** | A few uphill rails with boost panels every ~50 m | The rail way to climb back to the Crown |
| **Spire ziplines** | Guy-wires from the Spire summit out to each district's Upper terrace | The fastest way off the summit: 8 long ziplines fanning out from the top |

Rail rules:
- Rails **connect**: every rail end leads to another rail, a wall run, a grapple point or a safe landing within a jump.
- **Grind or zipline:** land on top to grind; jump up or grapple into a rail from below to hang and zipline. Players can flip from hanging to grinding and back.
- **Zipline clearance:** overhead rails and cables keep at least 4 m of open space below, so the player's hanging body clears roofs and heads.
- **Transfer gaps** between parallel rails are a jump or a short boost (6 to 10 m), so players can switch lines.
- **Boost panels** sit on the Spiral Rails about every 100 m, and on lift rails about every 50 m.
- Rails are **one colour city-wide** (magenta in the plans) so they read at speed, with district trim on the posts.
- Grinding and ziplining are part of the M1 movement prototype (added to the alpha roadmap alongside wall run, jet boots and grapple).

### Other routes

| Route | Type | Use |
|---|---|---|
| **8 Spokes** | Radial avenues, Crown to canal | Outward = downhill speed; inward = climbing practice |
| **3 Loops** (Crown, Upper, Middle) | Ring roads at r = 150, 300, 450 m | Natural race circuits at one height; time trials later |
| **Halo Bridge** | Ring bridge over the Crown Pool | Quick hop between districts at the summit |
| **Skyline Line** | Rooftop grapple ring | Expert route, never touch the ground |
| **The Tube** | L-2 tunnel loop | Fast, enclosed jet boot route; good for horde-off exploration |
| **The Cascade** | Waterfall slide, Crown edge to canal | One-way 120 m descent as a speed boost |
| **Cascade Escalators** | Covered escalators + skybridges | Slow vertical links for players not using movement tech |
| **Updraft fountains** | Vertical lifts | Free height on the way up, combo starters |

### Greybox metrics (starting values, tune in M1)

| Metric | Start value |
|---|---|
| Sprint speed (assumed) | ~14 m/s; boost/grapple peak 30 to 40 m/s |
| Grapple anchor spacing on routes | 25 to 40 m |
| Wall-run panels | 15 to 40 m long, 4 to 8 m off the ground |
| Street width: Spoke / Loop / lane | 30 m / 18 m / 6 to 10 m |
| Terrace step | 30 to 40 m (jet boost + wall run, a grapple, or a lift rail) |
| Max distance without something to do | ~100 m |
| Corner chamfer | 8 to 12 m cut on every block corner |
| Safe landings on rooftop routes | every ~60 m |
| Rail transfer gap | 6 to 10 m |
| Boost panels | every ~100 m on Spiral Rails, ~50 m on lift rails |

Crossing the hub at sprint takes ~85 s; downhill on a Spiral Rail from the Crown to a gate should take ~20 to 30 s. Climbing back should feel earned but never slow. If M1 movement is faster than assumed, scale the whole layout up evenly rather than adding empty space.

---

## 7. Landmarks

| ID | Landmark | District | Purpose |
|---|---|---|---|
| L1 | **Zenith Spire** | Spire Crown | Global compass on the highest point; mission hub at its base; Spiral Rails start here |
| L2 | **Great Keyaki** | Gardens | Giant zelkova (scaled-up `YakuzaTree`), solarpunk heart |
| L3 | **Bluenote Dome** | Jazz Quarter | Chrome dome club, jazz futurism centrepiece |
| L4 | **Bubble Towers** | Aero Heights | Frutiger Aero glass towers with sky pools |
| L5 | **Big Crane** | Foundry Row | Moving arm, grapple anchor, north marker |
| L6 | **Observatory Dish** | Academy | Big white dish on the outer terrace, catwalk |
| L7 | **The Cascade** | Harbor | Terraced waterfall from the Crown to the canal |
| L8 | **Airship Mast** | Skyport | Tall mast on the outer terrace; Sky Gate |
| L9 | **Halo Bridge** | Spire Crown | Glowing ring over the Crown Pool |

---

## 8. NPC markers (35)

Placeholder IDs and locations only; quests are designed later. Markers are spread across layers so finding them rewards exploring every height: **10 street, 9 interior, 9 rooftop, 5 underground, 2 hidden**.

Marker position = compass bearing from the Spire and distance from it, matching the numbers on the top-down diagram.

| ID | District | Layer | Marker (bearing°, radius m) | Location |
|---|---|---|---|---|
| `NPC_01` | Spire Crown (`SPR`) | Street / terrace | 200°, 62 m | Mission board plaza at the foot of the Spire |
| `NPC_02` | Spire Crown (`SPR`) | Interior | 300°, 24 m | Spire lobby atrium, ground floor |
| `NPC_03` | Spire Crown (`SPR`) | Rooftop / high | 60°, 24 m | Spire summit observation ring (+220 m) |
| `NPC_04` | Spire Crown (`SPR`) | Street / terrace | 115°, 105 m | Halo Bridge over the Crown Pool, east span, beside the music kiosk |
| `NPC_05` | Gatefront Concourse (`GTF`) | Street / terrace | 180°, 555 m | Gate 1 arch plaza, next to the gate console |
| `NPC_06` | Gatefront Concourse (`GTF`) | Interior | 168°, 420 m | Transit Hall ticket lounge |
| `NPC_07` | Gatefront Concourse (`GTF`) | Rooftop / high | 195°, 360 m | Billboard gantry above the South Spoke |
| `NPC_08` | Gatefront Concourse (`GTF`) | Underground | 186°, 250 m | Metro Central, platform 2 |
| `NPC_09` | Jazz Quarter (`JZQ`) | Interior | 225°, 330 m | Bluenote Dome club, stage-side booth |
| `NPC_10` | Jazz Quarter (`JZQ`) | Street / terrace | 242°, 470 m | Rain-glass arcade, record stall |
| `NPC_11` | Jazz Quarter (`JZQ`) | Rooftop / high | 213°, 410 m | Rooftop bandstand on the Saxophone Tower |
| `NPC_12` | Jazz Quarter (`JZQ`) | Hidden | 232°, 195 m | Speakeasy behind a door under the Upper Loop stairs |
| `NPC_13` | Glasshouse Gardens (`GDN`) | Street / terrace | 270°, 262 m | Great Keyaki root plaza |
| `NPC_14` | Glasshouse Gardens (`GDN`) | Interior | 286°, 380 m | Biodome 2 hydroponics lab |
| `NPC_15` | Glasshouse Gardens (`GDN`) | Rooftop / high | 258°, 520 m | Canopy walk on top of the vertical farm stack |
| `NPC_16` | Glasshouse Gardens (`GDN`) | Underground | 274°, 330 m | Irrigation cistern, pump gallery |
| `NPC_17` | Aero Heights (`AER`) | Interior | 315°, 340 m | Bubble Tower 3 apartment lobby |
| `NPC_18` | Aero Heights (`AER`) | Rooftop / high | 304°, 470 m | Sky pool deck on Bubble Tower 1 |
| `NPC_19` | Aero Heights (`AER`) | Street / terrace | 326°, 205 m | Upper terrace tram stop |
| `NPC_20` | Aero Heights (`AER`) | Hidden | 332°, 575 m | Maintenance ledge on the canal wall below the outer terrace (grapple only) |
| `NPC_21` | Foundry Row (`FND`) | Interior | 0°, 380 m | Main forge workshop |
| `NPC_22` | Foundry Row (`FND`) | Street / terrace | 348°, 250 m | Loading yard under the Big Crane |
| `NPC_23` | Foundry Row (`FND`) | Rooftop / high | 12°, 485 m | Cab of the Big Crane |
| `NPC_24` | Foundry Row (`FND`) | Underground | 6°, 315 m | Checkpoint in the Deep Gate access tunnel |
| `NPC_25` | Academy &amp; Observatory (`ACD`) | Interior | 45°, 350 m | Library atrium mezzanine |
| `NPC_26` | Academy &amp; Observatory (`ACD`) | Rooftop / high | 56°, 525 m | Observatory dish catwalk |
| `NPC_27` | Academy &amp; Observatory (`ACD`) | Street / terrace | 34°, 225 m | Lecture garden amphitheatre |
| `NPC_28` | Academy &amp; Observatory (`ACD`) | Underground | 50°, 290 m | Server vault, cold aisle |
| `NPC_29` | Cascade Harbor (`HRB`) | Street / terrace | 84°, 575 m | Canal pier at the foot of the Cascade |
| `NPC_30` | Cascade Harbor (`HRB`) | Rooftop / high | 78°, 175 m | Lookout at the Cascade source, Crown edge |
| `NPC_31` | Cascade Harbor (`HRB`) | Interior | 100°, 340 m | Teahouse behind the waterfall |
| `NPC_32` | Cascade Harbor (`HRB`) | Underground | 100°, 120 m | Old City ruins inside the mountain core, under the Crown |
| `NPC_33` | Skyport (`SKY`) | Rooftop / high | 135°, 560 m | Airship mast mooring ring, beside Gate 5 |
| `NPC_34` | Skyport (`SKY`) | Interior | 142°, 400 m | Pilot lounge in the control tower |
| `NPC_35` | Skyport (`SKY`) | Street / terrace | 124°, 270 m | Courier depot ramp on the Upper Loop |

Placement rules:
- NPCs stand at **nodes or landmarks**, never in the middle of a featureless street.
- Each NPC gets a soft **beacon** (a coloured light or sound) readable from ~60 m, so players notice them while moving fast.
- Hidden NPCs (`NPC_12`, `NPC_20`) need movement skill to reach and should not be required for mainline progress.
- The tutorial / mission-board NPC (`NPC_01`) is the only one planned for the alpha mainline; the boomerang map quest giver is chosen from this list later.

---

## 9. Streaming and performance plan

- Each district is its own **streaming cell** (additive scene); the Crown and Spire stay loaded.
- L-1 and L-2 spaces load through **portals** (stairs, hatches, lifts) and unload when you leave.
- **Terrace walls block sight lines** looking uphill, which helps occlusion culling; looking downhill the far skyline uses impostors.
- Distant districts use **impostors / HLODs** for the skyline below the Crown.
- Budget targets are the ones in the alpha roadmap (1080p60, VRAM ≤ 4 GB).

## 10. Alpha slice vs full hub

The alpha roadmap asks for a compact hub with one gate. For alpha, build only:
- **Spire Crown** (centre, mission board, `NPC_01` to `NPC_04`)
- **Gatefront Concourse** (`NPC_05` to `NPC_08`) and **Gate G1** to the suburb
- The South Spoke and one Spiral Rail stretch from the Crown down to G1, as the movement and grind playground

Everything else stays on paper and is blocked out after alpha.

## 11. Next steps

1. Lock the district list and names.
2. Prototype grinding and ziplining in M1 (now in the roadmap); after M1, re-measure the greybox metrics and rescale the plan.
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
