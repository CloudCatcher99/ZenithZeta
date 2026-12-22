# Rendering performance in Unity 6.7 (URP)

## What Unity recommends
- Keep the **SRP Batcher** and **GPU Resident Drawer** on. Turn static batching off, and leave the material's GPU instancing checkbox off.
- **Avoid MaterialPropertyBlock.** Objects using one leave the Resident Drawer. Use material variants.
- Forward+ with depth priming on Auto or Forced.
- The Resident Drawer saves CPU time but can **raise** GPU load. Measure both.
- Think in **milliseconds, not frames per second**. Profile a build, not the editor.
- Watch overdraw (fog, particles, glass). Cull small objects early with per-layer distances. Give post effects a fixed budget.

## Checked in our Alpha project (22 Dec 2026)
- Resident Drawer, GPU occlusion, SRP Batcher, Forward+ and depth priming are on. Static batching is off. This matches the advice.
- `RendererTint` uses property blocks on enemies and effects, so those drop out. Fine for 40 enemies, not for 200.

## Budget idea for our laptop target
| Goal | Time per frame |
|---|---|
| 60 fps minimum | 16.7 ms |
| 120 fps | 8.3 ms |
| 200 fps hub goal | 5 ms |

**Glass, neon bloom and miasma fog** are our art direction and also the three things that cost most in overdraw. Test them early on the laptop.

## Sources read
- [Choose a draw call method (Unity 6.7)](https://docs.unity.com/en-us/engine/6000.7/manual/analysis/graphics-performance-profiling/reduce-draw-calls/optimizing-draw-calls-choose-method)
- [GPU optimisation guide (Unity)](https://unity.com/en/how-to/gpu-optimization)
- Unity 6.7 manual, "GPU Resident Drawer performance" page
