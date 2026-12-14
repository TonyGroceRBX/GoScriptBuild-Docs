---
title: Making a Tool
---

# Making a Tool

Tools are items players can pick up and use. Insert a Tool, parent it to a player's Inventory, and add a Part or Mesh inside as the handle. Optionally set IconImage for the inventory bar.

```lua
local tool: Tool = script.Parent

tool.Equipped:Connect(function() print("Equipped") end)
tool.Unequipped:Connect(function() print("Put away") end)
tool.Activated:Connect(function() print("Swing!") end)
```

Do the visual effect in a ClientScript and the real effect (damage, score) in a ServerScript via a NetworkEvent, as described in Client-Server Communication.
