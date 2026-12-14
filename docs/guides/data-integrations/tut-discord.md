---
title: Discord Integration Examples
---

# Discord Integration Examples

Connect your GSB game and website to Discord. These are design patterns only — do not commit bot tokens or webhook URLs to scripts or GitHub.

## Discord webhook from a website function

```lua
-- Example: functions/api/webhook/discord.ts
-- POST /api/webhook/discord
-- body: { content: "Match ended! Winner: Team A", embeds: [...] }
-- validates shared secret, forwards to Discord webhook URL stored in secrets

```

## Example Discord message payload

```json
{
  "content": "@here War match ended!",
  "embeds": [ {
    "title": "Capture the Flag — US Army vs Axis",
    "description": "Winner: US Army (3-2)",
    "color": 3447003,
    "fields": [
      { "name": "MVP", "value": "TonyGroce (Commander)", "inline": true },
      { "name": "Duration", "value": "12 minutes", "inline": true }
    ]
  } ]
}
```

## Discord role sync concept

- Discord role @Commander ←→ Website guild role Owner ←→ In-game squad Commander.
- Discord role @NCO ←→ Website guild role Officer ←→ In-game squad NCO.
- Discord role @Rifleman ←→ Website guild role Member ←→ In-game squad Rifleman.

!!! note

    Full role sync (Discord ↔ website ↔ in-game) requires a bot and OAuth2. Start with manual mapping, then automate with a bot if needed. Webhook URLs and bot tokens must be stored in secrets/env vars only.

## Security

- Store Discord webhook URLs and bot tokens in Cloudflare Pages secrets or environment variables.
- Never put secrets in LocalScripts or client code.
- Validate signatures on every incoming Discord/webhook request.

!!! note

    Related: Pull Website Data into Creator/Server Scripts, Send Creator/Server Data to the Website.
