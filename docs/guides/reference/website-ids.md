---
title: Website IDs & URLs
---

# Website IDs & URLs

Every entity on goscriptbuild.com has a canonical ID. The website, Creator, and game server all use the same IDs so you can copy an ID from the website and use it in server config, heartbeat, join links, or moderation.

## Canonical ID map

- user_id — numeric account ID (also shown as “user_id” on profile). Used for friend requests, moderation bans, API calls.
- place_id (== WorldID) — persistent website listing ID for a world/server. Same ID the game uses for heartbeat and join. URL: /worlds/:placeId.
- asset_id — catalog item ID (shirt, pants, hat, face, model, mesh, audio, animation). URL: /shop/:assetId.
- guild_id — guild ID. URL: /guilds/:guildId.
- post_id — forum post/thread ID. URL: /forums/:postId.
- message_id, notification_id, trade_id — used in inbox/trade/mod logs.

## URL paths

- /home — home feed
- /worlds — world list
- /worlds/:placeId — world detail
- /shop — catalog
- /shop/:assetId — asset detail
- /users — user search
- /users/:username — profile
- /guilds — guild list
- /guilds/:guildId — guild detail
- /forums — forums
- /forums/:postId — forum post
- /create — publish worlds/assets
- /avatar — avatar rig
- /docs — documentation
- /moderation — staff moderation
- /account — account settings
- /inbox — messages
- /leaderboard, /trade, /builders, /rules, /terms, /ids

## Old hash links still work

- Old links like #/world/123, /#profile/Tony, #/shop/9 redirect to /worlds/123, /users/Tony, /shop/9.
- All internal go()/links now use real paths; hash links are kept for backward compatibility.
