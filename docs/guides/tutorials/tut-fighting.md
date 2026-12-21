---
title: Tutorial: Fighting
---

# Tutorial: Fighting

A Fighting game is skill-based combat with hitboxes, cooldowns, and loadouts. Core loop: pick a loadout → enter match → land hits → reduce opponent health → win by KO or time.

## Start from the Clash Ring template

The quickest start is the **Clash Ring** template in the Creator's new-world list. It is a finished
1v1 fighting game you can publish as it is or change:

- Best of three 60-second rounds in a roped ring, with health bars, a power meter, a timer and
  round markers.
- Fights are seen from the side, like a 2D fighting game. While you fight, the camera follows both
  fighters from the side and zooms out as they move apart, and your fighter stays on one line
  across the ring, always facing the other fighter. Back in the stands you have the normal camera.
- Moving: **A** / **D** walk (slower when you back away), **W** or **Space** jump. **W** while
  walking toward the other fighter is a front flip, **W** while backing away a back flip, and
  **S** + **W** a ninja jump. No hit lands on you during a flip or a ninja jump.
- Attacks: **J** (or left click) jab, **U** cross, **I** hook, **K** kick, **O** flying knee,
  **L** uppercut (knocks the other fighter back), **P** three-hit combo (uses half your power),
  **Q** fire burst when your power meter is full. Hold **F** to block: a blocked hit does a fifth of
  its damage. Three or more hits in a row are a combo and hit a little harder.
- Every move plays to its end before you can do the next one, so pressing keys fast does not cut
  moves short. A key pressed just before a move ends is kept and done next. Getting hit stops your
  own move, so its hit does not land.
- Fighters hold their guard up between moves.
- Finishing moves: the knockout that wins the match shows **FINISH HIM!** or **FINISH HER!** (by
  the loser's body type). The loser stands dazed and the winner has 5 seconds to walk up and press
  a move: **J**, **U**, **I** or **L** is a sky launch, **K** a whirlwind kick, **O** a ninja slam,
  and **Q** or **P** a fire blast (from any distance). If time runs out, the loser simply falls.
  The sparring bot does finishers too.
- Sound and effects: every hit plays a punch sound (a heavier one for big hits, a dull one for a
  blocked hit), an announcer calls the rounds, "Fight!", "Final round", "Flawless victory" and
  the winner, and hits throw red sparks (yellow when blocked). To turn the red sparks off, set
  `BLOOD = false` at the top of `FightRules`: every hit then throws yellow sparks.
- The winner stays in the ring and the next player in line fights them. Everyone else watches from
  the stands.
- Every player has a level from 1 to 10 that rises when they win and falls when they lose. A player
  on their own fights a sparring bot of their own level, so the bot gets better as they do. Levels
  are saved in the player's datastore when the server has one.
- The server decides every hit; a player's game only sends which key was pressed (see the steps
  below for why).

The rules are in `ScriptService.FightRules` and the screen and controls in
`Environment.FightScreen`. The tables at the top of `FightRules` are the easiest things to change:
round time, and for each move its animation, playing speed, range, damage and when each hit lands.
If you change a move's animation or speed, change it in the `MOVES` table at the top of
`FightScreen` too, so both agree how long the move lasts.

The side view uses the scripted camera (`Camera.Mode = Enums.CameraMode.Scripted`) and scripted
movement (`Player.MovementMode = Enums.PlayerMovementMode.Scripted`): the screen script moves the
fighter with `Player:Move` and picks the walk, idle and jump animations itself. Moves play as
animation layers (`Animator:PlayLayer`), which can run faster than the clip's own speed.

The sounds are files in the project's `assets/local/sounds` folder (free CC0 sounds; see
`CREDITS.txt` there). `FightRules` loads each one into a `Sound` with an audio asset whose
`LocalFilePath` is `assets/local/sounds/<name>.ogg`, and players download the file from the server
when the sound loads. Your own sound files must be inside `assets/local/` too, or players
cannot download them. The sparks are `Particles` objects on each fighter that `FightRules` fires
with `:Emit(count)`.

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
