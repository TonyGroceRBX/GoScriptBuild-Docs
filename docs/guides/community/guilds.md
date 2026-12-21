---
title: Guilds (Groups)
---

# Guilds (Groups)

Guilds are player groups on goscriptbuild.com. Create a guild, invite friends, manage roles with granular permissions, set allies or enemies, post to the guild wall, and link your game server to a website guild.

## Creating a guild

- Go to the Guilds tab and click "Create guild."
- Non-staff accounts pay 500 GSB Coins to create a guild (staff/founders create free). The price can change during deals; the Create guild button shows the current one.
- Enter a name (3-32 characters) and optional description.
- You become the Owner of the new guild and get the Owner role (rank 100, all permissions).
- Default roles are seeded: Owner (rank 100, all), Admin (rank 50, manage members, roles, settings, invites, wall and audit), Member (rank 10, post_wall).

## Member roles and permissions

- Owner: full control — can change any role, edit description/settings, set allies/enemies, delete the guild, transfer ownership.
- Admin: can change member roles below rank 50, edit settings, invite, kick/ban lower-ranked members, post and moderate the wall, and view the audit log.
- Member: default role — can chat and post to the wall.
- Roles have a numeric rank_order. You cannot manage a member or assign a role at/above your own rank.
- Permissions: all, manage_members, manage_roles, edit_settings, edit_shout, invite_members, post_wall, moderate_wall, view_audit.

## Ranks, fees and limits

- A guild can have at most 20 ranks, including Owner, Admin and Member.
- Adding a rank usually costs 25 GSB Bucks (the rank editor shows the current price). Editing an existing rank is free. The Founder account adds ranks free.
- Renaming the guild usually costs 100 GSB Bucks (the settings page shows the current price). Other guild settings are free. The Founder account renames free.
- The server checks the balance and the 20-rank limit in the same database batch as the write, so two requests cannot spend the same Bucks or create rank 21.
- Rank hierarchy is shown highest first. Keep ranks below your own when you create or assign them.

## Invite and join

- Browse guilds in the Guilds tab and click "Join" on any guild.
- Guilds with join_mode "open" let you join instantly. "request" requires approval from an officer/owner. "invite_only" requires a valid invite code. "closed" blocks new members.
- Owners and Officers can invite specific users (generates a one-time code with optional expiry).
- You can leave a guild at any time — Owners must transfer ownership first or delete the guild.
- Kicked or banned members lose all guild privileges.

## Allies & Enemies

- Guild owners/staff mark other guilds as allies or enemies on the guild detail page (Relations tab).
- Allied guilds show as friendly; enemy guilds show as hostile.
- Use these relations in your game server for friendly-fire rules and scoreboard labels (see Guild Allies/Enemies in Gameplay).

## Guild wall

- Every guild has a wall for announcements and discussion (Wall tab on the guild detail page).
- Members with post_wall permission can create posts (max 1000 chars).
- Post authors and moderators with moderate_wall can delete posts.
- The last 50 posts are shown on the guild detail page.

!!! note

    Related: Guild API Reference, Link a Game Server to a Website Guild, Guild Basics on the Website.
