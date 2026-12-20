---
title: Making Hats and Helmets
---

# Making Hats and Helmets

A hat is a model (`.glb`, `.gltf` or `.obj`) uploaded as the hat asset type. The game places it on
the top of the character's skull, sizes it to the skull and moves it with the head. Make it in hat
space, using the sizes on this page, and it fits both the male and the female head.

Hair is made the same way and uploaded as a hat, so a character wears a hat or a hair, not both.
For strands with ragged tips in a `.glb`, give the texture a clear (transparent) background and set
the material's alpha mode to `MASK`: the website and the game then cut the clear parts away.

## Hat space

- The origin (0, 0, 0) is the **crown**: the top centre of the skull.
- **Y is up**, so everything on the head is below 0, and a tall hat rises above 0.
- **+Z is forward**, the way the face looks. +X is the character's left.
- In hat space the skull is **round**: 0.5146 units wide and 0.5146 units deep where a hat band
  lies. A real skull is narrower than it is deep, so the game squeezes the hat to fit: across to
  about 0.47 of its width, front to back to about 0.64 of its depth, and in height to about 0.56.
  Make a round hat; the game makes it oval.

## The head

The skull is a dome. It is narrow at the crown and reaches its full width a quarter of a unit
lower, where a hat band lies.

| Height (Y) | Half width (X) | To the front (Z) | To the back (-Z) |
|---|---|---|---|
| -0.02 | 0.134 | 0.118 | 0.130 |
| -0.05 | 0.177 | 0.160 | 0.166 |
| -0.10 | 0.216 | 0.210 | 0.215 |
| -0.15 | 0.239 | 0.232 | 0.238 |
| -0.20 | 0.251 | 0.251 | 0.255 |
| -0.25 | 0.257 | 0.257 | 0.257 |

| What | Where |
|---|---|
| Hat band line (the skull's full width) | Y = -0.20 to Y = -0.28, radius 0.257 |
| Tops of the ears | about Y = -0.29, reaching out to X = ±0.30 |
| Brows | about Y = -0.30 |
| Eyes | about Y = -0.34 |

The numbers are the larger of the male and the female head, so a hat that clears them clears both.

## Rules for a good fit

- Keep at least 0.008 between the hat and the head everywhere, or the head shows through the hat
  when the character moves.
- A band, rim or brim that should sit on the head belongs between Y = -0.20 and Y = -0.28. Its
  opening needs a radius of 0.265 or more.
- Keep a brim above Y = -0.28 at the front, so the brows and the eyes stay visible, and at the
  sides, to clear the ears, unless the hat is meant to cover them.
- Hats made for the earlier box-shaped head have their band near Y = -0.10. They still load, but
  they sit on top of the new skull instead of around it: move the band down to the band line.
- A brim or visor can reach past the head. Large hats are fine; the shop preview frames the
  whole hat.
- Keep the triangle count modest (a few thousand is plenty). Hats are drawn for every player in a
  server.

## Examples

- **Steel helmet**: a dome that follows the skull table with 0.03 added, its top at Y = 0.03. The
  rim is at Y = -0.22 in front and drops to Y = -0.27 at the sides and back, with a small outward
  lip.
- **Kepi**: a band 0.012 out from the skull, at Y = -0.21 in front and Y = -0.25 at the back, a body
  that slopes back to a smaller tilted top, and a short visor tipped down 12 degrees.
- **Baseball cap**: a crown that follows the skull from Y = -0.24 up to Y = 0.02, with a peak
  sticking out at the front.
