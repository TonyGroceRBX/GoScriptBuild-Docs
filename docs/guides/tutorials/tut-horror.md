---
title: Tutorial: Horror
---

# Tutorial: Horror

A Horror game uses atmosphere, lighting, sound, and chase sequences. Core loop: explore dark areas → avoid or escape a monster → solve puzzles → escape.

## Required objects in Explorer

- Environment: dark map, lights, monster spawn, sound emitters.
- ScriptService: monster state machine, scare triggers, light flicker.
- Hidden: NetworkEvents for client sounds/UI (monster nearby).

## Step-by-step build checklist

- Build a dimly lit map (few point lights, shadows).
- Add sound Parts (ambient wind, footsteps, monster roar).
- Add a monster NPC/Part with a chase state machine.
- Add safe rooms (monster cannot enter).
- Add scare triggers (jump scare when entering a room).

## Step 1 — Atmosphere (lighting/sound)

- Set Environment lighting low; use PointLights sparingly.
- Play ambient sound on ClientScript per player (local only).
- Use tweens to flicker lights (TweenColor/TweenNumber).

## Step 2 — Monster state machine

```lua
-- ServerScript in ScriptService
local MonsterState = { Patrol = 0, Chase = 1, Attack = 2 }
local state = MonsterState.Patrol
local target = nil

function patrol()
    -- move monster between waypoints
    print("Monster patrolling")
end

function chase(player)
    state = MonsterState.Chase
    target = player
    -- tell clients monster is chasing (network event)
    local event = Hidden:WaitChild("MonsterEvent")
    local msg = NetMessage:New()
    msg:AddString("action", "chase")
    event:InvokeClients(msg)
end

-- patrol loop
while true do
    if state == MonsterState.Patrol then patrol()
    elseif state == MonsterState.Chase and target then
        -- move toward target character
    end
    task.wait(0.1) -- verify timing API
end
```

!!! note

    task.wait — verify in your Creator version. If unavailable, use a frame counter or tween-based timing. The monster's movement speed and chase logic run only on the server; clients see the monster move via replication.

## Step 3 — Safe scare triggers

```lua
local scareRoom = Environment:FindChild("ScareRoom")
local scared = {} -- [player] = true (already scared here)

scareRoom.Touched:Connect(function(hit: Physical)
    local player = hit.Parent
    if player and not scared[player] then
        scared[player] = true
        local event = Hidden:WaitChild("ScareEvent")
        local msg = NetMessage:New()
        msg:AddString("type", "jumpscare")
        event:InvokeClient(msg, player) -- one player only
        print("Scared " .. player.Name)
    end
end)
```

!!! note

    Security: scare triggers are server-authoritative. The client only plays the sound/UI when the server tells it to. Never let the client trigger its own jumpscare (would be annoying/exploitable).

## Step 4 — Chase state → damage

```lua
function monsterTouchMonster(hit: Physical)
    local player = hit.Parent
    if player and state == MonsterState.Chase then
        -- apply damage / respawn player
        print("Monster caught " .. player.Name)
        state = MonsterState.Patrol
        target = nil
    end
end
```

## Publishing/testing checklist

- Test lights flicker and ambient sound plays.
- Test monster chases and resets to patrol.
- Test jumpscare fires once per player per room.
- Publish with genre Horror.

## Next upgrades

- Multiple monsters with different behaviors.
- Hiding spots (lockers, under beds).
- Sanity meter (screen effects when low).
- Multiple endings / escape routes.
