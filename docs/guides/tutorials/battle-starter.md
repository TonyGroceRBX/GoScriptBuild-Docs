---
title: Battle Starter (a whole war game to build on)
---

# Battle Starter

**Battle Starter** is a new-world template in the Creator: **New**, then pick **Battle Starter**.
The same guide is in the new project's folder as `HOW_TO_USE.md`.

It is a whole war game you can build on. It has the same systems as D-Day The Original:
two sides, capture points, tickets and rounds, classes and guns that open by level, custom
classes, XP and ranks, medics, bots, tanks, fighter planes, machine-gun nests, a troop plane with
parachutes, gun camos you earn, uniforms, emotes, challenges, phone controls and the deploy
screen with its map. The battlefield in it is a small one made for this kit. Change it or
replace it with your own.

You may use everything in this project in your own GoScriptBuild games and change it as you like.

## Try it first

Press **Play**. Pick a class, pick where to come in on the map, press **START**. Bots fill both
sides. Keys are listed at the bottom left of the screen.

## Make the map yours

Nothing about the map is written into the scripts. When the game starts it reads the folder
**Environment > Battle**. Move, copy or delete the parts in it:

| In the Battle folder | What it does |
|---|---|
| `PlayArea` | One flat part under the map. The battlefield is what lies over it, up to 400 studs high. A soldier who walks off it is turned back, and one who falls under it dies. Resize it to fit your map. Do not turn it. |
| `CapturePoints` | One part for each point, up to ten. The part's name is the point's name on the screen. Parts inside it named `Spawn` are where its holders come in. |
| `AlliesSpawns`, `AxisSpawns` | Parts: where each side starts. |
| `Vehicles` | Parts named `AlliedTank`, `AxisTank`, `AlliedPlane`, `AxisPlane` or `MGNest` (a second one of a kind is `MGNest2`, and so on). A tank can be called at a tank part, a field telephone for fighters stands at a plane part, and a nest is built at an `MGNest` part, looking the way the part is turned. A nest needs a clear view of 70 studs in front of it, or it is left out. |

The markers are bright so you can find them while you build. In the game nobody sees them or
bumps into them.

Rules the game expects:

- **The Allies' end is the +Z end of the map and the Axis' end is the -Z end.** The troop plane
  flies in over the Allies' end. If the spawns are the other way round the server log says so.
- Points get their letters by themselves: A is the one nearest the Allies.
- Models named `MedicalCrate1`, `MedicalCrate2` and so on are where medics fill up.

Build anything round the markers: houses, walls, hills, trenches, bridges. Use parts, your own
meshes or terrain.

## The bots learn your map

When the server starts, the bots look the map over once (a few seconds on this map; the server
log says "the bots know the map"). They find where a soldier can stand, which walls and drops
are in the way, and the way to every capture point. You do not bake anything. Change the map and
press Play again.

What they can and cannot do:

- They walk through doorways at least 5 studs wide and 6 high, up ramps and over steps up to
  about 2 studs.
- They do not climb ladders and do not swim deep water (over 3.5 studs).
- Under a roof they use the lowest floor. They do not go up to a second floor.
- Anything you move or build while the game is running is not known to them until the next start.
- If nobody can walk to a point, the server log names it.

How many fight is `BOT_TOTAL` in the settings: players and bots together. Bots leave as
players join. Set it to 0 for no bots.

## Settings

Open **ScriptService > DDayRules**. Below the part that reads the map is a block called
**Settings**: how many fighters, health, capture time, walking speed, XP for a kill, grenades,
the troop plane's seats and so on. `rounds` further down has the tickets and the round time.
Each line says what it does.

`CLASSES` lists what each side's classes may carry and the level that opens it. `STANDARD` is
what the three standard classes carry.

## Guns and tools

The guns are in **ServerHidden > DDayTemplates > Tools**. Each is a Tool with a Gun inside:
damage, fire rate, recoil, reload time, magazine and sights are properties of the Gun. Copy one
to make a new gun and add its name to `CLASSES`.

You can animate them yourself: see
[A gun's own reload and firing animation](../creation/animation-editor.md#a-guns-own-reload-and-firing-animation).

## The map on the deploy screen

The picture is the file `assets/local/dday/startermap.png` in this project (1600 by 590, seen
from straight above, +X up and the Allies' end on the right). When you change the map, replace
the file with a picture of yours in the same shape. The markers on it are placed by the game
from the play area, so they are right as soon as the picture is.

## What the kit leaves to you

- **Passes and the shop.** The shop tab is empty. To sell things, make your game's passes on
  the website and list them in `PASSES` (in `DDayRules` and `DDayScreen`).
- **Badges.** The challenges work and are saved, but give no website badge until you make your
  game's badges and put their ids in `BADGES`.
- In a playtest on your own computer everything is open. In the published game things open by
  level, and for you as the game's maker.

## Hosting many players

A full battle sends each player a lot. See
[A big battle on a home line](../basics/hosting-a-server.md#a-big-battle-on-a-home-line).
