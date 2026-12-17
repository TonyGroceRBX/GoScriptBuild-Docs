---
title: Studio: Uploading Assets
---

# Studio: Uploading Assets

Studio lets you publish worlds and catalog assets. Every upload is gzip-compressed in your browser, capped at 2 MB compressed, and deduplicated by SHA-256.

## Accepted files per type

- shirt, pants, face, decal: .png only
- hat: .glb, .gltf or .obj, or a .gsbpacked model from the Creator
- model: a .gsbpacked model from the Creator
- mesh: .glb, .gltf or .obj
- script: .luau or .lua
- audio: .mp3, .ogg or .wav
- gsbanim: .json or .gsbanim

Faces and decals are different types. A face is worn on the front of an avatar's head. A decal is an image for part surfaces in your worlds, such as signs, logos and posters. In the Creator, decals are in the Toolbox's Decals tab; faces are not listed there.

Uploads are rejected if the file extension does not match the chosen asset type or if the file contents are not the right format (for example, a renamed .txt posing as a .png). Set a price in GSB Coins, or leave it blank to keep the asset unlisted.

The Creator can publish a model for you: right-click a model and choose Publish. The site checks your email, your authenticator and your GSB Bucks before it stores the file.

To publish a place listing, open the world in the Creator and choose File, then Publish. The Publish Project window lists your places. Press Publish listing to open the listing form, fill in the title and the server address, then press Publish Metadata. The form has a Close button and a Cancel button, and Esc closes it too. It does not block the rest of the editor.

Use the Toolbox tab with Mine switched on to see what you published.
