---
title: Send Creator/Server Data to the Website
---

# Send Creator/Server Data to the Website

## Existing: place heartbeat / listing

GSB creators publish places to the website (POST /api/creator/publish). The listing appears in Worlds and players can join from the client. Server heartbeats keep the listing live.

## Place heartbeat — POST /api/places/:id/heartbeat

- Sent by the game server every 10 seconds (GSB's NetworkService does this automatically).
- Body: { active_players, max_players, server_name?, map_name?, game_mode?, server_version?, region?, players_peak?, started_at?, server_ip?, server_port? }.
- Only the place creator can send a heartbeat (403 otherwise).
- Response: { success: true, active_players, max_players, last_heartbeat_at }.
- The place shows "online" on the website only if a heartbeat arrived within the last 5 minutes. Otherwise it shows offline with 0 players.

## Custom: game-event webhook endpoint

To send match results, killfeed summaries, or raid events from your server to your own website, add an endpoint to your own website (for example a Cloudflare Pages Function in your site's `functions/api/` folder) and call it from your server.

```lua
-- Example new endpoint: functions/api/webhook/game-event.ts
-- (you write this in TypeScript on the website repo)
-- POST /api/webhook/game-event
-- body: { event: "match_end" | "killfeed" | "raid", data: {...}, sig: "hmac" }
-- validate: HMAC shared secret, rate limit per IP, then store/log

```

## Server-side send pattern (verify HTTP API)

```lua
-- pattern/example — verify Http:Post and HMAC in GoScriptBuild docs
local function sendGameEvent(eventName, data)
    local payload = json.serialize({ event = eventName, data = data, ts = os.time() })
    local sig = hmacSha256(SHARED_SECRET, payload) -- verify hmac availability
    -- Http:Post("https://goscriptbuild.com/api/webhook/game-event", payload, { "X-Sig: " .. sig })
end
```

## Auth / signature / validation

- Use a shared secret stored in website secrets (Cloudflare Pages secrets), never in client code.
- Sign each payload with HMAC-SHA256; the website verifies it before accepting.
- Rate limit per IP (e.g. 60 events/minute) to prevent spam.
- Validate every field (event name, data shape, timestamp skew) before storing.

!!! note

    Do not commit bot tokens, webhook URLs, or shared secrets to GitHub. Use environment variables / secrets.
