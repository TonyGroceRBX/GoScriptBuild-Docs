---
title: Water
---

# Water

**Water** is a box of water players can swim in: lakes, rivers, pools and seas.

## Add water

1. Open **Insert** and pick **Water** (or click **Sea level...** in the [Terrain](terrain.md) panel).
2. Move and resize it like a part. The top of the box is the water surface.
3. Set its properties:

| Property | What it does |
|---|---|
| Color | The water's color |
| Opacity | 0 is clear, 1 is solid color (default 0.7) |
| WaveSpeed | How fast the surface moves (0 stops the waves) |
| Swimmable | Off makes the water only for looks: players walk through it |

Turned or stretched water boxes work too.

## Swimming

Players swim when the water reaches their chest:

- Move with the usual keys. Swimming is a little slower than walking.
- Hold **Jump** to swim up. Let go and you float gently back up to the surface.
- Walk forward while looking down to dive, or up to rise.

Players hear a splash when they jump in and a swim sound while they move. The screen turns blue
while their camera is under water.

## Water in scripts

```lua
local lake = Environment:FindChild("Lake")

lake.Color = Color.New(0.1, 0.5, 0.3)  -- a green swamp
lake.Swimmable = false                 -- frozen over

if lake:IsPointInWater(player.Position) then
    print(player.Name .. " is in the lake")
end
```
