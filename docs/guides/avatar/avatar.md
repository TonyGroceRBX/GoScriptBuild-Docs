---
title: Avatar & Clothing
---

# Avatar & Clothing

The Avatar Rig tab shows a live 3D preview of your GSB avatar. Set per-part body colors and equip owned shirts, pants, hats and faces; the preview updates as you change them. Your saved rig loads when you join a world.

## Clothing

!!! note

    Clothing uses the GSB shirt and pants maps: a new 1170 x 1118 high-resolution template (2x) and the original 585 x 559 template, both kept and named by size. Download the blank paint layer and guide overlay from the Clothing (Shirt & Pants) page, paint the panels, and upload the PNG.

Shirts paint the torso and both arms; pants paint both legs. The engine bakes each triangle's panel UV from the rest pose, so the picture stays in place while the avatar animates. Upload a shirt or pants from Studio; it goes through review like any other asset.

Hats are attached to the Head, Torso, Arms or Legs of the rig. Faces are a PNG applied to the front of the head. To make a hat or helmet that fits, see [Making Hats and Helmets](hats.md).

## The character

The GSB character has human proportions with a slightly stylised, sturdy look:

- A head about one fifth of the height, on a neck, with ears. The head turns and nods on the neck
  with each animation. Hats move with the head and are scaled to fit it.
- Five fingers on each hand, with three joints each, and a thumb that closes around a grip.
- Feet that bend at the ankle and the toes, so they roll while walking and running.
- Arms and legs that bend at the shoulders, elbows, hips and knees without gaps.

The head follows where the player looks, like a person's: when you turn the camera, the neck and
head turn toward the same direction (up to 70 degrees to each side, 40 down and 30 up) and ease there
smoothly. Everyone in the server sees it. When the camera looks back at the character, the head looks
ahead again. It works with the follow camera; a scripted or free camera leaves the head ahead. Turn
it off for a player with `player.UseHeadTurning = false`, or for everyone with
`PlayerDefaults.UseHeadTurning`. Scripts can read where a player's head looks from
`player.HeadLook` (X: degrees to the left, Y: degrees up).

The character is 2.075 model units tall (about 7.3 studs in a world). Shirts and pants use the same
templates as before.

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
