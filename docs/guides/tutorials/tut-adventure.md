---
title: Tutorial: Adventure
---

# Tutorial: Adventure

An Adventure game is story-driven with exploration, zones, keys, doors, and progression gates. Core loop: explore zone → find key/item → unlock door → enter next zone → boss/event → ending.

## Required objects in Explorer

- Environment: zones, doors, keys/items, NPCs.
- ScriptService: zone state, key/door logic, progression gates.
- Hidden: NetworkEvents for zone UI and cutscenes.

## Step-by-step build checklist

- Divide your map into zones (Zone1, Zone2, ...).
- Add door Parts that block zone transitions.
- Add key/item Parts players can collect.
- Add interactable Parts (levers, books, pressure plates).
- Track which zones/items each player has unlocked.

## Step 1 — Zone gating

```lua
local playerZone = {} -- [player] = current zone id
local unlockedZones = {} -- [player] = { [zoneId] = true }

function unlockZone(player, zoneId)
    unlockedZones[player] = unlockedZones[player] or {}
    unlockedZones[player][zoneId] = true
    print(player.Name .. " unlocked zone " .. zoneId)
end

function canEnterZone(player, zoneId)
    return (unlockedZones[player] or {})[zoneId] == true
end
```

## Step 2 — Keys and doors

```lua
local doorKeys = { Door1 = "Key1", Door2 = "Key2" }
local playerKeys = {} -- [player] = { [keyId] = true }

local door = Environment:FindChild("Door1")
door.Touched:Connect(function(hit: Physical)
    local player = hit.Parent
    if player and playerKeys[player] and playerKeys[player]["Key1"] then
        door.CanCollide = false -- open
        door.Transparency = 0.5
        print(player.Name .. " opened Door1")
    end
end)
```

## Step 3 — Interactables (levers, pressure plates)

```lua
local lever = Environment:FindChild("Lever1")
local leverOn = false

lever.Touched:Connect(function(hit: Physical)
    if leverOn then return end
    leverOn = true
    lever.Color = Color.FromRGB(0, 255, 0)
    -- trigger event: open a gate, spawn an NPC, etc.
    print("Lever pulled!")
    task.wait(5) -- verify timing
    leverOn = false
    lever.Color = Color.FromRGB(160, 160, 160)
end)
```

!!! note

    Multiplayer: levers/doors can be per-player or world-state. If world-state, one player pulling a lever affects everyone — decide which fits your adventure. Use NetworkEvent to tell clients when a zone unlocks (client shows UI).

## Step 4 — Progression gates

- Gate 1: collect Key1 → open Door1 → enter Zone2.
- Gate 2: talk to NPC in Zone2 → get Key2 → open Door2 → Zone3.
- Final: defeat boss in Zone3 → win.

## Publishing/testing checklist

- Test all doors open only with the right key.
- Test that keys persist (datastore) if you want progress saved.
- Verify zones gate correctly.
- Publish with genre Adventure.

## Next upgrades

- Cutscenes (camera tweens + dialogue).
- Boss fights with phases.
- Multiple endings based on choices.
- Co-op adventure (shared zone state).
