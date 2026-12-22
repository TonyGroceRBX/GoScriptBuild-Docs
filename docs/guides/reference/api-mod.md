---
title: Moderation API Reference
---

# Moderation API Reference

Staff-only endpoints for moderation. All require a valid session and an Action PIN for sensitive actions.

- POST /api/mod/ban — ban a user (username, reason, durationHours, evidenceUrl, pin).
- POST /api/mod/unban — unban a user (username, pin).
- POST /api/mod/role — set a user's role (username, role, pin).
- POST /api/mod/ipbans — list/create IP bans (ip, reason, expiresHours, pin).
- DELETE /api/mod/ipbans — remove an IP ban (ip).
- POST /api/mod/massban — mass ban by username prefix and/or IPs (username_prefix, ips[], reason, pin).
- POST /api/mod/assets/:id — ban/unban/delete an asset (action, reason, pin).
- POST /api/mod/places/:id — ban/unban/delete a world, or set its age rating (action, reason, pin; action=rate with age_rating 13, 16, 18 or empty).
- GET /api/mod/logs — moderation log.
