---
title: General / Starter: Your First Playable World
---

# General / Starter: Your First Playable World

Start here if you have never made a GSB world before. This tutorial walks through building a tiny lobby world where players spawn, can press a button to change the sky color, and see a welcome message. Use it as a template for any genre.

## What you will build

- A spawn point where players appear when they join.
- A button part that changes the sky color when touched.
- A welcome message printed to each player's Output.
- A leaderstat that counts how many times the button was pressed.

## Step 1 — Create the world

- Open Creator and create a new world. Give it a title (e.g. "My First World") and set genre to Creative.
- In the Explorer, make sure Environment exists — this holds all physical parts.
- Insert a Part into Environment. Name it SpawnPoint. Size it 4x1x4 and move it up so players land on top of it.
- Insert another Part into Environment. Name it ColorButton. Size it 2x1x2, place it nearby, and give it a bright color.

## Step 2 — Add a spawn script

```lua
-- ServerScript in ScriptService
Players.PlayerAdded:Connect(function(player)
    print("Welcome, " .. player.Name .. "!")
    -- teleport player to spawn (pattern — verify exact API in Creator docs)
    -- local char = player.Character
    -- if char then char:MoveTo(Vector3.New(0, 5, 0)) end
end)
```

!!! note

    Player spawning and character movement are handled by GSB's default player controller. The script above shows the pattern — verify exact API names (e.g. character move/set position) in the Creator's API reference before publishing.

## Step 3 — Make the button work

```lua
-- ServerScript inside ColorButton
local button: Part = script.Parent
local presses = 0

button.Touched:Connect(function(hit: Physical)
    presses += 1
    button.Color = Color.Random()
    print("Button pressed " .. presses .. " times")
end)
```

## Step 4 — Add leaderstats (coins counter)

```lua
-- ServerScript in ScriptService
local leaderstats = Instance:New("Folder")
leaderstats.Name = "leaderstats"
local coins = Instance:New("IntValue")
coins.Name = "Coins"
coins.Value = 0
coins.Parent = leaderstats

Players.PlayerAdded:Connect(function(player)
    local ls = leaderstats:Clone()
    ls.Parent = player
end)
```

!!! note

    leaderstats is a GSB convention: a Folder named "leaderstats" parented to a player creates a visible scoreboard. Verify that Instance:New/Clone are available in your Creator version; otherwise build the folder/values in the Editor and clone from there.

## Step 5 — Publish and test

- Click Publish in the Creator. Choose a title, genre, and max players (e.g. 8).
- Open the GSB client, find your world in Worlds, and click Play.
- Touch the button — it should change color and print to Output.
- Invite a friend to join and confirm the color change replicates to everyone.

## Next upgrades

- Add a timer that resets the button color every 60 seconds (see Tweening).
- Save button presses per player with Datastores (see Saving Data).
- Restrict the button to one press per player per round using a server-owned table.
- Turn this into an Obby, Arena, or any genre below by adding checkpoints, teams, or rounds.

!!! note

    Related docs: Client vs Server, Saving Data (Datastores), Client-Server Communication.
