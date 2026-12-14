---
title: Tutorial: Fighting
---

# Tutorial: Fighting

A Fighting game is skill-based combat with hitboxes, cooldowns, and loadouts. Core loop: pick a loadout → enter match → land hits → reduce opponent health → win by KO or time.

## Required objects in Explorer

- Environment: fighting stage/arena.
- ScriptService: damage, cooldowns, match rules, health.
- Hidden: NetworkEvents for attack intents (client → server).

## Step-by-step build checklist

- Build a flat fighting stage.
- Add spawn points for players.
- Add a Tool (fists, sword, or blaster) with Activated event.
- Add per-player health and a damage validation system.
- Add match rules (time limit, win condition).

## Step 1 — Attack intent (client → server)

```lua
-- ClientScript (in the Tool or StarterPlayerScripts)
local attackEvent = Hidden:WaitChild("AttackEvent")
local tool: Tool = script.Parent

tool.Activated:Connect(function()
    local msg = NetMessage:New()
    msg:AddString("move", "punch")
    attackEvent:InvokeServer(msg)
end)
```

## Step 2 — Damage validation (server)

```lua
-- ServerScript in ScriptService
local attackEvent = Hidden:WaitChild("AttackEvent")
local cooldowns = {} -- [player] = last attack time
local health = {} -- [player] = current HP

attackEvent.InvokedServer:Connect(function(sender: Player, msg: NetMessage)
    local move = msg:GetString("move")
    local now = os.clock() -- verify timing
    local last = cooldowns[sender] or 0
    if move == "punch" and now - last < 0.6 then return end -- cooldown
    cooldowns[sender] = now
    -- validate range to target, line of sight, sender alive
    local damage = 10
    -- apply to target (verified on server)
    print(sender.Name .. " punched for " .. damage)
end)
```

!!! note

    Security: the client sends only intent ("punch"). The server decides if it hits, how much damage, and enforces cooldowns. Never trust client-reported damage or hit targets.

## Step 3 — Health and KO

```lua
function applyDamage(player, amount)
    health[player] = (health[player] or 100) - amount
    if health[player] <= 0 then
        health[player] = 100
        -- KO: respawn, award kill to attacker
        print(player.Name .. " was KO'd")
    end
end

Players.PlayerAdded:Connect(function(player)
    health[player] = 100
end)
```

## Step 4 — Loadouts and teams

- Offer loadouts: Melee (sword, high damage, short range), Ranged (blaster, lower damage, long range).
- Assign loadout on spawn based on player choice.
- Optional teams: Red vs Blue, friendly fire off.

## Step 5 — Match rules

```lua
local matchTime = 300 -- 5 minutes
local kills = {} -- [player] = count

while true do
    -- match loop
    task.wait(matchTime)
    -- find player with most kills → winner
    print("Match over!")
    task.wait(30) -- intermission
end
```

!!! note

    task.wait — verify in your Creator version. If unavailable, use a frame counter. Match state (start/end, scores) is server-owned and replicated to clients.

## Publishing/testing checklist

- Test punches land with correct cooldown.
- Test health drops and KO respawn.
- Test loadout differences.
- Publish with genre Fighting.

## Next upgrades

- Combo system (chain attacks for more damage).
- Blocking / parrying.
- Special moves with ultimate charge.
- Ranked matchmaking (website integration).
