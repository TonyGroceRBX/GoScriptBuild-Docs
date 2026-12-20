---
title: How GoScriptBuild works
---

# How GoScriptBuild works

GoScriptBuild has four parts: the website and three apps built from one engine.

| Part | What it does |
| --- | --- |
| Website (goscriptbuild.com) | Accounts, avatars, the shop, worlds, guilds, forums and moderation. It stores published worlds and uploaded assets, and it decides who may join a world. |
| Creator | Build worlds and models, write Luau scripts, test them and publish them to the website. |
| Client | Play. It opens worlds from the website, draws the game and sends your input to the server. |
| Server | Runs one world. It is the authority for physics, scripts and game state. |

The Creator, Client and Server are built from the same Godot 4.7 project, written in C# (.NET), with Luau for game scripts. The build target decides which parts go into each app. See the [Engine source map](engine-source-map.md) for where the code lives.

## How the parts talk to each other

- **Apps and website:** HTTPS requests with JSON. The website is the source of truth for accounts, items, worlds, achievements and saved data.
- **Client and server:** game traffic over UDP, using ENet. Servers that GoScriptBuild hosts are found through Epic Online Services (EOS) lobbies.
- **Server and website:** the server checks join tickets, tells the website every 10 seconds that it is online, and saves achievements and data stores.

## Joining a world

1. You press **Play** on a world page. The website checks that you are logged in and that the world has a server online.
2. The website makes a **join ticket**. A ticket works once, only for that world, and expires after 60 seconds.
3. The website opens the Client with a `goscriptbuild://join/...` link that holds the ticket and the server's address.
4. The Client connects to the server and hands over the ticket. It never sends your website login to a game server.
5. The server asks the website whether the ticket is good for its world. The website marks the ticket as used and tells the server who you are.
6. You spawn with your avatar.

Because a ticket is single-use and tied to one world, a server cannot use it to sign in as you anywhere else, and a copied link stops working within a minute.

## Servers

- **Listed servers** run on a creator's own computer. The creator starts the Server for their world, and the world shows as online while the server's heartbeat reaches the website. A listed server keeps running when nobody is playing.
- **Hosted servers** are started by GoScriptBuild in the cloud (Fly.io) for the server hosting subscription. Players reach them through an EOS lobby. Hosted servers launch together with that subscription.

A world shows as online when its server has sent a heartbeat in the last 5 minutes. The heartbeat carries the player count, the player limit, the server name, the map, the game mode and the server version.

## Publishing a world

- Use **Publish** in the Creator. The Creator packs the world into one `.gsbpacked` file and uploads it to the website.
- Your account needs a verified email address and an authenticator app (2FA) to publish. A packed world can be up to 32 MB compressed.
- The website stores the packed world together with its version.

## Assets

Meshes, images, audio, models and other uploads each have a number, the asset ID.

- An app asks the website for an asset by its ID and kind, and the website answers with a download link.
- Catalog files (meshes, models, images and audio) are kept in a cache on your computer, so each one downloads once.
- World pictures and guild images are fetched fresh each time, so a new picture shows up right away.
- If the website does not have a file, the app keeps its default picture and logs a warning.
- Uploads stay private until a moderator approves them.

| Upload type | Files |
| --- | --- |
| model | `.gsbpacked` |
| mesh | `.glb`, `.gltf` or `.obj` |
| script | `.luau` or `.lua`, up to 200,000 characters, checked for banned words |
| hat | a mesh (`.glb`, `.gltf`, `.obj`) or a `.gsbpacked` model |

## Avatars and clothing

- Your avatar is saved on the website: body colors and the items you wear. A game receives it as a list of colors and items, each with its type.
- Shirts and pants are painted on a template: 1170 × 1118 (high resolution) or 585 × 559 (original). A shirt covers the torso and both arms; pants cover both legs. A face is a square picture on the front of the head. See [Clothing and Faces (Templates)](../creation/clothing-templates.md).
- The avatar file stores where every triangle of the body sits on the template, so the picture stays in place and bends with the body while the avatar animates.
- Hats sit on the head the same way in the website preview and in a game. Hair is a hat item.
- No character goes bare: an avatar with no shirt or no pants wears the default GSB shirt or pants, on the website and in a game.

## Achievements, purchases and saved data

- **Achievements** are set up per world on the website. The world's server awards them, and the player sees the achievement's name in a popup.
- **Purchases in a game** are made by the player's own Client: it shows the price and asks the website to buy. A game server can only check whether a player owns an item. It can never spend a player's currency.
- **Data stores** let a world's server keep data on the website between sessions.
- **Friends** and **game chat** also go through the website. Chat is logged so moderators can review reports.

## Who trusts whom

- The **server** is the authority. It checks everything a client sends.
- **Clients** are not trusted. Items and currency change only on the website, never because a client says so.
- **Player-run servers** are not trusted by players. That is why joins use single-use tickets and never your login.
- **Scripts** run in a Luau sandbox. One run of a script can last at most 20 seconds before it stops with an error. See [Embedding a sandboxed Luau virtual machine](../../luau-reference/sandbox.md).

## Learn more

- [Engine source map](engine-source-map.md)
- [Website IDs & URLs](website-ids.md)
- [Server Owner: which ID to use](server-ids.md)
- [Luau Reference](../../luau-reference/index.md)
