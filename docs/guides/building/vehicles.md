---
title: Cars, Boats and Planes
---

# Cars, Boats and Planes

Build a vehicle from parts, add a seat and wheels, and players can get in and drive. The
**Car Test**, **Plane Test** and **Boat Test** world templates have a working example of each to
start from.

## Vehicle, Boat and Plane

Insert a **Vehicle** (cars, trucks, tanks), a **Boat** or a **Plane** from the Insert menu and put
the vehicle's parts, seat and wheels inside it. Everything inside moves as one body, so no welds
are needed. Turn off **Anchored** on the Vehicle, Boat or Plane when it is ready to drive. The
handling and damage options are properties of that object. (A seat inside a plain unanchored part
still works as before.)

## A car

1. Insert a **Vehicle** and build the body from parts inside it. (Or build the body from parts
   welded together, with **AutoWeld** on each part; see [Physics](physics.md).) Leave it unanchored.
2. Insert a **VehicleSeat** where the driver sits, welded to the body.
3. Insert four **VehicleWheel** parts at the corners, welded to the body. Turn on **Steer** on the
   front wheels. **Drive** is on by default; turn it off on the front wheels for rear-wheel drive.

A player who sits in the seat drives with the movement keys: forward and back for throttle and
brakes, left and right to steer, **Shift** for the handbrake (the back wheels lock and slide, for
drifting). Space gets out: you step onto the ground beside the vehicle, on your seat's side.

A vehicle with nobody in the driver's seat has its brakes on. It stops quickly, also on a hill,
and then its wheels hold it where it is, like a parking brake, until someone drives it or
something hits it hard enough to push it faster than a walk. It does not creep down or across a
slope. A driver who lets go of the keys only rolls to a stop, without the brakes.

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

**Hills.** From a standstill a vehicle gets up a slope only when its Acceleration is stronger than
gravity's pull along that slope. With the default gravity, Acceleration 10 starts on slopes up to
about 17°, 16 up to about 28° and 30 on anything it can grip. Faster vehicles also get up with a
run-up.

**Ride on the wheels.** The wheels carry the vehicle; its other parts should stay clear of the
ground. A part that collides and hangs lower than about one stud above the wheels' bottoms (a
track box, a low bumper) wedges on banks and in ditches and the vehicle stops. Turn off
**CanCollide** on such parts and keep the collision higher up.

### Vehicle handling

These are on the Vehicle (and on Boat and Plane, which are kinds of Vehicle).

| Property | Default | What it does |
|---|---|---|
| Stability | 0.7 | How strongly the car stays level in turns (0 to 1). |
| LowerCenterOfMass | on | Puts the car's weight at its axles, so it doesn't tip over. Planes ignore it. |
| AutoFlip | on | On its side or roof for 2 seconds with a driver: it turns itself back over. |
| AirControl | 0.4 | Off a jump, the movement keys tip the nose and roll the car (0 to 1). |
| HandbrakeGrip | 0.35 | How much grip the back wheels keep with the handbrake on (lower slides more). |
| SpeedSteering | 0.6 | How much the steering eases off at top speed, so fast cars don't spin. |
| Downforce | 0.3 | Extra push into the road at speed. |

**Weight.** A Vehicle (or Boat or Plane) left at the default **Mass** of 1 weighs what its parts
weigh: each part's size times its density (its Density, or its material's). A steel tank is
thousands of times heavier than a player, so players can't shove it or flip it, and a car doesn't
get thrown around when someone climbs in. It drives, flies and floats the same at any weight.
Set Mass to any other number to choose the weight yourself.

### Crash damage

Off by default. Turn on **CrashDamage** on the Vehicle.

| Property | Default | What it does |
|---|---|---|
| CrashDamage | off | Hard hits cost Health. |
| MaxHealth | 100 | Health when new or repaired. |
| Health | 100 | Health now. At 0 the vehicle is destroyed. |
| CrashSpeed | 25 | Hits slower than this (studs per second) do no damage. |
| PartsBreakOff | on | Hits faster than 1.5 x CrashSpeed knock off the part nearest the hit (a bumper, a door, a wing). Seats, wheels and sails stay on. |
| ExplodeWhenDestroyed | off | At 0 Health the vehicle explodes and throws off pieces. |

| Script | What it does |
|---|---|
| Damage(amount) | Takes Health away (server). |
| Repair() | Back to MaxHealth. |
| Crashed (event) | A hard hit; gives the speed of the hit. |
| PartBroken (event) | A part was knocked off; gives the part. |
| Destroyed (event) | Health reached 0. |

```lua
local car = Environment:FindChild("MyCar")
car.CrashDamage = true
car.Crashed:Connect(function(speed)
    print("Crashed at", speed, "health left", car.Health)
end)
```

## A boat

Insert a **Boat** and build the hull inside it with a **VehicleSeat** (no wheels). Each part
floats by its own size and material, so a wooden hull holds up a heavy metal cannon, and the boat
rolls and pitches on the waves. A wooden part floats about 60% under water. The seat pushes the
boat through the water. A fast motor boat lifts its bow (planing) and leans into turns.

| Property | Default | What it does |
|---|---|---|
| Propulsion | Motor | Motor, or Sails (the wind drives it; see below). |
| Planing | 0.6 | How much a fast motor boat lifts its bow and slips through the water (0 to 1). |
| Keel | 0.7 | How well the hull stops the boat sliding sideways, and how strongly its ballast holds it upright (0 to 1). |
| SailPower | 1 | How hard the sails pull. |

### Sailing ships

Set the Boat's **Propulsion** to **Sails**, turn on **WindEnabled** in Environment (see Wind,
below) and put a **Sail** object inside each sail part (from the Insert menu). The sail part's two
biggest sides are its sail area. The crew trims the sails to the best angle for the wind on their
own, so:

- with the wind behind or across the ship it sails well;
- straight into the wind it can't, and slows to a stop. Sail across the wind, then turn (tack);
- a strong wind heels the ship over. A higher Keel heels it less.

The helmsman's W and S raise and lower the sails (the HUD shows how far), A and D steer. The HUD
also shows an arrow for where the wind blows.

| Sail property | Default | What it does |
|---|---|---|
| Efficiency | 1 | How well this sail pulls (0 to 2). |
| Area | read only | The sail's size. |

### Holes and sinking

Turn on **HullDamage** on the Boat. Hitting anything faster than **HoleSpeed** (default 12)
punches a hole in the hull where it hit. Water comes in, faster for harder hits, and the boat
lists toward the damage. When a damaged part is full the boat is heavier than water and sinks.

| Script | What it does |
|---|---|
| Holes | How many holes the boat has. |
| WaterInside | How full of water the boat is, 0 to 1. |
| MakeHole(position, strength) | Punches a hole at a point (server), for cannonballs and torpedoes. |
| RepairHoles() | Patches every hole and pumps the water out. |
| HoleMade (event) | A hole was made; gives where. |
| Sunk (event) | The boat is more than 60% full of water. |

## A plane

Insert a **Plane** and build the fuselage, wings and tail inside it, with a **PlaneSeat** in place of
a VehicleSeat and VehicleWheels as landing gear. The plane needs speed on the ground to take off.
Its engine pulls it, not its wheels: the wheels roll freely while the throttle is up, and hold the
plane still once it has stopped with the throttle off.

The pilot flies with the mouse: the plane turns toward where they look, banking into turns by
itself. A circle shows where the mouse aims, a cross where the nose points. The keys take over
from the mouse while held.

While you fly, the camera sits higher above the plane so your character does not block the view,
and it never hides behind the plane you sit in, at any angle. The HUD (bottom left) shows speed,
throttle, flaps and gear. Glass parts in the templates (canopy, windshields) do not collide, so you
can walk to the seat.

| Key | What it does |
|---|---|
| Mouse | Where to fly |
| Shift / Ctrl | Throttle up / down |
| W / S | Nose down / nose up |
| A / D | Roll left / right |
| Q / E | Rudder left / right |
| F / X | Flaps down / up, a quarter at a time |
| L | Landing gear up / down |
| B | Wheel brakes (hold) |

Flaps give more lift for a slower takeoff and landing, and more drag. With the gear up the wheels
hide and the plane is faster. If a wing breaks off in a crash the plane loses that wing's lift and
rolls toward it.

| Plane property | Default | What it does |
|---|---|---|
| Flaps | 0 | The flaps now: 0 up, 1 fully down. |
| FlapLift | 0.6 | How much full flaps lower the takeoff speed. |
| GearDown | on | Landing gear down. |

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
| MouseAim | on | The pilot flies with the mouse. Off: W, A, S and D fly it. |
| Brakes | read only | The pilot holds the wheel brakes. |

The flight model follows the approach of the MIT-licensed Godot Simplified Flight Simulation by
fbcosentino.

## Wind

Turn on **WindEnabled** in Environment's properties. Sailing ships need it, and scripts can use it
to push anything.

| Property | Default | What it does |
|---|---|---|
| WindEnabled | off | Turns the wind on. |
| WindSpeed | 20 | Studs per second (0 to 200). |
| WindDirection | 0 | Where the wind comes from, compass degrees: 0 north (-Z), 90 east (+X), 180 south, 270 west. |
| WindGusts | 0.3 | 0 steady, 1 very gusty. |

`Environment:GetWindAt(position)` gives the wind at a point right now, as a Vector3 in studs per
second (zero when the wind is off). Every player sees the same gusts.

```lua
-- Push loose crates with the wind.
while true do
    for _, crate in ipairs(Environment:FindChild("Crates"):GetChildren()) do
        crate.Velocity += Environment:GetWindAt(crate.Position) * 0.02
    end
    wait(0.1)
end
```

## Moving parts

Put a **MovingPart** inside a part of a vehicle to make that part move: propellers spin, flaps and
rudders tilt, landing gear folds, ramps open and sails swing to the wind. Parts inside it move with
it, and so does its collision: players can walk down an open ramp.

| Motion | Moves with |
|---|---|
| Propeller | The throttle. It idles while someone is in the seat and stops when the seat is empty. |
| Flap | The plane's flaps (F and X). |
| Aileron | The plane's roll. Turn on Reverse for the other wing. |
| Elevator | The plane's pitch. |
| Rudder | The plane's rudder (Q and E), or the steering on boats and cars. |
| Steering | The steering (A and D), for steering wheels and boat rudders. |
| Gear | Folds up while the plane's gear is up (L). |
| Ramp | Opens and closes when the driver presses **Key** (O by default), or when a server script sets `Open` or calls `Toggle()`. |
| Sail | Swings round to catch the wind. |
| Custom | Turns to `Target`, set by a script. |
| Track | Doesn't turn: tank-track links run round the part with the wheels on its side. The part's long side must be its Z. |

| Property | Default | What it does |
|---|---|---|
| Motion | Propeller | What makes it move (the table above). |
| Axis | Z | The part's own axis it turns about: `Enums.MovingPartAxis.X`, `Y` or `Z`. |
| Hinge | 0, 0, 0 | The point it turns around, as a share of the part's size on each axis, from -0.5 to 0.5. (0, -0.5, 0) is the middle of the bottom edge. |
| MaxAngle | 25 | The most it turns, in degrees: a flap fully down, a ramp fully open. |
| Speed | 20 | Propellers: turns a second at full throttle. Ramp, Gear and Custom: degrees a second. |
| Reverse | off | Turns the other way. |
| Open | off | Ramps: open or closed. |
| Key | O | Ramps: the key the driver presses. |
| Target | 0 | Custom: the angle to turn to. |
| Seat | none | The seat whose controls move it. Empty: the vehicle's first VehicleSeat. |

`Angle` is how far it is turned now.

A landing craft ramp that falls forward from its bottom edge:

```lua
local ramp = Instance.New("MovingPart", boat.Ramp)
ramp.Motion = Enums.MovingPartMotion.Ramp
ramp.Axis = Enums.MovingPartAxis.X
ramp.Hinge = Vector3.New(0, -0.5, 0)
ramp.MaxAngle = 90
ramp.Speed = 30

ramp.Open = true   -- from a server script; the driver can also press O
```

If the part turns the wrong way, turn on **Reverse**. Moving parts don't move while you edit in the
Creator; press Play to see them.

## Weapons, armour and tanks

Vehicles can carry guns, cannons and rockets, have armour, and steer on tracks. See
[Tanks and Vehicle Weapons](../scripting/vehicle-weapons.md).

## Many vehicles in one world

Vehicles are simulated by the server and sent to players like any unanchored part. Far-away
vehicles cost players very little, so a world can hold many of them, as in a large battle.
