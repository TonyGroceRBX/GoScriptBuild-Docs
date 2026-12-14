---
title: Tutorial: Arena
---

# Tutorial: Arena

An Arena is a round-based combat game. Core loop: join lobby → round starts → players spawn with loadouts → fight until one team/player remains → score → intermission → next round.

## Required objects in Explorer

- Environment: arena map, spawn points, team spawns.
- ScriptService: round loop, score, loadout logic.
- Hidden: NetworkEvents for round state (server → client UI).

## Step-by-step build checklist

- Build an enclosed arena map in Environment.
- Add spawn Parts (TeamA spawn, TeamB spawn, or free-for-all spawns).
- Add a Tool (sword/blaster) in StarterPack or give on spawn.
- Add a ServerScript for the round loop.
- Add leaderstats (Kills, Deaths, Score).

## Step 1 — Round loop

```lua
-- ServerScript in ScriptService
local roundActive = false
local roundTime = 180 -- seconds

while true do
    roundActive = true
    print("Round starting!")
    -- teleport players to spawn points, give loadouts
    task.wait(roundTime) -- verify timing API
    roundActive = false
    print("Round over!")
    task.wait(20) -- intermission
end
```

!!! note

    task.wait / round timing — verify availability in your Creator version. If task.wait is not exposed, use a TweenNumber or a frame counter in _Update.

## Step 2 — Spawn and loadout

```lua
function giveLoadout(player)
    -- clone a sword Tool into player's inventory/backpack
    -- pattern: find StarterPack tool, clone to player
    print("Gave loadout to " .. player.Name)
end

function respawnPlayer(player, spawnPart)
    -- pattern: move character to spawnPart.Position
    print("Respawning " .. player.Name)
end
```

## Step 3 — Damage validation (server-authoritative)

```lua
-- ServerScript: handle damage from a NetworkEvent
local damageEvent = Hidden:WaitChild("DamageEvent")
local lastHit = {} -- [player] = last hit time (cooldown)

damageEvent.InvokedServer:Connect(function(sender: Player, msg: NetMessage)
    local target = msg:GetString("target")
    local amount = msg:GetNumber("amount")
    local now = os.clock() -- verify os.clock availability
    local last = lastHit[sender] or 0
    if now - last < 0.5 then return end -- cooldown
    lastHit[sender] = now
    -- validate: sender must be alive, target must be in range
    print(sender.Name .. " hit " .. target .. " for " .. amount)
end)
```

!!! note

    Security: never let the client decide damage. The client sends an intent ("I attacked target X"); the server validates range, cooldown, line of sight, and applies the real damage. Use os.time()/os.clock() if available, otherwise a frame counter.

## Step 4 — Score and elimination

```lua
local scores = {} -- [player] = kills

function addKill(killer, victim)
    scores[killer] = (scores[killer] or 0) + 1
    -- update leaderstat
    print(killer.Name .. " eliminated " .. victim.Name)
end

-- when a player's health reaches 0 (verify health API):
-- local killer = getAttacker(victim)
-- addKill(killer, victim)
-- respawn victim after 3 seconds
```

## Step 5 — Teams (optional)

- Add TeamA and TeamB spawn Parts.
- On join, assign player to a team (balance team sizes).
- Only allow damage between opposing teams.
- Scoreboard shows team name next to each player.

## Publishing/testing checklist

- Test with 4+ players: rounds start, loadouts give, damage applies.
- Verify cooldown prevents spam damage.
- Verify score updates on kill.
- Publish with genre Arena or Fighting.

## Next upgrades

- Round timer with sudden death.
- Power-up spawns in the arena.
- Spectator mode for eliminated players.
- Tournament brackets / private lobbies.
