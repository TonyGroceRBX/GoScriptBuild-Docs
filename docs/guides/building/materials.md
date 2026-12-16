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

## Where the textures come from

All textures are realistic CC0 (public domain) textures from [ambientCG](https://ambientcg.com).
Terrain uses the same textures at the same size, so a Grass part matches grass terrain.
Textures are placed with a little random offset, so large surfaces do not show repeating rows.
