---
title: Version history
---

# Version history

Version history keeps a copy of your project each time you save, so you can go back to how it was
earlier: before a big change, or after something broke. It is **off** until you turn it on, and you
can turn it off at any time to save disk space.

## Turn it on

1. Open the project in the Creator.
2. Choose **File → Version History…**.
3. Tick **Keep version history**. The Creator saves straight away and keeps that as the first version.
4. Drag **Keep the last** to choose how many versions to keep (1 to 200, 20 to start).

From then on, every **File → Save** (Ctrl+S) keeps a version. The Creator also saves before each
play test, so those keep a version too. Saving when nothing changed since the last version keeps
nothing new. When there are more versions than you chose, the oldest is deleted.

The setting belongs to the project on this computer. Each project has its own.

## Where the versions are

Versions are in a folder named **OldProjectHistory** inside the project's folder, one
`.gsbversion` file per version, named by the date and time it was saved. Each one holds the whole
project: every world, script, sound, image and model, and the project's settings.

These are not in a version: the project picture (`thumbnail.png`) and the Creator's own `.gsb`
folder.

The window shows how many versions there are and how much disk space they use. **Show folder**
opens the folder.

## Go back to a version

1. Choose **File → Version History…**.
2. Pick a version in the list (newest first) and press **Open this version**, or double-click it.
3. Confirm.

The Creator first saves your project and keeps it as a version marked "Before going back to …",
even when version history is off, so you never lose your current work. Then it puts the project's
files back as they were in that version and opens the project again.

Files you added after that version stay in the project. Leave Team Create before going back.

## Save disk space

- Lower **Keep the last**: the oldest versions past the new number are deleted when you let go of
  the slider.
- **Delete all old versions** deletes every version (your project itself is not changed).
- Untick **Keep version history** to stop keeping new versions. Versions you already have stay
  until you delete them.

## Sharing and Team Create

Versions stay on your computer. They are not part of a [one-file project](sharing-projects.md), a
published world or a [Team Create](team-create.md) session, so they never make those bigger.
