---
title: Tanks and Vehicle Weapons
---

# Tanks and Vehicle Weapons

A **VehicleWeapon** turns a part of a vehicle into a gun barrel: a machine gun on a jeep, guns in a
plane's wings, a cannon on a ship or a tank. A **Turret** makes part of a vehicle turn and tilt
toward where its gunner looks. The player in the vehicle's seat shoots. Bots can shoot from a server
script. You don't need a script for players.

The server decides every hit. Shots fly over time and drop like gun shots ([Guns](guns.md)).
Shells and rockets can also blow up where they land, and vehicles can have armour.

## The ready-made tank

In the Creator, open **Insert → Weapons → Tank**. You get a Vehicle with:

- a hull and two tracks whose links run round as it drives (the tracks are for looks: the tank
  rides on its wheels, and a hidden guard inside each track takes the knocks);
- 8 wheels;
- a DriverSeat at the front and a GunnerSeat in the turret hatch (it turns with the turret);
- a turret that turns 25° a second;
- a 75 mm cannon (left mouse);
- a machine gun beside it (right mouse);
- armour zones and weak spots (see [Armour zones and weak spots](#armour-zones-and-weak-spots)).

Its hull armour is 50 mm, the front plate 80 and the gun mantlet 100. Its own machine gun only
scratches another tank. Its cannon goes through the sides and the lower front, and through the
front plate only when it hits square on.

One player can run the tank alone: the driver also aims and fires while the GunnerSeat is empty
(the tank has **DriverUsesEmptyGuns** on). When a second player sits in the GunnerSeat, they take
over the turret and both guns, and the driver just drives.

Sit in the DriverSeat to drive (and shoot, when alone):

| Input | What it does |
|---|---|
| W / S | Forward and back. |
| A / D | Turn. With TrackSteering on, the tracks turn the tank on the spot. |
| Mouse | Look around. The turret follows where you look, at its own speed. |
| Left mouse | Fire the Primary weapons (the cannon). |
| Right mouse | Fire the Secondary weapons (the machine gun). |
| Space | Get out. |

While you gun a turret, the camera rises above it and the mouse stays locked. The circle in the
middle shows where you look. The cross shows where the gun points now; when they meet, the gun is on
target. The bottom-right corner lists each weapon with its rounds and reloads. A hit shows a marker:
red for a kill.

## VehicleWeapon

Put a VehicleWeapon inside the part that is the barrel. Shots leave the front end of the part (its
+Z side, half its length from the middle), so make the part long along Z and point it forward.

Scripts can start from a ready-made setup:

```lua
local w = Instance.New("VehicleWeapon", barrelPart)
w:UsePreset("Machine Gun")   -- or "Aircraft Guns", "Tank Cannon", "Rockets", "Ship Cannon",
                             -- "Snowball Cannon", "Snowball Machine Gun", "Snowball Plane Guns"
print(table.concat(w:GetPresets(), ", "))
```

| Preset | Fires | Rounds | Power (mm) | Blast |
|---|---|---|---|---|
| Machine Gun | 550 a minute | belts of 105, 1000 spare, 5 s reload | 20 | none |
| Aircraft Guns | 800 a minute | 400, no reloading | 20 | none |
| Tank Cannon | one shell every 6.5 s (the reload) | 60 shells | 90 | 5 studs |
| Rockets | 2 a second | 8 rockets, no reloading | 60 | 10 studs |
| Ship Cannon | one shell every 8 s | never runs out | 150 | 10 studs |
| Snowball Cannon | one big snowball every 4 s | never runs out | 60 | 5 studs of snow splash |
| Snowball Machine Gun | 900 a minute | 150, 4 s reload, never runs out | 8 | none |
| Snowball Plane Guns | 1000 a minute | 300, 6 s reload, never runs out | 10 | none |

The snowball presets throw snowballs: slow enough to see, pushed by the wind, and a snowball to the
head counts double. A Snowball Cannon's snowball is drawn bigger and bursts into a cloud of snow
that hurts everyone close by, with no fire, push or crater. It gets through a tank's hull armour (50)
when it hits square on, but glances off at a steep angle and can't get through the front plate
(80); aim for the weak spots. The Snowball Machine Gun and Plane
Guns hurt thin plate (landing craft, jeeps, planes) but not tank or bunker armour.

| Property | Default | What it does |
|---|---|---|
| Button | Primary | `Enums.WeaponButton.Primary` fires on the left mouse button, `Secondary` on the right. |
| Seat | none | The seat whose player fires it. Empty: the vehicle's first VehicleSeat. If set and nobody sits there, the driver fires it when the Vehicle has DriverUsesEmptyGuns. |
| RoundsPerMinute | 550 | The fastest it fires (1 to 3000). |
| MagazineSize | 105 | Rounds before a reload. It reloads by itself when empty. |
| Ammo | 105 | Rounds loaded now. |
| ReserveAmmo | -1 | Spare rounds. -1 never runs out. |
| ReloadTime | 5 | Seconds a reload takes. |
| Damage | 30 | Damage of a hit. |
| HeadshotMultiplier | 1.5 | A headshot on a character does this many times the damage. |
| MaxRange | 3000 | How far shots fly, in studs. |
| MuzzleVelocity | 2700 | How fast shots leave the barrel, in studs per second. |
| BulletGravity | 29.4 | How fast shots fall. |
| Spread | 0.6 | How far shots stray, in degrees. |
| Power | 9 | How much armour a shot goes through, in mm (see Armour below). |
| Projectile | Bullet | `Enums.GunProjectile.Bullet`, `Shell` (a glowing tracer) or `Rocket` (a rocket with a smoke trail). |
| BlastRadius | 0 | Above 0, shots blow up where they land: they hurt everything within this many studs, less further out, and dig a crater in terrain. |
| BlastDamage | 0 | The blast's damage at its centre. |
| SplinterRadius | 0 | How far (studs, 0 to 60) the splinters of a shot that blows up reach people. They need `BlastRadius` above 0. Walls and vehicles stop them, and they break nothing. A shot with splinters bursts on the first thing it hits instead of going through. |
| SplinterDamage | 0 | What the splinters do. Full over the inner half of `SplinterRadius`, then less, down to a fifth at its edge. |
| Sound | MachineGun | `Enums.GunSound.MachineGun`, `Cannon`, `Rocket`, `Rifle` and the others listed under [Guns](guns.md). |
| WindAffects | true | Whether the wind pushes the shots. |
| FriendlyFire | false | Whether shots hurt the gunner's own team. |

`IsReloading` is true during a reload. `Gunner` is the character in the seat, or nil.

Events (server): `Fired(origin, direction)`, `Hit(victim, damage, headshot)`,
`Killed(victim, headshot, melee)` and `Reloaded()`. The victim can be a character or a Vehicle.

## Turret

Put a Turret inside the part that turns left and right (the turret ring). Set **PitchPart** to the
part that tilts up and down (the gun mantlet). Put the barrel parts inside the PitchPart, so they
turn and tilt with it.

| Property | Default | What it does |
|---|---|---|
| PitchPart | none | The part that tilts. Empty: the turret only turns. |
| Seat | none | The seat whose player aims it. Empty: the vehicle's first VehicleSeat. If set and nobody sits there, the driver aims it when the Vehicle has DriverUsesEmptyGuns. |
| TraverseSpeed | 25 | How fast it turns, in degrees a second. |
| ElevationSpeed | 8 | How fast the gun tilts, in degrees a second. |
| MinPitch | -8 | The lowest the gun points, in degrees. |
| MaxPitch | 20 | The highest the gun points. |
| YawLimit | 180 | How far it turns each way from the front. 180 turns all the way round. |
| SightZoom | 3 | How much the gun sight magnifies, up to 20. 1 means no gun sight. |

`Yaw` and `Pitch` are the angles now, in degrees.

The player who aims the turret holds **Shift** to look through the gun sight. For a driver who also
aims the gun, Shift is then the sight and not the handbrake.

## Armour

Set **Armor** on a Vehicle (in mm; 0 means none). A shot whose Power is at least the armour goes
through and does full damage. A weaker shot does a tenth. Sloped armour counts as thicker: a shot
that hits at an angle has to get through armour ÷ cos(angle), so shots that glance off do little.

| Shot | Power |
|---|---|
| Rifle bullet | 6–7 |
| Machine gun | 20 |
| Tank cannon | 90 |
| Bazooka rocket | 100 |
| Ship cannon | 150 |

Damage takes the Vehicle's Health. With **ExplodeWhenDestroyed** on, it blows up at 0. See
[Cars, Boats and Planes](../building/vehicles.md).

The [Bazooka](guns.md#ready-made-guns) is a hand-held Gun with a Rocket and a blast, so infantry can
fight tanks.

## Armour zones and weak spots

Put an **ArmorZone** (Insert → Weapons → ArmorZone) inside a part of a Vehicle. That part then has
its own armour instead of the Vehicle's, and its **Type** says what sits behind it:

| Type | A shot that gets through... |
|---|---|
| Plate | ...only does its damage. Use it for thicker or thinner plates. |
| AmmoRack | ...blows the vehicle up at once. |
| Engine | ...does a quarter more damage and stops the engine: the vehicle can't drive until `Repair()`. |
| Crew | ...also hurts the seated player nearest the hit (within 8 studs). |

| Property | Default | What it does |
|---|---|---|
| Armor | 50 | This part's armour in mm (0 to 10000). Angled hits count it thicker, as above. |
| Type | Plate | `Enums.ArmorZoneType.Plate`, `AmmoRack`, `Engine` or `Crew`. |

A weak spot is a part on the outside of the vehicle that a shot reaches first. The ready-made tank
has thin ammo racks on both sides above the tracks (30 mm), the engine grille at the back (25 mm)
and the driver's visor on the front plate (40 mm). Only shots from guns and vehicle weapons use
zones; blasts always hurt the vehicle as a whole.

On the Vehicle:

| Member | What it does |
|---|---|
| `EngineDisabled` | True after a shot to the engine. `Repair()` starts it again. |
| `DriverUsesEmptyGuns` | When a turret's or weapon's own seat is empty, the driver aims and fires it. |
| `ZoneHit(zone, penetrated)` | Event (server): a shot hit a part with an ArmorZone, and whether it got through. |

```lua
tank.ZoneHit:Connect(function(zone, penetrated)
    if penetrated and zone.Type == Enums.ArmorZoneType.Engine then
        print(tank.Name .. "'s engine is out")
    end
end)
```

## Tracks

Turn on **TrackSteering** on a Vehicle to steer like a tank: A and D drive one track forward and
the other back, so it turns on the spot. The wheels don't turn sideways. Mark every wheel as Drive.

To make the track links run round, put a MovingPart with **Motion** = Track inside each track
part. The part's long side must be its Z (front to back). Each screen draws the links from the
wheels on that side, so nothing extra is sent over the network.

## Bots

From a server script, any vehicle weapon and turret can be used without a player:

```lua
local tank = Environment:FindChild("EnemyTank")
local turret = tank.Turret.Turret
local cannon = tank.Turret.Mantlet.Barrel.Cannon
local mg = tank.Turret.Mantlet.CoaxGun.CoaxMachineGun

turret:AimAt(target.Position)   -- keeps turning toward the point at its own speed
task.wait(3)
cannon:Fire()                   -- one shot, if loaded
mg:SetTrigger(true)             -- hold the trigger...
task.wait(1)
mg:SetTrigger(false)            -- ...and let go
turret:StopAiming()
```

| Method | What it does |
|---|---|
| `Turret:AimAt(position)` | Turns toward a point until `StopAiming()`. |
| `Turret:StopAiming()` | Stops turning. |
| `VehicleWeapon:Fire()` | One shot now, if loaded. |
| `VehicleWeapon:SetTrigger(held)` | Holds or lets go of the trigger. |
| `VehicleWeapon:UsePreset(name)` | Sets it up as a ready-made weapon. |

These methods only work in server scripts.

## Fair play

- Shots leave from where the barrel really is, on the server.
- Only the player in the weapon's seat can fire it, no faster than its fire rate and only while
  it has ammo.
- The turret's angle comes from the gunner's view. The server checks it turns no faster than
  the turret can.

!!! note
    Explosion objects made by scripts don't damage vehicles. Use `vehicle:Damage(amount)` for that.
