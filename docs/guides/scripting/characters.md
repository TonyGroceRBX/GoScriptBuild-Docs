---
title: Characters
---

# Characters: how players look

By default players wear their own website avatar. With **Characters** you choose how they look in your
game: a uniform for each team, a different one for officers of your guild, a medic's outfit, or a
wardrobe that players pick from.

## Give a team a uniform (no script)

1. Insert an **NPC** and dress it: colors, Shirt, Pants, hats, BodyShape, outfit parts.
2. In the Explorer, right-click it and choose **Use as player look**. It moves to **Characters**, just
   below Players, and gets a **CharacterRule**.
3. Click the CharacterRule and pick the **Team** in Properties.

Everyone who spawns on that team now wears it, and players change as soon as they change team. The NPC
in Characters is only a pattern: it does not show up in the game.

## Who wears what

| CharacterRule property | Fits players who |
|---|---|
| `Team` | are on this team |
| `GuildID` | are in this guild |
| `MinGuildRank` | have at least this rank number in the guild |
| `GuildDivision` | are in this division of the guild |
| `Role` | have the same `CharacterRole` (a word your script sets) |

Everything you fill in must fit. An empty rule fits everyone: use it for your game's normal character.
When several looks fit, the closest one wins: a role beats a guild, a guild beats a team, and a higher
minimum rank beats a lower one. When none fits, the player keeps their own avatar.

An NPC without a CharacterRule is never worn by itself; scripts can still use it.

## Classes and squads

In a **ServerScript**:

```lua
Players.PlayerAdded:Connect(function(player)
    player.CharacterRole = "Medic"   -- any word: Medic, Squad 1, Captain
end)
```

## Let players dress up

Only the server can change a look, so check in your ServerScript what a player may wear.

```lua
player:WearCharacter(Characters.Pirate)        -- the whole look, also after a respawn
player:WearCharacter(nil)                      -- back to the rules
player:WearFrom(Characters.Pirate, "Hats")     -- only the hats, until the next respawn
```

`WearFrom` takes `Shirt`, `Pants`, `Hats`, `Outfit`, `Face`, `Colors`, `Body` or `Animations`.

| Method | What it gives |
|---|---|
| `Characters:GetLooks()` | every NPC in Characters |
| `Characters:GetLook(player)` | the look whose rule fits the player best |
| `player:GetCharacterLook()` | the look the player wears now, or `nil` for their own avatar |

## Animations without a script

Open the NPC's **Character → Animator** and type an animation's name in Properties:

- **IdleAnimation**, **WalkAnimation**, **RunAnimation**, **JumpAnimation**, **FallAnimation**,
  **LandAnimation**, **SitAnimation** and **ToolIdleAnimation** replace the usual ones.
- **StartAnimation** repeats from the moment the game starts, such as a guard's pose or a dance.

Use a built-in animation or your own [AnimationClip](../creation/animation-editor.md). This works for any
NPC, and a look in Characters brings its animations along to the players who wear it.

## Crouching and lying down

Turn on **CanCrouch** in PlayerDefaults. Players then crouch with **C** and lie down with **Z**; the same key stands up
again, and so do Jump and Sprint. On a phone there is a button for each. A crouched or lying player is slower and lower, so
low walls give cover.

```lua
print(player.Stance)       -- Stand, Crouch or Prone
player.CanCrouch = false   -- this player only stands
```

## Your own body in first person

Set **ShowBodyInFirstPerson** on the Camera, and players see their own body and the tool in their hands when they zoom all
the way in. Only their own screen changes.

```lua
-- in a ClientScript
Environment.CurrentCamera.ShowBodyInFirstPerson = true
```
