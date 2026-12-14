---
title: Client vs Server
---

# Client vs Server

GSB worlds run on a server and on every connected client. Where a script runs decides what it can see and who sees its changes.

- ServerScript: runs once on the server. Changes replicate to everyone. Use it for scores, game rules, spawning, and saving data.
- ClientScript: runs on each player's machine. Changes are local only. Use it for UI, camera effects, and reading input.

```lua
-- ServerScript (in ScriptService)
local button = Environment:WaitChild("ColorButton")

button.Touched:Connect(function(hit: Physical)
    button.Color = Color.Random() -- everyone sees this
end)
```

!!! note

    Test with two clients: a ClientScript doing the same thing would give each player a different color, because the server never learns what each client chose.
