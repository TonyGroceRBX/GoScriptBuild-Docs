---
title: Coming from another engine
---

# Coming from another engine

This guide turns a the other engine habit into the Go.Script.Build() (GSB) way of doing the same thing. GSB runs Luau, so your logic, tables, loops and modules come across. What changes is the names of the services, the globals, the script types and a few APIs.

Read this once from top to bottom. Then keep it open while you port a place.

## The one line that changes most

the other engine code starts at game. GSB code starts at world, and the objects you can see are on Environment. That single change fixes most of a broken port.

```lua
-- the other engine
workspace.Baseplate:Destroy()

-- GSB (wrong)
-- game.Workspace.Baseplate:Destroy()   this reads two missing names

-- GSB (right)
local baseplate = Environment:FindChild("Baseplate")
if baseplate then
    baseplate:Destroy()
end
```

!!! note

    FindChild returns nil when the name is not there. Check it before you call Destroy, or the script stops with an error. When you know the object always exists, script.Parent and wait for it with WaitChild.

## Wait for an object instead of guessing

WaitChild yields until the child exists. A world script can run before the parts finish loading, so this is the safe way to grab something by name.

```lua
local door = Environment:WaitChild("Door")   -- waits, then returns the object
door.Color = Color.Random()
```

## Globals you use every day

- game -> world
- workspace -> Environment
- ReplicatedStorage -> Hidden
- ServerStorage -> ServerHidden
- StarterGui -> PlayerGUI
- Players -> Players (same name)
- Lighting -> Lighting (same name)
- game:GetService("Players") -> Players (no GetService call)
- game.Workspace.Part -> Environment:FindChild("Part") or Environment:WaitChild("Part")

There is no GetService in GSB. The services are ready-made globals. The full list is in the Scripting reference: Players, Lighting, Hidden, ServerHidden, PlayerDefaults, PlayerGUI, Chat, Filter, Camera, Assets, Input, Achievements, Tween, CoreUI, Stats, Teams, Datastore, Http, Insert, Purchases, Capture, Presence, Preferences, Worlds, Hooks.

## Capital letters matter

the other engine writes vector helpers in lower case. GSB uses PascalCase for constructors, statics and methods that build something.

```lua
-- the other engine
local v = Vector3.new(0, 10, 0)

-- GSB
local v = Vector3.New(0, 10, 0)
```

```lua
-- the other engine
local part = Instance.new("Part")
part.Parent = workspace

-- GSB
local part = Instance.New("Part")
part.Parent = Environment
```

```lua
-- the other engine
local coin = Instance.new("IntValue", player)

-- GSB
local coin = Instance.New("IntValue", player)   -- same two arguments
```

## Enums live under Enums

```lua
-- the other engine
part.Material = Enum.PartMaterial.Brick

-- GSB
part.Material = Enums.PartMaterial.Brick
```

## Script types

- Script -> ServerScript
- LocalScript -> ClientScript
- ModuleScript -> ModuleScript (same name)
- Right-click an object in the Explorer and choose Add Script, then pick the type.

!!! note

    A ServerScript runs once on the server and everyone sees its changes. A ClientScript runs on each player machine and only that player sees its changes. The Client vs Server page has the full rules.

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
-- Respawn every player after a round
Players.PlayerAdded:Connect(function(player)
    print(player.Name .. " joined")
end)

Players.PlayerRemoved:Connect(function(player)
    print(player.Name .. " left")
end)
```

```lua
-- A part that kills what it touches
local killBrick = Environment:WaitChild("KillBrick")
killBrick.Touched:Connect(function(hit)
    if hit:IsA("Player") then
        hit:Kill()
    end
end)
```

## Client to server: no RemoteEvents, use NetworkEvent

the other engine uses RemoteEvent and RemoteFunction. GSB uses a NetworkEvent object with a NetMessage payload. Put the NetworkEvent in Hidden and name it.

```lua
-- ClientScript
local event = Hidden:WaitChild("DoorEvent")
local msg = NetMessage:New()
msg:AddString("action", "open")
event:InvokeServer(msg)

-- ServerScript
local event = Hidden:WaitChild("DoorEvent")
event.InvokedServer:Connect(function(sender: Player, msg: NetMessage)
    local action = msg:GetString("action")
    print(sender.Name .. " wants to " .. action)
end)
```

```lua
-- ServerScript, send to one player or to everyone
event:InvokeClient(msg, player)
event:InvokeClients(msg)
```

!!! note

    Do not trust the client. Check ranges, ownership and cooldowns on the server before you act on a message.

## Input: actions, not key codes

the other engine reads UserInputService key codes. GSB uses named Input Actions that you make in the Input Manager, so a key and a gamepad button can share one name.

```lua
-- Make an action called "Interact" in the Input Manager, bound to E
local interact = Input:GetButton("Interact")
interact.Pressed:Connect(function()
    print("interact pressed")
end)
```

## Tweens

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

Load on PlayerAdded, save on PlayerRemoved, and save on a timer too so a crash does not lose progress. Always wrap a read or a write in pcall.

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

- The Explorer shows the world tree. Environment is the workspace.
- The Properties panel edits the selected object. The same names work in code.
- Linked models replace the other engine packages: drop a model in a File Browser folder, then use Edit Model and Save Model.
- The Toolbox reads the website library, so models, meshes, decals, sounds, animations, shirts, pants and hats go from the site into the world.
- Terrain, unions and mesh parts do not exist. Build from parts and models.

## Clothing is our own map

GSB clothing uses its own map: one PNG with a box for each side of the torso, the arms and the legs. A face is a square PNG laid on the front of the head.

- A shirt paints the torso and both arms.
- Pants paint both legs, from the belt to the sole.
- The head and the hands stay clear.
- Download the templates from the [Clothing and Faces (Templates)](../creation/clothing-templates.md) page.

## Publishing and accounts

- Upload from the website Studio page or straight from the Creator with Publish.
- A verified email address is needed for any upload.
- An authenticator app (TOTP) is needed for any upload.
- Shirts, pants, faces, sounds and animations usually cost 10 GSB Bucks. Hats, models and meshes usually cost 25. The upload page shows the current price, which can change during deals. Worlds are free.
- The site stores gzip files up to 2 MB and rejects any file that unpacks past its limit.
- The website API is documented on the API Reference page. Every call needs the same bearer token the Creator uses.

## What the other engine has and GSB does not

- No MarketplaceService or in-experience purchases. Use GSB Coins and the website catalog.
- No TeleportService. Move players with your own server logic.
- No MessagingService. Use the website API or your own server.
- No built-in StarterGui, CoreGui or chat UI to restyle. Build your own UI with PlayerGUI.
- No Animation object in the other engine format. GSB uses .gsbanim animations and the Animation Browser.
- No LocalizationService, AnalyticsService or VoiceChatService yet.

## Port checklist

- Replace game and workspace with world and Environment.
- Replace every GetService call with the service global.
- Replace Instance.new with Instance.New, Vector3.new with Vector3.New, Enum with Enums.
- Split LocalScripts into ClientScripts and Scripts into ServerScripts.
- Replace RemoteEvent work with a NetworkEvent in Hidden and a NetMessage payload.
- Replace UserInputService checks with Input Actions.
- Replace DataStoreService with Datastore, TweenService with Tween, InsertService with Insert.
- Paint new clothing on the GSB shirt and pants map.
- Test with one server and two clients before you publish.
