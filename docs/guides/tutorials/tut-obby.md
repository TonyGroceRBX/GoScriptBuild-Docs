---
title: Tutorial: Obby (Obstacle Course)
---

# Tutorial: Obby (Obstacle Course)

An Obby is an obstacle course where players jump across platforms, avoid kill bricks, and reach the end. Core loop: spawn at stage 1, complete stages with checkpoints, win at the finish pad.

## Required objects in Explorer

- Environment: holds all parts (platforms, kill bricks, checkpoints, win pad, spawn).
- ScriptService: holds the stage-tracking ServerScript.
- Hidden: holds a NetworkEvent if you want to tell clients their current stage.

## Step-by-step build checklist

- Insert a Spawn Part at stage 1 (players spawn here).
- Insert platform Parts above the ground, spaced for jumping.
- Insert kill-brick Parts (lava, spikes) — give them the tag "KillBrick".
- Insert checkpoint Parts — give them the tag "Checkpoint" and name them Checkpoint1, Checkpoint2, ...
- Insert a Win Pad Part at the end — give it the tag "WinPad".
- Add a ServerScript in ScriptService to track stages.

## Step 1 — Kill bricks

```lua
-- ServerScript in ScriptService
local function setupKillBrick(part: Part)
    part.Touched:Connect(function(hit: Physical)
        local char = hit.Parent
        -- pattern: respawn player to last checkpoint (verify exact respawn API)
        print(hit.Name .. " touched a kill brick")
    end)
end

for _, part in ipairs(Environment:GetChildren()) do
    if part:HasTag("KillBrick") then
        setupKillBrick(part)
    end
end
```

!!! note

    Environment:GetChildren() and respawn/teleport APIs — verify exact names in your Creator version. If GetChildren is unavailable, place kill bricks in a folder and iterate that folder's children instead.

## Step 2 — Checkpoints and stage tracking

```lua
-- ServerScript in ScriptService
local playerStage = {} -- [player] = stage number

local function onCheckpoint(player, stage)
    playerStage[player] = stage
    print(player.Name .. " reached stage " .. stage)
end

for i = 1, 10 do
    local cp = Environment:FindChild("Checkpoint" .. i)
    if cp then
        cp.Touched:Connect(function(hit: Physical)
            local player = hit.Parent -- pattern: find owning player from character
            if player then onCheckpoint(player, i) end
        end)
    end
end
```

## Step 3 — Win pad

```lua
local winPad = Environment:FindChild("WinPad")
winPad.Touched:Connect(function(hit: Physical)
    local player = hit.Parent
    if player then
        print(player.Name .. " WINS the obby!")
        -- award coins, play win effect, etc.
    end
end)
```

## Step 4 — Leaderstats (stage + wins)

```lua
Players.PlayerAdded:Connect(function(player)
    local ls = Instance:New("Folder")
    ls.Name = "leaderstats"
    local stage = Instance:New("IntValue")
    stage.Name = "Stage"
    stage.Value = 1
    stage.Parent = ls
    local wins = Instance:New("IntValue")
    wins.Name = "Wins"
    wins.Value = 0
    wins.Parent = ls
    ls.Parent = player
end)
```

## Step 5 — Timer (optional)

```lua
-- Simple countdown using task.wait (verify task library availability)
function _Update()
    -- run per-frame logic here if needed
end
```

!!! note

    Multiplayer/security: all stage logic runs on the server. Clients never report their own stage — the server owns it. Use a NetworkEvent only to tell the client what stage to display (one-way, server → client).

## Publishing/testing checklist

- Test with 2+ players: checkpoints must be per-player, not shared.
- Verify kill bricks respawn players (not delete them).
- Publish with genre Obby.
- Join from the client and confirm the win pad triggers.

## Next upgrades

- Add moving platforms (TweenPosition).
- Add a global timer and best-time leaderstat.
- Save best stage/wins with Datastores.
- Add difficulty zones (easy/medium/hard).
