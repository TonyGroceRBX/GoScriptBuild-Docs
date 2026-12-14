---
title: Tutorial: Tycoon
---

# Tutorial: Tycoon

A Tycoon is a base-building game where players place droppers that generate currency, collect it with collectors, and buy upgrades/buttons. Core loop: earn currency → buy better droppers → rebirth for multipliers.

## Required objects in Explorer

- Environment: holds plots, droppers, collectors, buttons.
- ScriptService: holds ownership and currency logic.
- Hidden: NetworkEvents for purchase confirmations (server → client).

## Step-by-step build checklist

- Create plot Parts (one per player, spaced apart).
- Create dropper Parts that spawn collectible Parts over time.
- Create collector Parts that give currency when a collectible touches them.
- Create button Parts that sell upgrades (faster droppers, bigger collectors).
- Add ownership: first player to touch a plot owns it.
- Add leaderstats (Cash).

## Step 1 — Ownership

```lua
-- ServerScript in ScriptService
local plotOwners = {} -- [plotPart] = player

for _, plot in ipairs(Environment:GetChildren()) do
    if plot:HasTag("Plot") then
        plot.Touched:Connect(function(hit: Physical)
            local player = hit.Parent
            if player and not plotOwners[plot] then
                plotOwners[plot] = player
                plot.Color = Color.FromRGB(0, 255, 0) -- green = owned
                print(player.Name .. " owns this plot")
            end
        end)
    end
end
```

!!! note

    Environment:GetChildren() — verify in your Creator version. If unavailable, put plots in a folder named Plots and iterate that folder.

## Step 2 — Currency (leaderstats)

```lua
local cash = {} -- [player] = number

Players.PlayerAdded:Connect(function(player)
    cash[player] = 50 -- starting cash
    local ls = Instance:New("Folder")
    ls.Name = "leaderstats"
    local c = Instance:New("IntValue")
    c.Name = "Cash"
    c.Value = 50
    c.Parent = ls
    ls.Parent = player
end)
```

## Step 3 — Droppers (spawn collectibles)

```lua
-- ServerScript inside each dropper (or one script managing all)
local dropper: Part = script.Parent
local owner = nil

function spawnCollectible()
    local coin = Instance:New("Part")
    coin.Size = Vector3.New(1, 1, 1)
    coin.Position = dropper.Position + Vector3.New(0, 3, 0)
    coin.Parent = Environment
    coin:AddTag("Collectible")
end

while true do
    task.wait(2) -- verify task.wait exists; otherwise use a timer/tween
    if owner then spawnCollectible() end
end
```

!!! note

    task.wait / timers — verify availability. A simpler pattern: use TweenNumber or a heartbeat loop if task.wait is not exposed. Collectibles should be destroyed after collection to avoid clutter.

## Step 4 — Collectors (give currency)

```lua
local collector: Part = script.Parent

collector.Touched:Connect(function(hit: Physical)
    if hit:HasTag("Collectible") then
        local plot = collector.Parent -- pattern: find owning plot → owner
        local player = plotOwners[plot]
        if player then
            cash[player] = (cash[player] or 0) + 10
            -- update leaderstat IntValue here
            hit:Destroy() -- verify Destroy/Remove availability
        end
    end
end)
```

## Step 5 — Buttons / upgrades

```lua
local button: Part = script.Parent
local cost = 100

button.Touched:Connect(function(hit: Physical)
    local player = hit.Parent
    if player and cash[player] and cash[player] >= cost then
        cash[player] -= cost
        -- apply upgrade (faster dropper, etc.)
        print(player.Name .. " bought upgrade for " .. cost)
    end
end)
```

## Save-friendly currency pattern

```lua
-- Load on join, save on leave and periodically
local ds = Datastore:GetDatastore("TycoonData")

Players.PlayerAdded:Connect(function(player)
    local ok, saved = pcall(function() return ds:GetAsync(tostring(player.UserID)) end)
    cash[player] = ok and saved or 50
end)

Players.PlayerRemoved:Connect(function(player)
    pcall(function() ds:SetAsync(tostring(player.UserID), cash[player]) end)
    cash[player] = nil
end)

-- auto-save every 2 minutes
while true do
    task.wait(120)
    for player, amount in pairs(cash) do
        pcall(function() ds:SetAsync(tostring(player.UserID), amount) end)
    end
end
```

!!! note

    Multiplayer/security: currency changes only happen on the server. Clients never send "give me cash" messages. Validate cost/ownership on the server before deducting. Use Datastores with pcall — network calls can fail.

## Publishing/testing checklist

- Test with 2 players: each owns their own plot and cash.
- Verify droppers spawn and collectors give cash.
- Verify buttons deduct cash and apply upgrades.
- Publish with genre Tycoon.

## Next upgrades

- Rebirth: reset cash for a permanent multiplier.
- Unlockable droppers (tiered buttons).
- Save plot layout with Datastores.
- Tycoon vs Tycoon PvP arena.
