---
title: JSON
---

# JSON

The json library converts Luau tables to strings and back.

```lua
local encoded = json.serialize({ name = "Builder", score = 1500, items = { "sword", "map" } })
local data = json.parse(encoded)
print(data.name, data.score, data.items[1])
```
