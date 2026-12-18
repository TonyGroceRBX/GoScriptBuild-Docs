---
title: Making Hats and Helmets
---

# Making Hats and Helmets

A hat is a model (`.glb`, `.gltf` or `.obj`) uploaded as the hat asset type. The game places it on
the top centre of the character's head and moves it with the head. Make it in the head's own
units, using the sizes on this page, and it fits without any scaling.

## Hat space

- The origin (0, 0, 0) is the **crown**: the top centre of the head.
- **Y is up**, so everything on the head is below 0, and a tall hat rises above 0.
- **+Z is forward**, the way the face looks. +X is the character's left.
- 1 unit is the head's unit: the head is 0.5146 units wide.

## The head

| What | Size |
|---|---|
| Head box (width x depth x height) | 0.5146 x 0.5146 x 0.4552, from Y = 0 down to Y = -0.4552 |
| Skull above the ears | an oval: half width 0.2413 (X), half depth 0.2573 (Z) |
| Rounded top edge | radius 0.10 |
| Rounded bottom edge | radius 0.09 |
| Ears | on both sides, from Y = -0.185 to Y = -0.295, reaching out to X = ±0.2573, about 0.065 deep |
| Eyes of the default face | tops at about Y = -0.14 |
| Neck | radius 0.13, under the head |

The skull is deeper than it is wide, so a round hat that fits the sides is too tight at the front
and back. Use an oval opening, as wide as the skull plus your gap and 1.066 times as deep.

## Rules for a good fit

- Keep at least 0.004 between the hat and the head everywhere, or the head shows through the hat
  when the character moves.
- A cap band or helmet brim should sit above Y = -0.11 at the front, so the eyes stay visible.
  It can come lower at the sides and back. Stay above Y = -0.185 at the sides to clear the ears,
  unless the hat is meant to cover them.
- A brim or visor can reach past the head box. Large hats are fine; the shop preview frames the
  whole hat.
- Keep the triangle count modest (a few thousand is plenty). Hats are drawn for every player in a
  server.

## Examples

- **Steel helmet**: a dome whose opening is the skull oval plus 0.03, its top at Y = 0.035. The brim
  is at Y = -0.10 in front and drops to Y = -0.17 at the sides and back, with a small outward lip.
- **Kepi**: a band 0.012 out from the skull, at Y = -0.09 in front and Y = -0.115 at the back, a body
  that slopes back to a smaller tilted top, and a short visor tipped down 12 degrees.
- **Baseball cap**: a crown from about Y = -0.05 up to Y = 0.2, with a peak sticking out at
  the front.
