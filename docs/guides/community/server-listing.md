---
title: Publish a server listing (metadata only)
---

# Publish a server listing (metadata only)

List your server from the Create tab (List your server). The listing is metadata-only: no world or game files are uploaded; players click Play and the GSB client connects straight to your address.

## Fields

- Title (required, max 80 characters).
- Description (max 1000 characters).
- Public address: a hostname or IP players can reach (private/localhost is rejected).
- Port (1-65535, default 24221).
- Genre and max players (1-500).

## Server status

- Online/offline is based on the last heartbeat (a heartbeat newer than 5 minutes counts as offline).
- Active/max/peak player counts come from heartbeat data; a stale server shows Offline with 0 active players.
- Map, game mode, server version and region are shown when known.

## Keep guests out

Players without an account join a server you host yourself as **Guest 1**, **Guest 2** and so on.
Bots can use this to fill your server. To stop it, select **Players** in the Creator's Explorer and
turn off **AllowGuests** in the Properties panel. Then only you (the host) and players with an
account can join. A guest who tries to join is told that the world does not allow guests.

A server script can change it while the server runs, for example to close the server to guests
when it gets busy:

```lua
Players.AllowGuests = false
```

Website-listed worlds that players join through the website never take guests.
