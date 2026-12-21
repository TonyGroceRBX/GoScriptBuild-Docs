---
title: Clothing and Faces (Templates)
---

# Clothing and Faces (Templates)

Shirts, pants and faces are flat PNG pictures. The character is one smooth body with a sculpted head, and the templates show where the body is, so what you paint lands where you expect. The website and the game use the same layout, so what you paint is what players wear.

- A **shirt** or **pants** map is **1170 x 1118 pixels**. The old **585 x 559** size still works.
- A **face** is a **square** picture, **512 x 512** or **1024 x 1024**.
- Transparent pixels show the skin.
- A character with no shirt or no pants wears the default GSB shirt or pants, so no character goes bare.

You do not need any other tool: paint a template in any picture editor and upload the PNG.

## Get the templates

You can also download them on the website: open Create and choose the shirt, pants or face upload type, or open Avatar.

### Shirt

![The shirt template: every box with its name, the body area and the dashed lines](../../assets/templates/gsb_shirt_template_585x559.png){ loading=lazy }

| | 1170 x 1118 | 585 x 559 (old size) |
|---|---|---|
| Guide | [gsb_shirt_template_1170x1118.png](../../assets/templates/gsb_shirt_template_1170x1118.png){ download } | [gsb_shirt_template_585x559.png](../../assets/templates/gsb_shirt_template_585x559.png){ download } |
| Guide on a clear background | [gsb_shirt_outline_only_1170x1118.png](../../assets/templates/gsb_shirt_outline_only_1170x1118.png){ download } | [gsb_shirt_outline_only_585x559.png](../../assets/templates/gsb_shirt_outline_only_585x559.png){ download } |
| Paint layer | [gsb_shirt_paint_1170x1118.png](../../assets/templates/gsb_shirt_paint_1170x1118.png){ download } | [gsb_shirt_paint_585x559.png](../../assets/templates/gsb_shirt_paint_585x559.png){ download } |

### Pants

![The pants template: the two legs with the crotch, knee and ankle lines](../../assets/templates/gsb_pants_template_585x559.png){ loading=lazy }

| | 1170 x 1118 | 585 x 559 (old size) |
|---|---|---|
| Guide | [gsb_pants_template_1170x1118.png](../../assets/templates/gsb_pants_template_1170x1118.png){ download } | [gsb_pants_template_585x559.png](../../assets/templates/gsb_pants_template_585x559.png){ download } |
| Guide on a clear background | [gsb_pants_outline_only_1170x1118.png](../../assets/templates/gsb_pants_outline_only_1170x1118.png){ download } | [gsb_pants_outline_only_585x559.png](../../assets/templates/gsb_pants_outline_only_585x559.png){ download } |
| Paint layer | [gsb_pants_paint_1170x1118.png](../../assets/templates/gsb_pants_paint_1170x1118.png){ download } | [gsb_pants_paint_585x559.png](../../assets/templates/gsb_pants_paint_585x559.png){ download } |

### Face

![The face template: the guide over the male head](../../assets/templates/gsb_face_template_512x512.png){ loading=lazy width=320 }

| | 1024 x 1024 | 512 x 512 |
|---|---|---|
| Guide over the male head | [gsb_face_template_1024x1024.png](../../assets/templates/gsb_face_template_1024x1024.png){ download } | [gsb_face_template_512x512.png](../../assets/templates/gsb_face_template_512x512.png){ download } |
| Guide over the female head | [gsb_face_template_female_1024x1024.png](../../assets/templates/gsb_face_template_female_1024x1024.png){ download } | |
| Guide on a clear background | [gsb_face_outline_only_1024x1024.png](../../assets/templates/gsb_face_outline_only_1024x1024.png){ download } | [gsb_face_outline_only_512x512.png](../../assets/templates/gsb_face_outline_only_512x512.png){ download } |
| The two default faces, as examples | | [man](../../assets/templates/gsb_face_example_man_512x512.png){ download }, [woman](../../assets/templates/gsb_face_example_woman_512x512.png){ download } |

### Extra files

- [gsb_shirt_template_1170x1118.json](../../assets/templates/gsb_shirt_template_1170x1118.json){ download }, [gsb_pants_template_1170x1118.json](../../assets/templates/gsb_pants_template_1170x1118.json){ download }, [gsb_shirt_template_585x559.json](../../assets/templates/gsb_shirt_template_585x559.json){ download }, [gsb_pants_template_585x559.json](../../assets/templates/gsb_pants_template_585x559.json){ download }: the boxes and lines as data.
- [gsb_body_guides.json](../../assets/templates/gsb_body_guides.json){ download }: the heights of the dashed lines.
- [gsb_face_template.json](../../assets/templates/gsb_face_template.json){ download }: the face positions as data.
- [gsb_shirt_body_1170x1118.png](../../assets/templates/gsb_shirt_body_1170x1118.png){ download }, [gsb_pants_body_1170x1118.png](../../assets/templates/gsb_pants_body_1170x1118.png){ download }: only the body area, in white.
- [gsb_shirt_neck_1170x1118.png](../../assets/templates/gsb_shirt_neck_1170x1118.png){ download }: how far each pixel of the torso is from the neck opening (black at the opening, white 0.08 avatar units or more away: about 7 cm on a person). Use it for collars that follow the neck.

## The shirt and pants maps

The game reads a map by pixel position. Each box is one side of a body part: front, back, left, right, top and bottom. Every triangle of the body wears the box it faces, so only part of each box shows on the body. That part is the **lighter area** in the templates.

- **Orange** marks the front. The arrow marks the top of a box. R and L mean the wearer's right and left.
- **Dashed lines** mark heights on the body: armpit, elbow, crotch, knee and ankle. Each line runs at the same height in every box of a part, so a stripe painted along it goes all the way round.
- The top of a torso or arm box is the shoulder. The bottom of a torso box is the belt. A leg box runs from the belt to the sole, and each leg carries half the hips. Everything under the ankle line is the foot: paint shoes there. The bottom box of a leg is the sole.
- The borders between the boxes are not straight on the body. Keep the same colour on both sides of a border, or the border shows as a jagged line. Put logos in the middle of a box.
- A shirt paints the torso and both arms. Pants paint both legs.

Logical box positions (multiply by 2 for the 1170 x 1118 template):

| Part | Side | x | y | Size |
| --- | --- | --- | --- | --- |
| Torso | Top | 231 | 8 | 128 x 64 |
| Torso | Right side | 165 | 74 | 64 x 128 |
| Torso | Front | 231 | 74 | 128 x 128 |
| Torso | Left side | 361 | 74 | 64 x 128 |
| Torso | Back | 427 | 74 | 128 x 128 |
| Torso | Bottom | 231 | 204 | 128 x 64 |
| Right arm | Top | 217 | 289 | 64 x 64 |
| Right arm | Left | 19 | 355 | 64 x 128 |
| Right arm | Back | 85 | 355 | 64 x 128 |
| Right arm | Right | 151 | 355 | 64 x 128 |
| Right arm | Front | 217 | 355 | 64 x 128 |
| Right arm | Bottom | 217 | 485 | 64 x 64 |
| Left arm | Top | 308 | 289 | 64 x 64 |
| Left arm | Front | 308 | 355 | 64 x 128 |
| Left arm | Left | 374 | 355 | 64 x 128 |
| Left arm | Back | 440 | 355 | 64 x 128 |
| Left arm | Right | 506 | 355 | 64 x 128 |
| Left arm | Bottom | 308 | 485 | 64 x 64 |

The pants map uses the same sheet, with the two legs where the arms are. The upper block is unused.

Heights of the dashed lines, as a fraction down a box:

| Part | Line | Down the box |
| --- | --- | --- |
| Torso | armpit | 0.455 |
| Arm | elbow | 0.564 |
| Leg | crotch | 0.145 |
| Leg | knee | 0.476 |
| Leg | ankle | 0.898 |

## The face map

A face is laid flat on the front of the head and fades out towards the sides. The head has its own nose, lips, chin and ears, so paint the eyes, the brows and the lips where the head has them. Positions are fractions of the picture from its left and top edge:

| Feature | Across | Down |
| --- | --- | --- |
| Middle of the right and left eye | 0.344 and 0.656 | 0.410 |
| Brows | | 0.345 |
| Under the nose | 0.5 | 0.668 |
| Line between the lips | 0.363 to 0.637 | 0.762 |

One picture fits both heads: the game stretches it a little on the female head so that the eyes and the lips still land on hers. Leave the skin clear (transparent) and paint only the features, or the face will not take the player's skin colour.

Faces drawn for the old round head still work and their eyes land on the eyes. Their mouth sat higher, so it lands between the nose and the lips: move it down to the lips line.

## How to use a template

1. Open the paint layer (clothing) or a new square picture (face) and put the guide on a layer above it, at the same size.
2. Paint under the guide. For clothing, paint one pixel past each outline so no skin shows at a seam.
3. Hide the guide and export an RGBA PNG at the template's size.

## Uploading

- Open Create on the website, or use Publish in the Creator.
- Choose shirt, pants or face, pick the PNG, and add a name, description and optional price.
- The file is gzipped in your browser and must stay under 2 MB compressed. A thumbnail is made for the shop card.
- Uploads stay private until a moderator approves them.

!!! note

    Set up an authenticator app and verify your email before you upload. Clothing usually costs 10 GSB Bucks per upload (the upload page shows the current price, which can be lower during deals). Worlds are free.

## How it renders

The avatar file stores, for every triangle of a clothed part, which box it wears and where. The picture therefore stays on the same part of the body while the avatar walks, jumps or holds a tool, and it bends with the body at the shoulders, elbows, hips and knees.

The game pads each box before it filters the map, so a clear sleeve does not pick up paint from the box next to it. A 1170 x 1118 upload keeps its full detail; a 585 x 559 upload is scaled up to the same layout. Old 1024 x 1024 square maps were drawn for an earlier body and do not line up with the current character: redraw them on this layout.
