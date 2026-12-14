---
title: Saving Data (Datastores)
---

# Saving Data (Datastores)

Datastores save progress between play sessions. They are available to ServerScripts only. Always wrap reads and writes in pcall because network calls can fail.

```lua
local ds = Datastore:GetDatastore("PlayerData")

Players.PlayerAdded:Connect(function(player)
    local ok, coins = pcall(function()
        return ds:GetAsync(tostring(player.UserID) .. "_coins")
    end)
    if not ok or coins == nil then coins = 0 end
    print(player.Name .. " has " .. coins .. " coins")
end)

Players.PlayerRemoved:Connect(function(player)
    pcall(function()
        ds:SetAsync(tostring(player.UserID) .. "_coins", 100)
    end)
end)
```

The standard pattern: load on PlayerAdded, save on PlayerRemoved, and also save periodically so a crash does not lose progress. Call Disconnect() only when you are completely done with a datastore.
