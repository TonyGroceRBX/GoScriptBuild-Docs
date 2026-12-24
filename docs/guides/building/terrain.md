---
title: Terrain
---

# Terrain

Terrain is ground you sculpt and paint in the Creator: hills, valleys, paths and riverbeds that
players walk on, with footstep sounds that match the texture under their feet.

## Start with flat terrain

In **New world**, pick the **Flat Terrain** template. It starts with a 512 × 512 stud grass field
instead of a baseplate, ready to sculpt.

## Make terrain

1. Click **Terrain** in the ribbon. The Terrain panel opens in the corner of the 3D view.
2. Pick a tool and drag with the left mouse button:
    - **Raise** builds up hills. **Lower** digs down.
    - **Smooth** softens bumps and edges.
    - **Flatten** levels the ground to where you start. Turn on **Plane lock** and type a height
      to flatten everything to that exact height instead.
    - **Grow** widens hills and ridges outward. **Erode** wears their edges away.
    - **Paint** colors existing ground with the chosen texture.
    - **Replace** repaints only one texture: pick the texture to replace in **Replace**, and the new
      one in the swatches. Other textures under the brush stay as they are.
3. Change **Size** (brush width in studs) and **Strength** (how fast it shapes) with the sliders.
   Click **Round** to switch to a **Square** brush for straight edges and roads.
4. Press **Ctrl+Z** to undo a stroke and **Ctrl+Shift+Z** to redo it.
5. Click **×** on the panel, or pick another tool, to stop editing terrain.

The first stroke in a world adds a **Terrain** object to it. New ground starts just under the
surface you click and appears only where the brush shapes it, so raising a hill on a baseplate
makes just the hill. Grow, Erode, Replace and Plane lock change ground that already exists.

## Generate terrain

Click **Generate terrain...** in the Terrain panel. Drag the sliders; the value shows beside each one.

| Setting | What it does |
|---|---|
| Land | Flat, Hills, Mountains, Dunes, Islands, Canyons or Coast |
| World size | From 256 × 256 up to 16384 × 16384 studs |
| Seed | The same seed always makes the same land; **New** picks another |
| Hill height | Taller or flatter land (0.25× to 4×) |
| Ground at | The height of the land's base (and of the sea for Islands) |
| Paint grass, rock, sand and snow | Grass on flat ground, rock on slopes, sand low down, snow on peaks. Turn it off to use one **Texture** everywhere |
| Sea on (Coast) | The edge of the map that is open sea |
| Fill the sea with water (Islands, Coast) | Adds a 128-stud-deep **Sea** over the whole map when the land is ready |
| Sea floor (Islands, Coast) | The ground the sea paints under itself (see [Water](water.md#sea-floor)) |

Worlds up to 2048 studs wide have a height point every stud. Bigger worlds space the points out
(2, 4 or 8 studs apart, shown beside the slider) so the same amount of data covers more ground: hills
and coasts stay smooth, small bumps are coarser.

**Islands** makes separate islands of different sizes and shapes with deep sea between them: the
sea floor drops off a short way from each beach to about 90 studs down, and the edges of the map are
open sea.

**Coast** makes a landing coast, for maps such as a beach assault: the edge you pick in **Sea on** is
open sea about 60 studs deep (deep enough for ships), then the sea floor rises to a wide sand beach,
then steep bluffs about 32 studs high. Every few hundred studs a gentle valley leads up through the
bluffs, a way up for players and vehicles. Behind the bluffs is rolling farmland with three flat
spots for towns, and the land rises into hills and mountains toward the far edge. **Fill the sea with
water** fills only the sea side, up to the beach, so trenches you dig inland stay dry.

Generating replaces the world's terrain. **Ctrl+Z** brings the old terrain back.

The land is made in the background, so the Creator keeps running: the button shows
**Generating... %** until it is done. On a big terrain the ground becomes solid a few regions at a
time, starting nearest the camera; each region keeps its old ground until its new ground is ready.

## Sea level

Click **Sea level...**, drag **Water top** (and **Depth**, 128 studs to start), pick a **Sea floor**
and press **Fill with water**. A [Water](water.md) box named **Sea** fills the terrain's area up to that
height, so every valley under it becomes a lake, and the ground under it is painted with the sea
floor. Run it again to move the sea.

- **Water top** starts 2 studs under the land's usual height (never above 0), so a flat world is not
  flooded. If the world already has a Sea, it starts at that Sea's top.
- **Slope the ground down into the sea at the edges** (on by default): the terrain's outer edge
  sinks under the water and rises back to its own height further in, so the land meets the sea
  with a shore instead of ending in a wall. **Shore width** (16 to 512 studs, 96 to start) sets how
  far in the shore reaches. It only lowers ground, never raises it.
- **Rivers, lakes and bays**: use **Lower** to dig ground below the water top anywhere on the map,
  before or after you add the sea. The sea's water fills it.
- **Ctrl+Z** undoes the water first, then the shore. The sea floor paint stays.

## Flatten terrain to model

Put a building, a sidewalk or any model where you want it, sunk into the ground as deep as you like.
Select it (Shift+click to select several), open the **Terrain** panel and click **Flatten terrain to
model**. The ground under each selected thing becomes a flat pad just under its bottom: hills there are
cut down, dips are filled up. Around it the ground blends back into the land over a few studs (more
for big models, up to 16). Holes stay holes. It is one **Ctrl+Z** step.

Each selected thing can be at most 1024 studs on a side.

## Tunnels

The ground is a height map: it has one height at each point, so a brush cannot hollow it out. A tunnel
is made another way: a hollow lined with parts under the ground, with the ground opened only where the
tunnel comes out of it.

1. Put a **part** through the hill where the tunnel should be. The tunnel's inside is as wide, as high
   and as long as the part, and slopes the way the part does. Let both ends stick out of the ground.
2. Select the part, open the **Terrain** panel and click **Dig tunnel along part**.

The ground opens at the mouths, the tunnel gets a floor, two walls and a roof (a model named
**Tunnel**, made of ordinary parts you can recolour, resize or delete), and your part is taken away. It
is one **Ctrl+Z** step. Deeper in, the ground stays whole above the roof.

A tunnel is at least 4 studs wide and high and at most 512 studs long. For a longer one, or one that
turns, dig several, each ending inside the last. The lining is a little thicker than the distance
between two terrain vertices, so nobody sees a gap beside the mouth.

Server scripts dig one from the middle of the floor at one end to the middle of the floor at the other:

```lua
local tunnel = terrain:DigTunnel(Vector3.New(0, 2, -60), Vector3.New(0, 2, 60), 12, 11)   -- width, height
tunnel.Name = "Mine entrance"
```

It counts against the same edit budget as the region methods.

## Textures

24 textures, each with its own footstep sound:

- Ground: Grass, Dirt, Rock, Sand, Snow, Mud, Forest floor, Cobblestone, Ice, Sandstone
- Built: Brick, Concrete, Marble, Planks, Plywood, Wood
- Metal: Metal, Metal grid, Metal plate, Rusty iron
- Other: Fabric, Plastic, Smooth plastic, Neon

The textures match the part [Materials](materials.md), so a brick path lines up with brick parts.

## Texture variants

Each texture can show one of its part material's variants instead of its own picture, as parts can
(Rock and Cobblestone use Stone's variants; Mud and Forest floor use Dirt's). In the Terrain panel,
click a texture, then pick a **Variant** under the textures. Everything already painted with that
texture changes on this terrain; **Ctrl+Z** undoes it. **Default** puts the texture's own picture
back.

Scripts can do the same:

```lua
terrain:SetTextureVariant("Grass", "grass003")   -- "" for the texture's own picture
print(terrain:GetTextureVariant("Grass"))
print(terrain.TextureVariants)                     -- "Grass=grass003"
```

Like custom images, a terrain with any variant uses about 80 MB more video memory on every player's
device.

## Your own images

Terrain can also be painted with up to 8 of your own pictures:

1. On the website, upload the picture as a **Decal** in **Create**. Moderators check it like any decal.
2. When it is approved, open its shop page and copy the number at the end of the address: that is the decal ID.
3. In the Terrain tool, click **Add image...**, type the ID and click **Add**. The picture appears under **Custom images**; click it and paint.

The pictures are called Custom 1 to Custom 8, in the order you added them. To remove one, edit the list in the Terrain's **CustomImages** property (for example `1234, 5678`).

!!! note

    A terrain with custom images uses uncompressed textures on every player's device: about 70 to 80 MB more video memory. Worlds without custom images are not affected. Use them where they matter, such as a team logo field or a painted road.

Scripts can set the list too: `terrain.CustomImages = "1234, 5678"`.

## Change terrain from scripts

Server scripts can read and shape terrain while the world runs (craters, building plots, mining):

```lua
local terrain = Environment:FindChild("Terrain")

-- Read (x, z)
local height = terrain:GetHeightAt(10, 20)      -- ground height there
local hasGround = terrain:HasGroundAt(10, 20)
local material = terrain:GetMaterialAt(10, 20)  -- e.g. "Grass"
local all = terrain:GetMaterials()              -- every texture name, then "Custom 1"... for your images

-- Shape (center, radius in studs, then amount, height or strength)
local spot = Vector3.New(0, 0, 0)
terrain:RaiseAt(spot, 12, 4)      -- negative amount digs
terrain:FlattenAt(spot, 12, 5)    -- level to height 5
terrain:GrowAt(spot, 12, 1)
terrain:ErodeAt(spot, 12, 1)
terrain:PaintAt(spot, 8, "Sand")
terrain:PaintAt(spot, 4, "Custom 1") -- your first custom image

-- Make new land: "Flat", "Hills", "Mountains", "Dunes", "Islands" or "Canyons"
-- It waits (yields) until the land is made; the server keeps running meanwhile.
terrain:Generate("Islands", 2, 1234)
```

Limits keep a script from slowing the server down:

- Shaping and painting only work in server scripts.
- Radius and amount are at most 64 studs; at most 30 edits a second.
- `Generate` runs at most once every 30 seconds, up to 4 × 4 regions.
- Players see shaping and painting (`RaiseAt`, `FlattenAt`, `GrowAt`, `ErodeAt`, `PaintAt`,
  `ReplaceMaterialAt`) straight away: each edit is sent as a few numbers, so a full server can dig
  trenches. Region changes and `Generate` reach players within about 5 seconds.

## Move, copy and paste ground

In the Terrain tool, pick **Region** and drag to select ground. Then:

- **Copy**, **Cut**, **Paste** (click the ground to put it there) and **Delete**.
- **Turn** a quarter turn clockwise.
- **Move by** a number of studs across and up, or **Size** it to a percentage of its width, height
  and length.
- **Join with ground**: moved and pasted ground joins the ground where it lands; the higher ground
  wins and the edges blend in. Off, it replaces that ground.

Turning, moving or resizing never leaves a hole: the place the ground left is filled with level ground
that follows the ground around it. Only **Delete** (and `ClearRegion` in scripts) makes a gap.

Scripts do the same on the server:

```lua
local a, b = Vector3.New(-50, 0, -50), Vector3.New(50, 0, 50)
local hill = terrain:CopyRegion(a, b)            -- at most 512 studs on a side
print(hill.Position, hill.Size, hill.HasGround)
terrain:PasteRegion(hill:Turn(1), Vector3.New(200, 0, 0))   -- joins the ground there
terrain:PasteRegion(hill:Resize(Vector3.New(2, 1.5, 2)), Vector3.New(-200, 0, 0), false)  -- replaces
terrain:MoveRegion(a, b, Vector3.New(0, 10, 0))
terrain:ResizeRegion(a, b, Vector3.New(1, 2, 1))
terrain:TurnRegion(a, b, -1)
terrain:ClearRegion(a, b)                        -- leaves a gap
```

Big edits use more of the 30-edits-a-second budget: a 512-stud area counts as 17.

Explosions can dig craters and scorch the ground (see [Physics](physics.md)), and bullets go
into and through the ground (see [Bullets and Penetration](../scripting/bullets.md)).

## Limits

A world holds up to 64 terrain regions of 256 × 256 height points. With points 1 stud apart that is
2048 × 2048 studs of generated land; with points 8 studs apart, 16384 × 16384 studs.
Terrain is saved inside the world file.
