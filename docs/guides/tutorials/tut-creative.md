---
title: Tutorial: Creative (Sandbox)
---

# Tutorial: Creative (Sandbox)

A Creative game is a sandbox where players build, save, and share creations. Core loop: enter plot → build with tools → save → publish/shared assets → visit others' plots.

## Required objects in Explorer

- Environment: plots, building tools, save pads.
- ScriptService: build permissions, plot ownership, save logic.
- Hidden: NetworkEvents for build actions (place/delete).

## Step-by-step build checklist

- Create plot Parts (one per player, with borders).
- Add a build tool (place part, delete part, move part).
- Track who owns each plot.
- Only allow the owner to build in their plot.
- Add a save button that serializes builds.

## Step 1 — Plot ownership

```lua
local plotOwners = {} -- [plotPart] = player

for _, plot in ipairs(Environment:GetChildren()) do
    if plot:HasTag("Plot") then
        plot.Touched:Connect(function(hit: Physical)
            local player = hit.Parent
            if player and not plotOwners[plot] then
                plotOwners[plot] = player
                print(player.Name .. " owns this plot")
            end
        end)
    end
end
```

## Step 2 — Build permissions

```lua
local buildEvent = Hidden:WaitChild("BuildEvent")

buildEvent.InvokedServer:Connect(function(sender: Player, msg: NetMessage)
    local action = msg:GetString("action") -- "place" | "delete" | "move"
    local plot = msg:GetString("plotId")
    if plotOwners[plot] ~= sender then return end -- not your plot
    if action == "place" then
        -- spawn a part at the given position
        print(sender.Name .. " placed a part in " .. plot)
    end
end)
```

!!! note

    Security: build actions are server-authoritative. The client sends intent; the server validates plot ownership and placement bounds before creating anything. This prevents griefing and exploits.

## Step 3 — Save / publish workflow

- Serialize plot parts into a table (position, size, color, type).
- Save with Datastores per player + plot.
- Optionally publish the build as a catalog asset (website upload).
- Let other players visit and view (not edit) published plots.

## Publishing/testing checklist

- Test only plot owner can build.
- Test builds save and reload on rejoin.
- Test visiting another player's plot.
- Publish with genre Creative.

## Next upgrades

- Collaborative building (add friends to your plot).
- Publish builds to the catalog for others to download.
- Building contests with voting.
- Blueprint / template system.
