---
title: Guns
---

# Guns

A **Gun** object makes the Tool it is in a gun. The player who holds the tool fires with the left
mouse button and aims down the sights with the right mouse button. R reloads, and B hits with the gun.
You don't need a script for any of this.

The server decides every hit. Each shot flies over time: it drops, the wind pushes it, it goes
through thin walls, and it does less damage far away. A hit above the neck is a headshot.

## Ready-made guns

In the Creator, open **Insert → Weapons**. Each entry adds a Tool with a model made of parts and a
Gun that is already set up:

| Gun | Fires | Holds | Reload | Notes |
|---|---|---|---|---|
| M1 Garand | semi-automatic, 150 rounds a minute | 8 | a full clip, only when empty | the empty clip pings out on the last shot |
| Thompson | automatic, 700 rounds a minute | 30 | a magazine, any time | short range, low recoil |
| Kar98k | bolt action, 40 rounds a minute | 5 | a stripper clip | hard hitting, best zoom |
| Snowball Rifle | semi-automatic, 30 a minute | 5 | scoop snow, one at a time | two body hits or one headshot |
| Snowball SMG | automatic, 600 a minute | 20 | scoop snow, 4 at a time | |
| Snowball MG | automatic, 1200 a minute | 60 | scoop snow, 6 at a time | |
| Bazooka | one rocket at a time | 1 | 4.5 s, 6 spare rockets | the rocket blows up and gets through tank armour |

The snowball guns have giant barrels, wide enough to hold a snowball, with a ring of packed snow
at the mouth.

## How characters hold it

Characters hold each kind of gun with both hands, bring it up to aim and fire, work the bolt or pump,
and reload. This keeps going while they walk, run or jump, for players and NPCs alike. You don't need
an animation or a script.

The Tool's **HoldStyle** picks the pose. **Auto** fits the gun; a tool without a gun is held straight
out. The others are Straight, Pistol, Rifle, BoltAction, SubmachineGun, Shotgun, MachineGun, Launcher,
Melee, Digging, **Classic** (the old raised arm) and **None** (the arms follow the walking animation).

```lua
tool.HoldStyle = Enums.HoldStyle.Shotgun
```

**Melee** is for a knife: a click thrusts it. **Digging** is for a spade: a click drives the blade
down and throws the earth. A Gun held either way never fires, reloads or aims; a click hits what is
in reach with its **MeleeDamage**.

The mouse turns the view more slowly while a player aims a gun, and slower still through a telescope.

Animations you play yourself always win over the hold pose.

Insert a plain **Gun** into any Tool to make your own. Name a part in the tool **Muzzle** to set
where shots leave the gun. If there is no Muzzle part, shots start at the tool.

Scripts can set up a gun the same way:

```lua
local gun = Instance.New("Gun", tool)
gun:UsePreset("Thompson", true)  -- true also builds the model if the tool has no parts
print(table.concat(gun:GetPresets(), ", "))
```

## Controls

| Input | What it does |
|---|---|
| Left mouse | Fire. Hold it for automatic guns. |
| Right mouse (hold) | Aim down the sights: the view zooms in, shots spread less, and in third person the camera moves over the right shoulder. |
| R | Reload. |
| B | Hit with the gun (the nearest enemy in front, within MeleeRange). A player whose push-to-talk key is B hits with V instead: talking never swings the gun. |

Shots go where the crosshair points: the middle of the screen while the mouse is locked, otherwise
the cursor. The crosshair's gap shows the spread. The bottom-right corner shows the rounds in the
gun and the spare rounds. While you look through the sights of a gun set to **Sights** there is no
crosshair: the front sight is the aim. A hit shows a marker on the crosshair: yellow for a headshot, red for a
kill. While you aim with the wind on, an arrow shows which way the wind carries your shots.

## Properties

| Property | Default | What it does |
|---|---|---|
| FireMode | Semi | `Enums.GunFireMode.Semi` (one shot a click), `Auto` (while held) or `Bolt` (one a click, with a bolt sound between). |
| RoundsPerMinute | 120 | The fastest it fires (1 to 2000). |
| MagazineSize | 8 | Rounds a full magazine or clip holds. A gun that holds one round (a bazooka) is loaded again by itself after each shot. |
| Ammo | 8 | Rounds in the gun now. The server keeps it up to date. |
| ReserveAmmo | -1 | Spare rounds for reloading. -1 never runs out. |
| ReloadStyle | Magazine | `Enums.GunReloadStyle.Magazine`, `EnBloc` (only when empty), `OneByOne` or `ScoopSnow`. |
| ReloadTime | 2 | Seconds a reload takes (for OneByOne and ScoopSnow, each step). |
| RoundsPerReload | 1 | Rounds each OneByOne or ScoopSnow step adds. |
| Damage | 35 | Damage of a body hit at close range. |
| HeadshotMultiplier | 2 | A headshot does this many times the damage. |
| MaxRange | 2000 | How far a shot flies, in studs. Damage drops to half at the end. |
| MuzzleVelocity | 2400 | How fast a shot leaves the barrel, in studs per second. A rifle is about 2400 and a thrown snowball about 60. |
| BulletGravity | 29.4 | How fast shots fall. 29.4 is real gravity at 3 studs a metre. 0 flies straight. |
| Spread | 2 | How far shots stray when firing from the hip, in degrees. |
| AimSpread | 0.25 | How far shots stray while aiming, in degrees. |
| AimStyle | Shoulder | What aiming looks like. `Enums.GunAimStyle.Shoulder` zooms in over the right shoulder (third person). `Sights` puts the eye behind the gun, looking along its real sights. |
| BodyFollowsAim | false | The holder's body turns to where they look, also while standing still. |
| Recoil | 1.5 | How far each shot kicks the view up, in degrees. The kick settles back, so automatic fire climbs. |
| AimZoom | 1.6 | How much aiming zooms in (1 is none, 4 is like a scope). |
| Power | 4 | How much a shot can go through. See [Bullets and Penetration](bullets.md). |
| Projectile | Bullet | `Enums.GunProjectile.Bullet` (tracers and bullet holes), `Snowball` (slow enough to see and dodge), `Shell` or `Rocket`. Snowballs and rockets stop at the first thing they hit. |
| BlastRadius | 0 | Above 0, shots blow up where they land and hurt everything within this many studs (0 to 60). |
| BlastDamage | 0 | The blast's damage at its centre. It drops off toward the edge. |
| AirDrag | 0 | How much the air slows the shots. The share of its speed a shot loses per 1000 studs: a rifle bullet about 0.35, a pistol bullet about 0.6. A slower shot falls more and hurts less. |
| ZeroRange | 0 | The distance in studs where a shot lands exactly on the sights, as on a real rear sight. 0 fires straight along the barrel. |
| Sway | 0 | How much the gun moves while aiming, in degrees: breathing. Holding Shift holds the breath for a few seconds. |
| WindAffects | true | Whether the wind pushes the shots (only while `Environment.WindEnabled` is on). |
| FriendlyFire | false | Whether shots hurt players on the holder's own team. |
| MeleeDamage | 30 | Damage of a hit with the gun (B). 0 turns it off. |
| MeleeRange | 6 | How far a hit with the gun reaches, in studs. |
| Sound | Rifle | The built-in shot sound: `Enums.GunSound.Rifle`, `SubmachineGun`, `MachineGun`, `Snowball`, `Cannon`, `Rocket` or `Silent`. |
| AimAnimation, FireAnimation, ReloadAnimation, MeleeAnimation | Pistol Aim Neutral, Pistol Shoot, Pistol Reload, Melee Hook | The animations the holder plays. Use any clip name, including your own [animations](animation.md). Leave one empty for none. |

`IsReloading` is true during a reload. `IsAiming` is true on the holder's own screen while they aim.
`Holder` is the character holding the gun's tool.

### Aiming through your own model's sights

With **AimStyle** on Sights the eye goes behind the gun. Tell it where the sights are with a small part in
the tool named **Sight** at the rear sight; its X axis points along the barrel. Add a part named **Scope** too and it is a telescope: aiming shows a
round view, and the gun itself is hidden.

### Where the hands go

The fingers close round your own model by its real shape. If a hand is in the wrong place, add small see-through parts to the tool:
**Trigger** where the trigger finger goes, **Support** where the other hand holds the gun, and **Bolt** at the bolt handle, for the
hand that works it.

### Reloads you can see

Make the parts that move their own `Mesh` in the Tool and give them these names. The hands then take them out and put new
ones in on every player's screen:

| Name | What happens in a reload |
|---|---|
| **Magazine** | Comes out the way it sits (down, up or to the side) and drops. The left hand brings a new one. |
| **Clip** with **Action** | The bolt stands open, a full clip is pressed in from above, the bolt closes. |
| **Clip** with **Action**, and `HoldStyle` is `BoltAction` | The bolt is opened, five rounds are pressed in from above, and it is closed again. |
| **Shell** | Shells go in one after the other. Set `ReloadStyle` to one by one. |
| **Rocket** | For a bazooka: the soldier goes down on one knee, rests the front end of the tube on the ground and pushes a new rocket in from behind. |

**Action** is the bolt. It also moves with every shot. A Tool without these parts reloads with the hand alone.

## Events and methods

These events fire on the server:

```lua
gun.Fired:Connect(function(origin, direction) end)
gun.Hit:Connect(function(victim, damage, headshot) end)
gun.Killed:Connect(function(victim, headshot, melee)
    print(victim.Name, "was taken out", headshot and "with a headshot" or "")
end)
gun.Reloaded:Connect(function() end)
```

| Method | What it does |
|---|---|
| `FireAt(position)` | Fires toward a point. From a server script, the gun's holder fires, which works for bots (NPCs). From a client script, it fires as if the player clicked. |
| `Reload()` | Starts a reload if there is room and spare ammo. |
| `Melee()` | Hits with the gun. |
| `UsePreset(name, buildModel)` | Sets the gun up as one of the ready-made guns. Returns false for an unknown name. |
| `GetPresets()` | The names `UsePreset` knows. |

A bot with a Thompson:

```lua
local bot = Environment:FindChild("Bot")  -- an NPC
local tool = Instance.New("Tool")
local gun = Instance.New("Gun", tool)
gun:UsePreset("Thompson", true)
tool.Parent = Environment
bot:EquipTool(tool)

while task.wait(0.1) do
    local target = Players:GetPlayers()[1]
    if target then gun:FireAt(target.Position) end
end
```

### How the server runs bots

A world can hold a hundred armed bots. Three things keep that cheap, and a script can notice them:

- **A bot away from every player moves in bigger, fewer steps.** Players only see a bot where it was
  when its place was last sent, 20 times a second. So with no player within 30 studs the server
  moves a walking bot 20 times a second, and 10 times a second when the nearest player is more than
  200 studs away (or nobody is in the world). It covers the same ground at the same `WalkSpeed`.
  Within 30 studs of a player, in the air, or standing on something that moves (a boat, a lift),
  it moves on every physics step as before. A server script that reads a far bot's `Position`
  every step sees it change in those bigger steps.
- **A held tool takes no part in physics.** While a tool is in a hand or a backpack its parts are
  frozen to it and cannot be touched, so other parts' `Touched` events do not fire for them.
  Connect to `Touched` on the tool or on one of its parts (a sword's blade) and the whole tool
  takes part again for as long as it is held.
- **A server without a window runs 30 frames a second**, like the hosted servers. Physics and
  scripts still step 60 times a second.

## Fair play

The server checks every shot:

- it came from the player holding the gun;
- it is no faster than the gun's fire rate;
- there was ammo;
- it started near the holder.

A script can't fire faster than the gun or without ammo. The server can't check where a player aimed,
so it can't catch every aim cheat.

Damage uses the character's Health. A shot that brings Health to 0 counts as a kill. With
FriendlyFire off, players on the same team can't hurt each other.

Guns also hurt vehicles. Armoured vehicles stop weak shots: see
[Tanks and Vehicle Weapons](vehicle-weapons.md).
