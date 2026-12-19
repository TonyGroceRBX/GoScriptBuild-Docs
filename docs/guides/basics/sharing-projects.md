---
title: Share a project as one file
---

# Share a project as one file

A project is a folder: its worlds, sounds, images, models and settings. To send a project to
someone, save it as **one `.gsb` file**. That file holds everything in the folder that the project
uses.

## Save as one file

1. Open the project in the Creator.
2. Choose **File → Save as One File (.gsb)…**. The Creator saves the open world first.
3. Pick where to save it, for example your Desktop. The name is the project's name, such as
   `Clash Ring.gsb`.

Save it **outside** the project's own folder. The Creator refuses a place inside it, because the
next one-file save would pack the old one in again.

Send the file any way you like: a chat, a USB stick, a cloud drive.

## Open a one-file project

Any of these opens it:

- double-click the `.gsb` file;
- in the Creator, **File → Open** and pick the file;
- drag the file onto the Creator window.

The Creator unpacks it into a new project folder in `Documents/GoScriptBuild/`, named after the
project, and opens it. Your copy is a normal project: edit it and save with **File → Save**.

- Opening the same file again opens the folder made the first time, with your edits.
- A different file with the same project name gets its own folder, such as `Clash Ring (2)`.

## Double-click

The Creator registers `.gsb` files the first time it starts (and again after an update moves it),
on Windows and on Linux desktops. If double-clicking a `.gsb` file does not open the Creator,
start the Creator once, then try again.

- **Linux Flatpak:** double-click is not set up yet. Use **File → Open** in the Creator.
- **macOS:** double-click is not set up yet. Use **File → Open** in the Creator.

## What is in the file

Everything the project uses: every world, `input.json` (controls), the project settings, and every
file the project links (sounds, images, meshes and other files), with the ids that keep the
links working.

The file leaves out the project's `.gsb` folder (editor caches, bans list and docs cache) and its
thumbnail picture, which the Creator makes again when you save.

## Safety

A `.gsb` file from someone else is like any download: it can contain scripts. Scripts run only
when you press **Play** or **Test**, not when you open the project.

The Creator checks every file it unpacks. It writes nothing outside the new folder and refuses
files with unsafe paths. It also refuses files over 4 GB unpacked or with more than 50,000 files.
