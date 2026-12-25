---
title: Ladders
---

# Ladders

There are two kinds of ladder. Characters climb both in the same way.

- A **Truss** part is a ladder.
- **Rungs made of plain parts** are a ladder too: bars one above the other with gaps between them,
  each bar no taller than 1.5 studs, no more than 3 studs from one to the next, and the lowest no
  more than 3 studs off the floor. At least two bars. A flat wall, a fence post or a single step is
  not a ladder. A ladder that is one mesh with a box round it has no rungs to take hold of: put a
  Truss with **Transparency** 1 on it.

How characters climb:

- Walk into it to start climbing. The forward key climbs up and the backward key climbs down.
- A character holds on whichever way they face, so you can look round while on a ladder.
- **Down from the top:** step off the edge beside the ladder. A character who drops past a
  ladder within reach catches it instead of falling. They hold still until you let go of the
  forward key; then climb down with the backward key.
- At the bottom or the top, the character steps off by themselves.

A short step, such as a kerb, never catches a ladder: only a real drop does.

Place the truss so it reaches from the floor below to the edge of the floor it leads to.

To stop characters climbing rungs of plain parts in your game (a prison's bars, a bookshelf), turn
off **RungClimbingEnabled** on **Players**, or from a script:

```lua
game["Players"].RungClimbingEnabled = false
```

Trusses stay ladders either way.

Bots made with the [Battle Starter](../tutorials/battle-starter.md) do not climb ladders.
