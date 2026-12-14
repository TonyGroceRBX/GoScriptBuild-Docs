---
title: Tweening
---

# Tweening

Tweens animate a property over time instead of changing it instantly. Create one with Tween:NewTween(). Tweens start automatically on the next frame.

```lua
local part: Part = script.Parent
local tween = Tween:NewTween()

tween:TweenPosition(part, part.Position + Vector3.New(0, 10, 0), 2) -- target, destination, seconds
tween.Finished:Wait()

tween:TweenRotation(part, Vector3.New(0, 90, 0), 1)
tween:TweenSize(part, Vector3.New(4, 4, 4), 1.5)
```

You can also tween colors and plain numbers with TweenColor and TweenNumber, which call a function every step with the current value.
