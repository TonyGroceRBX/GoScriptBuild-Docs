---
title: Tutorial: Side-scroller
---

# Tutorial: Side-scroller

**Gate Runner** in the Creator's new-world list is a small space adventure for two players, seen from the
side. Run, jump on the servants of the alien gods, break mystery boxes, beat the guard and step through the gate.
It works with touch buttons on a phone and with keys on a PC: **A** / **D** or the arrows run, **Space** jumps,
**F** shoots while you have the sun blaster.

Each player has five lives. A player with none left waits until the other one reaches a flag.

## The three scripts

| Script | Where | What it does |
|---|---|---|
| `Levels` | Hidden | the levels, drawn as text |
| `Rules` | ScriptService | the server: builds the level, moves the enemies, decides every hit |
| `Player` | Environment | each player's own device: running, the camera, the buttons |

In the Creator you see only the start pad. The level is built from its text when the game starts.

## Draw a level

Open `Levels`. A level is a row of pieces placed side by side, and every letter is one block:

```lua
[[
................
.........ooo....
.....?...===....
..s.............
####..##########
]],
```

`#` is ground, `=` a thin platform, `o` a coin, `?` a mystery box, `s` a servant that walks. The full list is at the
top of the script. Three rules:

- All lines of a piece must be equally long, and all pieces of a level must have the same number of lines.
- A player jumps two rows up and about three letters far.
- Leave two empty rows under a box, or nobody can walk under it.

To add a level, copy the whole block of the first one, put it at the end of the list, give it a name and draw.
The gate always leads to the next level in the list.

## Change the rules

The settings are at the top of `Rules`: `LIVES`, `BACK_AFTER` (seconds until a player is back) and `BLASTER_TIME`.
Running speed and jump height are at the top of `Player`.

## Your own touch buttons

A world with its own buttons can hide the walking stick and the jump button: select **CoreUI** and switch
**Use Touch Controls** off, or set it in a client script:

```lua
CoreUI.UseTouchControls = false
```
