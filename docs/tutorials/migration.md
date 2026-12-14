---
title: Coming from another engine
description: Port the other engine code, builds, clothing and uploads to GoScriptBuild step by step
weight: -2
---

# Coming from another engine

Go.Script.Build() (GSB) runs Luau, so your logic, tables, loops, modules and most of
your patterns come across. What changes is the names of the services, the globals, the
script types, and a few APIs.

Read this page once from top to bottom. Then keep it open while you port a place.

## The one line that changes most

the other engine code starts at `game`. GSB code starts at `world`, and the objects you can see
are on `Environment`. That one change fixes most of a broken port.

```lua
-- the other engine
workspace.Baseplate:Destroy()

-- GSB (wrong): two missing names, so the script stops
-- game.Workspace.Baseplate:Destroy()

-- GSB (right)
local baseplate = Environment:FindChild("Baseplate")
if baseplate then
    baseplate:Destroy()
end
```

`FindChild` returns `nil` when the name is not there. Check it before you call
`Destroy`, or the script stops with an error.

## Globals you use every day

| the other engine | GSB |
| --- | --- |
| `game` | `world` |
| `workspace` | `Environment` |
| `game.Workspace.Part` | `Environment:FindChild("Part")` or `Environment:WaitChild("Part")` |
| `game:GetService("Players")` | `Players` |
| `ReplicatedStorage` | `Hidden` |
| `ServerStorage` | `ServerHidden` |
| `StarterGui` | `PlayerGUI` |
| `Lighting` | `Lighting` |
| `Workspace` (as a service) | `Environment` |

There is no `GetService` in GSB. The services are ready-made globals:
`Players`, `Lighting`, `Hidden`, `ServerHidden`, `PlayerDefaults`, `PlayerGUI`, `Chat`,
`Filter`, `Camera`, `Assets`, `Input`, `Achievements`, `Tween`, `CoreUI`, `Stats`,
`Teams`, `Datastore`, `Http`, `Insert`, `Purchases`, `Capture`, `Presence`,
`Preferences`, `Worlds`, `Hooks`.

## Wait for an object instead of guessing

A world script can run before the parts finish loading. Use `WaitChild` to wait for a
name.

```lua
local door = Environment:WaitChild("Door")
door.Color = Color.Random()
```

## Capital letters matter

the other engine writes vector helpers in lower case. GSB uses PascalCase for constructors and
for the static methods that build something.

```lua
-- the other engine
local v = Vector3.new(0, 10, 0)
local part = Instance.new("Part")
part.Parent = workspace

-- GSB
local v = Vector3.New(0, 10, 0)
local part = Instance.New("Part")
part.Parent = Environment
```

`Instance.New` takes the same two arguments as the other engine, so
`Instance.New("IntValue", player)` still works.

Enums live under `Enums`:

```lua
-- the other engine
part.Material = Enum.PartMaterial.Brick

-- GSB
part.Material = Enums.PartMaterial.Brick
```

## Script types

| the other engine | GSB |
| --- | --- |
| `Script` | `ServerScript` |
| `LocalScript` | `ClientScript` |
| `ModuleScript` | `ModuleScript` |

A `ServerScript` runs once on the server and everyone sees its changes. A
`ClientScript` runs on each player machine and only that player sees its changes.

## Everyday parts of a place

```lua
-- A part that damages on touch
local lava = Environment:WaitChild("Lava")

lava.Touched:Connect(function(hit: Physical)
    if hit:IsA("Player") then
        hit.Health = hit.Health - 10
    end
end)
```

```lua
-- React to players joining and leaving
Players.PlayerAdded:Connect(function(player)
    print(player.Name .. " joined")
end)

Players.PlayerRemoved:Connect(function(player)
    print(player.Name .. " left")
end)
```

## Client to server: NetworkEvent, not RemoteEvent

the other engine uses `RemoteEvent` and `RemoteFunction`. GSB uses a `NetworkEvent` object with a
`NetMessage` payload. Put the `NetworkEvent` in `Hidden` and give it a name.

```lua
-- ClientScript
local event = Hidden:WaitChild("DoorEvent")
local msg = NetMessage:New()
msg:AddString("action", "open")
event:InvokeServer(msg)
```

```lua
-- ServerScript
local event = Hidden:WaitChild("DoorEvent")

event.InvokedServer:Connect(function(sender: Player, msg: NetMessage)
    local action = msg:GetString("action")
    print(sender.Name .. " wants to " .. action)
end)
```

```lua
-- ServerScript: send one or many
event:InvokeClient(msg, player)
event:InvokeClients(msg)
```

Never trust the client. Check ranges, ownership and cooldowns on the server before you
act on a message.

## Input: actions, not key codes

the other engine reads `UserInputService` key codes. GSB uses named Input Actions that you make in
the Input Manager, so a key and a gamepad button can share one name.

```lua
-- Make an action called "Interact" in the Input Manager, bound to E
local interact = Input:GetButton("Interact")
interact.Pressed:Connect(function()
    print("interact pressed")
end)
```

## Tweening

```lua
-- the other engine
local tween = TweenService:Create(part, TweenInfo.new(1), {Position = goal})
tween:Play()

-- GSB
local tw = Tween:NewTween()
tw:TweenVector3(part.Position, goal, 1, function(value)
    part.Position = value
end)
tw.Finished:Wait()
```

## Saving data

```lua
-- the other engine
local ds = DataStoreService:GetDataStore("PlayerData")

-- GSB
local ds = Datastore:GetDatastore("PlayerData")
```

Load on `PlayerAdded`, save on `PlayerRemoved`, and save on a timer too so a crash does
not lose progress. Always wrap a read or a write in `pcall`.

```lua
local ds = Datastore:GetDatastore("PlayerData")

Players.PlayerAdded:Connect(function(player)
    local key = tostring(player.UserID) .. "_coins"
    local ok, coins = pcall(function()
        return ds:GetAsync(key)
    end)
    if not ok or coins == nil then coins = 0 end
    print(player.Name .. " has " .. coins .. " coins")
end)
```

## Building in the Creator

- The Explorer shows the world tree. `Environment` is the workspace.
- The Properties panel edits the selected object. The same names work in code.
- Linked models replace packages: drop a model in a File Browser folder, then use
  **Edit Model** and **Save Model**.
- The Toolbox reads the website library. Models, meshes, images, sounds, animations,
  shirts, pants and hats go from the site into the world.
- Terrain, unions and mesh parts do not exist yet. Build from parts and models.

## Clothing is our own map, and it is being remade

GSB paints clothing on its own map: one 585 x 559 PNG with a box for each flat side of
the torso, the hips, the arms and the legs. The game picks the box from the face
direction of the body, so the seams line up on every part.

- A shirt paints the torso and both arms.
- Pants paint the hips and both legs.
- The head and the hands stay clear.

**The old maps are removed and the new maps are not ready.** Do not paint on the old
files and do not use an old 1024 sheet: it is resized onto the 585 x 559 map and it will
not line up. Your upload still goes through review and stays on your account.

- A shirt or pants that you upload now may not show correctly yet.
- Wait for the new maps before you make clothing to sell.
- Faces and hats work: a face sits flat on the front of the head.

## Publishing, email and money

- Upload from the website Studio page, or straight from the Creator with **Publish**.
- A verified email address is needed for any upload.
- An authenticator app (TOTP) is needed for any upload.
- Shirts, pants, faces, sounds and animations cost 10 GSB Bucks. Hats, models and
  meshes cost 25. Worlds are free.
- The site stores gzip files up to 2 MB compressed, and rejects any file that unpacks
  past its size limit for the type.
- The website API is documented in `gsb-web/docs/API.md`. Every call needs the same
  bearer token the Creator uses.

## What the other engine has and GSB does not

- No `MarketplaceService` or in-experience purchases. Use GSB Coins and the website
  catalog.
- No `TeleportService`. Move players with your own server logic.
- No `MessagingService`. Use the website API or your own server.
- No built-in `StarterGui` or `CoreGui` to restyle. Build your own UI with `PlayerGUI`.
- No the other engine `Animation` objects. GSB uses `.gsbanim` animations and the Animation
  Browser.
- No `LocalizationService`, `AnalyticsService` or `VoiceChatService` yet.

## Port checklist

1. Replace `game` and `workspace` with `world` and `Environment`.
2. Replace every `GetService` call with the service global.
3. Replace `Instance.new` with `Instance.New`, `Vector3.new` with `Vector3.New`,
   `Enum` with `Enums`.
4. Split `LocalScript`s into `ClientScript`s and `Script`s into `ServerScript`s.
5. Replace `RemoteEvent` work with a `NetworkEvent` in `Hidden` and a `NetMessage`.
6. Replace `UserInputService` checks with Input Actions.
7. Replace `DataStoreService` with `Datastore`, `TweenService` with `Tween`,
   `InsertService` with `Insert`.
8. Wait for the new clothing maps, then paint on the GSB shirt and pants map.
9. Test with one server and two clients before you publish.
