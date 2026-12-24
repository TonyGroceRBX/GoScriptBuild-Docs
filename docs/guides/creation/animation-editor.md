---
title: Animation Editor
---

# Animation Editor

The Animation Editor in the Creator makes your own animations: for characters (a wave, a reload,
a new walk) and for the parts of tools and models (a rifle bolt, a door, a turret). You pose a
character or move parts at points in time, and the editor fills in the movement between them.

## Opening it

Press **Animate** on the ribbon (right of Team Create). The editor opens across the bottom of the
3D view and works on what you have selected:

- **an NPC** (or a part of one): its body is animated, bone by bone;
- **a model or tool** (or a part inside one): its parts are animated;
- **nothing**: press **Insert rig** to put an NPC in front of the camera to animate.

The name of what is being animated is shown next to the title.

## Posing a character

The list on the left holds the character's bones (hips, spine, arms, legs, head; tick
**Fingers** to show the finger bones too). The timeline shows each bone's keys as diamonds.

1. Pick a bone in the list, or **Alt+click** a body part in the view. An orange dot marks it.
2. Move the red playhead to a time: click the ruler at the top.
3. Turn the bone with the **Turn** boxes (degrees from its rest pose). Changing a box sets a key
   for that bone at the playhead. **Key** sets one from the boxes as they are.
4. Move to another time and pose again. Press **▶ Play** to watch it.

The hips can also **Move** (for jumps, crouches and dives). **Reset** puts the bone back in its
rest pose at the playhead.

Keys snap to 1/30 of a second.

### Editing keys

- Drag a diamond to move a key in time. Press **Delete** (or **Delete key**) to remove the selected one.
- Right-click a key, or use **Easing**, to choose how it moves on to the next key: Linear,
  Constant (hold, then jump), Ease in, Ease out, or Ease in and out.
- Scroll the mouse wheel over the list to see more bones.
- **↶** and **↷** undo and redo changes to the animation.

### The animation's settings

- **Name**: the animation's name. Scripts play it by this name.
- **Length**: how long it is, in seconds. Keys past a shorter length are removed.
- **Loop**: repeat it (for walks, idles and dances).

### Starting from an existing animation

**Start from…** lists the character's built-in animations (more than 350). Search, then
double-click one to copy it into the editor. Change it and save it under a new name: the
built-in animation stays as it is.

## Animating tools and models

Select a model or tool (or any part inside one) and press **Animate**. The list now holds the
object's parts, nested like in the Explorer. Clicking a part in the view (or Alt+click) picks its
row.

- **Turn** and **Move** are measured from where the part is when the animation starts, so the
  same animation works wherever the object stands.
- The parts move in the view while you edit and play. They go back to where they were when you
  close the editor or pick something else. Close the editor before you save the world, so the
  parts are saved where they belong.
- Parts are found by their names and path (for example `Hinge/Panel`). Give each part that moves
  its own name.

**Tools on a character:** when an NPC holds a tool, the tool's parts are listed below the bones
(for example `▪ Bolt` for `Rifle/Bolt`). One animation can then move the arms and the tool
together, like a reload that pulls the bolt.

Play part animations from a script with `AnimationClip:PlayOn(object)`. See
[Playing Animations](../scripting/animation.md#animating-tools-and-models).

### A gun's own reload and firing animation

You can animate a gun yourself: the bolt, the magazine, the slide, and where the hands go.

1. Select the gun (the Tool) and press **Animate**.
2. Press **Hand marks**. Two unseen parts are added to the tool: `RightHand` at the grip and
   `LeftHand` where the other hand holds it. Wherever you move them in the animation, the
   soldier's hands follow, on every player's screen.
3. Key the gun's moving parts (for example `Bolt` or `Magazine`) and the two hand marks. A hand
   mark you do not key stays where it is, and that hand stays on the gun.
4. **Save** the animation and write its name in the Gun's **ReloadAnimation** or
   **FireAnimation** property.

- A reload animation is stretched or squeezed to the Gun's **ReloadTime**, so it always ends
  when the gun is loaded. Change the time without redoing the animation.
- A firing animation plays from each shot. A gun with its own firing animation no longer plays
  the built-in bolt or pump movement.
- This works for an animation that moves only parts. One that also moves bones plays on the
  character as before.
- For a tool that is not a gun, play the animation from a script with `clip:PlayOn(tool)`.

## Saving, exporting and importing

| Button | What it does |
|---|---|
| **Save** | Keeps the animation in the world as an **AnimationClip** in `Environment/Animations` (one with the same name is replaced). Save the world afterwards to keep it. |
| **Open** | Opens an animation saved in this world. |
| **New** | Starts an empty animation. |
| **Export…** | Saves a `.gsbanim` file on your computer, to use in another world or upload on the website (Create → Animation). |
| **Import…** | Opens a `.gsbanim` file. |

A `.gsbanim` file keeps the keys and their easing, so it opens in the editor just as you left it.
Animations are limited to 512 KB, 128 animated bones or parts, and 1,000 keys on each.

## Playing it in your game

```lua
-- A character animation, on top of walking
player.Character.Animator:PlayLayer("Wave")

-- Your walk instead of the built-in one
npc.Character.Animator:SetStateAnimation("walk", "SneakWalk")

-- A part animation on a model
Environment:FindChild("Animations"):FindChild("OpenDoor"):PlayOn(Environment:FindChild("Gate"))
```

More in [Playing Animations](../scripting/animation.md).
