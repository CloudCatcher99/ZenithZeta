# Titanfall 1 and 2: wall running and slides

## What they learned
- **A wall run starts by pulling you toward the wall**, then gravity slowly wins. A designer first tested it inside Half-Life 2.
- **Tilt the view away from the wall, and start the tilt early**, while the jump toward the wall begins, so players can plan.
- **Players do not trust wall running at first.** Titanfall 2's campaign teaches it with spaces that force it.
- **Reward it with speed.** Wall runs and wall jumps must be faster than running or nobody uses them. Acrobatics reach about
  30 mph (about 13 m/s), over double the sprint speed.
- **Wall tops caused bugs**: runs starting near the top arced off the wall, which Titanfall 2 fixed.
- **Slides** give a small boost, and are harder to steer and stop. They are the normal ground movement code with small changes.
- **Never move the view without player input.** It is a main cause of motion sickness.
- Many advanced moves were found by testing systems as they arrived, not planned.

## For ZenithZeta
- We already tilt the camera on walls (8 degrees). Check that it starts before contact, not on contact.
- The tutorial needs at least one gap that only a wall run can cross.
- Test wall runs that begin in the top half metre of a wall.
- Keep a build flag or arena where odd move combinations can be tried. Emergent tricks are a feature.

## Sources read
- [Getting Titanfall's controls just right (Game Developer)](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)

## Leads, not read
- [Solving Titan Sized Problems: evolving Titan combat (GDC Vault)](https://gdcvault.com/play/1024056/Solving-Titan-Sized-Problems-Evolving)
- [How Respawn evolved Titan combat (Game Developer)](https://gamedeveloper.com/design/video-how-respawn-evolved-the-titan-combat-in-i-titanfall-2-i-)
