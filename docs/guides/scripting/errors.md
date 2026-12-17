---
title: Fixing Script Errors
---

# Fixing Script Errors

When a script fails, the Output shows the script, the line and a tip, with a link to the matching part of this page:

```
ScriptService.Main, line 13. Tip: Something before the dot or colon is nil. ...
```

Open the script, go to that line and use the section below that matches the message.

## Attempt to index nil

`attempt to index nil with 'Position'` means the thing before `.Position` is `nil`.

- It may not exist yet when the script starts. Wait for it: `local door = Environment:WaitChild("Door", 5)`.
- The name may be misspelled. Names are case sensitive: `door` and `Door` are different.
- Check it before you use it:

```lua
local door = Environment:FindChild("Door")
if door then
    print(door.Position)
end
```

## Attempt to call a nil value

The function you called does not exist.

- Check the spelling and capital letters: `part:Destroy()`, not `part:destroy()`.
- Methods use a colon: `player:Respawn()`. Functions in a table use a dot: `task.wait(1)`.

## Attempt to perform arithmetic

A value in the math is `nil` or text. `"5" + 1` works, `nil + 1` does not. Check the value first, or turn text into a number with `tonumber()`:

```lua
local coins = tonumber(saved) or 0
```

## Attempt to concatenate

`..` joins only text and numbers. Wrap anything else in `tostring()`:

```lua
print("Team: " .. tostring(player.Team))
```

## Attempt to compare

`<` and `>` compare two numbers or two strings, not one of each and not `nil`. Make both sides the same type before comparing.

## Server only

Some services (Purchases, Achievements, Http, Datastore and others) only work in a server Script, so players cannot cheat them. Move the code to a Script, or ask the server from a ClientScript with a [NetworkEvent](network.md).

## Client only

Some calls, like `InvokeServer`, only work in a ClientScript, which runs on the player's computer. See [Client vs Server](clientserver.md).

## Too many requests

Datastores, web calls and some services limit how often you can call them. Save when a player leaves instead of every second, and wait between calls. See [Saving Data](datastores.md).

## Invalid argument

A value passed to a function has the wrong type, for example text where a number belongs. Check the order and types of the arguments in the Scripting reference. The script editor underlines most of these while you type.
