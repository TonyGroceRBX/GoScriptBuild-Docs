---
title: Graphics settings
---

# Graphics settings

GoScriptBuild picks graphics settings that fit your PC the first time you start it. While you
play, it can lower or raise the resolution and quality to hold the framerate you choose.

You find these settings in **Settings → Graphics** in the Client and in the Creator.

## The first start

On the first start, GoScriptBuild reads your graphics card, processor and memory and picks a
starting preset:

| Your PC | Starting preset |
|---|---|
| Very old graphics (for example Intel HD 4000, Radeon HD, GeForce GT 710), or a PC with 2 or 3 GB of memory | Very Low |
| Newer built-in (integrated) graphics, or a PC with 2 processor cores or under 6 GB of memory | Low |
| Older or entry-level graphics cards, and newer integrated graphics (for example Radeon 780M, Apple M1) | Medium |
| Mid-range graphics cards (for example GTX 1660, RTX 2060, RX 6600) | High |
| Fast graphics cards (for example RTX 3060 and up, RX 6700 and up) | Ultra |

A PC with 4 processor cores starts at Medium at most, whatever the card.

You can change the preset at any time. Your choice is kept.

## Very old PCs

**Very Low** keeps the picture sharp and saves work in other places: no shadows or glow, a draw distance of 350 studs, simpler far-away meshes and plain surfaces without bumps or shine. It draws the world at your full screen resolution. If the game is still slow, Dynamic Resolution lowers it to 80% at most.

GoScriptBuild needs a 64-bit PC with a processor that has SSE4.2 (most since about 2009 to 2011) and graphics with OpenGL 3.3.

## Rendering Method

With **Rendering Method** set to **Auto**, a PC with a fast graphics card uses the Standard renderer,
which supports AMD FSR. Other PCs use the Compatibility renderer, which runs on almost any
graphics card.

If the Standard renderer fails to start on your PC, GoScriptBuild remembers that and uses
Compatibility from then on.

## Upscaler

The upscaler draws the 3D world at a lower resolution and scales it up to your screen. This
gives more frames per second for a small loss of sharpness. The menus and text are always drawn
at full resolution.

| Option | What it does |
|---|---|
| **Auto** | The best upscaler for your renderer: FSR 2.2 on Standard, Sharpened on Compatibility. |
| **AMD FSR 2.2** | Uses earlier frames to rebuild detail. Standard renderer only. |
| **AMD FSR 1.0** | Scales one frame at a time and sharpens it. Standard renderer only. |
| **Sharpened** | Simple scaling followed by FSR 1.0's sharpening pass. Works on every renderer. |
| **Off** | Simple scaling, no sharpening. |

FSR 2.2 and FSR 1.0 need the Standard renderer. On the Compatibility renderer they fall back to
**Sharpened**.

**Render Scale** sets the resolution the 3D world is drawn at, as a share of your screen.
At 100% the upscaler has no work to do.

## Target framerate

**Target Framerate** is the framerate GoScriptBuild tries to hold.

- **Match FPS Limit** uses your FPS limit. With no FPS limit and V-Sync on, it uses your
  screen's refresh rate; otherwise 60.
- A number (30 to 240) holds that framerate. It never goes above your FPS limit, or above
  your screen's refresh rate when V-Sync is on.

Two settings decide what happens when the game is slower or faster than the target:

### Dynamic Resolution

On by default. When the game falls below the target, the 3D resolution drops a step at a time, down to half of your Render Scale, but never below 50% of your screen (60% on Low, 80% on Very Low). When there is room to spare again, it climbs back up. If a step up makes the game slow again, it waits longer before the next try, so the picture does not flicker between two sizes.

### Auto Quality

On by default. When the resolution is already at its lowest and the game is still slow, the graphics preset drops one step (for example from High to Medium). After 30 seconds at full resolution with room to spare, it tries one step up, at most one step above the preset picked for your PC. Auto Quality never changes the Photo or Custom presets.

Turn both off to keep the resolution and preset fixed.

## Draw Distance

How far away the world is drawn, in studs. Past it the world fades into fog, and small props fade out a little sooner than big ones. A shorter distance makes big maps much faster, both in the Creator and in games.

**Auto** (the default) follows the graphics preset:

| Preset | Draw Distance | Mesh Detail |
|---|---|---|
| Very Low | 350 | Very Low |
| Low | 600 | Low |
| Medium | 1500 | Medium |
| High | 3000 | High |
| Ultra | Unlimited | High |
| Photo | Unlimited | Full |
| Custom | 1500 | Medium |

Because Auto follows the preset, Auto Quality lowers the draw distance too when a game is slow. Pick a number to keep it fixed, or **Unlimited** to draw everything.

- Only still scenery (anchored objects) fades out early. Players, tools and anything that moves are shown up to the full draw distance.
- The fog matches the sky. If the game has its own fog, the game's fog is kept whenever it is thicker.
- Draw Distance makes the graphics card and the processor do less work. It does not lower memory use or loading time: the whole map is still loaded.

## Mesh Detail

Far-away meshes and unions are drawn with fewer triangles. **Low** lowers detail soonest and is the fastest. **Full** always draws every triangle. **Auto** follows the preset (see the table above). Textures already switch to smaller copies with distance on every setting.

## Playtesting in the Creator

A local playtest runs a test server and a game window, and each loads the whole map. To leave room for them, the Creator does this on its own:

- When you press Play, the Creator stops drawing its 3D view and slows down until the test ends. A message in the middle of the window says so.
- Right after the save, the Creator closes the map you are testing, stops loading meshes and pictures, and frees the memory they used. It shows **Playtest running**. Nothing is lost.
- When you stop the test, the map opens again at the same camera view. A loading screen shows **Opening the map again** until it is ready.
- To work on the map while the test is still running, press **Load Creator World Back Anyway** on the message. The map opens again and the Creator runs at full speed. This uses more memory, so on a PC with little memory the test may slow down.

The map stays open, with only the 3D view paused, when it has unsaved changes, during Team Create, and when you host a LAN test. On a PC with little memory, close other large programs such as web browsers before you playtest a big map.

When a player joins a game or a playtest, the loading screen stays up until every mesh and picture in the map has loaded. It shows **Loading meshes and pictures** with a count, then the player spawns into the finished map. If a file never finishes loading, the player is let in after a minute anyway.

The game keeps the map's meshes, pictures and sounds on the player's PC. The next time the player joins the same server, only files that changed are downloaded. These copies use at most 2 GB, and the ones not used for longest are deleted first.

## Opening a world

When the Creator opens a world, a loading bar shows how many of the world's objects are built, the percentage, and about how long is left. When it reaches 100%, the screen changes to **Starting the world** and counts the meshes and pictures still loading. You can already look around then; the screen closes by itself when they are all loaded.

## Project files for players

Players in a playtest or an online game download your project's own meshes, pictures and sounds from the game server, so they must be inside the project's `assets/local/` folder. The server sends each file once to each player, a little at a time, so a big map does not fill the memory of the server or the players' PCs.

A game server has no screen, so it skips what is only for drawing: the pictures inside mesh files and the distance detail levels. Big asset files (64 KB and over) stay in the project file on disk and are read when a player needs them.

