---
title: Unions
---

# Unions: join, cut and intersect parts

A union is one solid object made from several parts. Use unions for shapes you can't make from
single parts: an arch, a window hole in a wall, a rounded corner, or a tunnel through a block.

All four commands are in the **Model** menu.

| Command | Shortcut | What it does |
|---|---|---|
| Union | Ctrl+Shift+U | Joins the selected parts into one object. |
| Negate | Ctrl+Shift+N | Marks the selected parts as cutters. Press it again to turn it off. |
| Intersect | — | Keeps only the space where all the selected parts overlap. |
| Separate | Ctrl+Shift+E | Gives back the parts a union was made from. |

## Make a union

1. Select two or more parts. Hold Shift and click to add parts to the selection, or use Ctrl+A.
2. Press **Union** on the ribbon (right of Insert), or **Model > Union** (Ctrl+Shift+U). Negate,
   Intersect and Separate have ribbon buttons too.

The parts become one object named **Union**. Anything selected that is not a part, such as a
camera or a light, is left out and stays where it is. The status bar names what was left out.

## Cut a hole

1. Select the part that should make the hole, and press **Model > Negate** (Ctrl+Shift+N). It turns
   see-through red. You can also tick **Negate** in its Properties.
2. Place it where the hole should be.
3. Select it together with the parts to cut, and press **Union**.

Where the negated part overlapped the others, the union has a hole. The faces inside the hole take
the colour and material of the first part that is not negated.

## Keep only the overlap

Select two or more parts and press **Model > Intersect**. Only the space that all of them fill is
kept. For example, a ball and a brick that overlap make a rounded block. Negated parts in the
selection still cut.

## Separate

Select a union and press **Model > Separate** (Ctrl+Shift+E). You get back the parts it was made
from, with their colours, materials and settings, including Negate. If you moved, turned or
resized the union, the parts come back moved, turned and resized with it.

Each command is one step in **Edit > Undo** (Ctrl+Z).

## Colours and materials

By default each piece of a union keeps the colour and material of the part it came from. To give the
whole union one look, turn on **UsePartColor**. The union then uses its own **Color** and **Material**
properties.

## How unions behave in game

- A union moves, turns, resizes, anchors and collides like a part. Its collision follows its exact
  shape, holes included.
- The shape is worked out once, when you make the union, and saved in the world. Players and servers
  only load the finished shape, so a union costs no more than a mesh of the same size.
- The parts a union was made from are saved too (for Separate), but are never sent to players.

## Limits

- **Frame** parts can't go in a union yet.
- A union can have up to 64 different colour and material pairs. If you reach that, turn on
  UsePartColor or repaint some parts.
- A union can't be bigger than 300,000 points (very detailed unions of many balls and cylinders).
- A part that has other things inside it (for example a decal or a script) can't go in a union.
  Move those out first, so nothing is lost.
- Make big unions from a few large pieces, not hundreds of small ones: each union is built in one go.
