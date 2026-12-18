---
title: Bullets and Penetration
---

# Bullets and Penetration

`Environment:RaycastPenetrate` fires a bullet along a ray that goes through what it hits while it
has power left. Each stud of a material uses up that material's **resistance**, so a bullet with
power 6 goes through 6 studs of wood or 1 stud of concrete.

```lua
local hits = Environment:RaycastPenetrate(muzzle, direction, 12, 500)
for _, hit in ipairs(hits) do
    print(hit.Instance.Name, hit.Material, hit.Thickness, hit.PowerLeft)
    Environment:CreateBulletHole(hit.Position, hit.Normal, 0.3, 60, hit.Instance)
    if hit.Stopped then break end
end
```

`RaycastPenetrate(origin, direction, power, maxDistance = 1000, ignoreList = nil, passthroughMask = 0)`
returns every part, terrain and character hit, in order. Parts that cannot collide are skipped.

| Hit field | What it is |
|---|---|
| Instance | The part, terrain or character that was hit. |
| Material | What it is made of where it was hit, such as "Concrete" or "Grass". |
| Position, Normal | Where the bullet went in, and the surface's direction there. |
| ExitPosition, ExitNormal | Where it came out (or stopped), and the surface's direction there (zero when it stopped inside). |
| Distance | From the ray's start to where the bullet went in. |
| Thickness | How far it went inside: the thickness it went through, or how deep it got. |
| Resistance | The power one stud of this uses up. |
| Stopped | True when the bullet ended inside this. |
| PowerLeft | The bullet's power after this hit. |

## Resistance

Built-in values include wood 1, grass 1.5, concrete 6 and metal plate 15; sand stops bullets better
than dirt. Change them for the whole world, or per part:

```lua
Environment:SetPenetrationResistance("Concrete", 8)
print(Environment:GetPenetrationResistance("Concrete"))   -- 8
Environment:ResetPenetrationResistances()                  -- back to the built-in values

tank.FrontPlate.PenetrationResistance = 40   -- armour: harder than the sides, not thicker
```

A part's **PenetrationResistance** is -1 by default, which uses the value for its Material. Names
work with or without spaces and case ("Metal plate", "MetalPlate"); terrain textures use their own
names.

## Bullet holes

`Environment:CreateBulletHole(position, normal, size = 0.3, lifetime = 60, instance = nil)` leaves a
mark on a part or the ground; give the part as `instance` so the hole moves with it.
`Environment:ClearBulletHoles()` removes them all. Call it on the server: players get the hole's
place, size and lifetime from the server only. Each machine draws at most 512 holes; the oldest are
replaced.
