---
title: Materials
---

# Materials

A part's **Material** sets what it looks like and how it sounds to walk on. Each material can
also show one of several textures, chosen with **MaterialVariant**.

## Choose a material in the Creator

1. Click **Material** in the ribbon and pick a material, such as Grass or Metal.
2. If the material has more textures, a grid of them opens next to the list. Click one to
   choose it, or keep **Default**. Double-click to close the grid.
3. Pick the **Brush** tool and click parts to apply the material and texture. Ctrl+Z undoes it.

The part's color tints the texture, so one texture works for many colors.

## From a script

```lua
part.Material = Enums.PartMaterial.Grass
part.MaterialVariant = "grass005" -- one of Grass's textures; "" is the default
```

To find a texture's id, brush it onto a part and read **MaterialVariant** in Properties.
Variant ids are lowercase letters, numbers and dashes. A part shows its material's default
texture when the id is empty or does not belong to its material.

## Your own pictures (custom materials)

Use any picture as a part's texture:

1. On the website, upload a PNG as a **Decal** in **Create**. Moderators check it like any decal.
2. When it is approved, open its shop page and note its ID (the number in the address).
3. In the Creator, select the parts, open **MaterialVariant** in Properties and pick
   **Custom image (decal ID)...**. Type the ID and click **Use**.

The part keeps its material's bumps and shine, with your picture repeated over it. The part's
color tints the picture, so use white to show its own colors. Square pictures that repeat
seamlessly look best.

From a script:

```lua
part.MaterialVariant = "decal-1234" -- decal 1234 as the picture; "" goes back to the default
```

Players download each picture once. Until it arrives, the part shows its material's default texture.

## Where the textures come from

All textures are realistic CC0 (public domain) textures from [ambientCG](https://ambientcg.com).
Terrain uses the same textures at the same size, so a Grass part matches grass terrain.
Textures are placed with a little random offset, so large surfaces do not show repeating rows.

## Transparency

Every part has a **Transparency** setting from 0 (solid) to 1 (invisible). A part at 1 is not drawn
at all but still collides, so you can use it for invisible walls, floors and trigger areas. Turn off
**CanCollide** as well if players should walk through it.

```lua
part.Transparency = 0.5 -- half see-through
part.Transparency = 1   -- invisible
```

Transparency is the same value as the alpha of the part's **Color**: changing one changes the other.
