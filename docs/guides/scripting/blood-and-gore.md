---
title: Blood, Gore and the Slow Death
---

# Blood, Gore and the Slow Death

A war or horror world can show blood and gore. Each player sees only what their account
may see, and your world is never told a player's age.

## Who sees what

| Account | Blood | Gore |
|---|---|---|
| Under 16, age not known, or not logged in | Never | Never |
| 16 or 17 | On. The player can turn it off in Settings | Never |
| 18 and older | On. The player can turn it off in Settings | Off until the player turns it on in Settings |

This is decided on each player's own computer. Your scripts cannot read it and do not
need to: you turn the effects on for the world, and the engine leaves them out on the
screens that may not show them.

Set an age rating on your world that fits what you turn on.

## Turn the effects on

All three switches are on the `Players` service and are off in a new world. Set them in
the Creator (select **Players** in the explorer) or in a server script:

```lua
Players.BloodEffects = true   -- a hit throws a spray and leaves a stain; a body shot dead leaves a puddle
Players.GoreEffects = true    -- a killing shot to the head, an arm, a hand or a leg takes that part off
Players.SlowDeath = true      -- a killing shot through the heart: three last seconds (see below)
```

- **BloodEffects**: stains fade after a short while and their number is limited, so a
  long fight does not slow the game down. Players who may not see blood get the small
  dust puff instead.
- **GoreEffects**: the part comes off with its clothes and lies on the ground for a while.
  It needs `Players.RagdollOnDeath` or the death animation; both work. Only the look
  changes: damage, hit boxes and scores are the same for everybody.
- Both are drawn by each player's own computer. Nothing extra is sent over the network.

## The slow death

With `Players.SlowDeath` on, a player whose **killing shot went through the heart** does
not fall at once. For three seconds:

- their screen goes dark and sways,
- they cannot aim down the sights, but they can still fire,
- other players see them bend over and sink,
- then they die. Healing does not save them, and any other hit ends it at once.

The kill goes to the player who fired the heart shot, when the three seconds are over
(`gun.Killed` fires then). Head shots, knives, explosions and every shot on a bot kill
at once, as before. The server decides all of it.

A script can read `player.IsDying` (true during the three seconds). If your game has
its own "downed" or "medic" rule for players with low health, skip it while
`IsDying` is true:

```lua
if player.IsDying then return end   -- three seconds left; no medic can help
```

The slow death shows no blood by itself, so it is the same for every account.

## Mark your own blood and gore

If you build your own effects (a blood pool part, a wound decal, a severed-limb mesh,
particles, a picture on the screen), mark them with a tag:

| Tag | Shown to |
|---|---|
| `content:blood` | Players who see blood |
| `content:gore` | Players who see gore |

Add the tag in the Creator (select the object, then **Tags** in the properties) or in
a script:

```lua
local pool = Instance.New("Part")
pool:AddTag("content:blood")
pool.Parent = Environment
```

The marked object and everything inside it is not drawn for players who may not see
it. It stays in the world for everybody: it still collides, scripts still find it, and
its sounds still play, so nothing in your game works differently between players.
Mark a model once and everything inside it follows. In the Creator's editor you always
see everything you made; in a play test you see what your own account may see.

Sounds are not muted by the tags. Keep a scream or a splatter sound out of worlds for
young players with the world's age rating.
