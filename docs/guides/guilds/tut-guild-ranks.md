---
title: Plan Your In-Game Rank Structure from Website Guild Roles
---

# Plan Your In-Game Rank Structure from Website Guild Roles

Your website guild roles should map directly to in-game squads or ranks. This keeps moderation in one place (the website) and lets your game server read ranks from guild data.

## Example mapping (WW2 American Army)

- Guild Owner → Commander (can call in support, access officer spawn).
- Guild Admin → NCO (leads a squad, can promote Riflemen within limits).
- Guild Member → Rifleman (standard infantry).
- Custom ranks (up to 20 total) → extra squads such as Medic, Sniper or Engineer. A new rank usually costs 25 GSB Bucks (the rank editor shows the current price); the Founder adds ranks free.

```lua
-- Example role → squad mapping (server-side Lua)
local GuildRoleToSquad = {
    Owner = "Commander",
    Officer = "NCO",
    Member = "Rifleman",
}

local squadLoadouts = {
    Commander = { weapon = "M1 Carbine", color = Color.FromRGB(0, 0, 128) },
    NCO = { weapon = "M1 Garand", color = Color.FromRGB(0, 100, 0) },
    Rifleman = { weapon = "M1 Garand", color = Color.FromRGB(128, 128, 128) },
}

```

## Why this works

- Promote someone on the website → they spawn as a higher rank next time data refreshes.
- Demote or kick on the website → they lose in-game privileges automatically.
- No in-game rank commands needed — staff manage ranks on the website.

!!! note

    Related: Link a Game Server to a Website Guild, Guild API Reference.
