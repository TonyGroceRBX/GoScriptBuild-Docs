---
title: Server Owner: which ID to use
---

# Server Owner: which ID to use

As a server owner / creator, use place_id (== WorldID) everywhere the game or website asks for the world identifier.

- World listing page: /worlds/:placeId shows the place ID in the header and in the Copy link button.
- Heartbeat: the game server POSTs to /api/places/:placeId/heartbeat every ~10s (see NetworkService.SendPlaceHeartbeat).
- Join: players open /worlds/:placeId and click Play to join via the client join flow.
- Server status: GET /api/places/:placeId returns online/offline + active players.

!!! note

    place_id is the persistent listing ID. A live game server also has a transient serverId/session ID (from LAN discovery) — do not confuse the two.
