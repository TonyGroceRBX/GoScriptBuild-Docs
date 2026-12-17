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

## Ask the server and wait for the answer

A client can send a message and get the server's reply in one call. Set `OnServerRequest` on the
server; whatever message it returns goes back to the client.

```lua
-- ServerScript
local shop = Hidden:WaitChild("ShopEvent")

shop.OnServerRequest = function(player: Player, msg: NetMessage)
    local reply = NetMessage:New()
    reply:AddNumber("price", 50)
    reply:AddBool("canBuy", player:GetGuildRank(42) >= 10)
    return reply
end
```

```lua
-- ClientScript
local shop = Hidden:WaitChild("ShopEvent")
local ask = NetMessage:New()
ask:AddString("item", "Sword")

local reply = shop:RequestServerAsync(ask, 5) -- wait up to 5 seconds
if reply then
    print("Price:", reply:GetNumber("price"))
else
    print("The server did not answer in time")
end
```

Each player can have up to 8 requests waiting and send up to 30 a second; extra requests get no
answer, so they return nil after the timeout.

!!! note

    Never trust the client. Validate every value you receive on the server (range, ownership, cooldowns) before acting on it.
