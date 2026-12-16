---
title: Terrain
---

# Terrain

Terrain is ground you sculpt and paint in the Creator: hills, valleys, paths and riverbeds that
players walk on, with footstep sounds that match the texture under their feet.

## Make terrain

1. Click **Terrain** in the ribbon. The Terrain panel opens in the corner of the 3D view.
2. Pick a tool and drag with the left mouse button:
    - **Raise** builds up hills. **Lower** digs down.
    - **Smooth** softens bumps and edges. **Flatten** levels the ground to where you start.
    - **Paint** colors existing ground with the chosen texture.
3. Change **Size** (brush width in studs) and **Strength** (how fast it shapes) with the sliders.
4. Press **Ctrl+Z** to undo a stroke and **Ctrl+Shift+Z** to redo it.
5. Click **×** on the panel, or pick another tool, to stop editing terrain.

The first stroke in a world adds a **Terrain** object to it. New ground starts just under the
surface you click and appears only where the brush shapes it, so raising a hill on a baseplate
makes just the hill.

## Textures

Grass, Dirt, Rock, Sand, Snow, Mud, Forest floor and Cobblestone. Each one has its own footstep
sound.

## Limits

A world holds up to 64 terrain regions of 256 × 256 studs, from -4096 to 4096 studs on each axis.
Terrain is saved inside the world file.
