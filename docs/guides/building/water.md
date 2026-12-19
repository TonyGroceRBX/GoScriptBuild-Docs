---
title: Water
---

# Water

**Water** is a box of water players can swim in: lakes, rivers, pools and seas. Players have to
swim to stay up, run out of air under water, and can drown. Scripts decide how much of that
applies to each player.

## Add water

1. Open **Insert** and pick **Water** (or click **Sea level...** in the [Terrain](terrain.md) panel).
2. Move it, and resize it with the **Scale** tool's handles like a part. The top of the box is the
   water surface.
3. Set its properties:

| Property | What it does |
|---|---|
| Color | The water's color |
| Opacity | How murky the water is: 0 is a clear pool (you see about 32 studs down), 0.7 about 11 studs (default), 1 muddy (about 2 studs) |
| Look | The kind of water: Default, Ocean (choppy, lots of foam), Lake (calm), Tropical (glassy), Swamp (patches of weed), Murky (patches of mud) or Arctic (floating slush). Color and Opacity still set the colour and how clear it is |
| SurfaceImage | An approved decal ID drawn floating on the surface, such as leaves, lily pads or oil (0 for none) |
| SurfaceImageScale | How many studs one copy of the SurfaceImage covers (1 to 512, 16 to start) |
| WaveSpeed | How fast the surface moves (0 stops the waves) |
| Swimmable | Off makes the water only for looks: players walk through it |
| Seabed | The ground the Creator paints on the terrain under the water (Sand for new water; None leaves it alone) |

Turned or stretched water boxes work too.

!!! tip

    Put walls or ground around your water. A water box has no sides of its own: a player who
    swims out of its side falls out of the water.

## Swimming

Players swim when the water is deeper than their chest. In shallower water they wade (walk).

- **At the top** the player treads water with the head out (the *Swim Idle* animation) and stays
  there without pressing anything.
- **Move** and the player lies flat and swims (the *Swim Forward* animation). Swimming is slower
  than walking (10 studs a second). **Sprint** swims 1.5 times faster while stamina lasts.
- **Turning** is slow, as in real water: the body turns gradually and swims in a curve, and speed
  builds up and glides to a stop.
- **Under the top nothing holds the player up.** Stop swimming and they sink slowly to the bottom.
  Hold **Jump** to swim up. Swim forward while looking down to dive, or up to rise; looking straight
  ahead keeps the depth.
- **On the bottom** players do not walk: moving swims along the bottom.
- **Climb out** by swimming up to a dock, a bank, a pool edge or a boat and pressing **Jump**. In
  open water, Jump at the top just keeps the player treading water; holding Jump on the way up
  stops at the top instead of throwing the player out of the water.
- A player who jumps or falls in plunges under and has to swim back up.

Players hear a splash when they jump in and a swim sound while they swim. The screen turns blue
while their camera is under water.

## Sea floor

Pick a **Seabed** (Sand, Rock, Dirt, Mud, Grass, Snow, Ice or Cobblestone) and the Creator paints the
terrain under the water with it: every point inside the box's outline and under its top. Move or
resize the water and, half a second after you let go, the ground under its new place is painted too.
Ground the water no longer covers keeps the paint, like a dried-up shore; repaint it with the
Terrain tool's **Paint**. Opening a world never repaints anything.

## How it looks from above

Light fades the farther it travels through the water, so depth shows the way it does in real water:

- In shallow water you see the bottom, bent by the ripples, with moving bright lines of sunlight on it.
- Deeper down, the bottom and anything on it fade into the water's deep colour. Players swimming deep
  are hidden from people above the water.
- Foam forms where the water meets the shore, rocks and anything standing in it.
- The surface reflects more of the sky toward the horizon.

**Opacity** sets how far down you can see. On **Low** effects quality (Settings → Graphics) the water
is drawn the cheap way, as tinted glass without the depth fade; it stays mostly solid so deep things
do not show.

## Under the water

When the camera goes under the water, the view takes on the water's colour and fades into murk with
distance: about 60 studs at full **Opacity**, up to twice as far in clear water. Looking up, the surface
shows a bright window overhead and turns dark and mirror-like toward the sides, as real water does.

## Air and drowning

While a player's head is under water, an **air bar** appears above the stamina bar and runs down.

- Players have 15 seconds of air. Above water it refills 5 seconds of air per second.
- The bar turns red when less than 30% is left.
- With no air left, the player loses 10 health every second until they reach the surface or die.
- Air fills up again when the player respawns.

The server keeps track of air and does the damage, so it works the same for every player.

## Player settings

Every player has these properties. Set them on **PlayerDefaults** (in the Explorer, or from a script)
to change them for everyone; players get those values when they join and each time they respawn.
Change them on one **Player** from a server script to change just that player, for example while
they wear scuba gear.

| Property | Default | What it does |
|---|---|---|
| CanSwim | true | Off: the player is too heavy to swim. They sink, walk slowly on the bottom and can still drown |
| CanDrown | true | Off: no air is used under water and there is no drowning damage (scuba gear, a fish, a god mode) |
| SwimSpeed | 10 | Swimming speed in studs a second (0 to 1000) |
| MaxOxygen | 15 | Seconds of air (0 to 3600). 0 means no air at all |
| Oxygen | 15 | Air left now, in seconds. Set it to give air or take it away (player only) |
| OxygenRegen | 5 | Seconds of air regained per second above water |
| DrownDamage | 10 | Health lost each second with no air left |
| CarryWeight | 0 | Kilograms of gear carried in water. Up to about 10 swims nearly as normal; more slows swimming and makes treading water harder; from 25 (a soldier's full kit) the player cannot swim up and sinks |

Read-only, on each player:

| Property | What it tells you |
|---|---|
| IsSwimming | The player is swimming now |
| IsUnderwater | The player's head is under water |

## Water in scripts

Put these in a **ServerScript** (for example in ScriptService).

A swamp with lily pads (upload the picture as a Decal on the website first):

```lua
local pond = Environment:FindChild("Pond")
pond.Look = Enums.WaterLook.Swamp
pond.SurfaceImage = 123456   -- your approved decal ID
pond.SurfaceImageScale = 24
```

Longer breath and gentler drowning for everyone:

```lua
PlayerDefaults.MaxOxygen = 30
PlayerDefaults.DrownDamage = 5
```

Scuba gear: touching the gear part lets the player breathe under water; touching the dry-off part
takes it away again.

```lua
local gear = Environment:FindChild("ScubaGear")
local dryOff = Environment:FindChild("DryOff")

gear.Touched:Connect(function(hit)
    if hit:IsA("Player") then
        hit.CanDrown = false
        hit.Oxygen = hit.MaxOxygen
    end
end)

dryOff.Touched:Connect(function(hit)
    if hit:IsA("Player") then
        hit.CanDrown = true
    end
end)
```

An air pocket in an underwater cave that fills the player's air:

```lua
local pocket = Environment:FindChild("AirPocket")

pocket.Touched:Connect(function(hit)
    if hit:IsA("Player") then
        hit.Oxygen = hit.MaxOxygen
    end
end)
```

Heavy armor that stops a player swimming, and a faster swimmer:

```lua
Players.PlayerAdded:Connect(function(player)
    if player.Name == "Diver" then
        player.SwimSpeed = 16
        player.MaxOxygen = 60
    end
end)

local armor = Environment:FindChild("HeavyArmor")
armor.Touched:Connect(function(hit)
    if hit:IsA("Player") then
        hit.CanSwim = false
    end
end)
```

Change the water itself, and check who is in it:

```lua
local lake = Environment:FindChild("Lake")

lake.Color = Color.New(0.1, 0.5, 0.3)  -- a green swamp
lake.Swimmable = false                 -- frozen over

for _, player in ipairs(Players:GetPlayers()) do
    if player.IsUnderwater then
        print(player.Name .. " is under water with " .. math.floor(player.Oxygen) .. " seconds of air")
    elseif lake:IsPointInWater(player.Position) then
        print(player.Name .. " is in the lake")
    end
end
```
