---
title: Show a model in your UI
---

# Show a model in your UI

A **UIModelView** is a UI box that shows a model, tool or part in 3D: a gun in a loadout menu, a
hat in a shop, a car before you buy it. It needs no picture file. It always fits the whole
object in the box.

## Add one

Insert a **UIModelView** into a UI (Insert menu, next to UIViewport) and put the thing to show
inside it, as its child. To show something that is also used in the world, show a copy:

```lua
local view = Instance.New("UIModelView")
view.Parent = script.Parent            -- a UI
local copy = Environment:FindChild("Rifle"):Clone()
copy.Parent = view
```

Nothing inside the box falls, moves or collides: it is only looked at.

## Properties

| Property | What it does |
|---|---|
| **Yaw** | Turns the camera round the object, in degrees. `0` looks at its front. The default is `30`. |
| **Pitch** | Looks from higher up (or from below, with a negative number). The default is `15`. |
| **Zoom** | `1` fits the object in the box. `2` shows it twice as large, `0.5` half as large. From `0.1` to `10`. |
| **FieldOfView** | The camera's angle, from `5` to `120`. A small angle looks flatter, like a catalogue picture. The default is `30`. |
| **SpinSpeed** | Degrees a second the object turns by itself. `0` stands still. |
| **Lamp** | Lights the object with the box's own lamp. On by default. |
| **Live** | Draws the box again every frame. Turn it on when what is inside is animated. |

A box that stands still and is not Live is drawn again only when something changes, so a menu
with many of them stays cheap.
