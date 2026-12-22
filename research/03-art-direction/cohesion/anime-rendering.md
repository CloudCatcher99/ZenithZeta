# Anime rendering in 3D

## Guilty Gear Xrd (the classic reference)
- Light is compared with a **threshold**: lit or shaded, nothing between.
- **Vertex colour** moves the threshold per area, so artists paint where shadow falls early.
- **Normals are edited by hand** to give clean shadow shapes on faces.
- Each character has its **own light**, not the scene's.
- Shade colour is the lit colour times a tint, for example warm red under skin.
- Outlines: a second, slightly larger, inside-out copy of the model. Width is stored in vertex colour.
- Inner lines use straight, axis-aligned UVs so they stay sharp up close.
- About 40,000 triangles and 500 bones per character, with stepped animation.

## Environments (solarpunk scene breakdown)
- Warm key light with cool fill.
- Leaves borrow normals from a **sphere**, so a tree shades as one soft form. Our v3 tree already does this.
- No outlines on grass.
- Detail comes from colour variation, not noisy textures.

## Hand-painted backgrounds
Kazuo Oga (Totoro, Princess Mononoke) works with about 21 colours, lays a wet base in 30 to 60 minutes, and paints the **essence** with true plant details. Detail sits at the focus, softness elsewhere.

## For ZenithZeta
- One shared toon shader for everything, with switches for outline and foliage.
- **Hull outlines draw a model twice.** With 200 enemies, use them near and drop them at distance.
- Shader features must work with the GPU Resident Drawer: no per-object property blocks.
- Study an MIT-licensed URP example before writing our own.

## Sources read
- [Guilty Gear Xrd's art style (GDC, PDF)](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf)
- [URP toon shader example (GitHub, MIT)](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample)
- [Solarpunk environment breakdown (Games Artist)](https://gamesartist.co.uk/solar-punk/)
- [What Kazuo Oga thinks about when he paints (Animation Obsessive)](https://animationobsessive.substack.com/p/what-kazuo-oga-thinks-about-when)
