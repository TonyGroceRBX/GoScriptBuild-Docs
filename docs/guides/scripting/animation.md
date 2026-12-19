---
title: Playing Animations
---

# Playing Animations

Every character (players and NPCs) has an **Animator** at `Character.Animator`. Scripts use it
to play animations on top of walking and running, and to swap the character's own walk, run or
idle for one of yours. Parts of tools and models (a rifle bolt, a door, a turret) are animated
with an **AnimationClip**'s `PlayOn`.

The animations you can play are:

- the character's built-in animations (for example `Celebration`, `Pistol Aim Neutral`,
  `Zombie Walk Forward`, `Hand Point`, `Pistol Reload`);
- your own, made in the [Animation Editor](../creation/animation-editor.md) or imported from a
  `.gsbanim` file. They are kept in the world as **AnimationClip** objects and played by their
  name.

## Layers: animations on top of movement

```lua
local anim = player.Character.Animator

-- Fade in over 0.2 s, full strength, normal speed, whole body, once
anim:PlayLayer("Celebration")

-- Aim with the arms only, keep walking with the legs, and hold the pose until stopped
anim:PlayLayer("Pistol Aim Neutral", 0.3, 1, 1, true, true)
task.wait(3)
anim:StopLayer("Pistol Aim Neutral", 0.3)
```

`PlayLayer(name, fadeTime, weight, speed, upperBodyOnly, looped)`:

| Parameter | Default | What it does |
|---|---|---|
| `name` | | The animation to play. Playing the same name again restarts it. |
| `fadeTime` | `0.2` | Seconds to fade in. |
| `weight` | `1` | How strongly it shows, 0 to 1. `0.5` blends half with what is under it. |
| `speed` | `1` | `2` is double speed; a negative speed plays backwards. |
| `upperBodyOnly` | `false` | Only the spine, arms and head: the legs keep walking. |
| `looped` | `false` | Repeat until `StopLayer`. A one-frame pose (like an aim) needs this, or it ends at once. Clips made to loop always loop. |

Up to 8 layers play at once. A later layer shows on top of an earlier one.

| Method or event | What it does |
|---|---|
| `StopLayer(name, fadeTime = 0.2)` | Fades a layer out and ends it. |
| `StopAllLayers(fadeTime = 0.2)` | Fades every layer out. |
| `SetLayerSpeed(name, speed)` | Changes the speed of a playing layer. |
| `SetLayerWeight(name, weight, fadeTime = 0.2)` | Moves a playing layer's strength (0 to 1). |
| `IsLayerPlaying(name)` | `true` while it plays. |
| `GetPlayingLayers()` | The names of the layers that are playing. |
| `LayerEnded` | Fires with the name when a layer ends (it reached its end, or faded out after `StopLayer`). |

```lua
anim.LayerEnded:Connect(function(name)
    print(name .. " finished")
end)
```

### Who sees it

- Called from a **server script**, everyone in the game sees the animation.
- Called from a **local script** on your own character, everyone sees it as well (your game sends it).
- Called from a local script on someone else's character, only you see it.

## Your own walk, run and idle

`SetStateAnimation(state, name)` makes a character use your animation for one of its states:

| State | When it plays |
|---|---|
| `idle` | Standing still |
| `walk` | Walking |
| `run` | Running (sprinting) |
| `jump` | Taking off |
| `fall` | In the air |
| `land` | Touching down |
| `sit` | Sitting in a seat |
| `toolidle` | Standing still while holding a tool |

```lua
-- Zombies walk like zombies
npc.Character.Animator:SetStateAnimation("walk", "Zombie Walk Forward")

-- Give the state its own animation back
npc.Character.Animator:SetStateAnimation("walk", "")
```

`GetStateAnimation(state)` gives the name in use, or an empty string. The choice is saved with
the world when it is set in the Creator, and it is sent to every player. An unknown state is an
error; while the animation doesn't exist, the state keeps its own animation.

The walk and run animations are chosen by how fast the character really moves, so every player
sees the same one.

## AnimationClip objects

The Animation Editor saves each animation as an **AnimationClip** in `Environment/Animations`.
Its name is the animation's name: `PlayLayer`, `SetStateAnimation` and `PlayAnimation` find it
by that name anywhere in the world. Rename the AnimationClip to rename the animation.

| Property | What it is |
|---|---|
| `Length` | How long the animation is, in seconds. |
| `Looped` | Whether it repeats. |

### Animating tools and models

An animation can also move **parts**: a gun's bolt or magazine, a door, a drawbridge, a turret.
Make it in the Animation Editor (see
[Animating tools and models](../creation/animation-editor.md#animating-tools-and-models)), then
play it on the object with `PlayOn`:

```lua
local clips = Environment:FindChild("Animations")
local open = clips:FindChild("OpenDoor")
local door = Environment:FindChild("Gate")

open:PlayOn(door)                 -- once, normal speed
open.Finished:Connect(function(obj)
    print(obj.Name .. " is open")
end)
```

| Method or event | What it does |
|---|---|
| `PlayOn(object, speed = 1, looped = false)` | Plays the animation on `object`. Part tracks move the parts found by their path below it; bone tracks play on its character, like `PlayLayer`. |
| `StopOn(object)` | Stops it and puts the parts back. |
| `Finished` | Fires with the object when a one-time `PlayOn` reaches its end. |

Good to know:

- Parts move **from where they are when it starts**, so the same animation works wherever the
  object stands. At the end (or on `StopOn`) the parts go back where they started.
- Parts are found by name: an animation made on a model with a part `Hinge/Panel` moves the part
  called `Panel` inside `Hinge` in whatever object you play it on. Parts that aren't there are
  skipped.
- A tool's parts are found below the character holding it, for example `Rifle/Bolt` on a player
  holding a tool called `Rifle`: `clip:PlayOn(player)`.
- Played from a server script, everyone sees the parts move. Played from a local script, only
  that player does.
- Playing the same animation on the same object again restarts it.

## Files and the website

A script can also build an animation in code: set an AnimationClip's `ClipData` to the text of a
`.gsbanim` file. A broken file is an error and leaves the clip as it was.

Animations are `.gsbanim` files. Export one from the Animation Editor to keep it on your
computer or upload it on the website (Create → Animation); import one to use it in another world.
