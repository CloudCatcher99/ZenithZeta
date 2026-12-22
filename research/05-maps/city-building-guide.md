> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta PR 3. Edit the original there, not this copy.

# Building a City That Feels Alive: A Practical Guide for Zenith

Status: **research guide** (15 Dec 2026). Requested by CCR_Project.

This guide collects advice from real urban planning, real cities with remarkable transit (Chongqing and Tokyo above all),
fiction, developers of famous game cities, and the builder communities of Minecraft, Cities: Skylines and SimCity.
Every section ends with **what it means for Zenith**, so it can be used directly while reworking the hub greybox.

It sits beside the hub plan, [hub-map-outline.md](hub-v1-plan/hub-map-outline.md) (ZenithZeta PR #2), and responds to the
feedback on the first greybox: the hub should **not** be simple concentric rings; it should have varied platforms and
surging, uneven elevation trending up to the Spire; rails and bridges between buildings; Chongqing-style trains through
buildings; a dense, lively Yakuza 0 feel with calm spots, nooks, underground bars and several landmarks.

Sources are listed at the end. Where a point is my own synthesis rather than a quote, it says so.

---

## 0. The short version: 15 rules

1. **Small and stuffed beats big and empty.** Measure the hub in "things per minute of movement", not square metres.
2. **Stack the variety vertically.** One flight of stairs should lead to a different scene (Yakuza's multi-tenant buildings).
3. **The ground is a myth.** Like Chongqing, every building has a "ground floor" on several levels; streets exist at many heights.
4. **Transit is architecture.** Trains run through buildings, stations are towns, and the space under tracks is full of bars (Chongqing, Tokyo).
5. **One compass, several signposts.** The Spire is visible from everywhere; each district has its own secondary landmark seen from its neighbours.
6. **Frame views on purpose.** At every arrival point (top of a climb, exit of a tunnel, end of a rail) put a composed view.
7. **Paths, edges, districts, nodes, landmarks.** Check every area against Lynch's five elements before adding detail.
8. **Contrast is the spice.** Busy against calm, tight against open, dark against bright, old against new, low against tall.
9. **Clump the noise, keep negative space.** Signs and neon in readable clusters with blank walls between (CD Projekt Red).
10. **Mixed use in every block.** Shops, homes, work and play side by side make streets busy at every hour (Jacobs).
11. **Short blocks, many routes.** No dead ends; every pocket has a way up or down (Jacobs, Mirror's Edge Catalyst).
12. **Shape the city for the movement.** Building heights, gaps and anchor spacing come from movement metrics, district by district (Spider-Man).
13. **Pressure and release.** Busy strips lead to calm pockets; the player should be able to find quiet within ~30 s from anywhere.
14. **Terrain first, then the city grows on it.** Builders who start from the land get organic cities; grids dropped on flat land look fake.
15. **Signs of history.** A city is layers: ruins under new towers, an old shrine wedged between offices, a closed station.

---

## 1. Reading a city: Lynch's five elements

Kevin Lynch (*The Image of the City*, 1960) asked people in Boston, Jersey City and Los Angeles to draw their city from
memory. The ones that people could draw clearly had five things:

| Element | What it is | Failure mode |
|---|---|---|
| **Paths** | Channels people move along (streets, rails, canals) | Paths that look alike, or that do not lead anywhere |
| **Edges** | Boundaries (walls, shorelines, cliffs, elevated tracks) | Edges you cannot see or cross at all |
| **Districts** | Areas with a recognisable character | Districts that only differ on the map |
| **Nodes** | Points of focus you enter (squares, junctions, stations) | Junctions with nothing to do |
| **Landmarks** | Points you see from outside (towers, signs, domes) | Too many landmarks of the same size, so none stands out |

**For Zenith:** the outline already maps these (Spokes and rails are paths, terrace walls and the canal are edges, 8
wedges are districts, plazas are nodes, 9 landmarks). The upgrade is to make each one **work at speed**:

- Paths: a rail line is a path, so rails need the same hierarchy as streets (main line > branch > handrail), each with its own look.
- Edges: terrace walls should be **seams, not barriers**. Lynch notes that the best edges are crossable and visible; give every terrace wall wall-run panels, lifts, stairs and trains punching through it.
- Nodes: every node is where at least **two movement systems meet** (rail + street, train + roof, zipline + plaza).
- Landmarks: see section 5. One dominant (Spire), then one per district, then small local markers.

## 2. Density that feels alive, not cluttered

### What the Yakuza team says

RGG Studio's design manager Eiji Hamatsu credits Japanese **zakkyo buildings** (multi-tenant buildings) for
Kamurocho's feel: they give an entertainment-district look and "variety packed into little space", and "ascending one
flight of stairs can create a completely different scene or experience." Western cities put shops at street level, so
they need more spaciousness, which is why the flatter Hawaii map in Infinite Wealth became the series' largest.
Kamurocho works because "shops with completely different business types can coexist without contradiction": a space
that is "confined, but high density." For *Stranger Than Heaven*, RGG says enterable buildings and walk-in shops are the
main source of its densest-ever level design, while keeping the map sizes similar to mainline games.

Toshihiro Nagoshi, the series creator, has said the era when game size mattered most is ending, and that repeating
similar experiences across a huge map is not modern.

### What CD Projekt Red says

Night City aimed to be among the densest urban spaces in games, but the team's fix for visual noise was to **keep
negative space and group adverts, neon and colours into readable clusters**, so the eye can rest. They used a "rule of
contrast" (a normal suburban house with a flying car crashed through the roof) and steered players toward composed
"golden frame" views. Everyday props (paper, bottles, benches) were used to show the scale of nearby buildings.

### What Jane Jacobs says

In *The Death and Life of Great American Cities* (1961), Jacobs lists four conditions that make a street lively all day:
**mixed primary uses** (people there for different reasons at different hours), **short blocks**, **buildings of
different ages**, and **enough concentration of people**. Busy streets are safe because of "eyes on the street": shops
and windows facing the pavement.

### For Zenith

- **Density target (my synthesis):** within any 60 m circle at street level there should be at least one interactable
  (door, shop, NPC, collectible, movement toy) and at least three "life" props (stall, sign cluster, crowd spot, music source).
- **Zakkyo towers:** at least one per district, 4 to 8 storeys, a different business on each floor, an outside stair or
  lift so players see the stack. Floors open onto different terraces where the hill allows.
- **Mixed use per block:** every block mixes at least two of: home, shop, food, work, play. Avoid "the shopping wedge"
  and "the housing wedge"; districts get a **flavour**, not a single function.
- **Signs in clusters:** greybox signage as coloured panels grouped at corners and stair heads; leave plain wall between clusters.
- **Faces to the street:** windows, counters and balconies face rails and paths, so the city "watches" you go by (also where NPC beacons go).
- **Keep the footprint:** if something feels empty, add content or fold the space vertically. Do not scale the hub up.

## 3. Transit is architecture: Chongqing and Tokyo

The two most game-like transit cities on Earth. Both treat rail as something buildings are built *around*, not beside.

### Chongqing: the 8D mountain city

- **Trains through buildings.** At **Liziba station** (Line 2 monorail, opened 2005), the monorail runs through a
  19-storey residential building, with the station on floors 6 to 8. The station and building were designed and built
  together, with noise-reduction equipment between station and homes. A viewing platform now draws tourists to watch
  trains disappear into the building.
- **Monorails on stilts along cliffs.** Line 2 follows the Jialing River on elevated track, hugging hillsides and
  diving between towers (Chongqing Rail Transit).
- **Many ground floors.** The **Kuixing Building** has a public plaza on its 22nd floor that is also "ground level" for
  the street above, and its first floor is ground level for the street below. Visitors' hotels have lobbies on "level 5"
  that look like the first floor from the street. A metro exit opens beside Kuixing Square, skipping the climb.
- **Hongyadong** is an 11-storey complex of stilt houses (Bayu *diaojiaolou* style) stacked up a cliff, with shops,
  restaurants and streets on several levels. Its 11th floor opens onto a city road; the bottom is the riverside.
- **Other vertical transit (well known, not from the fetched sources):** the Yangtze River cableway crosses the river in
  a cable car; long public escalators and lifts link streets at different heights; footbridges and skybridges join
  buildings across ravines.

### Tokyo: the station city

- **Railways built the city.** Tokyo's private rail companies developed land around their lines and built department
  stores, offices and homes at their stations, so **stations became the town centres** (Lee Kuan Yew World City Prize
  case study on Tokyo's rail development).
- **Stations are mega-buildings.** Shinjuku serves several rail companies across roughly 30 tracks, subway levels
  underground, bus and taxi stands on its edges, department stores stacked above, and underground passages leading
  directly to office towers. It is open to all surrounding streets, so it connects radially to the city.
- **Lines at different heights.** At Shibuya (well known, not from a fetched source), the Ginza Line arrives at the
  third floor of a building while other lines run deep underground; the station is a vertical stack of lines.
- **Life under the tracks (*gado-shita*).** Since about 1920, restaurants have filled the arches under the elevated
  line between Yurakucho and Shinbashi: yakitori joints and izakaya, with trains rumbling overhead. Newer projects do the
  same with style: **Nakameguro Koukashita** (700 m of shops and bars under the tracks), **mAAch ecute Kanda Manseibashi**
  (a 1912 brick viaduct turned into shops and a brewpub), and **Sanagi Shinjuku** under a highway. In Tokyo, unlike most
  Western cities, the space under a viaduct is a desirable place, not a dark and dangerous one.
- **The loop line.** The Yamanote Line circles central Tokyo and links its major hubs; most trips are "get on the loop,
  get off at the hub" (well known).
- **Alleys beside the giants.** Tiny bar alleys (*yokocho*) like Omoide Yokocho and Golden Gai survive next to huge
  stations: the calm, cramped counterweight to the crowd (well known).

### For Zenith: the transit layer

This is the biggest new idea for the greybox. Make transit part of the movement system, not scenery.

1. **The Zenith Line (Chongqing monorail).** A looping elevated line that does **not** follow the terrace rings. It
   climbs and dives with the terrain, **runs through at least 4 buildings** (one station inside a tower, Liziba style),
   hugs a cliff face for a stretch, and crosses a gorge on a high viaduct. Trains are moving platforms: you can land on
   the roof, grind the beam, or zipline under it. The beam itself is a grind rail.
2. **Station towers (Tokyo station city).** Each major station is a vertical town: platform level, shops and food above,
   a concourse below that leads straight into the underground layer. One station per 2 districts in the full hub; for the
   alpha, **Gatefront Central** is the station tower.
3. **Under-track streets (gado-shita).** Every elevated stretch of track has a strip of bars, food counters and stalls
   beneath it. This is where the underground bars and calm nooks naturally go, and it turns the line into a Lynch edge
   that people use instead of avoid.
4. **Many ground floors.** Every building that touches two terraces has a public "ground" on both. Signpost them like
   Chongqing: the floor number differs from what it feels like. Interiors become shortcuts between heights.
5. **Funiculars, lifts and escalators as landmarks.** A funicular up a steep slope, a glass lift tower, a covered
   escalator stack: slow for walkers, but their tracks and cables are grind and zipline routes for fast players.
6. **Cable car across a gorge.** One cable car line between two high points (Chongqing's river cableway): its cables are
   the longest zipline in the hub.
7. **A loop, but not a ring road.** One train loop links the districts' station towers (Yamanote), so "take the loop" is
   a way to get around for players who are not chaining movement. It can be a fast travel later.
8. **Noise, rhythm, light.** Trains every 30 to 60 s, audible across the district, with lights that sweep the street.
   A rumbling train overhead is the cheapest way to make a calm bar feel alive.

## 4. Verticality and uneven terrain

### What real hill cities do

- **Chongqing:** the street grid exists on many levels, linked by stairs, lifts, bridges and buildings; you navigate in 3D.
- **Hong Kong:** the Central–Mid-Levels escalator and elevated walkways carry people uphill and above traffic.
- **Italian hill towns and Mont-Saint-Michel:** streets wind up irregularly to a crown, with the key building at the top;
  you always know where "up" is.
- **Santorini:** buildings follow the cliff; roofs of one row are the terraces of the next.

### What games do

- CD Projekt Red carried Witcher-style verticality into Night City, with "lots of ways to go up and down"
  (megabuilding lifts, stairs, ramps, roof access) (Wccftech interview).
- Insomniac's Manhattan varies building height by district: the Financial District's tall towers make it easy to gain
  altitude and swing wide; Hell's Kitchen's lower buildings keep you near the street grid. Central Park was sized by
  building smaller and larger versions and testing which felt right to swing beside.
- The original Assassin's Creed made buildings feel taller by making the climb slow and deliberate (Game Developer,
  "The illusion of scale"). For us the opposite: speed shrinks space, so height must come in big, readable steps.

### For Zenith: surge, don't ring

The first greybox read as rings because each terrace was a flat circle. Break that:

- **Ridges and saddles, not rings.** Treat the hill as 3 to 5 **ridges** surging toward the Spire, with **saddles and
  gorges** between them. The terrace heights (+15, +45, +80, +120 m) become *average* heights; each district rises and
  falls ±10 to 20 m around them.
- **Platforms of different sizes.** Mix big plazas (40 to 80 m), medium courtyards (15 to 30 m) and tiny ledges
  (3 to 8 m). Avoid repeating the same platform size next to itself.
- **Height bands by district (Spider-Man rule).** Give each district a **height profile** that sets its movement style:
  - Tall and sparse (Aero Heights, Skyport): long swings, ziplines, big drops.
  - Low and tight (Jazz Quarter, Gatefront back streets): wall-run chains, grinds, alley parkour.
  - Mixed (Foundry, Harbor): cranes and cables over low sheds.
- **Skyline silhouette:** in a side view, the skyline should zigzag but trend upward to the Spire, like a stock chart in a
  bull market. No two adjacent buildings should share the same roof height (±3 m minimum).
- **Bridges at every level change.** Bridges between buildings across gorges and saddles, at several heights. Each one is
  a node: a small stall or bench, and a rail on each side.
- **Cliff buildings (Hongyadong).** At least one stilt-house stack per district built into a terrace wall, with streets
  entering at top, middle and bottom.
- **Uphill must be quick for the skilled, possible for everyone.** Updraft fountains, lift rails, escalators, funicular.
  The Spire's pull orb is the "home" button at the top of the chain.

## 5. Landmarks and sightlines

### Sources

- Walt Disney called the tall focal points that pull visitors along a path "weenies" (Sleeping Beauty Castle at the end
  of Main Street, with paths radiating from the hub in front of it). Game designers borrowed the term for any visual
  magnet (Game Developer, "What Mario learned from Mickey Mouse").
- Lynch: a landmark works by contrast with its background, and by being seen from many places. Distant landmarks give
  direction; local landmarks (a sign, a tree, a door) give the turn-by-turn memory.
- CD Projekt Red composes "golden frame" views and guides the player to them.

### For Zenith

- **Three tiers of landmark (my synthesis):**
  1. **Global:** the Spire. Visible from 95% of outdoor spots. Always "up and in".
  2. **District:** one per district (Great Keyaki, Bluenote Dome, Bubble Towers, Big Crane, Observatory, Cascade, Airship
     Mast) plus **the Zenith Line viaduct** as a moving landmark. Each should be visible from at least two neighbouring
     districts and have a unique silhouette at 300 m.
  3. **Local:** one per node: a giant sign, a tree, a statue, a neon clock, a vending machine wall. Unique colour or shape.
- **View corridors.** Every Spoke and every main rail line ends in a view of either the Spire or a district landmark.
  Do not block them with tall buildings; let the uneven skyline frame them.
- **Reveal moments.** Put a framed view at every **arrival**: top of a climb, exit of a tunnel or station, end of a
  zipline, the moment a train leaves a building. Hide the view just before (tight alley, tunnel), then open it up.
- **Silhouette test (greybox):** render the hub in flat black against the sky from 6 points around the canal. You should
  name the district from the silhouette alone.
- **Night readability:** each landmark gets a light signature (colour, pulse) so it reads at night and at speed.

## 6. Districts with real identity

### Sources

- CD Projekt Red gave each Night City district its own "main direction" and colour coding, planned from world-building
  logic (cheap housing here, harbour and warehouses by the sea), with shared rules for consistency.
- Insomniac: each Manhattan district has its own swing feel because of building height and density.
- Fiction (section 10): Ankh-Morpork and New Crobuzon feel real because each quarter has its own trade, people and smell.

### For Zenith

Each district gets a **one-line identity card** covering five things (my synthesis):

| Axis | Question | Example (Jazz Quarter) |
|---|---|---|
| Economy | Who works here and what do they sell? | Musicians, bar owners, record dealers, late-night food |
| Hours | When is it busiest? | Night |
| Movement | What is its signature toy? | Chrome rails, alley wall runs |
| Height profile | Tall/sparse, low/tight or mixed? | Low and tight |
| Sound | What do you hear first? | Saxophone, rain on glass, trains overhead |

Then **blur the borders**: put a sliver of each neighbour's trade near the edge (a Foundry tool shop at the edge of the
Jazz Quarter), so transitions feel natural instead of like wedge lines on a map.

## 7. A city built for the movement

### Sources

- **Mirror's Edge Catalyst (DICE):** built the whole city first in huge geometric chunks, then refined; "create the world
  as big as you want it to be, early"; signalled runnable surfaces with consistent cues; guaranteed routes from anywhere
  to anywhere with no dead zones; rebuilt districts that were not readable; used colour-coded movement prefabs as
  placement guides (Game Developer). Runner Vision paints the route red only when needed.
- **Insomniac's Spider-Man:** district height drives traversal style; swing points added on trees and lamp posts in the
  park so open areas still work.
- **Skate games and Sonic speed stages (from the hub outline):** the city is a skatepark of rails, ledges and gaps.

### For Zenith

- **Metrics first.** Use the hub outline's greybox metrics table as the law (anchor spacing 25 to 40 m, rail transfer gap
  6 to 10 m, terrace step 30 to 40 m, safe landing every ~60 m). Build a **metrics gym** in the greybox scene with every
  standard gap and height, and tune against it.
- **Every surface states its use.** One colour per movement verb (rails magenta, wall-run panels, grapple anchors), the
  same across the whole hub.
- **No dead ends.** Every pocket has a way up (wall run, grapple, updraft) or down (drop, hatch, rail). Check on the map.
- **Lines, not just spots.** A player at speed needs **chains**: rail > jump > wall run > grapple > rail. Draw the main
  chains on the map first, then place buildings to hold them up.
- **Two speeds for every place.** A walking route (stairs, lifts, escalators) and a flow route (rails, wall runs) through
  every district. Calm visitors and speed runners share the same city.
- **Open spaces need anchors.** Plazas, parks and the Crown Pool need lamp posts, trees, masts or floating drones as
  grapple points, or they become dead air for the movement.
- **Trains as movement.** Train roofs are moving platforms; the track beam is a grind rail; under-track arches are wall-run lanes.

## 8. Pacing: busy versus calm

### Sources

- Christopher Alexander, *A Pattern Language* (1977): **Activity Nodes** (concentrate activity in small hubs rather than
  spreading it thin), **Promenade**, **Intimacy Gradient** (spaces go from public to private as you move in), **Small
  Public Squares** (Alexander suggests public squares should be modest, around 18 m across, or they feel deserted),
  **Pedestrian Street**, **Street Cafe**, **Arcades**, **Sitting Spots**, **Raised Flowers**, **Holy Ground**
  (a few quiet sacred places in every city). Exact numbers are from memory of the book; check before quoting.
- Tokyo pairs mega-stations with tiny bar alleys and shrines tucked behind them.
- Sound sells life: the first Assassin's Creed's ambient audio (dogs, babies, musicians) makes the city feel busier than
  its crowds are (Game Developer).

### For Zenith: pressure and release

- **The rhythm (my synthesis):** busy strip (60 to 150 m) > threshold (gate, arch, stair, tunnel) > calm pocket
  (10 to 30 m) > busy again. From anywhere in the hub, a calm pocket should be within ~30 s of walking.
- **Calm pocket kit:** a bench or step to sit on, one tree or water feature, one view (Spire or sky), quieter music, no
  hordes, no rails crossing through. Examples: a rooftop shrine, a garden behind a station tower, a pier on the canal, a
  library courtyard, an empty sky pool.
- **Intimacy gradient for interiors:** public front (shop counter), semi-public middle (seating), private back (bar room,
  hidden door). Players love going one layer deeper than expected.
- **Busy has a centre.** Each district concentrates its crowd in 1 to 2 activity nodes (station plaza, market street)
  instead of spreading people evenly, which reads as empty everywhere.
- **Time and sound.** Ambient audio zones (crowd chatter, train rumble, music leaking from doors) do more for liveliness
  than more NPC models, and cost far less GPU. Budget crowds; spend on sound.
- **Hordes off = explore mode.** Calm pockets should still feel worth visiting when hordes are on: they are where the
  player breathes between fights.

## 9. Nooks, underground bars and secrets

### Sources

- Yurakucho's under-track izakaya, Golden Gai and Omoide Yokocho in Tokyo (section 3).
- **Kowloon Walled City** (demolished 1993): ~33,000 people in 2.6 hectares; buildings fused into one block, with
  alleys, rooftop playgrounds and shops at every level. It inspired many games (Stray, Shenmue II's Kowloon,
  Call of Duty Black Ops' rooftops) (Wikipedia; Rhizome).
- Prohibition speakeasies: the hidden door is the attraction.

### For Zenith

- **Every district hides one nook** that is not on the map: a bar under the tracks, a rooftop garden reached only by
  grapple, a shrine in a light well, a basement record shop.
- **Underground bars:** at least 3 in the hub: one under the Zenith Line arches (Yurakucho), one deep in the Jazz Quarter
  (the planned speakeasy), one in the Undercity (L-2) as the rough, Kowloon-style bar.
- **Doors that lead somewhere.** Prefer fewer, real interiors over many fake doors (RGG's lesson).
- **Rewards for curiosity:** a nook always pays (NPC, collectible, lore, a view, a shortcut).

## 10. What fiction teaches

| City | Source | Lesson for Zenith |
|---|---|---|
| **Ankh-Morpork** | Terry Pratchett, *Discworld* | A city is its **guilds and trades**: every street belongs to someone. Give each district and many buildings an owner, trade or guild, even if only in a sign. |
| **New Crobuzon** | China Miéville, *Perdido Street Station* | The **elevated railways radiate from one giant station** (Perdido Street Station) at the centre, crossing districts of very different peoples. A direct match for the Spire as a transit hub with lines fanning out. |
| **Kowloon-style "arcologies"** | William Gibson's Sprawl, Ghost in the Shell's Hong Kong-inspired city | Density as texture: wires, pipes, signs, laundry. Used sparingly, it says "people live here". |
| **Invisible Cities** | Italo Calvino | Every city described as one idea (a city on stilts, a city of threads, a city reflected in a lake). Give each district **one poetic idea**: the Harbor is "the city that flows downhill", Aero Heights "the city of bubbles". |
| **Tempest-style fantasy towns** | Isekai city-building anime | A town that grows during the story. Plan **visible growth**: scaffolding, cranes and new shops appear as progression advances. |
| **Neo-Tokyo** | Katsuhiro Otomo, *Akira* | Massive new towers rising from an old city's ruins: the Old City under the hill is the same idea. |

(Facts about these works are well known; the lessons are my synthesis.)

## 11. Lessons from the builders: Minecraft, Cities: Skylines, SimCity

These communities spend thousands of hours on what makes a city look real from above and from street level.

- **Terrain first.** Planet Minecraft builders terrace streets and buildings to "flow with the landscape", with retaining
  walls and stairs holding the terraces. Shape the land, then place roads, then buildings.
- **Contrast.** "Contrast between building heights, environmental changes, block palettes" is what makes a city
  interesting (Planet Minecraft).
- **Limited palette.** Use 5 to 8 main materials per area, not too few and not too many. For our greybox: a fixed set of
  greybox colours per district plus the shared movement colours.
- **Signs of age.** Damaged roofs, weathered paths, trees of different ages, a construction site.
- **Grow organically (Cities: Skylines detailers, common community advice):** start with a main road along the terrain,
  let side streets branch from it, and add the grid only where a planner "would have" (a new district). Old cores are
  irregular; new districts are ordered. That contrast reads as history.
- **Zone mixes, not zones.** City-builder players learn that pure zoning (all housing here, all industry there) makes
  traffic jams and dead streets; mixed-use and transit hubs fix both (Cities: Skylines tips, Steam discussions).
- **Transit first.** Experienced Skylines players plan metro and tram lines before dense zones, then put the densest
  buildings around stations: the Tokyo model in miniature.
- **Detail at the eye level.** Detailers spend most effort where the camera will be: street props, fences, planters,
  parked vehicles. For us, the eye level is **rail level and roof level** as much as street level.

## 12. Applying it to Zenith: the greybox rework checklist

Hand this to whoever is rebuilding the hub greybox. Ordered by impact.

### Shape

- [ ] Replace flat terrace rings with **3 to 5 ridges** surging toward the Spire, separated by gorges and saddles; each
      district varies ±10 to 20 m around its terrace height.
- [ ] Mix platform sizes (big plazas, courtyards, ledges); no two neighbouring roofs at the same height (±3 m).
- [ ] At least one **cliff building** (Hongyadong) per district with streets at top, middle and bottom.
- [ ] Bridges between buildings across every gorge, at more than one height.

### Transit

- [ ] Block out the **Zenith Line** monorail: a loop that climbs and dives with the terrain, passes **through** at least
      4 buildings (one with a station inside), hugs a cliff, crosses a gorge on a viaduct. The beam is grindable.
- [ ] **Gatefront Central** station tower for the alpha: platform, shops above, concourse below into L-1.
- [ ] Under-track strip of stalls and bars (gado-shita) under every elevated stretch.
- [ ] One funicular or glass lift tower and one cable car whose cables double as ziplines.
- [ ] Moving trains every 30 to 60 s on the greybox line (even as boxes on a spline) to test feel and noise.

### Density and life

- [ ] One **zakkyo tower** per district (4 to 8 floors, different business per floor, visible outside stair).
- [ ] Every 60 m at street level: one interactable and three life props.
- [ ] Sign clusters at corners and stair heads with blank wall between.
- [ ] Ambient sound zones placed per node (even placeholder loops).

### Landmarks and views

- [ ] Silhouette test from 6 canal points: each district nameable from its outline.
- [ ] Framed view at every arrival point (stair tops, tunnel and station exits, zipline ends).
- [ ] Spire visible from every open-air spot; each district landmark visible from two neighbours.

### Movement

- [ ] Draw the main **movement chains** on the top-down map before placing buildings.
- [ ] Walking route and flow route through every district.
- [ ] Grapple anchors in every open space (plaza, park, pool).
- [ ] No dead ends.

### Pacing

- [ ] A calm pocket within ~30 s walk of anywhere (bench, tree or water, a view, quieter sound).
- [ ] Each district's crowd concentrated in 1 to 2 activity nodes.
- [ ] One hidden nook per district; three underground bars in the hub.

### Alpha slice only (Spire Crown + Gatefront)

For the alpha, the minimum that proves the ideas: an uneven Gatefront with two ridges and a gorge; Gatefront Central
station tower with one Zenith Line stretch running through one building and over a viaduct to the Crown; an under-track
bar strip; one zakkyo tower; one cliff building; one calm pocket (a rooftop shrine or garden); the Spire pull orb; a
framed Spire view at the G1 arrival.

### Greybox fixes noted in feedback

- Z-fighting: never put two coplanar faces at the same height. Offset overlapping slabs by at least 2 cm, or merge them.

---

## Sources

### Urbanism

- Kevin Lynch, *The Image of the City* (1960): [Wikipedia](https://en.wikipedia.org/wiki/The_Image_of_the_City)
- Jane Jacobs, *The Death and Life of Great American Cities* (1961): [Wikipedia](https://en.wikipedia.org/wiki/The_Death_and_Life_of_Great_American_Cities)
- Christopher Alexander et al., *A Pattern Language* (1977): [Wikipedia](https://en.wikipedia.org/wiki/A_Pattern_Language), [pattern summary](https://www.patternlanguage.com/apl/aplsummary.htm)
- Disney "weenies": [What Mario learned from Mickey Mouse, part 3 (Game Developer)](https://gamedeveloper.com/design/what-mario-learned-from-mickey-mouse---part-3-decision-making-and-weenies), [Disney in a Minute: What is a Wienie? (TouringPlans)](https://touringplans.com/blog/disney-in-a-minute-what-is-a-wienie/)
- [Central–Mid-Levels escalator (Wikipedia)](https://en.wikipedia.org/wiki/Central%E2%80%93Mid-Levels_escalator)

### Chongqing

- [Liziba station (Wikipedia)](https://en.wikipedia.org/wiki/Liziba_station)
- [Line 2, Chongqing Rail Transit (Wikipedia)](https://en.wikipedia.org/wiki/Line_2_(Chongqing_Rail_Transit))
- [Chongqing Rail Transit (Wikipedia)](https://en.wikipedia.org/wiki/Chongqing_Rail_Transit)
- [The City Where Floor 20 Feels Like Ground Level (Karol Martyński)](https://karolmartyski.substack.com/p/chongqing)
- [Kuixinglou: the "22nd floor on the first floor" (Into Travel China)](https://intotravelchina.com/attractions/chongqing_attraction/kuixing_tower.html)
- [Hongyadong visiting guide (Trip.com)](https://www.trip.com/guide/attraction/hongyadong.html)

### Tokyo

- [Tokyo: Rail Development (Lee Kuan Yew World City Prize case study)](https://leekuanyewworldcityprize.gov.sg/case-studies/tokyo-rail-network/)
- [Shinjuku Station (Project for Public Spaces)](https://www.pps.org/places/shinjuku-eki-train-station)
- [Shinjuku Station (Wikipedia)](https://en.wikipedia.org/wiki/Shinjuku_Station)
- [What the world can learn from life under Tokyo's rail tracks (Bloomberg CityLab)](https://www.bloomberg.com/news/features/2020-09-10/what-the-world-can-learn-from-life-under-tokyo-s-rail-tracks)
- [Life under the tracks (Time Out Tokyo)](https://www.timeout.com/tokyo/nightlife/life-under-the-tracks)
- [Transport in Greater Tokyo (Wikipedia)](https://en.wikipedia.org/wiki/Transport_in_Greater_Tokyo)

### Game developers

- [How Cyberpunk 2077's Night City was built almost entirely by hand (80.lv)](https://80.lv/articles/interview-how-cyberpunk-2077-s-night-city-was-built-almost-entirely-by-hand/)
- [Cyberpunk 2077 has "lots of ways" to go up and down (Wccftech)](https://wccftech.com/cyberpunk-2077-has-lots-of-ways-to-go-up-and-down-as-cdpr-really-took-advantage-of-verticality/)
- [Art Direction Summit: Building Night City (GDC Vault)](https://gdcvault.com/play/1027571/Art-Direction-Summit-Building-Night)
- [Night City: how the megacity was built (Domus)](https://domusweb.it/en/architecture/gallery/2020/12/21/night-city-how-the-cyberpunk-2077s-megalopolis-was-built.html)
- [Japanese multi-tenant buildings and Like a Dragon's compact worlds (PC Gamer)](https://pcgamer.com/games/action/a-unique-aspect-of-japanese-architecture-turned-out-to-be-a-key-reason-the-like-a-dragon-games-can-reuse-assets-so-effectively-and-deliver-more-compact-memorable-open-worlds-than-western-cities)
- [Stranger Than Heaven's cities: highest density in RGG history (Automaton)](https://automaton-media.com/en/news/stranger-than-heavens-explorable-cities-offer-the-highest-density-in-rgg-studios-history-devs-say/)
- [Nagoshi: the era of game size being most important is ending (VGC)](https://videogameschronicle.com/news/yakuza-creator-nagoshi-says-the-era-of-game-size-being-most-important-is-coming-to-an-end)
- [How the Yakuza devs choose and craft the series' Japanese locales (Game Developer)](https://www.gamedeveloper.com/design/how-the-i-yakuza-i-devs-choose-and-craft-the-series-iconic-japanese-locales)
- [Making Insomniac's Spider-Man (Game Developer)](https://gamedeveloper.com/design/making-insomniac-s-i-spider-man-i-do-what-a-spider-can)
- [Marvel's Spider-Man (GDC Vault)](https://gdcvault.com/play/1026495/-Marvel-s-Spider-Man)
- [How Battlefield devs learned to build an open world for Mirror's Edge Catalyst (Game Developer)](https://gamedeveloper.com/design/how-i-battlefield-i-devs-learned-to-build-an-open-world-for-i-mirror-s-edge-catalyst-i-)
- [Runner's Vision in Mirror's Edge Catalyst (EA)](https://www.ea.com/news/runners-vision-in-mirrors-edge-catalyst)
- [Assassin's Creed: the illusion of scale (Game Developer)](https://gamedeveloper.com/design/assassin-s-creed-the-illusion-of-scale)

### Fiction and Kowloon

- [Kowloon Walled City (Wikipedia)](https://en.wikipedia.org/wiki/Kowloon_Walled_City)
- [Kowloon Walled City lives on in videogames (Rhizome)](https://old.rhizome.org/editorial/2011/sep/14/kowloon-walled-city-lives-videogames)
- [Ankh-Morpork (Wikipedia)](https://en.wikipedia.org/wiki/Ankh-Morpork)
- [Perdido Street Station (Wikipedia)](https://en.wikipedia.org/wiki/Perdido_Street_Station)
- [Invisible Cities (Wikipedia)](https://en.wikipedia.org/wiki/Invisible_Cities)

### Builder communities

- [How dynamic cities work (Planet Minecraft)](https://www.planetminecraft.com/blog/how-dynamic-cities-work/)
- [My techniques for fast, high-quality city building (Planet Minecraft)](https://planetminecraft.com/blog/my-techniques-for-fast-high-quality-city-building/)
- [Cities: Skylines 2 tips (PC Gamer)](https://www.pcgamer.com/au/cities-skylines-2-tips/)
- [Cities: Skylines quick starter's guide: transportation, districts and policies (Shacknews)](https://shacknews.com/article/88693/cities-skylines-the-quick-starters-guide---transportation-districts-and-policies)
