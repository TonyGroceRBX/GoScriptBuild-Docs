---
title: Moderation: find & copy IDs
---

# Moderation: find & copy IDs

Staff use /moderation to find and copy IDs for ban/unban/delete actions. Every row shows its ID in a monospace font with a copy button.

- Users: /moderation shows id, username, role, ban status, last login IP. Copy user_id for bans/role changes.
- Worlds: /moderation lists worlds by place_id (WorldID). Copy to ban/unban/delete a world.
- Assets: /moderation lists assets by asset_id (shirt/pants/hat/face/model). Copy to ban/unban/delete an asset.
- Guilds: /moderation lists guilds by guild_id. Founder-only delete.

## Moderation endpoints

- POST /api/mod/users — force-verify email (user_id).
- POST /api/mod/places/:id — ban/unban/delete a world (place_id).
- POST /api/mod/assets/:id — ban/unban/delete an asset (asset_id). Delete needs developer or founder.
- POST /api/mod/deletion-requests — action=request asks for a deletion (staff). action=approve/reject decides it (developer or founder). Approving deletes the item.
- POST /api/mod/guilds/:id — delete a guild (guild_id, founder only).
- POST /api/mod/ban, /api/mod/unban — ban/unban a user by username.

!!! note

    All moderation writes require an Action PIN and a reason, and are recorded in the moderation log.
