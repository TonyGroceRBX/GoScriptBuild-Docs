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

## Shortcuts

These calls retry up to 3 times when the website is briefly unreachable:

```lua
local ds = Datastore:GetDatastore("PlayerData")
local key = tostring(player.UserID) .. "_coins"

local coins = ds:IncrementAsync(key, 10)        -- add 10 (missing counts as 0), returns the new total
local data = ds:GetOrDefaultAsync("settings", {}) -- the saved value, or {} when nothing is saved
if not ds:TrySetAsync(key, 100) then            -- false instead of an error when saving fails
    warn("Could not save " .. player.Name)
end
```

!!! note

    `IncrementAsync` reads and then writes. If two servers change the same key at the same moment,
    one change can be lost, so keep each player's data on the server they are playing on.
