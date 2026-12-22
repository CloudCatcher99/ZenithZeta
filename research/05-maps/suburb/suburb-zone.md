> **Reading copy**, taken on 22 Dec 2026 from ZenithZeta_Alpha PR 7. Edit the original there, not this copy. File paths in the text refer to the ZenithZeta_Alpha repo.

# Suburb zone behind Gate 1 (M5)

Requested by CCR_Project. Roadmap: `ZenithZeta` repo, `docs/alpha-roadmap.md`, milestone **M5** ("walk from the hub
through the gate into the suburb and back without hitches"). Builder: `Assets/_Project/Scripts/Editor/SuburbZoneBuilder.cs`
(menu **ZenithZeta > Build Suburb Zone**). Runtime: `Assets/_Project/Scripts/Runtime/Zones/`.

## 1. How to try it

1. **ZenithZeta > Build Suburb Zone** (writes `Scenes/SuburbZone.unity`, adds it to the END of the build profile's list).
2. **ZenithZeta > Build Hub Slice** (Gate 1 now has the Gate Road instead of the old road stub).
3. Open HubSlice, press Play, take the Spiral Rail or the spine avenue south to Gate 1 and keep going.
   You can also play `SuburbZone` on its own (it has its own player, camera and HUD).

Both scenes are generated and gitignored (like the hub). Build them locally.

## 2. Hub to suburb without a loading screen

The suburb is not a separate little world. It sits in the **same world space** as the hub, south of Gate 1, so arriving
is just running out of a tunnel.

```
 hub (Ring Road) ── G1 arch ── canal bridge ── Gate Road (cut) ──┐
   z = -580          -613          -616..-646      -648..-760     │  S-bend tunnel (no sight line)
                                                                 └─ -760 → (30,-810) → (30,-850) → -900 ── shutter
                                                                                         ramp down to -6 m
 suburb (own scene): z = -960 (north edge) .. -1580 (miasma wall), x = -300 .. 300, ground at -6 m
```

`ZoneStreamer` (on the Gate Road object in the hub scene) reads ONE number each frame: how far the player is along
Gate 1's outward axis (metres south of the Spire).

| Distance | What happens |
|---|---|
| > 560 (Ring Road near G1) | start `LoadSceneAsync("SuburbZone", Additive)` at low background priority |
| < 450 (back in the city) | unload the suburb (frees memory) |
| > 832 (inside the S-bend) | put the hub to sleep: its objects switch off a few per frame (1 ms budget) |
| < 814 | wake the hub the same way (hysteresis so standing on the line does not flicker) |
| shutter at ~894 | a door that stays shut until the suburb is loaded: speed can never outrun streaming |

While the hub sleeps, a skyline stand-in (a handful of boxes for the Spire, Assay Tower and both cones) is shown so the
city does not vanish when you look back from a rooftop. A respawn that teleports you deep into a sleeping hub wakes it
all at once. A hub-side checkpoint at the start of the Gate Road means respawns never land in an unloaded suburb.

When the suburb loads on top of the hub, its own player, camera, HUD, sun and volume switch themselves off
(`SingleInstance`), and everything in the suburb that needs the player finds the active one at runtime. The wave and
upgrade-card HUDs live on an unguarded "Zone HUD" object for that reason.

## 3. The suburb (greybox)

A Japanese suburb, lower and less developed than the hub, with the miasma pressing in from the south.

- **Gate 1 outpost** (north edge): sandbag chevrons, tents, trucks, radio mast (grapple), konbini, SUB_01.
- **Shotengai**: the main street (x = 0) lined with shops; an arcade frame with two long rails on top (grind or hang).
- **Residential grid**: 48 x 40 m lots between 8 m lanes. Two-storey houses with pitched roofs (both slopes are solid:
  rooftop running), block walls (mantle/vault), small apartments with open walkways, parking, rice paddies. About one
  house in eight has lost its roof (the siege).
- **Movement lines**: a power line on every east-west lane at 8 m (grind on top, zipline underneath), signal masts with
  grapple points at every third crossing (the town is low, so swinging needs anchors), the shotengai arcade rails,
  the railway tracks, river and bridge hand rails.
- **Landmarks**: school (three storeys, gym, schoolyard: horde defence set piece, SUB_03), supermarket with car park
  (groceries near homes, hub guide rule), park with a big tree, elevated railway across the whole zone with a station
  and a wrecked train, a water tower (east edge, way-finding), a river channel with three bridges, and the shrine hill
  with torii stairs (the top of the zone, SUB_02).
- **Siege**: barricades, wrecked and burning cars, miasma crystals and the purple miasma front at the south wall.
- **Horde**: one `HordeDirector` with spawn points on the lane crossings plus the miasma edge. `startOnPlay` is off;
  `ZoneArea` calls `Begin()` when you walk in and `Halt()` 3 s after you leave, so no waves run while you are in the
  hub. `maxSpawnDistance` (85 m) keeps groups near you in a zone this size. Hordes off (H) works as everywhere.

Checkpoints: outpost, shotengai, schoolyard, station platform, shrine top.

## 4. Hooks for M6 (missions and the intro questline)

Not built yet, on purpose: missions are the next step. What is in place for them:

- `Zones.ZoneEvents`: static bus with `Entered(zoneId)` / `Left(zoneId)` and `Current` ("hub" or "suburb").
  A "reach the suburb" objective subscribes to `Entered`; "return to the hub" to `Left`.
- `HordeDirector.Begin()` / `Halt()` / `Running` plus the existing `WaveCleared` event: a "defend the school"
  objective can run waves on its own terms (today `ZoneArea` starts them on entry; a mission can take over that switch).
- Placeholder NPCs `SUB_01` (outpost captain), `SUB_02` (shrine keeper, candidate for the optional boomerang map quest),
  `SUB_03` (survivor at the school). Hub NPCs keep the `NPC_xx` ids.

### Intro questline plan (placeholder NPC now, intro cutscene later)

The intro questline (tutorial ending in the **shield** reward) should not care what started it. Proposed shape for M6:

1. A `QuestLine` asset (ScriptableObject): ordered steps, each an objective (talk, reach zone, defend N waves, ...) and
   a reward (the last one unlocks the shield).
2. One entry point, `QuestLog.Begin(QuestLine line, string source)`. Anything can call it.
3. **Now**: the placeholder NPC (NPC_01 on Zenith Square, next to the player start) calls `Begin(intro, "npc")` when
   you talk to it.
4. **Later**: the intro cutscene's last frame calls `Begin(intro, "cutscene")` and the NPC stops offering it
   (it checks `QuestLog.HasStarted(intro)`). No quest logic moves; only the trigger changes.
5. Save data stores which lines started and which step they are on, so a cutscene added later does not replay for
   players who already started the line from the NPC.

## 5. Performance notes

- The suburb is built on the same rules as the hub: every static block goes through `Block()` (isStatic), then
  `ZFightFixer.Fix` and `StaticMeshCombiner.Combine` run on the zone root.
- With the hub asleep, the suburb frame only pays for the suburb. Check F2 at the outpost and on the shrine top.
- Things to measure on the PC: the frame where the async load integrates (should be spread by the low background
  priority), the hub sleep/wake frames (1 ms budget per frame), and the shutter never closing in your face at top speed.
