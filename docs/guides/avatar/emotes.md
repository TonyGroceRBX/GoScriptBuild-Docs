---
title: Emotes
---

# Emotes

Emotes play an animation on your character, to show how you feel.

## The emote wheel

Press **G** in a game to open the wheel. Point at an emote and click (or press Enter) to play
it; click the **×** in the middle, or press G again, to close the wheel without playing one.

| On the wheel | What it does |
|---|---|
| cheer | Celebrates once |
| dance | Dances until you move |
| yes | Nods once |
| no | Shakes the head once |
| cry | Cries until you move |
| surprised | Looks surprised once |
| embarrassed | Looks embarrassed once |
| sit | Sits on the ground until you move |

Emotes that play once return to standing by themselves. The others stop as soon as you walk or
jump. Emotes do not play while you sit in a seat or vehicle.

## Chat commands

Type `/` and the emote's name in chat, for example `/dance`. These work from chat but are not on
the wheel:

| Command | What it does |
|---|---|
| `/dance2` | A freestyle dance |
| `/peace` | A peace sign |
| `/facepalm` | "What have I done" |
| `/flex` | A strong-man pose |
| `/tired` | Stands tired |

Older names still work and play the closest new emote: `/wave` and `/point` (peace), `/agree`
(yes), `/disagree` (no), `/helicopter` (dance2), `/scream` (surprised) and `/disappointed`
(facepalm).

## Make your own emotes

!!! note
    This needs the next app version. GoScriptBuild 1.0.5 and older cannot do this yet.

You can add emotes to your world. Players see them on the same wheel, before the built-in ones.

1. Make the movement in the [Animation Editor](../creation/animation-editor.md) and save it as an **AnimationClip** in your world.
2. Insert an **Emote** anywhere in the world. Its name is what players see on the wheel.
3. Set its **Animation** to the clip's name. Give it an **Icon** if you want a picture.

| Property | What it does |
|---|---|
| Animation | The name of an AnimationClip in this world, or of a built-in animation. Empty: the emote's own name |
| Icon | The picture on the wheel. Without one, only the name shows |
| OnWheel | Off: the emote is not on the wheel, but chat and scripts still play it |
| Order | The place on the wheel. Lower numbers come first |
| Looped | On: repeats until the player moves. Off: plays once |
| UpperBodyOnly | On: only the arms, chest and head move, so the player can walk while doing it |

The wheel holds 12 emotes. The rest still work from chat: `/handsup` plays an emote called "Hands Up".

To show only your own emotes, turn the built-in ones off in a client script:

```lua
CoreUI.UseDefaultEmotes = false
```

Scripts can play and stop emotes too, and hear when a player uses one:

```lua
player:PlayEmote("Salute")     -- false when there is no such emote
player:StopEmote()
player.EmotePlayed:Connect(function(name) print(player.Name, "did", name) end)
```

A server script can do this for any player. A client script can only move its own player.
