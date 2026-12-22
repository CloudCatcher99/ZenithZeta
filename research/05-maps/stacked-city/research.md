> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 10. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Stacked City: research and references

Second research pass, commissioned by CCR_Project on 2026-12-22. It adds to the city-building guide in the design repo
(`docs/hub/city-building-guide.md`) and does not repeat it. Each entry says what we took from it.

## What the two earlier maps taught us

| | Hub v3 ("the old map") | Combined map (Zenith Hub) | Stacked City |
|---|---|---|---|
| Strength | Packed blocks, tight alleys, platforms on platforms | Clean graded roads, landmarks, chasm, validator | Both |
| Weakness | Hard to read from a distance, metro hard to find | Bare sand between buildings, buildings without a purpose | See "Open points" in the README |

## Zoning: how real mixed cities stay mixed

- **Japan zones by nuisance, not by use.** Each zone sets the *most* disturbing thing allowed, and quieter uses stay allowed, so
  homes, shops and small workshops mix by default. Only the exclusive industrial zone keeps homes out. Shop size limits step up
  zone by zone, and wider streets allow taller buildings.
  ([Urban kchoze](https://urbankchoze.blogspot.com/2014/04/japanese-zoning.html),
  [land use zones](https://www.realestate-tokyo.com/news/land-use-zones-in-japan/))
  *Taken:* our zones have one main purpose but mixed floors, and the neighbour rules only forbid real conflicts.
- **Edo's town blocks (machi)** had their own head, alley gates that closed at night and their own fire brigades with standards.
  ([Edo](https://en.wikipedia.org/wiki/Edo)) *Taken:* numbered blocks as social units, and the two rival brigades.
- **Hong Kong's planning standards** give a service radius or ratio for clinics, sports and open space.
  (Hong Kong Planning Standards and Guidelines) *Taken:* parks, shrines, schools and civic halls repel their own kind, so
  they spread out. The standing grocery rule (one within 150 m) stays.

## Stacking: what makes a second and third street work

- **Streets in the sky failed** where they dead-ended, had no doors or windows on them, or could not be reached from the ground.
  They worked on slopes where the deck meets the ground, and with shops on them.
  (The Academy of Urbanism, article on streets in the sky) *Taken as hard rules:* every Upper Street run has stairs at both ends, shopfronts
  on it and crossings.
- **Hong Kong's footbridge network** works because main entrances sit at bridge level, and it is criticised for starving the
  street below. ([ArchDaily](https://www.archdaily.com/1040682)) *Taken:* it is a design rule and also a plotline (The Street Above the Street).
- **Chongqing**: squares some twenty floors up, hotel lobbies on "floor 5" that are at street level on the other side, and Hongya Cave's
  eleven storeys down a cliff. ([Karol Martyski](https://karolmartyski.substack.com/)) *Taken:* back doors one street lower, sky squares, cliff buildings.
- **Kowloon Walled City**: about 33,000 people on 2.6 ha, alleys 1 to 2 m wide, a network of upper passages that crossed the city
  without touching the ground, and roofs as the social space. ([Wikipedia](https://en.wikipedia.org/wiki/Kowloon_Walled_City))
  *Taken:* roof paths and rooftop homes. Alleys are 3 to 4 m here, because the player has to fit through at speed.

## Buildings with a purpose

- **Zakkyo buildings** (Yakuza): one stairwell, one new situation per floor.
  (PC Gamer on zakkyo buildings, Game Developer on Yakuza's locations) *Taken:* every building has a street use, an upper use and often a roof use.
- **CD Projekt on Night City**: contrast between neighbours, a few clear style layers, and empty space to make the full space readable.
  (80 Level interview) *Taken:* zone palettes and paving, open avenues, quiet green blocks next to dense ones.
- **Arcane's two cities**: symmetry above, patched and asymmetric below, about a dozen landmarks. (80 Level interview)
- **Gravity Rush**: exaggerated silhouettes so each level is recognisable from any angle. (PlayStation Blog)

## Side stories: how to carry 200 of them

- **CD Projekt**: a quest pitch is about four sentences, and only 5 to 10 % of pitches survive. *Taken:* all 210 quests are pitches of one or two
  sentences. Expect to cut.
- **Yakuza**: a side story needs one message you understand at a glance, and each district one activity you find only there.
- **Majora's Mask**: people on schedules, a notebook, and side quests that repeat the main theme in small.
  (Zelda Dungeon, two essays) *Taken:* named characters have a day place and a night place, and quests a time of day.
- **Storylets** (Emily Short): small pieces with conditions and effects instead of one long branch.
  ([emshort.blog](https://emshort.blog/2019/11/29/)) *Taken:* every quest is a record with needs, a choice and a reward, and plotlines
  unlock each other across districts.

## Crowds without the cost

One manager that moves everybody and GPU instancing, instead of an object with its own Update per person (Unity's advice for large
counts). `City.CityCrowd` does that.

## Not confirmed

Figures that could not be checked at the source were left out, among them frontage rhythm numbers often credited to Jan Gehl and
the floor-by-floor programme of Kampung Admiralty. Sources named without a link were read during research but their exact address was not kept.
