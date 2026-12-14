---
title: Tutorial: RPG
---

# Tutorial: RPG

An RPG has quests, NPCs, stats, and inventory. Core loop: talk to NPCs → accept quests → kill/collect → turn in → gain XP/levels → better gear.

## Required objects in Explorer

- Environment: NPC Parts, quest markers, spawn points.
- ScriptService: quest state, inventory, XP/level logic.
- Hidden: NetworkEvents for quest UI (accept/turn in).

## Step-by-step build checklist

- Create NPC Parts (name them, e.g. QuestGiver1).
- Add dialogue Parts or use proximity prompts (Touched).
- Define quests as tables: {id, title, goal, reward}.
- Add leaderstats (Level, XP, Gold).
- Add an inventory table per player.

## Step 1 — Quest data

```lua
local Quests = {
    Q1 = { title = "Rat Problem", goal = "Kill 3 rats", rewardXP = 50, rewardGold = 10 },
    Q2 = { title = "Herb Gathering", goal = "Collect 5 herbs", rewardXP = 75, rewardGold = 15 },
}

local playerQuests = {} -- [player] = { [questId] = status }
-- status: "active", "complete", "claimed"

```

## Step 2 — NPC dialogue (Touched pattern)

```lua
local npc = Environment:FindChild("QuestGiver1")
npc.Touched:Connect(function(hit: Physical)
    local player = hit.Parent
    if player then
        -- tell client to open dialogue UI via NetworkEvent
        local event = Hidden:WaitChild("QuestDialogEvent")
        local msg = NetMessage:New()
        msg:AddString("npc", "QuestGiver1")
        event:InvokeClient(msg, player)
    end
end)
```

## Step 3 — Safe progression saving pattern

```lua
local ds = Datastore:GetDatastore("RPGData")

Players.PlayerAdded:Connect(function(player)
    local ok, data = pcall(function() return ds:GetAsync(tostring(player.UserID)) end)
    if ok and data then
        playerQuests[player] = data.quests or {}
        -- set level, xp, gold from data
    else
        playerQuests[player] = {}
    end
end)

Players.PlayerRemoved:Connect(function(player)
    pcall(function()
        ds:SetAsync(tostring(player.UserID), { quests = playerQuests[player] })
    end)
end)

-- periodic save every 3 minutes
while true do
    task.wait(180)
    for player, data in pairs(playerQuests) do
        pcall(function() ds:SetAsync(tostring(player.UserID), { quests = data }) end)
    end
end
```

!!! note

    Security: XP, levels, and quest progress are server-owned. Clients never send "I completed the quest" — they send "I turned in item X" and the server verifies the player actually has the item. Save with pcall and on PlayerRemoved + periodically.

## Step 4 — Inventory

```lua
local inventory = {} -- [player] = { [itemId] = count }

function giveItem(player, itemId, count)
    inventory[player] = inventory[player] or {}
    inventory[player][itemId] = (inventory[player][itemId] or 0) + count
    print(player.Name .. " got " .. count .. "x " .. itemId)
end

function takeItem(player, itemId, count)
    inventory[player] = inventory[player] or {}
    if (inventory[player][itemId] or 0) >= count then
        inventory[player][itemId] -= count
        return true
    end
    return false
end
```

## Publishing/testing checklist

- Test NPC dialogue opens on touch.
- Test quest acceptance and completion.
- Test inventory add/remove.
- Verify data saves on leave and rejoins correctly.
- Publish with genre RPG or Adventure.

## Next upgrades

- Quest chains (quest B requires quest A complete).
- Equipment system (weapons/armor with stats).
- Skills/abilities with cooldowns.
- Dungeons (instanced zones per party).
