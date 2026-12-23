---
title: Phone Controls
description: Make your GoScriptBuild world playable with fingers. Built-in buttons for guns and vehicles, and TouchButton for your own.
---

# Phone Controls

Your world can be played with fingers. A player on a phone always gets a walking stick, a jump button and a view they turn by
dragging. Guns, tanks, planes and boats bring their own buttons, so you only add buttons for keys you made up yourself.

Players on a PC never see any of this, unless they turn it on to test (see below).

## Buttons you get for free

| The player | Buttons |
|---|---|
| Holds a [gun](guns.md) | Fire, Aim (tap on, tap off), Reload |
| Sits at a vehicle's guns | Fire, and Fire 2 when there is a second weapon |
| Drives | Brake |
| Flies a plane | Faster, Slower, Wheels. The plane flies where the player looks |

Keep a finger on **Fire** and drag to aim while shooting. Interaction prompts show a finger instead of a key, and are held down the same way.

## Your own button

Insert a **TouchButton** anywhere in the Environment. It presses a key for the player, so a script that already listens for that key
works on phones without any change.

```lua
-- ClientScript: works for the G key and for a TouchButton with Key set to G
Input.KeyDown:Connect(function(key)
    if key == Enums.KeyCode.G then
        print("Whistle!")
    end
end)
```

Or listen to the button itself:

```lua
-- ClientScript
local whistle = Environment:FindChild("Whistle") -- your TouchButton

whistle.Pressed:Connect(function()
    print("Finger down")
end)

whistle.Released:Connect(function()
    print("Finger up")
end)
```

| Property | Default | What it does |
|---|---|---|
| Key | None | The key or mouse button it presses: letters, digits, Space, Tab, Shift, Ctrl, Alt, the arrows and the mouse buttons. |
| Label | | The words on it, up to 24 letters. Left empty, it shows the button's name. |
| Icon | | A picture instead of the words. |
| Position | | Where its middle is: `0, 0` is the top left of the screen and `1, 1` the bottom right. |
| Size | 0.14 | How big, as a share of the screen's shorter side (0.06 to 0.5). |
| Toggle | off | Tap once to hold the key down, tap again to let go. |
| ShowWhen | Always | Only show it OnFoot, HoldingTool, HoldingGun, InSeat, Driving or Flying. |
| ToolName | | Only show it while the player holds the tool with this name. |
| Shown | on | Turn it off to hide it, also from a script. |

A TouchButton with the same Key as a built-in button takes its place. To move Reload, add a TouchButton with Key **R** where you want it.
To remove Reload, turn that button's **Shown** off.

## Room for thumbs

- The bottom left is for walking and the bottom right for jumping. Keep your buttons clear of both.
- Phones are small. Use few buttons, and `ShowWhen` or `ToolName` so each appears only when it does something.
- Hide the buttons while a menu of yours is open: `CoreUI.UseTouchControls = false`.
- `Input.IsTouchscreen` tells a ClientScript that the player uses fingers. Use it to leave out help such as "Press G".

## Try it on a PC

Start a test, open the settings and turn on **Phone controls (test)** under General. The mouse is now your finger. It is off until you turn it
on, and it only changes your own game. Try your world on a real phone too: a mouse is one finger, and a player has two thumbs.
