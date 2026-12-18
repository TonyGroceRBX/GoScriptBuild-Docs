---
title: Cars, Boats and Planes
---

# Cars, Boats and Planes

Build a vehicle from parts, add a seat and wheels, and players can get in and drive. The
**Car Test**, **Plane Test** and **Boat Test** world templates have a working example of each to
start from.

## A car

1. Build the body from parts and weld them together (or turn on **AutoWeld** on each part; see
   [Physics](physics.md)). Leave the body unanchored.
2. Insert a **VehicleSeat** where the driver sits, welded to the body.
3. Insert four **VehicleWheel** parts at the corners, welded to the body. Turn on **Steer** on the
   front wheels. **Drive** is on by default; turn it off on the front wheels for rear-wheel drive.

A player who sits in the seat drives with the movement keys: forward and back for throttle and
brakes, left and right to steer. The car stops by itself when no one drives it. Once it has
stopped with no throttle, its wheels hold it where it is, like a parking brake, until someone
drives it or something hits it hard enough to push it faster than a walk.

### VehicleSeat

| Property | Default | What it does |
|---|---|---|
| MaxSpeed | 70 | Top speed, in studs per second. Reverse is half. |
| Acceleration | 30 | How quickly it speeds up, in studs per second each second. |
| BrakePower | 70 | How hard the brakes slow it. |
| TurnAngle | 30 | How far the steering wheels turn, in degrees (0 to 80). |
| TurnSpeed | 3 | How quickly the steering reaches full lock, in full turns per second. |
| Throttle | 0 | 1 forward, -1 back (brakes first when moving forward). Set it from a server script to drive a car no one sits in. |
| Steer | 0 | 1 right, -1 left, 0 straight. |
| Speed | read only | Forward speed now, in studs per second. |

### VehicleWheel

The wheel's size sets its radius (half of Size.Y).

| Property | Default | What it does |
|---|---|---|
| Steer | off | The wheel turns with the steering. |
| Drive | on | The engine turns this wheel. |
| SuspensionLength | 1 | How far the spring travels, in studs (0.1 to 10). The wheel sits mid-travel where you place it. |
| Stiffness | 1 | How firm the spring is: 0.1 soft, up to 10. |
| Damping | 1 | How quickly bouncing stops: 0 bouncy, up to 10. |
| Grip | 1 | How well the tyre holds the road: 0 ice, up to 10. |
| IsGrounded | read only | The wheel touches the ground. |

Heavy vehicles such as tanks use the same parts: more wheels, a lower MaxSpeed, a higher
Acceleration and BrakePower, and a high Grip.

## A boat

A boat floats when its hull is lighter than water. Give the hull parts a low **Density** (for
example 0.3) and put a VehicleSeat in it. Without wheels the seat pushes the boat through the water.
Holes, flooding and sinking are on the [Physics](physics.md) page.

## A plane

Use a **PlaneSeat** in place of a VehicleSeat. The plane needs speed on the ground to take off,
then flies with the stick. Its engine pulls it, not its wheels: the wheels roll freely while the
throttle is up, and hold the plane still once it has stopped with the throttle off.

| Key | What it does |
|---|---|
| Shift / Ctrl | Throttle up / down |
| Forward / back | Nose down / nose up |
| Left / right | Roll left / right |
| Q / E | Rudder left / right |

### PlaneSeat

A PlaneSeat has every VehicleSeat property, plus:

| Property | Default | What it does |
|---|---|---|
| MaxSpeed | 160 | Top speed in level flight at full throttle, studs per second. |
| Acceleration | 45 | Engine thrust at full throttle. |
| TakeoffSpeed | 60 | Airspeed where the wings hold the plane up. |
| LiftPower | 1 | How strong the wings are; more climbs sooner. |
| PitchSpeed | 70 | How fast the nose moves up or down at full stick, degrees per second. |
| RollSpeed | 140 | How fast the plane rolls at full stick, degrees per second. |
| YawSpeed | 35 | How fast the rudder turns the nose, degrees per second. |
| Pitch, Roll, Yaw | 0 | The stick and rudder (-1 to 1). Server scripts may set them to fly a plane with no pilot. |

The flight model follows the approach of the MIT-licensed Godot Simplified Flight Simulation by
fbcosentino.

## Many vehicles in one world

Vehicles are simulated by the server and sent to players like any unanchored part. Far-away
vehicles cost players very little, so a world can hold many of them, as in a large battle.
