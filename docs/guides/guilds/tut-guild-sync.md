---
title: Roster Sync & Moderation Workflow
---

# Roster Sync & Moderation Workflow

When staff update guild roles on the website, your game server should pick up the changes without restarting. This tutorial shows the sync workflow.

## Workflow

- Staff promotes/demotes/kicks a member on the website guild page.
- The server re-fetches guild data every 5 minutes (cache).
- On next refresh, players' in-game squads update automatically.
- Kicked members revert to Rifleman and lose officer privileges.

## Manual refresh command (optional)

```lua
-- pattern/example: an officer can trigger a refresh
local chatEvent = Hidden:WaitChild("ChatEvent")
chatEvent.InvokedServer:Connect(function(sender: Player, msg: NetMessage)
    if msg:GetString("text") == "/refreshguild" then
        if playerRole[sender] == "Owner" or playerRole[sender] == "Officer" then
            guildCache.fetchedAt = 0 -- force re-fetch
            getGuildData()
            -- re-assign squads for all players
            for player in pairs(playerSquad) do
                spawnPlayer(player)
            end
        end
    end
end)
```

!!! note

    Chat/command APIs — verify in your Creator version. If unavailable, implement the refresh as a server-side timer only.

## Moderation notes

- All role changes are audited on the website moderation log.
- Game servers reflect website decisions — no dual moderation needed.
- If a guild is deleted on the website, its members fall back to default squad.

!!! note

    Related: Link a Game Server to a Website Guild, Guild Basics on the Website.
