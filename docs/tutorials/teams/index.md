---
title: Teams & Leaderboards
description: Learn how to create teams, assign players, and use the built-in leaderboard behavior.
---

# Teams & Leaderboards

[← Back to Tutorials](../index.md)

## Overview

GoScriptBuild supports player teams through the `Team` and `Teams` API. Setting `Player.Team` assigns a player to a team, updates the player's chat color, and fires `TeamChanged`.

The built-in leaderboard UI also refreshes when teams change.

## Create teams

Create each team under the global `Teams` container so it is tracked by the team system.

```lua
local redTeam = Team.New(Teams)
redTeam.Name = "Red"
redTeam.DisplayName = "Red Team"
redTeam.Color = Color.New(1, 0, 0)

local blueTeam = Team.New(Teams)
blueTeam.Name = "Blue"
blueTeam.DisplayName = "Blue Team"
blueTeam.Color = Color.New(0, 0, 1)
```

## Assign players to teams

Assign a team using `Player.Team`. This updates chat color and fires the player's `TeamChanged` event. Setting `Player.Team` to `nil` removes the team and restores the player's previous chat color.

```lua
for _, player in ipairs(Players.GetPlayers()) do
    if player.UserID % 2 == 0 then
        player.Team = redTeam
    else
        player.Team = blueTeam
    end
end
```

## Assign teams automatically when players join

Use `Players.PlayerAdded` to assign new players as they connect.

```lua
Players.PlayerAdded.Connect(function(player)
    if player.UserID % 2 == 0 then
        player.Team = redTeam
    else
        player.Team = blueTeam
    end
end)
```

## Custom team assignment

There is no built-in `Guild` object in the current API. If you want group-based teams, store group membership in your own data table and map group names to teams.

```lua
local groupTeams = {
    alpha = redTeam,
    beta = blueTeam,
}

local function assignPlayerToGroup(player, groupName)
    player.Team = groupTeams[groupName] or nil
end
```

Use your own group lookup data from a datastore, player tags, or external service, then assign `player.Team` from that mapping.

## Inspect team membership

Use `Teams.GetTeams()` and `Team:GetPlayers()` to list current teams and members.

```lua
for _, team in ipairs(Teams.GetTeams()) do
    print("Team:", team:GetDisplayName())
    for _, member in ipairs(team:GetPlayers()) do
        print("  -", member.Name)
    end
end
```

## Leaderboard behavior

The default GoScriptBuild leaderboard UI listens for team and player changes, so creating teams under `Teams` and assigning `Player.Team` is enough to keep the leaderboard synced.

If you want to react to team changes directly, use these events:

```lua
Teams.TeamAdded.Connect(function(team)
    print("Team added:", team:GetDisplayName())
end)

Teams.TeamRemoved.Connect(function(team)
    print("Team removed:", team:GetDisplayName())
end)

Players.PlayerAdded.Connect(function(player)
    player.TeamChanged.Connect(function()
        print(player.Name, "team changed to", player.Team and player.Team:GetDisplayName() or "none")
    end)
end)
```