---
title: Host a server
---

# Host a server

You can run your own server for your world on your computer. Players join it over the
internet or on your home network, and you can list it on the website so everyone finds it.

## Open the Host a Server window

Any of these opens it:

- **The Server app.** Start it on its own, with nothing else on the command line.
- **The Creator's start screen.** Click **Host Dedicated Server**.
- **After you publish.** When you publish a listing with **My own server**, the Creator asks
  **Start my server now?** Click it and the window opens, filled in from the listing.

## Fill it in

| Field | What it does |
|---|---|
| **World** | A project folder (or its `project.gsbproj`), or a packed world (`.gsbpacked` zip). |
| **Server name** | The name players see in the server list. |
| **Genre** | The genre players see. |
| **Max players** | How many players can be on the server at once (1 to 1000). |
| **UDP port** | The port players connect to. The default is `24221`. If another server on this computer already uses it, the next free port is used (never `24222`, which every server shares to show up in server lists) and a listing is updated to it. |
| **List on website** | **Don't list it**, or one of your listings. |
| **Upload speed** | Your internet line's upload speed in megabits a second. `0` means no limit. See [A big battle on a home line](#a-big-battle-on-a-home-line). |
| **Open the port on my router automatically (UPnP)** | Asks your router to open the port while the server runs. |

Click **Start Server**.

## What happens when you start

- **In the Creator**, the open project is saved first. Then the Creator packs the world into the
  project's `.gsb/host/world.gsbpacked` file and starts the **Server app** with it.
- **In the Server app**, a project folder uses the packed copy the Creator last made. If there is
  none yet, host the project once from the Creator, or pick a packed world.
- The server runs as **its own program with its own window**, the server dashboard. You can close
  the Creator, or the Host a Server window, and the server keeps running.
- The dashboard lists connected players and lets you kick, ban and unban them. Close the
  server's window to stop the server.
- Bans and saved data for a project's server are kept in the project's `.gsb` folder.

## List it on the website

1. Sign in to your GoScriptBuild account in the Creator (the Account panel). The Server app uses
   the same sign-in.
2. Make a listing in the Creator: **File → Publish**, and choose **My own server**. Enter the
   public address players should connect to and the port.
3. In the Host a Server window, pick that listing under **List on website**. The port is taken
   from the listing, unless another server on this computer already uses it: then the server takes
   the next free port and the listing is updated to it.
4. Start the server. While it runs, the listing shows as online on the website, with the player
   count. About 90 seconds after the server stops, the listing shows as offline.

The address on the listing must reach your computer: your public IP address or a domain name
that points to it.

## Let players in from the internet

Players connect over **UDP** on your server's port.

- With **UPnP** ticked, the server asks your router to forward the port while it runs and
  removes the rule when it stops. The dashboard shows whether it worked and your public address.
- If your router has UPnP turned off, or the dashboard says the router said no, forward the UDP
  port by hand in your router's settings, to the computer that runs the server.
- Players on your own network see the server in the Creator's **Join LAN Server** list without
  any of this.

## Several servers on one computer

You can run as many servers as your computer can handle, together with Team Create servers. Start
each one from the Host a Server window: each gets its own free port, opens it on your router with
UPnP, and shows up in server lists. A listed server tells the website which port it uses.

## A big battle on a home line

A server tells every player where everything near them is, many times a second. In a battle
with 100 fighters that is about 300 kilobits a second for each player, so 100 players need
about 30 megabits of upload. Most home lines have less. The computer is rarely the limit: a
100 fighter battle on a large map used half of one processor core and about 1.2 GB of memory
on an old four-core laptop.

Write your line's upload speed in **Upload speed**. The server then shares it out among the
players who are on:

- Things near a player and things that move still come first.
- Things far away are told less often.
- With few players on, each one gets more, up to what a server sends without a limit.

With a 10 megabit line shared among 100 players, each one got about 105 kilobits a second in
our measurement, and what is not movement (shots, messages, changes to the world) was about a
third of that. Plan for a little more upload than players times 0.1 megabits.

A dedicated server started from a terminal takes the same number as `-upload-mbps 10`.

## Update a dedicated server from the Creator

A dedicated server can take new versions of a [shared game](shared-games.md) by itself, without
anyone signing in to the server computer. It needs GoScriptBuild 1.0.7, a **server key** from the
world's page in the setting `GSB_SERVER_KEY`, and a folder it may write in, given at the start as
`-updates /path/to/folder`. Start it with something that starts it again when it stops, because it
restarts for each update.

Players get a minute's notice. A game with rounds can choose the moment in a server script:

```lua
Worlds.UpdateWaiting:Connect(function()
    -- a new version is ready: wait for the round to end, at most an hour
    -- (roundIsOver is your game's own variable)
    while not roundIsOver do task.wait(1) end
    Worlds:RestartForUpdate()
end)
```

Players need an app at least as new as the server. An older app is told to update.
