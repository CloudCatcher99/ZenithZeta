# Game feel

An academic survey splits it into three jobs:

| Job | Means | Examples |
|---|---|---|
| **Physicality** (tuning) | movement reacts as expected | gravity, acceleration, friction |
| **Amplification** (juice) | important events feel big | hit-stop, shake, particles, sound |
| **Support** (streamlining) | the game reads your intent | coyote time, jump buffer, aim help |

- Numbers from it: Braid buffers a jump for 0.23 s. Disc Room delays death by up to 50 ms to forgive near misses. Hit-stop is a few frames.
- **Do the jobs in that order.** Juice cannot save bad tuning.
- Juice everything and nothing stands out. Save the biggest effects for parries, finishers and miniboss kills.

## For ZenithZeta
- We already have coyote time and jump buffer (0.12 s each), hit-stop and shake. Try a buffer of 0.15 to 0.2 s, since our player covers more ground per second.
- Rails, wall and grapple catches need the same forgiveness: a wider catch when the player is clearly aiming at one.
- Missing is hard to judge at speed. A short grace before damage lands (30 to 50 ms) is cheap to try.

## Source read
- [Designing Game Feel: a survey (arXiv)](https://ar5iv.arxiv.org/html/2011.09201)
