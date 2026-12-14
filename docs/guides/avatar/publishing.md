---
title: Studio: Uploading Assets
---

# Studio: Uploading Assets

Studio lets you publish worlds and catalog assets. Every upload is gzip-compressed in your browser, capped at 2 MB compressed, and deduplicated by SHA-256.

## Accepted files per type

- shirt, pants, face: .png only
- hat, model, mesh: .glb, .gltf or .obj, or a .gsbpacked model from the Creator
- audio: .mp3, .ogg or .wav
- gsbanim: .json or .gsbanim

Uploads are rejected if the file extension does not match the chosen asset type or if the file contents are not the right format (for example, a renamed .txt posing as a .png). Set a price in GSB Coins, or leave it blank to keep the asset unlisted.

The Creator can publish a model for you: right-click a model and choose Publish. The site checks your email, your authenticator and your GSB Bucks before it stores the file.

To publish a place listing, open the world in the Creator and choose File, then Publish. The Publish Project window lists your places. Press Publish listing to open the listing form, fill in the title and the server address, then press Publish Metadata. The form has a Close button and a Cancel button, and Esc closes it too. It does not block the rest of the editor.

Use the Toolbox tab with Mine switched on to see what you published.
