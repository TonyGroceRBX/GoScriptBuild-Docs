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
