---
title: Client-Server Communication
---

# Client-Server Communication

Clients cannot change server state directly, and the server cannot read client input. A NetworkEvent is the bridge. Place one in Hidden and give it a name.

## Client to server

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

## Server to client

```lua
-- ServerScript
event:InvokeClient(msg, player) -- one player
event:InvokeClients(msg)        -- everyone
```

```lua
-- ClientScript
event.InvokedClient:Connect(function(msg: NetMessage)
    print("You took " .. msg:GetNumber("damage") .. " damage")
end)
```

!!! note

    Never trust the client. Validate every value you receive on the server (range, ownership, cooldowns) before acting on it.
