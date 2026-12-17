---
title: Your First Script
---

# Your First Script

GSB scripts are written in Luau, a fast, typed dialect of Lua. A script is an object you insert into the Explorer; it runs when the world starts.

## Adding a script

- Right-click an object in the Explorer and choose Add Script, or right-click a folder in the File Browser and choose New > Script.
- Pick ServerScript or ClientScript (see Client vs Server) and give it a name.
- Double-click the script to open the editor.

## Hello, world

```lua
print("Hello, Go.Script.Build()!")
```

Run the world and check the Output window.

## Variables and functions

```lua
local message = "Hello!"
local score = 0
local ready = true

local function greet(name: string)
    print("Hello, " .. name .. "!")
end

greet("builder")
```

## Events

Events run your code when something happens. Physical objects fire Touched when something touches them:

```lua
local part: Part = script.Parent

part.Touched:Connect(function(hit: Physical)
    part.Color = Color.Random()
    print(part.Name .. " was touched by " .. hit.Name)
end)
```

!!! note

    Mini project: insert a Part, add a ServerScript inside it with the code above, run the world and walk into the part. It should change to a random color on every touch.

## The script editor helps you

- **Autocomplete:** type a dot or colon after an object to see its properties and methods with their types. Wrong types are underlined while you type.
- **Templates:** on an empty line press Tab, or type a template name and press Tab. Whole-script starters include `leaderboard` (a saved Coins column), `teamspawn`, `passshop`, `round` (an intermission and round loop), `request`, `reply`, `delay` and `guildteam`.
- **Your own templates:** add a `.gsb/luau/templates.json` file to your project with a list of `{"key": "...", "detail": "...", "body": "..."}` entries.
- **Errors:** when a script fails, the Output names the script and line and links to [Fixing Script Errors](errors.md).

