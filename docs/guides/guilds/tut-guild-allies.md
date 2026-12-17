---
title: Guild Allies & Enemies in Gameplay
---

# Guild Allies & Enemies in Gameplay

!!! tip

    Teams now have built-in guild settings and scripts have guild calls (`player:IsInGuild`,
    `Teams:GetGuildEnemiesAsync` and more). See [Battles, Events, Divisions & Guild Teams](tut-guild-battles.md)
    before building it by hand.

Use website guild ally/enemy relations to drive in-game diplomacy: friendly-fire rules, team diplomacy, and scoreboard labels.

## Fetch ally/enemy data

```lua
-- pattern/example — verify /api/guilds/:id allies/enemies shape
local guild = getGuildData()
local allies = guild.allies or {} -- array of guild IDs
local enemies = guild.enemies or {} -- array of guild IDs

function isAllied(guildIdA, guildIdB)
    for _, id in ipairs(allies) do if id == guildIdB then return true end end
    return false
end

function isEnemy(guildIdA, guildIdB)
    for _, id in ipairs(enemies) do if id == guildIdB then return true end end
    return false
end
```

## Friendly-fire rules

```lua
function canDamage(attacker, victim)
    local aGuild = attackerGuild[attacker] -- the guild each player belongs to
    local vGuild = attackerGuild[victim]
    if aGuild and vGuild and isAllied(aGuild, vGuild) then
        return false -- allies cannot hurt each other
    end
    return true
end

-- use inside your damage validation (see Fighting/Arena tutorials)
```

## Scoreboard labels

- Show guild name next to each player: "Smith (US Army)".
- Color allied players green, enemies red, neutrals white.
- Update labels when guild data refreshes.

!!! note

    The allies/enemies fields depend on the deployed /api/guilds/:id shape — check it in your browser and adjust the parser.
