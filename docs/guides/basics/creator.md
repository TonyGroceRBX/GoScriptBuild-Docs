---
title: The Creator
---

# The Creator

The Creator is where you build worlds. The main panels are the Explorer (the object tree), Properties (settings for the selected object), the Toolbox (ready-made models and assets), the File Browser and the Output window.

## World structure

- Environment: everything physical in your world (parts, models, spawn points, the camera).
- Players: connected players. Use it to react to players joining and leaving.
- ScriptService: put your ServerScripts here so they run on the server.
- Hidden: objects that clients can see but that are not part of the 3D scene, such as NetworkEvents.
- ServerHidden: server-only storage that clients can never read.

## Publishing

Use Publish in the Creator and pick a title, genre and player limit. The genres are the same as on the website: Arena, Obby, Tycoon, Creative, Adventure, Horror, Fighting, RPG, Roleplay, Shooter, Simulator and Hangout (the default). Publishing uploads a gzip-compressed copy of your world (max 2 MB compressed). Identical content is deduplicated automatically, so re-publishing an unchanged world costs no extra storage.
