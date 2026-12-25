---
title: Shared games (GitHub)
---

# Shared games (GitHub)

Build one game with other people, each on their own computer and in their own time. The game's
project lives in a private GitHub repository that belongs to the game's owner. Everyone who works
on the game fetches the newest version, changes things, and sends the changes back as a version
with a note and their name.

Only the owner needs a GitHub account. Developers sign in with their GoScriptBuild account, and
only the owner publishes the game to players.

## For the owner: set it up once

1. On GitHub, create a **private** repository for the game, with a README file.
2. On GitHub open **Settings**, **Developer settings**, **Fine-grained tokens** and make a key
   for **only that repository**, with the permission **Contents: Read and write**.
3. On goscriptbuild.com open your game's page, press **Manage**, then **Developers**. Write the
   repository as `yourname/your-game`, paste the key and press **Connect**.
4. Add your developers by their GoScriptBuild name in the same place.
5. In the Creator, open the game's project and choose **File**, **Shared Game (GitHub)**. Write
   the game's number (it is shown on the Developers page), press **Connect this project**, then
   **Get latest**, write a note such as "First version" and press **Send changes**.

Each game needs its own repository. Access to one game never gives access to another: a
developer of one of your games sees nothing of your other games.

The key is stored encrypted on the website. It is never shown again and never sent to a Creator,
not even yours. If the key runs out, the Developers page asks you to connect again with a new one.

## For developers: open the game

On goscriptbuild.com open the **Creator** page. Under **Shared games** press **Edit in Creator**
next to the game. The Creator asks before it does anything, then fetches the newest version into
`Documents/GoScriptBuild/<game> (shared <number>)` and opens it. The next time, the same button
opens that folder and fetches what changed.

## Working

Everything is in **File**, **Shared Game (GitHub)**:

- **Get latest** fetches what the others sent. Your own changes stay.
- **Send changes** sends your changes as one version. Write a short note first: what did you
  change? If somebody sent a version since you last fetched, press **Get latest** first, then
  send again. Your changes stay.
- The list shows the versions, newest first, with the note and who sent each one.
- The owner can select a version and press **Go back to this version**. This adds a new version
  with the old files; nothing is deleted.

### When two people changed the same file

**Get latest** then shows those files side by side: yours on the left, the other person's on the
right. Tick **Use the other person's file** for the ones to replace. Your own copy of a replaced
file is kept in the project's `.gsb/replaced` folder. Files you do not tick stay as they are on
your computer and go out with your next send.

A world file is one file. If two people build in the same world at the same time, one of the two
versions of that world wins. To build in one world together, use Team Create (below), or agree
who works on which world.

### Limits

- One file can be up to 74 MB. A larger file is named when you send; shrink it or split it.
- The preview picture of a project and the Creator's own working files are not shared.

## Update the game's server

If the game runs on [your own dedicated server](hosting-a-server.md#update-a-dedicated-server-from-the-creator),
**Update server** in the same window gives it the newest version on GitHub (from 1.0.7). Send your
changes first, then press it. The server:

1. fetches only the files that changed;
2. waits for a good moment, such as the end of a round;
3. saves everyone and restarts.

If the new version does not start, the server goes back to the one before. The owner can always
press the button. A developer can only when the owner turns on **Can update the server** for them,
on the game's page under **Developers**. That page also lists who updated what and when.

The button updates the game, not the GoScriptBuild server program.

## Team Create for a shared game

In a project that is connected to a shared game, [Team Create](team-create.md) belongs to the
game:

- Anyone who works on the game can host a session, also while the owner is offline.
- Everyone who works on the game can join from the **Creator** page of the website. Nobody else
  can join, and the host cannot invite anyone else.
- One session runs per game. If somebody is already hosting, the Creator offers to join that
  session.
- The session's work is saved on the host's computer. When the host presses **Stop server**, the
  Creator reminds them to send it to GitHub. That version lists everyone who worked in the session.

## Safety

- Your GoScriptBuild sign-in is sent only to the website. The Creator never talks to GitHub and
  never holds a GitHub key.
- Every fetched file is checked before it is put in place, and nothing in your project changes
  until every file has arrived.
- A link or a button on a web page cannot make the Creator fetch anything without asking you.
- Removing a developer on the website takes effect at once.
- Developers can change every object and every script in the project. Add only people you trust,
  and read what a version changed before you publish the game.
