---
title: Engine source map
---

# Engine source map

Where the engine's code lives, for anyone who wants to read it or contribute. The open-source part of the engine is published under the Mozilla Public License 2.0 at [github.com/TonyGroceRBX/Go.Script.Build](https://github.com/TonyGroceRBX/Go.Script.Build). A few platform parts are proprietary and are not in that repository; they are marked below.

For how the engine works with the website, read [How GoScriptBuild works](how-goscriptbuild-works.md) first.

## One project, three apps

- The Godot project in `GoScriptBuild/` builds the Creator, the Client and the Server.
- Code inside `#if CREATOR` is compiled only into the Creator (build flag `PT_BUILD_TARGET=CREATOR`). Release exports define `CLIENT` for every app.
- The datamodel and networking code is shared: it runs in both the Client and the Server.
- You need Godot 4.7 (.NET build) and the .NET 10 SDK.

## Top-level folders

| Path | What it holds |
| --- | --- |
| `GoScriptBuild/` | The Godot 4.7 .NET project: `project.godot`, `scenes/`, `scripts/`, `assets/`, `resources/`, `addons/`, `native/` libraries, `samples/` (example worlds such as the baseplate) and the Android and iOS export files. |
| `GoScriptBuild.SourceGen/` | C# source generators. They write the code that registers assets, describes datamodel classes, syncs properties over the network, dispatches RPCs and exposes enums and interfaces to scripts. |
| `GoScriptBuild.Tests/` | Unit tests (xUnit) that run without starting the engine. |
| `launcher/` | A small, separate Godot project for the launcher. |
| `local-server/` | A small HTTP server list with no dependencies, for the optional Internet tab in the Creator's server browser. LAN discovery works without it. |
| `dm-tests/` | A test world and scripts for the datamodel tests. |
| `scripts/` | Repository scripts: `verify.sh` (the check every change must pass), log checks, git hooks, Linux setup and packaging. |
| `tools/` | Helper tools: the avatar atlas and clothing template builders, a world builder, export checks, and the script that makes the public repository. |
| `docs/` | Contributor documentation. |
| `war_ww2_project/` | An example game project, with Creator steps and a server launch script. |
| `Dockerfile`, `fly.toml` | The container and the Fly.io settings for hosted servers. |
| `build-all.sh`, `.gsb_build_one.sh` | Export the apps for Linux. |
| `com.goscriptbuild.GoScriptBuild.*` | The Linux desktop entry, icon and Flatpak manifest. |

## Inside `GoScriptBuild/scripts`

| Folder | What it holds |
| --- | --- |
| `attributes/` | C# attributes that say how a datamodel member behaves: editable in the Creator, shown in the Explorer, visible to Luau, synced over the network, copied on clone, or obsolete. |
| `client/` | The Client: `ClientEntry` (start-up and join links), `DatamodelBridge`, settings, social features, the script executor and debugger, and `webapi/` (the website account). |
| `creator/` | The Creator: `CreatorEntry`, `CreatorSession`, `CreatorInterface`, gizmos, the clipboard, docks, built-in docs, the debugger and `lsp/` (language server support for the script editor). |
| `datamodel/` | The game object model: every instance class (parts, models, cameras, sounds, values, animators, accessories and more) and the services, such as `NetworkService`. `GoScriptBuildModel` builds the avatar and its clothing. |
| `datamodeltest/` | The entry point that runs the datamodel tests. |
| `docsgen/` | Generates the scripting API reference and the Luau type definitions from the C# classes. |
| `enums/` | Enums that scripts can use, such as `KeyCode`, `Material` and `Font`. |
| `extensions/` | Runtime extension hooks. |
| `external/` | Third-party SDKs, such as Discord Rich Presence. |
| `formats/` | Project and world file formats: packed worlds (`.gsbpacked`), XML and the older project format. |
| `hostlauncher/`, `launcher/`, `renderer/` | Entry points of the smaller apps built from the same project. |
| `mobile/` | The mobile UI and touch controls. |
| `network/` | Game networking: network instances, RPC dispatch, property syncs, rate limiters, LAN discovery, saved servers and the server list. |
| `providers/` | Swappable services: asset loading and caching, capture and publish, data stores and player movement. |
| `schemas/` | JSON types for website responses and for debugger and progress messages. |
| `scripting/` | The Luau runtime: native bindings, the sandbox and its 20-second watchdog, data types such as vectors and colors, events, and the script debugger. |
| `shared/` | Code every app shares: app start-up, the website address, the HTTP client, the asset resolver, the datamodel loader and join-link parsing. |
| `utils/` | Helpers: website API calls, network address checks, compression, images, math and paths. |
| `tools/` | Godot editor helpers for the avatar model. |
| `*.py` in `scripts/` | Clothing template and UV tools: bake clothing, convert templates, generate the GSB templates and transfer clothing UVs. |
| `goscriptbuild/`, `networking/` | Proprietary platform code, such as the Epic Online Services integration. Not in the public repository. |

`GoScriptBuild/assets/goscriptbuild/` (brand assets) is proprietary as well.

## Building and checking

- `./.gsb_build_one.sh CREATOR`, `CLIENT` or `SERVER` exports one app to `builds/linux/<App>/`. `./build-all.sh` exports several in turn.
- `scripts/verify.sh` is the check every change must pass: build, unit tests, local-server tests, export and a short smoke run of each app. CI runs the same script.
- Never set `PT_BUILD_TARGET` in your shell; pass it per command (`-p:PT_BUILD_TARGET=CREATOR`). Otherwise every build quietly becomes a Creator build.
