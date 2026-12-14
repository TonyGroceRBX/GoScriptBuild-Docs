---
title: Pull Website Data into Creator/Server Scripts
---

# Pull Website Data into Creator/Server Scripts

Your game server can fetch public website data to enrich gameplay: guild info, user profiles/avatars, catalog items, and place listings. Verify exact HTTP API names in the GoScriptBuild Creator reference before using.

## Fetch guild info — GET /api/guilds/:id

```json
{
  "guild": { "id": 42, "name": "US Army 101st Airborne", "memberCount": 12, "description": "..." },
  "members": [ { "user_id": 1, "username": "TonyGroce", "role": "owner", "role_name": "Owner" } ],
  "roles": [ { "id": 1, "name": "Owner", "rank_order": 100, "color": "#ffd700" } ],
  "allies": [ { "id": 7, "name": "Allied Guild" } ],
  "enemies": [ { "id": 9, "name": "Axis Powers" } ]
}
```

## Fetch place/listing info — GET /v1/places/:id

```json
{
  "id": 7,
  "name": "D-Day Beach",
  "description": "WW2 landing map",
  "genre": "Arena",
  "maxPlayers": 32,
  "visits": 1250,
  "playing": 0,
  "online": false,
  "active_players": 0,
  "players_peak": 0,
  "server_name": null,
  "map_name": null,
  "game_mode": null,
  "server_version": null,
  "region": null,
  "last_heartbeat_at": null,
  "started_at": null,
  "iconUrl": "/api/places/7/thumb",
  "creator": { "name": "TonyGroce" },
  "rating": { "likes": 42, "dislikes": 3, "percent": "93%" }
}
```

## Fetch place live status — GET /api/places/:id/heartbeat

```json
{
  "id": 7,
  "online": true,
  "active_players": 8,
  "max_players": 32,
  "players_peak": 12,
  "server_name": "D-Day Beach Server",
  "map_name": "Omaha Beach",
  "game_mode": "Arena",
  "server_version": "1.0.0",
  "region": "us-east",
  "started_at": 1767000000000,
  "last_heartbeat_at": 1767000060000,
  "server_ip": "203.0.113.45",
  "server_port": 24221
}
-- "online" is false if no heartbeat within 5 minutes.
```

## Fetch user profile/avatar — GET /v1/users/:id

```json
{
  "id": 1001,
  "username": "TonyGroce",
  "description": "Builder",
  "signature": "",
  "thumbnail": { "avatar": "", "icon": "" },
  "membershipType": "None",
  "isStaff": false,
  "userRoleClass": "Member"
}
```

## Fetch user avatar assets — GET /v1/users/:id/avatar

```json
{
  "colors": { "head": "#f5b88c", "torso": "#1f70eb", ... },
  "assets": [ { "id": 5, "type": "clothing", "accessoryType": "shirt", "name": "Camo Shirt", "thumbnail": "", "path": "/api/assets/5" } ],
  "isDefault": false
}
```

## Fetch catalog/store item — GET /v1/store/:id

```json
{
  "id": 5,
  "type": "shirt",
  "accessoryType": "shirt",
  "name": "Camo Shirt",
  "description": "WW2 camo",
  "creator": { "id": 1, "name": "TonyGroce", "thumbnail": "" },
  "thumbnail": "/api/assets/5/thumb",
  "price": 50,
  "sales": 12,
  "createdAt": "2026-01-01T00:00:00Z"
}
```

## Example Lua fetch pattern (verify HTTP API)

```lua
-- pattern/example — verify Http:Get and response handling in GoScriptBuild docs
local function fetchJson(url)
    -- local response = Http:Get(url)
    -- return json.parse(response)
end

local guild = fetchJson("https://goscriptbuild.com/api/guilds/42")
print(guild.guild.name, guild.guild.member_count)

local status = fetchJson("https://goscriptbuild.com/api/places/7/heartbeat")
if status.online then
    print(status.active_players .. " players on " .. status.server_name)
end
```

!!! note

    These are website (Cloudflare Pages Functions) endpoints, not Creator-internal APIs. Fetch them from server-side scripts only. Cache results to avoid rate limits. Place status is stale (offline) if last_heartbeat_at is more than 5 minutes old.
