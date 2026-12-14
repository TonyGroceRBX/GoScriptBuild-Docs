---
title: Tutorial: War / WW2 (American Army Guild Example)
---

# Tutorial: War / WW2 (American Army Guild Example)

A War / WW2 game is a team-based objective shooter. This tutorial uses an American Army guild theme: players join the "US Army" guild on the website, and in-game they spawn as Riflemen, NCOs, or Commander based on their website guild role. Core loop: pick a squad role → capture points → push the front line → win the match.

## Part 1 — Website guild setup

- Create a guild on the website named "US Army 101st Airborne" (or similar).
- Set roles: Owner = Commander, Officer = NCO, Member = Rifleman.
- Add members to the guild with appropriate roles.
- Note the guild ID from the guild detail page URL (/guilds/:id).

## Part 2 — In-game rank structure from guild roles

```lua
-- Map website guild roles to in-game squads
local GuildRoleToSquad = {
    Owner = "Commander",
    Officer = "NCO",
    Member = "Rifleman",
}

local squadLoadouts = {
    Commander = { weapon = "M1 Carbine", roleColor = Color.FromRGB(0, 0, 128) },
    NCO = { weapon = "M1 Garand", roleColor = Color.FromRGB(0, 100, 0) },
    Rifleman = { weapon = "M1 Garand", roleColor = Color.FromRGB(128, 128, 128) },
}

```

## Part 3 — Store the Guild ID in server config

```lua
-- ServerScript in ScriptService (or ServerHidden config object)
local SERVER_CONFIG = {
    GuildId = "YOUR_GUILD_ID_HERE", -- from website guild detail page
    GuildApiUrl = "https://goscriptbuild.com/api/guilds/",
}

```

## Part 4 — Fetch guild data from the website (server-side)

Verify the exact HTTP/fetch API names in the GoScriptBuild Creator scripting reference before using. The pattern below shows the intended design:

```lua
-- pattern/example — verify HTTP API names in GoScriptBuild docs
local function fetchGuildData()
    -- local response = Http:Get(SERVER_CONFIG.GuildApiUrl .. SERVER_CONFIG.GuildId)
    -- local guild = json.parse(response)
    -- guild.members = [{user_id, username, role}, ...]
    -- cache it for 5 minutes
end

local guildCache = { data = nil, fetchedAt = 0 }

function getGuildData()
    local now = os.clock() -- verify timing
    if guildCache.data and (now - guildCache.fetchedAt) < 300 then
        return guildCache.data
    end
    local data = fetchGuildData()
    if data then
        guildCache = { data = data, fetchedAt = now }
    end
    return guildCache.data
end
```

## Part 5 — Map website users to in-game players on join

```lua
local playerSquad = {} -- [player] = squad name

Players.PlayerAdded:Connect(function(player)
    local guild = getGuildData()
    if not guild then
        playerSquad[player] = "Rifleman" -- fallback
        return
    end
    -- find this player in guild.members by username or user_id
    local member = nil
    for _, m in ipairs(guild.members or {}) do
        if m.username == player.Name then member = m break end
    end
    if member then
        playerSquad[player] = GuildRoleToSquad[member.role] or "Rifleman"
    else
        playerSquad[player] = "Rifleman" -- default
    end
    print(player.Name .. " is a " .. playerSquad[player])
end)
```

## Part 6 — Assign team, role, and loadout based on guild membership

```lua
function spawnPlayer(player)
    local squad = playerSquad[player] or "Rifleman"
    local loadout = squadLoadouts[squad]
    local spawn = Environment:FindChild(squad .. "Spawn") -- CommanderSpawn, NCOSpawn, RiflemanSpawn
    -- move player to spawn, give loadout weapon
    print(player.Name .. " spawned as " .. squad .. " with " .. loadout.weapon)
end

Players.PlayerAdded:Connect(function(player)
    spawnPlayer(player)
end)
```

## Part 7 — Capture points (objective basics)

```lua
local capturePoints = {
    { id = "PointA", owner = nil, progress = 0, team = nil },
    { id = "PointB", owner = nil, progress = 0, team = nil },
}

function capturePoint(pointId, playerTeam)
    local point = nil
    for _, p in ipairs(capturePoints) do if p.id == pointId then p = p break end
    if not p then return end
    p.progress += 1
    if p.progress >= 100 then
        p.team = playerTeam
        p.owner = playerTeam
        print("Point " .. pointId .. " captured by " .. playerTeam)
    end
end
```

## Part 8 — Guild allies/enemies in gameplay

- Fetch ally/enemy guilds from /api/guilds/:id.
- If two squads are from allied guilds, disable friendly fire between them.
- Scoreboard labels show guild name + role (e.g. "Smith - NCO - US Army").
- Enemy guild players show as hostile on the HUD.

!!! note

    Security: all guild data is fetched on the server. The client never requests guild info or decides its own rank. Cache results and fall back to Rifleman if the website is unreachable — never block gameplay on a website call.

## Part 9 — Roster sync & moderation workflow

- Staff promote/demote members on the website guild page.
- Server re-fetches guild data every 5 minutes (or on a reload command).
- If a member is kicked from the guild on the website, they revert to Rifleman on next data refresh.
- Officers can kick members via the website; the change propagates automatically within the cache window.

## Publishing/testing checklist

- Create the guild on the website and note its ID.
- Add test members with Owner/Officer/Member roles.
- Set SERVER_CONFIG.GuildId and test the fetch pattern.
- Verify players spawn with the right squad/loadout.
- Verify fallback to Rifleman when website is unavailable.
- Publish with genre Fighting or Arena.

## Next upgrades

- Rank-gated equipment (Commander gets binoculars/officer pistol).
- Squad voice chat (if available).
- War map with front-line territory control.
- Automated Discord announcements when a point is captured.
