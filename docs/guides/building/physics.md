---
title: Physics
---

# Physics: Floating, Welds and Explosions

## Floating and sinking

Every unanchored part floats or sinks in water by its **Density**, compared with water (1):

- Below 1 it floats; 0.5 floats half out of the water.
- Above 1 it sinks.
- 0 (the default) uses the part's material: wood 0.6, metal 7.8 and so on.

For a hull that holds air, give the hull parts a low Density. **WaterDrag** (default 1, 0 to 10)
sets how much water slows the part.

A part that falls into water starts to float within a tenth of a second: the engine looks through
each water for new parts six times a second, and pushes the parts already in it on every physics step.

Players sink too when they carry a lot: set a player's **CarryWeight** (kilograms of gear) and from
25 kg they cannot swim up (see [Water](water.md)).

## Holes and flooding

| Property or call | What it does |
|---|---|
| Leaking | The part has a hole. While it is in water it fills up. |
| Flooded | How full of water the part is, 0 to 1. A full part no longer holds itself up; inside a [Boat](vehicles.md#holes-and-sinking) it is heavier than water, so the boat sinks. Lower it from a script to pump water out. |
| FloodRate | How fast a leaking part fills, as a share per second (0.05 fills it in 20 seconds). |
| Puncture() | Makes a hole (sets Leaking). |
| Repair() | Patches the hole. The water already inside stays until Flooded is lowered. |

An explosion with **PunctureParts** on makes holes in every part it reaches, so a hit boat takes on
water and sinks.

## Water parts

Turn on **IsWater** on a part to make it water in its own shape (box, ball or cylinder): players
swim in it and things float in it. A water part lets things through instead of being solid (in the
Creator it stays solid so you can click it).

## Welds

- **AutoWeld**: when the part is unanchored, the server welds it to every touching part that also
  has AutoWeld. A building or vehicle then holds together as one piece. `part:WeldTouching()` welds
  it at once from a script. A part gets at most 16 welds.
- **NoWeldBreaks**: explosions never break this part's welds. Use it for bunkers, bridges and
  anything a blast must not take apart.

An explosion with **AffectWelds** on breaks the welds of the unanchored parts it reaches (except
NoWeldBreaks parts), so walls and vehicles blow apart.

## Explosions and craters

| Explosion property | Default | What it does |
|---|---|---|
| DestroyTerrain | off | The explosion digs a crater when it goes off on or near the ground. |
| CraterScale | 1 | The crater's size compared with the usual size for the Radius (0 to 4). |
| PunctureParts | off | Parts the blast reaches start leaking. |
| TerrainPaint | "" | What the blast turns the ground into, as "From=To" rules. |

TerrainPaint examples: `"Grass=Dirt, Snow=Mud"` turns grass to dirt and snow to mud; `"*=Dirt"`, or
just `"Dirt"`, turns any ground to dirt. A rule for a named material wins over a `*` rule. Names are
terrain materials (`terrain:GetMaterials()`) or part material variants. It works with or without
DestroyTerrain; the scorched ground reaches a little past the rim and blends at the edge.
`explosion:SetTerrainPaint("Grass", "Dirt")` adds one rule, `explosion:ClearTerrainPaint()` removes
them all.

```lua
local boom = Instance.New("Explosion")
boom.Position = Vector3.New(0, 2, 0)
boom.Radius = 12
boom.DestroyTerrain = true
boom.TerrainPaint = "Grass=Dirt"
boom.PunctureParts = true
boom.Parent = Environment
```
