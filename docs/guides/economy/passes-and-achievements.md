---
title: World Passes & Achievements
---

# World Passes & Achievements

Every world can sell **passes** and give **achievements**. You make both on the website; your scripts decide what a pass gives and when an achievement is earned.

!!! note

    Passes and achievements need GoScriptBuild 1.0.3 or newer.

## Make them

1. Open your world's page and press **Manage**, or press **Passes & achievements** next to the world on the Create page.
2. Open the **Passes & achievements** tab.
3. To add a pass, type a name, what it gives, and a price in GSB Coins, GSB Bucks or both. A price of 0 makes it free.
4. To add an achievement, type a name and how players earn it.
5. Press **Icon** to upload a square picture (PNG, JPG or WebP, up to 512 KB). A moderator checks each icon before players see it. If it is rejected, the reason shows under the icon.

A world can have up to 50 passes and 50 achievements. Each one shows its ID in a script line you can copy.

**Stop selling** hides the buy button. **Remove** takes a pass off your world page; players who bought it keep it.

## Sales

Passes follow the same rules as shop items:

- You get your usual creator share of each sale (more with a Builders Pass).
- You and the people who manage your world own every pass of that world for free, for testing.
- Staff get passes free, and those do not pay you.

The world's Manage tab shows how many of each pass sold and what you earned.

## Use passes in scripts

Run these in a server script.

```lua
-- Ask the player to buy pass 12. Returns true when they own it afterwards.
local owns = Purchases:PromptPassAsync(player, 12)

-- Check without asking.
if Purchases:OwnsPassAsync(player, 12) then
    -- give the perk, for example a tool or a faster walk speed
end

-- Runs whenever someone buys a pass in this server.
Purchases.PassPurchased:Connect(function(player, passID)
    print(player.Name .. " bought pass " .. passID)
end)
```

- A player who already owns the pass is not asked again.
- The player pays on the website from their own account. Your server never handles their money.
- A server can only check passes of its own world.
- When you play-test in the Creator, a pass you "buy" counts until you stop the test. No currency is spent.

Players can also buy your passes on the **Passes** tab of your world page. Check `OwnsPassAsync` when a player joins, so a pass bought on the website works too.

## Give achievements in scripts

```lua
-- Give achievement 5 to a player.
Achievements:AwardAsync(player.UserID, 5)

-- Check whether they have it.
local has = Achievements:HasAchievementAsync(player.UserID, 5)
```

Earned achievements show on the player's profile, grouped by world, and on your world's **Achievements** tab with how many players have each one.
