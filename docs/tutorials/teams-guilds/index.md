---
title: External API Team Assignment
description: Assign players to teams based on external API data (e.g., group membership, Discord roles, etc.).
---

# External API Team Assignment

[← Back to Tutorials](../index.md)

## Overview

GoScriptBuild does not have a built-in guild/group system. However, you can use `HttpService` to fetch group membership data from an external API (Discord, custom backend, etc.) and assign players to `Team` objects based on that data.

This example demonstrates the pattern using a hypothetical external API.

## Create teams

Create a `Team` for each group you want to represent.

```lua
local groupATeam = Team.New(Teams)
groupATeam.Name = "GroupA"
groupATeam.DisplayName = "Group A"
groupATeam.Color = Color.New(0.2, 0.6, 1)

local groupBTeam = Team.New(Teams)
groupBTeam.Name = "GroupB"
groupBTeam.DisplayName = "Group B"
groupBTeam.Color = Color.New(0.8, 0.4, 0.1)
```

## Map group membership to teams

Use a lookup table keyed by group ID or name.

```lua
local groupTeams = {
    ["group_a"] = groupATeam,
    ["group_b"] = groupBTeam,
}

local function fetchGroupMembers(groupId)
    local url = ("https://api.example.com/v1/groups/%s/members"):format(groupId)
    local success, result = pcall(Http.GetAsync, Http, url)
    if not success or result == nil then
        return {}
    end

    local data = json.parse(result)
    return data.members or {}
end

local function buildGroupLookup(groupId)
    local lookup = {}
    for _, memberData in ipairs(fetchGroupMembers(groupId)) do
        local user = memberData.user
        if user and user.id then
            lookup[user.id] = groupId
        end
    end

    return lookup
end

local groupLookup = buildGroupLookup("group_a")

local function assignTeamByGroup(player)
    local groupId = groupLookup[player.UserID]
    player.Team = groupTeams[groupId]
end
```

## Assign teams when players join

Use `Players.PlayerAdded` to assign a team as soon as the player enters the game.

```lua
Players.PlayerAdded.Connect(function(player)
    assignTeamByGroup(player)
end)
```

## Keep teams updated

If a player's group changes while they are connected, call `assignTeamByGroup(player)` again. Setting `player.Team` updates chat color and fires `TeamChanged`.

```lua
local function onGroupChange(player, newGroupId)
    player.Team = groupTeams[newGroupId]
end
```

## Inspect group-based teams

Use `Teams.GetTeams()` and `Team:GetPlayers()` to verify which players belong to each group team.

```lua
for _, team in ipairs(Teams.GetTeams()) do
    print("Team:", team:GetDisplayName())
    for _, member in ipairs(team:GetPlayers()) do
        print("  -", member.Name)
    end
end
```

## Notes

- Replace `https://api.example.com/` with your actual external API endpoint.
- Ensure your external API returns data in a format compatible with the parsing logic above.
- GoScriptBuild's API supports `Player.Team`, `Team.New`, `Teams.GetTeams()`, and `Team:GetPlayers()`.
- For production use, consider caching API responses and handling rate limits.