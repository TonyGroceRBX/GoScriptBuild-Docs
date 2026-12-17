---
title: Waiting and Running Code Later
---

# Waiting and Running Code Later

The `task` library pauses a script or runs a function later, without stopping the rest of your code.

| Call | What it does |
|---|---|
| `task.wait(seconds)` | Pauses this script. Returns how long it really waited. With no number it waits one frame. |
| `task.spawn(f, ...)` | Runs `f(...)` now, on its own thread. Your code continues when `f` first waits. |
| `task.delay(seconds, f, ...)` | Runs `f(...)` after the given seconds. |
| `task.defer(f, ...)` | Runs `f(...)` on the next frame, after the current code finishes. |

`wait()` and `spawn()` still work; they are the same as `task.wait` and `task.spawn`.

```lua
-- A countdown that does not block the rest of the script
task.spawn(function()
    for i = 10, 1, -1 do
        print(i)
        task.wait(1)
    end
    print("Go!")
end)

-- Remove a part five seconds from now
task.delay(5, function(part)
    part:Destroy()
end, script.Parent)
```

Everything a script started with `task` stops when the script stops. One script can have 5,000 delayed or deferred functions waiting at once; the longest delay is 30 days.
