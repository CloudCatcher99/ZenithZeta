> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 6. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Hub v3: two cones and the Deepcut fissure

Design note for the third hub greybox (requested by CCR_Project, 2026-12-16). It replaces the single-hill, eight-wedge
layout of hub v2. Everything here is built by `HubCityPlan` (data) and `HubSliceBuilder` (GameObjects); run
**ZenithZeta > Build Hub Slice**. Numbers are greybox numbers and meant to be tuned in play.

The city-building guide (ZenithZeta repo, `docs/hub/city-building-guide.md`) is still the rulebook. Each section below
names the guide rule it follows (G0.n = rule n of the guide's "15 rules", G12 = the greybox checklist).

## 1. Feedback this answers

| Ask (2026-12-16) | Answer in v3 |
|---|---|
| Sectors feel cartoonishly split | Districts are organic regions (warped Voronoi) on two hills, not 8 pie slices; 1 in 4 buildings borrows a neighbour's style near borders; tints toned down (G0.10 mixed use) |
| Central high-rise + a second rising cone, a massive mining fissure between | **Zenith Cone** (Spire, +66 m crown) in the south, **Ember Cone** (Assay Tower, +48 m crown) in the north, the **Deepcut** fissure (up to 70 m deep, 100-150 m wide) between them |
| Tons of rails side by side in the fissure | **Rift Rails**: two tiers of three parallel rails, 7 m apart (rail-transfer gap from the guide's metrics), 16-30 m off the centre line, running the whole fissure, plus the Ore Line cart track and the Rift Plunge from the Ember crown |
| Mining and resource gathering for tech | Mine galleries cut into both walls, ore/crystal/salvage **ResourceNode** hooks, ore lifts, cart line; Foundry Row and the Assay Exchange on the Ember Cone refine and trade it |
| Buildings and scaffolding on both walls going down | Cliff buildings, scaffold decks with posts and gallery mouths on both walls at several depths (G4 Hongyadong cliff buildings) |
| Streets and roads around buildings, car travel | Every block has a road ring (6.5-12 m lanes per side, so 13-24 m streets), an outer **Ring Road** around the whole city, and **Haul Roads**: the fissure floor ramps up to the Ring Road at both ends |
| Gentler height gain, more space between tall buildings for swinging | Crown down from +120 to +66 m, grade about 13 % instead of 16 %, ridge swing ±8 m instead of -12/+20; tall districts get the widest streets (G7 "Spider-Man rule": heights and gaps from movement metrics) |
| Couldn't find the second rail (metro) | Four colour-coded metro lines with **30 m glowing totems** over every station entrance; one line crosses the fissure in the open (see section 5) |
| Subways beneath the platforms, linked underground chamber webs | **Warrens** (L-1, -14 m): a web of chambers (bars, markets, workshops, shrines) joined by corridors with loops, entered by street shafts; **Metro** at L-2 (-32 m); **Old City** ruins at L-3 |
| The centre tower needs a purpose | The Zenith Spire is the **Ward Lantern** (keeps the miasma out: why corruption fades in the hub), the **Guild Hall** (mission board, Tech Bench for permanent hub upgrades) and the **Grand Terminal** (Spire Lift down to the metro hub) |
| Keep the huge tree | The Great Keyaki stays, bigger, in its own Keyaki Commons park |
| Open spaces / a town square for cultural events | **Zenith Square** on the Spire crown: festival stage, amphitheatre steps, market ring, lantern masts. Also Assay Commons (Ember crown, the Ore Fair), Keyaki Commons, Slime Pond, the Rimwalk lookout |
| Residential areas need supermarkets and grocery shops nearby | Every street block has a grocery within about 150 m; the big ones are supermarkets (green signs and awnings) |
| Minimap | Later, with the UI overhaul (not in this pass) |

## 2. Shape

```
                 N (G3)
           .-----------.
          /  Ember Cone  \        crown +48, Assay Tower ~+200
         |   ACD  LNT FND |
         |    Assay Commons|
   G6 ===|=== DEEPCUT =====|===   fissure, floor -70 m, mouths ramp up to the Ring Road
 (Deep)  |   AER  RIM  HRB |
   G2 -- |  GDN  Zenith    | -- G4
         |  JZQ  Square SKY|      crown +66, Spire +300
          \   GTF         /
           '-----------'
                 S (G1)
```

- Capsule-shaped city: Spire at (0, 0), Assay Tower at (0, 1100), radius 580 m. Ring Road (36 m), canal and bank
  around it. About 1.2 km x 2.3 km, roughly the area of v2.
- Each cone: surging ridges (3-4 per cone) with saddles between (G4 "surge, don't ring"), platforms of mixed sizes
  snapped to 3 m, ramps or lift orbs between platforms (G0.11 no dead ends).
- Avenues: one spine (x = 0) from G1 over both crowns to G3, crossing the fissure on the **Rift Bridge**; a cross
  avenue through each crown (G2/G4 on the Zenith Cone, east/west on the Ember Cone).
- Districts. Zenith Cone: GTF Gatefront (S, alpha slice), JZQ Jazz Quarter, GDN Glasshouse Gardens, AER Aero Heights,
  RIM Rimside (the lip market facing the fissure), HRB Cascade Harbor, SKY Skyport. Ember Cone: FND Foundry Row,
  ACD Academy, LNT Lantern Rise (garden homes), SOL Solar Steps (terraced solar-garden homes, NE). The fissure is DPC Deepcut.

## 3. The Deepcut (mining)

- Walls follow a wavy centre line, 100-150 m apart (half width 62 m, plus or minus 12), vertical, from the lip (about +10) down to -70 in the middle;
  the floor ramps up to the Ring Road at both mouths (the Haul Roads, about 16 %).
- **Rift Rails**: upper tier (3 rails, south half, about -6 m, 16-30 m south of the centre line) and lower tier (3 rails, north half, about -48 m, 16-30 m north of it),
  waving gently, with boost gates; at the mouths they rise to run just over the Haul Road. Rails are grindable and
  ziplinable both ways, like every rail (hub plan rule).
- **Rift Plunge**: one long rail from the Assay Commons down the Ember slope, over the lip and down the fissure's
  centre to the lower tier (the Sonic-style speed line the guide asks for, G7 "lines, not just spots").
- **Ore Line**: a loop of mine carts along the floor (ride them, grind the track).
- Crossings at several depths: Rift Bridge (road, +10), the Metro M2 bridge with Rift Station (-32), footbridges at
  -16/-26/-38, the Zenith Line viaducts, zipline cables between the lips and a cable car (G12 "bridges across every
  gorge, at more than one height").
- Walls: cliff buildings (roofs are ledges), scaffold decks on posts, mine gallery mouths with resource nodes, ore
  lift orbs from the floor to the lip. Rim rails along both lips.
- Mining hook: `ResourceNode` (Ore, Crystal, Salvage) with yield and respawn, registered in a static list. No
  mining input or inventory yet; it is the anchor for the tech/cybernetics loop (mine in the Deepcut, refine in
  Foundry Row, trade at the Assay Exchange, spend at the Spire's Tech Bench).

## 4. Purpose of the two towers

- **Zenith Spire** (Zenith Cone): Ward Lantern at the summit (the glowing beacon is the compass seen from everywhere,
  G0.5), observation ring, Guild Hall in the lobby (mission board NPC_01, Tech Bench), Spire Lift shaft in the lobby
  floor to Spire Station (metro hub, L-2). Pull orbs up the south face, summit ziplines.
- **Assay Tower** (Ember Cone): the Exchange, where mined resources are graded and traded; Ore Fair on the Assay
  Commons; four ziplines off its top.

## 5. Underground and where the metro is

| Line | Colour | Route (all at L-2, -32 m) | Stations (surface entrance = glowing totem) |
|---|---|---|---|
| M1 Gate Line | blue | under the South Avenue | Spire Station, Gatefront (about 330 m south of the Spire), Gate 1 (by the Ring Road) |
| M2 Rift Line | orange | under the spine north, **in the open across the Deepcut**, on to the Ember Cone | Spire Station, Rimside, **Rift Station (on the bridge inside the fissure)**, Assay Station |
| M3 Cross Line west | green | under the West Avenue | Spire Station, Keyaki |
| M3 Cross Line east | green | under the East Avenue | Spire Station, Harbor |

- Spire Station is reached from the **Spire Lift** (the hole in the Guild Hall floor; drop in, the orb at the bottom
  throws you back up). Station entrances are shafts on the street next to the avenue under a 30 m totem in the
  line's colour: drop in, the lift orb at the bottom brings you back up.
- Warrens (L-1, -14 m): about 30-45 chambers, joined by L-shaped corridors (a spanning tree plus extra links so there
  are loops, G0.11), entrances under amber totems. Kinds: bar, market, workshop, shrine, nook (G9: three
  underground bars and a hidden nook per district at least).
- Old City ruins (L-3) under Spire Station, through a pit in the station floor (G0.15 signs of history).

## 6. Guide checklist status (G12)

Done in v3: ridges not rings; mixed platform sizes; cliff buildings per district; bridges at several heights; Zenith
Line loop through buildings with Gatefront Central station and viaducts over the fissure; stalls under elevated track;
cable car; trains on a loop; zakkyo tower per district; groceries near every block; landmarks per district; Spire
visible everywhere; grapple anchors in every open space; walking + flow route (stairs/ramps/lifts vs rails/orbs);
calm pockets (parks, Slime Pond, Rimwalk, shrines); hidden nooks and underground bars.
Still open: ambient sound zones, sign clusters at corners, framed-view pass at every arrival, silhouette test from the
Ring Road, a metrics gym. These need a playtest pass.

## 7. Performance

Builds on the perf branch (static mesh combining, lighter URP). The fissure walls, base slabs and roads are plain
boxes that the combiner merges; resource nodes, orbs and trains stay separate. Target: 200 fps in a 1080p build
(`docs/performance.md`).

## Plan image

Top-down plan written by the builder (`Temp/hub-plan.svg`), copied here: [hub-two-cones-plan.svg](hub-two-cones-plan.svg).
North (the Ember Cone) is at the top.
