---
title: Tags
---

# Tags

Tags are strings that identify an object. One object may have many tags. Add them in the Properties window or from a script.

```lua
coin:AddTag("interactable")
coin:RemoveTag("interactable")

player.Touched:Connect(function(hit: Physical)
    if hit:HasTag("coin") then
        score += 1
    end
end)
```
