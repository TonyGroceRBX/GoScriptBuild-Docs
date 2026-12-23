---
title: Avatar & Clothing
---

# Avatar & Clothing

The Avatar page shows a live 3D preview of your GSB avatar. Pick a body type, a build and skin colors, then choose a face, a shirt, pants and a hat or hair from the wardrobe, which lists the items you own and the free ones. The preview updates as you change them, and your saved avatar loads when you join a world.

## Clothing

!!! note

    Clothing uses the GSB shirt and pants maps: a 1170 x 1118 PNG (the old 585 x 559 size still works). Download the templates from the [Clothing and Faces (Templates)](../creation/clothing-templates.md) page, paint under the guide, and upload the PNG.

Shirts paint the torso and both arms; pants paint both legs. The character is one smooth body, and its file stores where every triangle sits on the map, so the picture stays in place and bends with the body at the shoulders, elbows, hips and knees. Upload a shirt or pants from Create on the website or from the Creator; it goes through review like any other asset.

A character always wears a shirt and pants. Where an avatar has none of its own, it wears the default GSB shirt or pants, on the website and in every world.

Hats sit on top of the skull and are sized to it. Hair is a hat item too, so a character wears a hat or a hair, not both. The GSB Cap, Short Hair and Bob Cut are free. To make a hat, a helmet or a hair that fits, see [Making Hats and Helmets](hats.md).

A face is a square PNG laid on the front of the head. The head has its own nose, lips, chin and ears, so a face paints the eyes, the brows and the lips. With no face worn, a character shows the default face of its body: a man's on the male body and a woman's on the female body. The face template is on the [Clothing and Faces (Templates)](../creation/clothing-templates.md) page.

## The character

The GSB character is one smooth body with human proportions, about five and a half heads tall:

- A sculpted head with a nose, lips, a chin and ears, joined to the shoulders by the neck without a
  seam. The head turns and nods on the neck with each animation. Hats move with the head and are
  sized to its skull.
- Hands that grow out of the wrists, with five fingers of three joints each and a thumb that closes
  around a grip. Every animation sets a hand pose: loose and relaxed with the fingers together
  (standing, walking, running), closed around a handle (tools and weapons), or a fist with the
  thumb folded over the fingers (punches and kicks).
- Feet that bend at the ankle and the toes, so they roll while walking and running.
- Arms and legs that bend at the shoulders, elbows, hips and knees without gaps.

The head follows where the player looks, like a person's: when you turn the camera, the neck and
head turn toward the same direction (up to 70 degrees to each side, 40 down and 30 up) and ease there
smoothly. Everyone in the server sees it. When the camera looks back at the character, the head looks
ahead again. It works with the follow camera; a scripted or free camera leaves the head ahead. Turn
it off for a player with `player.UseHeadTurning = false`, or for everyone with
`PlayerDefaults.UseHeadTurning`. Scripts can read where a player's head looks from
`player.HeadLook` (X: degrees to the left, Y: degrees up).

The character is 2.07 model units tall (about 7.7 studs in a world). Shirts and pants use the same
boxes as before; the [templates](../creation/clothing-templates.md) now show where the body is in
each box.

## Feet on the ground

Characters keep their feet on whatever they stand on (foot IK):

- On a step or a part's edge, one foot stands on the part and the other reaches down to the ground
  below, with the knee and hips bending to match. Going up, the higher foot's knee bends instead.
- On slopes and terrain both feet follow the ground and the ankles tilt with it.
- Standing and walking, a foot near the ground is set down on it, so feet don't hover; the walk keeps
  its stride and kicks keep their height. Jumping, falling, swimming and sitting play the animation
  as it is.
- A foot reaches down at most about 1.6 studs. If the middle of the body is over a bigger drop, the
  character slides off the ledge and falls, as a person would.

Players spawn with their feet on the spawn point, also on terrain. Every player's screen works this
out on its own, so nothing extra is sent over the network.

## What characters bump into

Two switches on `Players` let people pass where they would get stuck. Both are in the Creator's
Properties panel, and a server script can change them while the game runs:

| Property | Default | Off means |
|---|---|---|
| ArmCollisionEnabled | on | Arms no longer bump into builds. Only the trunk (1.2 studs wide instead of 2) stops at walls and posts, so characters fit through narrow doors and trenches. |
| PlayerCollisionEnabled | on | Players walk through each other. |

Neither changes damage: bullets, blows, explosions and `Touched` still reach the whole body, arms
included.

```lua
Players.ArmCollisionEnabled = false
Players.PlayerCollisionEnabled = false
```

## Clothes from your own files

An **OutfitPart** inside a character is a piece of 3D clothing. Give it a **Mesh** (a `.glb` in your
world's files) and it is worn as it is, with its own materials. The mesh must be skinned to the
character's bones, with the same bone names (`mixamorigHips`, `mixamorigSpine` and so on). **Slot**
says where it goes: Hat, Hair, Top, Bottom, Shoes, Back. [3D Clothing](3d-clothing.md) has a template to
download and shows how to make your own.

```lua
local jacket = Instance.New("OutfitPart")
jacket.Slot = Enums.OutfitSlot.Top
jacket.Mesh = myJacketMesh
jacket.Parent = player.Character
```

## Dying

When a player dies, the body goes limp and falls with physics (a ragdoll): it tips over, rolls down
slopes and drapes over edges. It stands back up when the player respawns. Each player's screen runs
the ragdoll on its own, so the pose can differ a little between screens.

To use the death animation instead, turn off **RagdollOnDeath** on `Players` in the Creator's
Properties panel, or from a server script:

```lua
Players.RagdollOnDeath = false
```

With the ragdoll off, the death animation lays the body down on the ground under it, also on slopes
and terrain.

## Body type and build

Every character can be male or female, and slim, normal or chubby. Both body types share every
animation. Shirts, pants and hats fit all six bodies.

Every NPC has two settings in the Creator's Properties panel: **BodyType** (Male or Female) and
**BodyBuild** (Slim, Normal or Chubby). Scripts can set them too:

```lua
npc.BodyType = Enums.BodyType.Female
npc.BodyBuild = Enums.BodyBuild.Slim
```

Wider bodies hold their hanging arms a little further out, so the arms do not go into the body.

To choose the body for one character from a script, you can also put a `BodyShape` inside the
character. It takes the place of the NPC's settings:

```lua
local shape = Instance.New("BodyShape", npc.Character)
shape.BodyType = Enums.BodyType.Female   -- Male or Female
shape.Build = Enums.BodyBuild.Chubby      -- Slim, Normal or Chubby
```

Removing the `BodyShape` gives the male, normal body back. A player's own choice from the website
is loaded with their avatar.
