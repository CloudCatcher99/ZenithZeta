# Making speed feel fast

## Techniques that keep coming up
1. **Pull the camera back while widening the view.** The character stays the same size and the world rushes past (Formula Fusion).
2. **Thin objects close to the path**: poles, fences, lamps, rail ties at mid distance.
3. **Stripes on the ground and walls** that flick by.
4. **Motion blur, shake, sound.** Wind pitch and volume should follow speed.
5. **Spend detail in slow places.** Nobody sees art on a long straight. Put it in corners, landings and plazas.
6. **Arena size changes perceived speed.** Hugo Martin on Doom Eternal: too big feels slow, too small frustrates.

## Camera traps (third person)
- Tie distance and FOV together. Changing them separately makes the character seem to change size.
- Whisker rays should find walls early and swing the camera away, but **the player's input always wins**.
- Treat hills differently from walls: rise over them.
- Thin columns should not push the camera around. Tag them as ignorable.
- If something blocks the view from behind, pull the camera in instead of sideways.
- Leave a gap to the near clip plane, or fade the character out.

## For ZenithZeta
- `SpeedCamera` already does FOV 70 to 98, distance and shake. It stops at walls with one sphere test. **Whiskers and a "thin object"
  tag are the next step** in a city full of poles, signs and skybridges.
- Motion blur, shake and FOV change need sliders. See [accessibility](../../02-game-development/design/accessibility.md).
- Lay lamp posts and sign brackets along rail lines at a regular beat. They act as a speedometer.

## Sources read
- [How Formula Fusion nailed the feeling of fast (Unreal Engine)](https://www.unrealengine.com/developer-interviews/how-formula-fusion-nailed-the-feeling-of-fast)
- [Making characters feel lightning fast (80 Level)](https://80.lv/articles/how-to-make-game-characters-feel-lightning-fast)
- [Notes on "50 Game Camera Mistakes" (Matellion)](https://matellion.blogspot.com/2016/08/50-common-game-camera-mistakes-and-how.html)
- [Dynamic third-person camera (Unreal Engine)](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera)
- [Evolving the combat design of Doom Eternal (Game Developer)](https://www.gamedeveloper.com/design/q-a-evolving-the-combat-design-of-id-software-s-i-doom-eternal-i-)
## Leads, not read
- [50 Camera Mistakes, the talk (GDC Vault)](https://gdcvault.com/play/1020460/50-Camera)
