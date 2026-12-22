> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 10. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Stacked City

The zoned, multi-tiered version of the hub. Commissioned by CCR_Project on 2026-12-22: the packing of Hub v3, the roads and landmarks of
the combined map, zoning blocks, buildings with purposes and a living city that can carry 200+ side quests.

**Build it:** ZenithZeta > Build Stacked City (about 90 seconds). It writes `Scenes/StackedCity.unity` and
`Scenes/StackedCity_Meshes.asset`, both generated and gitignored. The combined map (Build Zenith Hub) stays as it was, for comparison.

- [research.md](research.md): references and what each one changed
- [quests.md](quests.md): plotlines, characters and side quests (draft)

## The tiers

| Tier | Height | What it is | Who lives on it |
|---|---|---|---|
| Sky | towers, +50 to +150 m | Skybridges with a balcony ring at each landing, 8 sky squares | Money, views, the twentieth-floor park |
| Roofs | +6 to +45 m | Rooftop homes, gardens, courts, cafes, joined by roof paths | Roof Town, kite kids, the Roof Clinic |
| Upper Street | +7 m over the road | Walkways on both sides of busy streets, with their own shopfronts | Tailors, clubs, landlords |
| Street | ground | Zoned blocks, markets, courts, alleys | Everyone |
| Back street | one storey down | Where a slope falls away, the rear of a building opens on a lower street | Workshops, kitchens |
| Warrens | -12 m | Linked chambers: bars, night market, unlicensed repairs, shrines | People who prefer not to be found |
| Metro | -24 m | Three lines and one platform that is on no map | Commuters, the Stationmaster |
| Chasm floor | -54 m | Mine, haul road, cliff buildings up both walls | The shifts |

## Zoning

After the roads are planned, the land between them is flood-filled into blocks. Oversized pieces are split at about 0.8 ha. Every block gets
an address (district and number, counted outward from the Crown, such as `VJQ-02`) and one of twelve zones.

| Code | Zone | Floors | Upper Street | Notes |
|---|---|---|---|---|
| CIV | Civic and Guild | 5-9 | yes | court with a statue |
| COM | Commercial Core | 8-14 | yes | |
| MKT | Market Street | 4-7 | yes | covered market hall, narrow lots |
| NIT | Nightlife | 6-10 | yes | stacked signs, busiest after dark |
| MIX | Mixed Homes | 5-9 | yes | balconies, rooftop homes |
| RES | Quiet Homes | 2-4 | no | gardens, porches |
| CRF | Craft Quarter | 3-6 | yes | workshops |
| IND | Heavy Works | 4-7 | no | large lots, stacks |
| LOG | Docks and Depots | 3-6 | no | large lots |
| EDU | Learning and Care | 4-8 | yes | schools, hospitals, court |
| GRN | Gardens and Farms | 1-3 | no | park with pond and allotments |
| SAC | Shrine and Memory | 1-3 | no | gate, pagoda, memorial stones |

Weights per district are in `ZsDistrictMix`, one row for blocks on a main road and one for inner blocks. Neighbour rules: quiet homes never touch
heavy works, docks or nightlife. Works, docks, nightlife and quiet homes cluster. Parks, shrines, schools and civic halls spread out.
To change the feel of a district, change its row and rebuild.

## Every building has a purpose

Each lot gets an address, a name, a street use, an upper use and sometimes a roof use, picked from its zone's table (`ZsZone.ground`,
`.upper`). They are stored in `City.CityDirectory`, not on objects, because the buildings are merged into chunks. 61 story places from
`Assets/_Project/Story/city-story.json` replace an ordinary building in the right district and zone, marked with a gold lantern.

## Life

- `CityClock`: one day is 36 real minutes. Sun, sky, fog and lit windows follow it. `SetHour` jumps.
- `CityCrowd`: up to 420 walkers near the player, drawn with GPU instancing. How busy a path is depends on its zone and the time of day.
- `CityCast`: 103 named characters move between a day place and a night place.
- `CityPlaceHUD`: block and zone on entry, and the nearest building's name and uses, the tier and the time.

## Story data

`tools/story/*.txt` are the tables to edit. `python3 tools/story/build_story.py` checks them (places and people exist, 15 quests per
plotline, no requirement loops) and writes the JSON and `quests.md`. The quest system itself is M6; the data is shaped for it (id, needs, choice, reward).
**All lore is a proposal.** The largest one: the Ward Lantern that keeps the miasma out also makes it, so the mine, the lamp and the fog are one machine.

## Checks (2026-12-22)

- Zenith Hub validator: total 0. It does not look at the Upper Street, so that was probed separately with raycasts and a person-sized capsule.
- Upper Street: 298 runs, no gaps in the floor. 555 of 596 sampled stair ends step onto the ground within 0.7 m; the rest need a small jump.
- Groceries: every home lot is within 143 m of one (`ZsFillGroceryGaps`).
- Frame rate: no controlled benchmark yet. The owner saw 120 fps while playing, with a browser open.

## Open points

- Two Upper Street spots to fix: a market hall roof cuts headroom at (804, 178), and a stair foot sits 2 m under Broadway South at (242, -427).

- Interiors: buildings are solid boxes. Doors that open need a separate pass for the 61 story places.
- The chasm stays simple, as asked on 2026-12-18.
- No pathfinding: walkers follow fixed lines and do not react to the player.
