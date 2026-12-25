---
title: 3D Clothing
---

# 3D Clothing

!!! note
    You need GoScriptBuild 1.0.6 or newer. Older versions cannot show clothes from a world's own files.

Helmets, jackets, trousers, boots, hair and gear can be real 3D models that bend with the body. This page shows how to make a piece in Blender, put it on the characters in your world, and sell it in the Shop, using a US rifleman's uniform from 1944 as the example.

[Download the clothes kit](../../assets/templates/gsb_clothes_kit.zip){ .md-button .md-button--primary download }

![The template: the grey character wearing the example uniform](../../assets/templates/gsb_clothes_example.png){ width=320 loading=lazy }

The kit holds the character with its bones, the example uniform, a helper script that does the hard part, and the finished files of the uniform. You need [Blender](https://www.blender.org/download/) 4.2 or newer, which is free.

You can use a finished piece in two ways: put it on the characters in [your own world](#try-the-example-first), or [upload it to the Shop](#sell-it-in-the-shop) so that players can wear it everywhere. Painted shirts and pants are something else: see [Clothing and Faces (Templates)](../creation/clothing-templates.md).

## Try the example first

1. Copy the files from `example uniform` into your world's files.
2. In the Creator, make a folder called `Uniform` in **Hidden**.
3. Put an **OutfitPart** in the folder for each file. Set its **Mesh** to the file and its **Slot** to where it is worn (see the table below).
4. Put this in a server script. It dresses every player when they join and again when they respawn.

```lua
local Uniform = Hidden:WaitChild("Uniform")

local function dress(player)
    local character = player.Character
    if not character then return end
    -- take off what the player wears in the same slots
    for _, worn in ipairs(character:GetChildren()) do
        if worn:IsA("OutfitPart") then
            for _, piece in ipairs(Uniform:GetChildren()) do
                if worn.Slot == piece.Slot then worn:Destroy() break end
            end
        end
    end
    for _, piece in ipairs(Uniform:GetChildren()) do
        piece:Clone().Parent = character
    end
end

Players.PlayerAdded:Connect(function(player)
    player.Respawned:Connect(function() dress(player) end)
    task.wait(1)          -- the player's own avatar loads first
    dress(player)
end)
```

To let players choose, put more pieces in the folder and clone only the one they picked. NPCs wear clothes the same way: use `npc.Character`.

## The slots

Each piece goes in one slot. Keep pieces apart, so players can mix them: the example's boots are not part of its trousers.

| Slot | For | In the example |
|---|---|---|
| Hat | Hats and helmets | M1 Helmet |
| Hair | Hair | Crew Cut |
| Top | Shirts, jackets, coats | M1941 Field Jacket |
| Bottom | Trousers, skirts | Wool Trousers |
| Shoes | Shoes, boots, leggings | Service Shoes and Leggings |
| Back | Packs, belts, webbing | US Rifleman Webbing |

## Make your own piece

1. **Open the template.** The grey character stands with its arms out. Do not move or scale it. Hide the example with the eye icon when it is in the way.
2. **Model over the body.** Keep the cloth 0.005 to 0.02 above the skin. The character is 2.07 units tall. An easy start is to copy a piece of the example and change it.
3. **Leave room for other pieces.** The example's trousers lie close to the leg below the knee, so any boot goes over them.
4. **Give it materials.** Use the Principled BSDF with a base color or a picture (PNG or JPEG).
5. **Run the helper.** Open the **Scripting** tab, pick `gsb_clothes.py` and press **Run**. Go back to **Layout**, press **N** and open the **GoScriptBuild** tab.
6. **Pick your piece and its slot**, then press **1. Fit to the character**. The piece now follows the bones, and it has the slim, chubby and female shapes.
7. **Test it.** Pick the bones, switch to **Pose Mode** and turn an arm or a leg.
8. **Press 2. Check and export.** It tells you what is wrong, if anything, and saves a `.glb`. It also notes which skin is covered, so the body cannot poke through.

Changed the shape after fitting? Press **Fit to the character** again before you export.

## Sell it in the Shop

1. Open [Create](https://goscriptbuild.com/create) on the website and choose **3D clothing**.
2. Choose your `.glb`. The page checks it and shows it on a character. If something is wrong, it says what.
3. Look at **Where is it worn?** and change it if it is not right. For a helmet, or a hat that covers the whole head, tick **Hide the hair under it**.
4. Give it a name, a description and a price, or a price of 0 to give it away. Then press **Submit for review**.

A moderator looks at every upload before it goes public. The upload fee is shown on the page. Like every upload, it needs a verified email address and an authenticator app.

Players find it in the Shop under **3D clothes**. After they get it, it is on their Avatar page in the **3D** tab, and they wear it in every world.

The website accepts:

| | Limit |
|---|---|
| Slots | Hair, Hat, Top, Bottom, Shoes, Back |
| Triangles | 20,000 |
| File size | 4 MB, and 2 MB after the website compresses it |
| Pictures | 8, each a PNG or JPEG of at most 2048 x 2048 and 1 MB |
| Skeleton | The template's bones, not moved, turned or scaled |

Upload only your own work. The example uniform belongs to GoScriptBuild: use it to learn from and in your own worlds, but do not upload it to the Shop.

## Colors that players can change

A material with one of these names takes a color from the `OutfitPart`: `primary`, `secondary`, `accent`, `metal`, `hair`, `eyes`. Any other name keeps its own colors. With a picture, the color is multiplied with it, so use a light grey picture.

```lua
hairPart.HairColor = Color.FromHex("#6b3f26")
```

For a piece in the Shop, players pick these colors on the Avatar page. It starts with the colors your materials have.

The example's Crew Cut has a material called `hair`.

## When something looks wrong

| You see | Do this |
|---|---|
| The piece stays behind when the character moves | Press **Fit to the character**, then export again |
| Skin shows through | Move the cloth out a little, then export again |
| A helmet bends with the neck | Choose the slot **Hat** before you fit |
| The piece is white | Give it a material, or pack its picture into the file |
| The world gets slow | Use fewer triangles. A few thousand per piece is plenty |

## What is in the file

You only need this if you use another program than Blender.

- A binary glTF file (`.glb`), Y up, facing +Z, with colors stored the standard glTF way.
- One skin that uses the character's bone names (`mixamorigHips`, `mixamorigSpine` and so on), with up to four bones per point.
- Three morph targets called `Slim`, `Chubby` and `Female`, listed in the mesh's `extras.targetNames`.
- Optional: a `gsbItem` note in `extras` with the slot and the covered skin. The helper writes it.
