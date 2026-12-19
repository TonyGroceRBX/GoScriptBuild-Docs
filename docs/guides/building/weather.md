---
title: Weather, Time of Day and Seasons
---

# Weather, Time of Day and Seasons

Turn on **WeatherEnabled** in Environment's properties to give a world a clock that moves the sun,
a climate that brings rain and snow, temperature, snow that settles on the ground and on top of
parts, wet surfaces after rain, and lightning in storms. Every player sees the same sky, worked out
from the shared game clock.

## The clock and calendar

| Property | Default | What it does |
|---|---|---|
| ClockTime | 14 | The time of day in hours, 0 to 24 (13.5 is half past one in the afternoon). |
| DayLength | 0 | Real minutes for one game day. 0 stops the clock. 24 makes one game hour a real minute. |
| DayOfYear | 172 | 1 to 365 (172 is 21 June, 355 is 21 December). Moves on at midnight. |
| Year | 2026 | The calendar year. Each day's weather depends on it. |
| SunFollowsClock | on | The sun and sky follow the clock: sunrise, sunset and night skies. Off: the sun stays where you put it. |

The sun rises in the east (+X), is highest at noon, and sets in the west. How high it gets and how
long the days are depend on the date and the latitude: summer days are long, winter suns are low.
At night a dim moon lights the world.

## Climate

| Property | Default | What it does |
|---|---|---|
| Climate | Temperate | A real place's weather: Normandy, London, Paris, Berlin, Moscow, Siberia, Reykjavik, Oslo, Alps, Rome, Madrid, Athens, Istanbul, Cairo, Sahara, Dubai, Mumbai, Bangkok, Singapore, Tokyo, Beijing, Seoul, Sydney, Melbourne, Auckland, Amazon, RioDeJaneiro, BuenosAires, Patagonia, Lima, MexicoCity, Miami, NewYork, Chicago, Denver, Seattle, LosAngeles, Alaska, Arctic, Antarctica, Temperate, or Custom. |
| Latitude | 45 | How far north (positive) or south of the equator. A climate brings its own; Custom uses yours. |

Each climate has its own temperatures through the year, its wet and dry seasons and its usual
wind. In the south, the seasons are the other way round.

## Rain, snow and clouds

| Property | Default | What it does |
|---|---|---|
| WeatherMode | Auto | Auto: rain, snow and clouds follow the climate, changing every few hours. Manual: only what you and your scripts set. |
| Precipitation | 0 | How hard it rains or snows, 0 to 1. In Auto it follows the climate; set WeatherMode to Manual to choose it. |
| PrecipitationType | Auto | Rain, Snow, or Auto (snow when it is freezing). |
| Cloudiness | 0.2 | 0 clear to 1 overcast. In Auto it follows the climate. |
| SnowCover | 0 | Snow lying on the ground and on top of parts, 0 to 1. In Auto it builds up while it snows (a heavy fall covers everything in about a game hour) and melts above freezing. |
| Wetness | 0 | How wet surfaces look, 0 to 1 (darker and shinier). In Auto rain soaks them and they dry afterwards. |
| LightningEnabled | on | Lightning and thunder in heavy rain. |

Rain and snow fall around each player's camera, and fog closes in while they fall (thicker in
snow). Snow settles on surfaces that face up: the ground, roofs, ledges and the tops of walls.
Sides stay as they are.

For a world that is always snowy, use Manual mode:

```lua
Environment.WeatherEnabled = true
Environment.WeatherMode = Enums.WeatherMode.Manual
Environment.PrecipitationType = Enums.PrecipitationType.Snow
Environment.Precipitation = 0.6
Environment.SnowCover = 1
```

!!! note

    Snow on terrain is not drawn yet: paint snow terrain materials for snowy ground. Rain and snow
    also fall under roofs for now.

## Temperature

`Environment:GetTemperatureAt(position)` gives the air temperature in °C at a place: warmest in
the afternoon, colder at night, in winter, in rain, and higher up (6.5 °C colder for every 1000 m,
about 3000 studs). Use it for survival games:

```lua
while true do
    for _, player in ipairs(Players:GetPlayers()) do
        if Environment:GetTemperatureAt(player.Position) < -10 then
            player.Health -= 1 -- too cold
        end
    end
    wait(1)
end
```

## Scripts

| Method or event | What it does |
|---|---|
| `GetTemperatureAt(position)` | The temperature in °C there now. |
| `GetSunDirection()` | The direction toward the sun (its Y is below 0 at night). |
| `GetWindAt(position)` | The wind there now (see [Wind](vehicles.md#wind)). |
| `Strike(position)` | Lightning strikes there now. From a server script everyone sees and hears it. |
| `LightningStruck` | Fires with the position whenever lightning strikes. |

Every property above can be set from scripts at any time, for example to start a storm:

```lua
Environment.WeatherMode = Enums.WeatherMode.Manual
Environment.PrecipitationType = Enums.PrecipitationType.Rain
Environment.Precipitation = 1
Environment.Cloudiness = 1
```

Thunder follows the flash by how far away the strike was, like real thunder.
