---
title: Link a Game Server/Team to a Website Guild
---

# Link a Game Server/Team to a Website Guild

!!! tip

    Teams now have built-in guild settings and scripts have guild calls (`player:IsInGuild`,
    `Teams:GetGuildEnemiesAsync` and more). See [Battles, Events, Divisions & Guild Teams](tut-guild-battles.md)
    before building it by hand.

This tutorial shows how a GSB game server reads a website guild and assigns in-game teams/roles/loadouts based on guild membership. Everything happens on the server — clients never decide their own rank.

## Step 1 — Pick and store a Guild ID

```lua
-- ServerScript in ScriptService
local SERVER_CONFIG = {
    GuildId = 42, -- numeric guild ID from /guilds/:id on the website
    GuildApiBase = "https://goscriptbuild.com/api/guilds/",
    CacheSeconds = 300, -- re-fetch every 5 minutes
}

```

## Step 2 — Server-side fetch pattern (verify HTTP API)

Verify the exact HTTP client API names in the GoScriptBuild Creator scripting reference (e.g. Http:Get, Http:Post) before using. The response shape from GET /api/guilds/:id is:

```json
{
  "guild": {
    "id": 42,
    "name": "US Army 101st Airborne",
    "description": "WW2 American Army guild",
    "owner": { "id": 1, "username": "TonyGroce" },
    "thumb": "/api/guilds/42/icon",
    "banner": "/api/guilds/42/banner",
    "shout": "Hooah!",
    "visibility": "public",
    "join_mode": "open",
    "member_count": 12,
    "verified": false,
    "featured": false,
    "created_at": 1767000000000,
    "updated_at": 1767000000000
  },
  "roles": [ { "id": 1, "name": "Owner", "rank_order": 100, "color": "#ffd700", "permissions_json": "{\"all\":true}", "is_default": true } ],
  "members": [ { "user_id": 1, "username": "TonyGroce", "role": "owner", "role_name": "Owner", "status": "active", "rank_order": 100 } ],
  "allies": [ { "id": 7, "name": "Allied Guild" } ],
  "enemies": [ { "id": 9, "name": "Axis Powers" } ],
  "wall": [ { "id": 101, "author_id": 1, "author": "TonyGroce", "body": "Welcome!", "created_at": 1767000000000 } ]
}
```

!!! note

    The exact members/roles shape is fixed by the deployed API — check /api/guilds/:id in your browser and match your parser to it. Do not guess field names.

## Step 3 — Server-side fetch pattern (verify HTTP API)

```lua
-- pattern/example — verify HTTP API names in GoScriptBuild docs
local guildCache = { data = nil, fetchedAt = 0 }

function getGuildData()
    local now = os.clock() -- verify timing API
    if guildCache.data and (now - guildCache.fetchedAt) < SERVER_CONFIG.CacheSeconds then
        return guildCache.data
    end
    -- local response = Http:Get(SERVER_CONFIG.GuildApiBase .. tostring(SERVER_CONFIG.GuildId))
    -- local data = json.parse(response)
    -- guildCache = { data = data, fetchedAt = now }
    -- return guildCache.data
end
```

## Step 4 — Map website users to in-game players on join

```lua
local playerRole = {} -- [player] = website guild role
local playerSquad = {} -- [player] = in-game squad

local GuildRoleToSquad = { owner = "Commander", admin = "NCO", member = "Rifleman" }

Players.PlayerAdded:Connect(function(player)
    local guild = getGuildData()
    if not guild then
        playerRole[player] = "member"
        playerSquad[player] = "Rifleman"
        return
    end
    local member = nil
    for _, m in ipairs(guild.members or {}) do
        if tostring(m.user_id) == tostring(player.UserID) or m.username == player.Name then
            member = m
            break
        end
    end
    if member then
        playerRole[player] = member.role
        playerSquad[player] = GuildRoleToSquad[member.role] or "Rifleman"
    else
        playerRole[player] = "member"
        playerSquad[player] = "Rifleman"
    end
    print(player.Name .. " → " .. playerSquad[player])
end)
```

## Step 5 — Assign team/role/loadout based on guild membership

```lua
function spawnPlayer(player)
    local squad = playerSquad[player] or "Rifleman"
    local spawn = Environment:FindChild(squad .. "Spawn")
    -- move character to spawn, give squad weapon, set team color
    print(player.Name .. " spawned as " .. squad)
end

Players.PlayerAdded:Connect(function(player)
    spawnPlayer(player)
end)
```

## Step 6 — Server heartbeat (show your place as live on the website)

When your server starts, it receives a Place ID from the website listen endpoint. Send a heartbeat every 10 seconds so the place shows as "Live" with current player count:

```lua
-- pattern/example — sent automatically by GSB's NetworkService every 10s
-- POST /api/places/{placeId}/heartbeat
-- body: { active_players, max_players, server_name, map_name, game_mode, server_version, region, players_peak, started_at, server_ip, server_port }
-- Response: { success: true, active_players, max_players, last_heartbeat_at }

-- The place shows offline on the website if no heartbeat arrives within 5 minutes.
```

## Step 7 — Caching, polling, and failure fallback

- Cache guild data for 5 minutes (CacheSeconds).
- Re-fetch on a server command (e.g. officer types /refresh in-game, verified by website role).
- If the website is unreachable, fall back to default role (Rifleman) — never block gameplay.
- Log fetch failures to Output so staff can debug.

## Security notes

- All guild fetches happen on the server. Clients never call /api/guilds directly for rank decisions.
- Never trust a client that claims "I am Commander." — always verify against website guild data.
- Do not store website secrets or cookies in client scripts.
- Heartbeat endpoint rejects calls from non-creators (403). Only the place creator can heartbeat.

!!! note

    Related: Guild API Reference, Guild Allies/Enemies in Gameplay, Roster Sync & Moderation.
