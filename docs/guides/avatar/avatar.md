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

The GSB character is a blocky figure with rounded edges:

- A rounded head on a neck. The head turns and nods on the neck with each animation, so a runner looks
  ahead and an idle character looks around a little. Hats move with the head.
- Small ears, a chest, a belly, and a small pelvis and seat at the back.
- Three fingers on each hand: two on the outer side and one nearer the body. The fingers close on a held
  tool, and the Grab and Release animations close and open them.
- Arms and legs that bend at the shoulders, elbows, hips and knees without gaps, and a waist that bends
  and twists between the hips and the ribs.

Every default animation was checked on this body: no part pushes into another, the skin stretches
smoothly at the waist and neck, and the feet stay on the ground.

The character is 2.075 model units tall (about 7.3 studs in a world), of which the neck adds 0.076.
Shirts and pants use the same templates as before.
