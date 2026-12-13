---
title: Migrating from Other Engines
description: Guide on how to migrate your project from Roblox or other Luau engines to GoScriptBuild
weight: -1
---

# Migrating from Roblox / Other Luau Engines

GoScriptBuild uses Luau as its scripting language, so if you're coming from Roblox or another Luau-based engine, most of your code will work with minor adjustments.

## Key Differences

### Global Objects

| Roblox | GoScriptBuild |
|--------|---------------|
| `game` | `world` |
| `workspace` | `Environment` |
| `ReplicatedStorage` | `Hidden` |
| `ServerStorage` | `ServerStorage` |
| `Players` | `Players` |
| `RunService` | N/A (use `_Update` / `_FixedUpdate`) |

### Capitalization

GoScriptBuild uses PascalCase for constructors and static methods:

```lua
-- Roblox
Vector3.new(1, 2, 3)
part.Position = Vector3.new(0, 10, 0)

-- GoScriptBuild
Vector3.New(1, 2, 3)
part.Position = Vector3.New(0, 10, 0)
```

### Enum Access

Enums are accessed from the global `Enums` table:

```lua
-- Roblox
Enum.PartMaterial.Brick

-- GoScriptBuild
Enums.PartMaterial.Brick
```

### Script Types

```lua
-- Roblox
Script, LocalScript, ModuleScript

-- GoScriptBuild
ServerScript, ClientScript, ModuleScript
```

### Network Communication

GoScriptBuild uses `NetworkEvent` and `NetMessage` for client-server communication:

```lua
-- ServerScript
local event = Hidden.MyEvent
event.InvokedServer:Connect(function(player, msg)
    print(player.Name .. " sent: " .. msg:GetString("data"))
end)

-- ClientScript
local event = Hidden.MyEvent
local msg = NetMessage:New()
msg:AddString("data", "Hello Server!")
event:InvokeServer(msg)
```

### Datastores

```lua
-- Roblox
local ds = DataStoreService:GetDataStore("MyStore")
ds:SetAsync("key", value)
local value = ds:GetAsync("key")

-- GoScriptBuild
local ds = Datastore:GetDatastore("MyStore")
ds:SetAsync("key", value)
local value = ds:GetAsync("key")
```

### Tweening

```lua
-- Roblox
local tween = TweenService:Create(part, TweenInfo.new(1), {Position = pos})
tween:Play()

-- GoScriptBuild
local tw = Tween:NewTween()
tw:TweenVector3(part.Position, pos, 1, function(val)
    part.Position = val
end)
tw.Finished:Wait()
```

### Input Handling

GoScriptBuild uses Input Actions configured in the Input Manager:

```lua
-- Roblox
UserInputService.InputBegan:Connect(function(input, processed)
    if input.KeyCode == Enum.KeyCode.E then
        -- ...
    end
end)

-- GoScriptBuild
-- Create "Interact" action in Input Manager bound to E key
local interact = Input:GetButton("Interact")
interact.Pressed:Connect(function()
    -- ...
end)
```

## Services Comparison

| Roblox Service | GoScriptBuild Equivalent |
|----------------|--------------------------|
| `DataStoreService` | `Datastore` |
| `HttpService` | `Http` |
| `TweenService` | `Tween` |
| `InsertService` | `Insert` |
| `RunService` | `_Update` / `_FixedUpdate` callbacks |
| `UserInputService` | `Input` (with Input Actions) |
| `Players` | `Players` |
| `Teams` | `Teams` |
| `Chat` | N/A (custom implementation) |
| `MarketplaceService` | N/A |

## Project Structure

GoScriptBuild projects use `.gsb`, `.gsbproj`, and `.gsbpacked` file formats instead of `.rbxl` / `.rbxlx`. Projects are fully local - no cloud upload required.

## Unsupported Roblox Features

The following Roblox features are not available in GoScriptBuild:
- `DataStoreService` v2 APIs (`UpdateAsync`, `IncrementAsync`, etc.)
- `MessagingService`
- `TeleportService`
- `MarketplaceService` / purchases
- `VoiceChatService`
- `LocalizationService`
- `AnalyticsService`
- `CoreGui` / `StarterGui` built-in UI
- `Animation` / `Animator` (uses custom `.gsbanim` format)