---
title: Handling Input
---

# Handling Input

Input Actions let you read player input without hard-coding keys. Create actions in the Input Manager (Edit menu): choose Button, Axis or Vector2, name it, and bind a key, mouse button or gamepad input.

!!! note

    Input can only be read in a ClientScript.

```lua
-- ClientScript
local interact = Input:GetButton("Interact")

-- Fire once per press
interact.Pressed:Connect(function()
    print("Interacted!")
end)

-- Or poll every frame
function _Update()
    if interact.IsPressed then
        print("Holding Interact")
    end
end
```

A Released event is also available when the player lets go.
