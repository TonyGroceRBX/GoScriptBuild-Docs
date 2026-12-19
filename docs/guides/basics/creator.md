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

## Saving

Press **Ctrl+S** (or **File → Save**) to save the open world. A world with changes that are not saved
yet shows **•** before its name on its tab.

When you close the Creator with unsaved changes, it asks **Save changes?**: **Save** saves them and
closes, **Don't save** closes and loses the changes since the last save, **Cancel** keeps the Creator
open. With nothing unsaved it closes straight away.

Opening a project that is already open switches to its tab instead of opening a second copy, so two
copies can never overwrite each other's saves. To keep older versions of your work, turn on
[Version history](version-history.md).

## Publishing

Use Publish in the Creator and pick a title, genre and player limit. The genres are the same as on the website: Arena, Obby, Tycoon, Creative, Adventure, Horror, Fighting, RPG, Roleplay, Shooter, Simulator and Hangout (the default). Publishing uploads a gzip-compressed copy of your world (max 2 MB compressed). Identical content is deduplicated automatically, so re-publishing an unchanged world costs no extra storage.
