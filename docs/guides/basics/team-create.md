---
title: Team Create
---

# Team Create

Team Create lets several people edit one world at the same time, each in their own Creator, from
anywhere in the world. One person hosts: the real project and its saves stay on their computer.
Everyone else joins and gets a copy of the project that stays in step with the host's.

## Host a world

1. Sign in on the **Account** panel.
2. Open the world you want to share.
3. Press **Team Create** on the ribbon (right of Insert), or choose **File → Team Create…**, and
   stay on **Host this world**.
4. Under **Who may join**, type the usernames of the people you invite, separated by commas.
5. Leave **Run as its own server**, **Open the port on my router automatically (UPnP)** and
   **Show it on the website to the people on my list** ticked.
6. Press **Start hosting**. The Creator saves the world and starts your **Team Create server**. After
   a few seconds you join it, and the **Team Create box** opens in the top-right corner of the 3D view.
7. The people on your list now find the session on the **Create** page of goscriptbuild.com. You
   can also press **Copy invite** in the box and send the invite privately.

### Your Team Create server

With **Run as its own server**, the session runs in a separate GoScriptBuild program with no window:

- It keeps running when you close your Creator. To get back in, open the same project and press
  **Start hosting** again: you join the server that is already running.
- It saves the team's changes to your project every minute, and once more when it stops.
- **Stop server** in the Team Create box saves and ends it for everyone.
- You join it like everyone else, so you work in a copy too (in the Creator's data folder under
  `TeamCreate`). The real project is the one the server saves. Do not edit the original project in
  another tab while the server runs.
- Its log is `logs/team-server.log` in the GoScriptBuild data folder.

Untick **Run as its own server** to host inside your own Creator, as before: the session then ends
when you close it.

## The Team Create box

While a session runs, a small box sits in the top-right corner of the 3D view (below the view
cube). It shows:

- **Team Create · N online** at the top. Click it, or the **–** button, to fold the box down to that
  one line and give the view more room. Hover over it to see the port and session code.
- Everyone in the session, each with their colour (the same colour as their head and selection
  boxes in the view). **(host)** marks the host and **(you)** marks you.
- **Remove** next to a member (host only) sends them out of the session.
- **Copy invite** (host only), and **Stop server**, **Stop hosting** or **Leave**. Stopping ends the
  session for everyone; members keep their copy.
- The session **chat**. Type in the box at the bottom and press Enter or **Send**. Only the people in
  this session see it, and it is not saved. Messages are plain text, up to 300 characters, and
  a few per second at most.
- The last Team Create message (someone joined, a script is held, …). Hover over it to read the
  whole line.

**File → Team Create…** and the ribbon button bring the box back while a session runs.

Each session gets a new code. If you think the code reached someone you did not invite, stop
hosting and start again: the old code stops working. After ten wrong codes, a session takes no
more joins.

### Can others reach you?

The host listens on UDP port **24230** (you can change it before you start). If that port is already in use on
your computer, for example by another Team Create server, the next free port is used and shown in the invite.

- **Your own server with UPnP ticked:** the server asks your router to open the port and puts your
  public address in the invite, so people in other countries can join. The router rule is removed
  when the server stops.
- **If your router has UPnP turned off:** forward the UDP port on your router to the computer that
  hosts. The invite still has your public address.
- **Same home or office network:** someone on your network can replace the address in the invite
  with your computer's local address, if the public one does not work for them.

## Join a session

### From the website

1. Sign in on goscriptbuild.com and in the Creator (**Account** panel), with the same account.
2. Open the **Create** page. Sessions you are invited to are listed under **Team Create**.
3. Press **Join in Creator**. The Creator opens on the **Join** tab.
4. Press **Join**. No code is needed: the website tells the host who you are.

A session shows only to the people on the host's list, and only while the host's Team Create server
is running.

### With an invite

1. Sign in on the **Account** panel. Your username must be on the host's list.
2. Choose **File → Team Create…**, then the **Join** tab.
3. Paste the invite into **Invite**. The address, port and code fill in by themselves.
   You can also type them.
4. Press **Join**.

Clicking the invite link also works: the Creator opens on the **Join** tab with everything filled
in. It connects only when you press **Join**.

The Creator downloads the project and opens it. Your copy is saved in the Creator's data
folder, under `TeamCreate`; hover over the box's title to see the exact folder. When the session ends, the copy
stays there and you can open it like any project.

Everyone in a session needs the same Creator version. Creators from before the chat was added
cannot join newer hosts: they get a message that the host uses a different version.

## What is shared

| Change | How it travels |
|---|---|
| Adding, deleting, moving and renaming objects | Right away, to everyone |
| Properties of objects and of world services (Lighting, Environment, …) | Right away. While you drag, only the latest value is sent |
| Undo and redo | Each person has their own history; an undo is shared like any other change |
| Scripts and other project files | When the file is saved |
| Saving the world | Each person saves their own copy. The host's save is the real project |

If two people change the same property at the same moment, everyone ends up with the same value:
the one the host received last.

## Seeing each other

Everyone else in the session shows up in your 3D view as a coloured head with their name. The
dark visor faces the way their camera looks. Whatever they have selected gets a box in their
colour. Only you see these: nothing is added to the world.

## Scripts: one editor at a time

The first person to save a script holds it. While they keep working on it (and for 90 seconds
after their last save), other people's saves of that script are not kept: their copy goes back
to the holder's version and a message says who is editing it. After that, anyone can take it.

A script open in your editor updates by itself when someone else saves it, unless you have
unsaved changes in it. Then you see a message instead, so your work is not overwritten.

## Safety

- Only invite people you trust with your project: members can change every object and every
  script in it.
- Members can only write inside the project folder. The Creator's own settings, add-ons and the
  project file cannot be changed through Team Create.
- The session code is never sent over the network; joining proves the code another way.
- Joining from the website uses a one-time ticket that works for that session only, for 5 minutes.
  The host's server asks the website whose ticket it is, so nobody can join under someone else's
  name. Your sign-in is sent only to the website, never to the host.
- Edits are not encrypted on the way. Host on networks you trust.
- The host's Creator checks every edit and every file a member sends, and members check what the
  host sends.

## Shared games

A project that is connected to a shared game uses Team Create with the game's people instead of a
list of names. See [Shared games (GitHub)](shared-games.md).
