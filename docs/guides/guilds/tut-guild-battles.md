---
title: Battles, Events, Divisions & Guild Teams
---

# Battles, Events, Divisions & Guild Teams

Tools for war groups, regiments and reenactment communities. Set them up on the guild page, then
let your world use them with a few team settings and script calls.

## On the website: the Battles & Events tab

Open your guild and pick **Battles & Events**.

### Events

Officers with **Schedule events** can plan drills, battles and meetups:

1. Fill in the title, start time, length (up to 24 hours) and orders.
2. Add a **World ID** to record attendance: members who join that world from 15 minutes before
   the start until the end are marked as attended.
3. Members answer **Going**, **Maybe** or **Can't**. Officers click **Roster** to see who signed up
   and who came.

### Divisions

With **Manage divisions**, add up to 20 divisions (companies, squads, platoons) and pick each
member's division in **Assign members**. Deleting a division leaves its members without one.

### Battle record

Wins, losses and draws reported by worlds your guild owns (see below). Only your guild's own
worlds can add to your record, one result a minute, and a result never changes another guild's
record.

### Tryouts & uniform

Guild settings managers can:

- Write up to 5 **application questions**. With join mode **request**, players must answer them,
  and reviewers see the answers in **Join requests**.
- Pick a **uniform**: a shirt, pants and hat your guild made (the item IDs). Worlds can read it
  and dress members in it.

Give officers the **Manage divisions** and **Schedule events** permissions in **Roles**.

## In the Creator: guild teams

Select a **Team** in the Explorer. In Properties:

| Property | What it does |
|---|---|
| GuildID | Your guild's number (from its address, `/guilds/42`). 0 means no guild |
| MinGuildRank | Lowest rank number that joins this team. Rank numbers are in your guild's Roles tab |
| GuildDivision | Only members of this division join (empty for any) |
| AutoAssignGuild | Put matching members on this team when they join (on by default) |

When a player joins, they go to the most specific matching team: a team with a division first,
then the one with the highest minimum rank. Players in no matching team keep the normal team rules.

Example: a "Cavalry" team (GuildID 42, GuildDivision "Cavalry") and an "Officers" team
(GuildID 42, MinGuildRank 50). A cavalry officer goes to Cavalry; an infantry officer goes to Officers.

## In scripts

Guild information is only on the server, so use these calls in server scripts.

```lua
local GUILD = 42

Players.PlayerAdded:Connect(function(player)
    if player:IsInGuild(GUILD) then
        print(player.Name .. " is a " .. player:GetGuildRole(GUILD)
            .. " (rank " .. player:GetGuildRank(GUILD) .. ") in " .. player:GetGuildDivision(GUILD))
    end
    -- All guilds the world may see: the player's public guilds and the world's own guild
    local ids = player:GetGuildIDs()
end)

-- Does a player fit a team's guild settings?
local cavalry = Teams:FindChild("Cavalry")
print(cavalry:IsGuildMatch(somePlayer))
```

Allies, enemies and uniform (cached for a minute):

```lua
local allies = Teams:GetGuildAlliesAsync(GUILD)    -- guild IDs
local enemies = Teams:GetGuildEnemiesAsync(GUILD)
local atWar = Teams:AreGuildsEnemiesAsync(GUILD, 77)

local uniform = Teams:GetGuildUniformAsync(GUILD)  -- { shirt, pants, hat }, 0 for none
if uniform[1] ~= 0 then
    local shirt = Insert:ClothingAsync(uniform[1])
    -- parent it to the player's character to dress them
end
```

Report a battle when a round ends (your world must be owned by the guild):

```lua
-- result: "win", "loss" or "draw"; opponent guild ID (0 for none); a short score
Teams:ReportGuildBattleAsync(GUILD, "win", 77, "3-1")
```

!!! note

    Players in a private guild show up only in that guild's own worlds. In a local play test,
    guild calls return empty results and battle reports are not sent.
