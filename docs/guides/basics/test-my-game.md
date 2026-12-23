---
title: Test my game
---

# Test my game

Find out what your game needs before you share it: how big its server must be, how many
players fit, and what computer your players need. It is free and runs on your own computer.

1. Open your project and point the camera at the busiest place of your world.
2. Press **Test Game** in the ribbon, or **Tools → Test my game…**.
3. Press **Start the test** and wait about half a minute.

The Creator starts a server for your world, measures it, and closes it again. Nothing is sent
to the website and no one can see your game.

## What you get

| Part | What it means |
|---|---|
| **Server** | The memory and processor your game uses with nobody in it, and how long it takes to start. Below it: about how many players fit on each Creator Pass server. |
| **Your players' computers** | The weakest computer that should run it, and the one to recommend on your game's page. |
| **What would help most** | The heaviest things in your world and how to make them lighter. |

!!! note "These are estimates"
    Players and computers are worked out from the measurements, not tried. Scripts that only
    start when people play are not in the numbers. Play with a few friends to be sure.

Hosted servers are not open yet. [Hosting on your own computer](hosting-a-server.md) is free.

## Stop speed and teleport cheats

A player's own computer moves their character, so a cheater can make it say "I am over there
now". Let the server check it: click **PlayerDefaults** in the Explorer and set **MovementChecks**.

| Value | What it does |
|---|---|
| **Off** | No check. The value every world starts with. |
| **Lenient** | Stops big jumps and very high speeds. Leaves room for launch pads, explosions and short dashes. |
| **Strict** | Stops anything clearly faster than `SprintSpeed`. For games where players only walk, run and jump. |

A move that is too fast is ignored, and the player is put back. The server's log says who.

- Move players from a **server** script (`player.Position = ...`): that is always allowed.
- Set `WalkSpeed` and `SprintSpeed` on the server too. The server only knows its own values.
- Leave it **Off** when your own client script moves the player, as side-scrollers do.
- Vehicles are only checked for impossible speeds. Walking through walls is not checked.
