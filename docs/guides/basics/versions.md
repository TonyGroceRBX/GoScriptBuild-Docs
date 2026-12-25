---
title: Versions and updates
---

# Versions and updates

GoScriptBuild updates itself, and it can keep several versions installed side by side, so worlds
hosted on an older version keep working.

## The shortcuts

The installer adds these shortcuts:

| Shortcut | What it does |
|---|---|
| **GoScriptBuild** | Checks GitHub for a new version, installs it if there is one, then opens goscriptbuild.com. |
| **GoScriptBuild Client** | Starts the newest installed Client (the server browser). |
| **GoScriptBuild Creator** | Starts the newest installed Creator. |

On Linux (Flatpak) the same entries appear in your app menu.

## Joining a world on another version

Every world on the website shows the version its server runs, for example **v1.0.6**. An
older one is marked **older**.

When you press **Play**, GoScriptBuild checks the server's version:

- **Same version as yours:** it joins right away.
- **The server is newer:** it asks **Update now?** The update installs next to your current version.
- **The server is older:** it asks **Download 1.0.6?** (or whichever version the server runs).
  That version is installed next to your newest one and is only used for servers that need it.
- **The server's version can't be downloaded:** it asks whether to join with your newest
  version anyway. Some things may not work.

Choosing **Cancel** downloads nothing.

## Managing installed versions

Open the **GoScriptBuild** shortcut and choose **Versions**. The list shows every version on
GitHub and the ones on your computer. From there you can:

- **Install** a version.
- **Remove** a version you no longer need (not the one the installer put in, and not the one running).
- **Start Client** or **Start Creator** for a chosen version.

Downloaded versions are kept per user: in `%LOCALAPPDATA%\GoScriptBuild\versions` on Windows
and in `~/.local/share/GoScriptBuild/versions` on Linux. Uninstalling GoScriptBuild removes them.

## Older versions

Versions before 1.0.6 are no longer offered. 1.0.6 encrypts the connection between players and servers,
so older apps can't join a 1.0.6 server and the other way round. If you host a server, update it together
with your game. If a server still runs an older version, GoScriptBuild asks whether to join with your newest
version instead.

From 1.0.7 a server refuses apps older than itself and tells the player to update. A newer app can still
join an older server, from 1.0.6 on.

To update an older install, use the **GoScriptBuild** shortcut or run the new installer from
[GitHub Releases](https://github.com/TonyGroceRBX/Go.Script.Build/releases/latest). It upgrades your install
in place and keeps the parts you chose before (Client, Creator, Server).

## Android

The Android app is the Client: you can play worlds, but not build or host them on a phone. It needs a 64-bit
phone or tablet.

1. On your phone, press **Download for Android** on goscriptbuild.com.
2. Open the file. Android asks you to allow your browser to install apps the first time.
3. The app opens goscriptbuild.com. Sign in and press **Play** on a world.

When a new version is out, the app asks to download it, and then Android asks you to press **Install**.

!!! note

    Every download is checked against the SHA-256 that GitHub publishes for it, and is only taken
    from GitHub. On macOS, versions are not managed yet: download each release from GitHub.
