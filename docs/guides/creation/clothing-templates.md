---
title: Clothing (Shirt & Pants)
---

# Clothing (Shirt & Pants)

Shirts and pants use one GSB clothing map. The map is split into labelled panels: a shirt paints the torso and both arms, and pants paint both legs. The website and the engine use the same panel layout, so what you paint is what players wear.

The map comes in two sizes:

- **1170 x 1118 high-resolution PNG (2x)** - recommended for new clothing. It keeps finer logos and patterns.
- **585 x 559 PNG** - the original size, still accepted for existing items and older templates.

## Get the templates

- Open Create and choose the shirt or pants upload type, or open Avatar.
- Press **Paint layer 1170×1118** to download a blank high-resolution PNG, or **Guide overlay 1170×1118** for the same map with panel names and front arrows.
- The old **585 × 559** paint and guide downloads are still available beside them.
- Open both images at the same size with the guide on top. Orange marks the front. R and L mean the wearer's right and left.
- Align stripes with the centre ticks. Paint one pixel past each outline so no skin shows at the seam.
- Hide the guide and export a 1170 x 1118 PNG (or the old 585 x 559 size). Transparent pixels show skin. Pants use only the two leg blocks.

## Uploading clothing

- Open Create on the website, or use Publish in the Creator.
- Choose shirt or pants, pick the PNG, and add a name, description and optional price.
- The file is gzipped in your browser and must stay under 2 MB compressed. A thumbnail is made for the shop card.
- Uploads stay private until a moderator approves them.

!!! note

    Set up an authenticator app and verify your email before you upload. Clothing costs 10 GSB Bucks per upload. Worlds are free.

## How it renders

The torso is rigidly attached to the spine, so arm, leg and hip bones cannot bend or warp the shirt torso during animations. The engine bakes each triangle's panel UV from the rest pose into UV2. The picture therefore stays on the same part of the body while the avatar walks, jumps or holds a tool; it does not slide or stretch with the animation. Arms and legs stay skinned so elbows and knees bend naturally.

The atlas is fixed at 1920 x 960 with a 32 pixel guard around every panel so mipmaps cannot pull colour from a neighbouring panel. A 1170 x 1118 upload maps directly at full detail; a 585 x 559 upload is scaled into the same atlas. Old 1024 x 1024 square maps were drawn for the earlier body and do not line up with the current character; make new items with the 1170 x 1118 or 585 x 559 map, and redraw old square items on it.
