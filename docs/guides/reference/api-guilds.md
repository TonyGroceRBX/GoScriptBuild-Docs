---
title: Guild API Reference
---

# Guild API Reference

All guild endpoints require a valid session token (Bearer) unless noted. Guild creation costs 500 GSB Coins for non-staff. Member-management actions require the appropriate role permission.

## List guilds

- GET /api/guilds — list guilds with search/sort/filter. Query: q, sort (members/newest/featured), visibility, join_mode, page, perPage, uid (optional viewer's uid for join state).
- Response: { data: [{ id, name, description, owner, thumb, banner, shout, shout_at, visibility, join_mode, member_count, verified, featured, created_at, updated_at, membership: { role, status } }], meta: {...} }

## Create guild

- POST /api/guilds — body: { name, description?, visibility?, join_mode? }.
- Non-staff pay 500 GSB Coins. Staff create free.
- Response: { success: true, id }

## Guild detail

- GET /api/guilds/:id — public detail: owner, thumb, banner, shout, shout_by, shout_at, visibility, join_mode, member_count, verified, featured, created_at, updated_at, roles[], members[], allies[], enemies[], wall[].
- Response shape matches C# APIGuildInfo + nested roles/members/relations/wall.

## Edit guild settings (requires edit_settings or owner)

- PATCH /api/guilds/:id — body: { name?, description?, visibility?, join_mode?, shout?, is_verified?, is_featured? }.
- Renaming the guild costs 100 GSB Bucks (Founder free). The balance check and rename run in one D1 batch.
- is_verified/is_featured are staff-only. shout requires edit_shout permission or owner.
- Response: { success: true }

## Members

- POST /api/guilds/:id/members — body: { action, user_id?, message?, role_id?, reason?, expires_in_days? }.
- Actions: join, request, invite, accept, decline, leave, kick, ban, unban, set-role, transfer.
- join/request/accept/decline act on the caller. kick/ban/unban/set-role/transfer require manage_members and target user_id. invite requires invite_members.
- Response: { success: true, status?, code?, invitee? }

## Roles

- GET /api/guilds/:id/roles — list roles: { id, name, rank_order, color, permissions_json, is_default, created_at }.
- POST /api/guilds/:id/roles — create or update role. Body: { id?, name, rank_order, color, permissions_json, is_default }. Requires manage_roles.
- A new role costs 25 GSB Bucks (Founder free). Editing a role is free. A guild can have at most 20 roles; the fee and the limit are checked in the same D1 batch as the insert.
- DELETE /api/guilds/:id/roles?role_id=X — delete a role. Requires manage_roles. Cannot delete default roles.
- Response: { success: true }

## Wall

- GET /api/guilds/:id/wall — list wall posts (last 100): { id, author_id, author, body, created_at, updated_at, is_deleted }.
- POST /api/guilds/:id/wall — create post: { body } (max 1000 chars). Requires post_wall.
- DELETE /api/guilds/:id/wall?post_id=X — delete post (author or moderate_wall).
- Response: { success: true }

!!! note

    Role permissions: all, manage_members, manage_roles, edit_settings, edit_shout, invite_members, post_wall, moderate_wall. Rank protection: cannot manage roles at/above your own rank.
