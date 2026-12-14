---
title: API Reference
---

# API Reference

All endpoints live under /api on the site origin, return JSON, and are never cached.

- Auth: POST /api/auth/login, /register, /logout; GET /api/auth/me.
- Content: GET /api/places, /api/catalog, /api/leaderboard, /api/builders, /api/guilds, /api/forums.
- Assets: GET /api/assets/:id (gzip stream), /api/assets/:id/meta; POST /api/creator/publish (multipart).
- Avatar: GET /api/avatar/:userId; POST /api/avatar/equip.
- Economy: POST /api/economy/daily; GET/POST/PATCH /api/bucks.
- Security: POST /api/security/totp/setup, /pin, /revoke-all.
- Staff: POST /api/mod/ban, /unban, /role, /bucks, /assets/mass, /places/mass, /account/{id}; GET /api/mod/logs.
