---
title: Team Create
---

# Team Create

Team Create lets several people edit one world at the same time, each in their own Creator. One
person hosts: their Creator holds the real project and its saves. Everyone else joins and gets
a copy of the project that stays in step with the host's.

## Host a world

1. Sign in on the **Account** panel.
2. Open the world you want to share.
3. Press **Team Create** on the ribbon (right of Insert), or choose **File → Team Create…**, and
   stay on **Host this world**.
4. Under **Who may join**, type the usernames of the people you invite, separated by commas.
5. Press **Start hosting**. The window shows a **session code** and an **invite**.
6. Press **Copy invite** and send it privately to the people on your list.

The window lists who is in the session. Select someone and press **Remove from session** to
send them out. **Stop hosting** ends the session for everyone; members keep their copy.

Each session gets a new code. If you think the code reached someone you did not invite, stop
hosting and start again: the old code stops working. After ten wrong codes, a session takes no
more joins.

### Can others reach you?

The host's Creator listens on UDP port **24222** (you can change it before you start).

- **Same home or office network:** nothing to set up. The invite already has your local address.
- **Over the internet:** forward the port on your router (UDP, to the computer that hosts), and
  replace the address in the invite with your public address.

## Join a session

1. Sign in on the **Account** panel. Your username must be on the host's list.
2. Choose **File → Team Create…**, then the **Join** tab.
3. Paste the invite into **Invite**. The address, port and code fill in by themselves.
   You can also type them.
4. Press **Join**.

Clicking the invite link also works: the Creator opens on the **Join** tab with everything filled
in. It connects only when you press **Join**.

The Creator downloads the project and opens it. Your copy is saved in the Creator's data
folder, under `TeamCreate`; the window shows the exact folder. When the session ends, the copy
stays there and you can open it like any project.

Everyone in a session needs the same Creator version.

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
- Edits are not encrypted on the way. Host on networks you trust.
- The host's Creator checks every edit and every file a member sends, and members check what the
  host sends.
