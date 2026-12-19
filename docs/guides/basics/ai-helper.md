---
title: AI Script Helper
---

# AI Script Helper

The AI Script Helper is a chat window in the Creator. You can ask Claude, Anthropic's AI, about
the script you have open, or ask it to change that script. It knows GoScriptBuild's own Luau: it
gets these scripting guides and the engine's full API list with every message.

It uses **your own Anthropic account**. You pay Anthropic for what you use; GoScriptBuild doesn't
charge for it and never sees your key.

The AI Script Helper is part of **Creator Pass** (any tier). Sign in to your GoScriptBuild account
in the Creator's **Account** panel; before the first message, the Creator checks with
goscriptbuild.com that your pass is active. Without an active pass it sends nothing.

## What it can and can't do

- It works on **the one script open in the editor**. It can't see or change other scripts, files,
  the world or anything else on your computer.
- Every change it proposes is shown as a **diff** (red lines go, green lines come in). Nothing
  changes until you press **Accept change**. One Ctrl+Z in the editor undoes an accepted change.
- An accepted change is not saved until you save the script.
- It follows the GoScriptBuild Rules: it won't put passwords, keys or tokens in a script, or write
  code that collects players' personal information or cheats in other games.
- It is only in the Creator. Players and game servers never run it.

## Set it up

1. Get a key at [console.anthropic.com](https://console.anthropic.com) (**API keys**).
2. In the Creator, press **AI Helper** on the ribbon, then **Key settings**.
3. Paste the key and press **Save key**.

The key is saved only on your computer, in the Creator's settings folder, in a file only your user
account can read. It is not saved in your project, so sharing or publishing a project never shares
it. **Remove key** deletes it.

If you use Anthropic's command-line tool, you can sign in with `ant auth login` instead and leave
the key empty, or set the `ANTHROPIC_API_KEY` environment variable. With no key and no sign-in, the
helper sends nothing.

## Use it

1. Open a script in the built-in editor.
2. Press **AI Helper** on the ribbon. The window opens beside the editor and shows which script it
   works on.
3. Type a question or a change, for example *"Make the door turn a random colour when a player
   touches it"*, and press **Send** (or Ctrl+Enter).
4. Read the proposed change and press **Accept change** or **Reject**. If you reject it, say what
   you want instead.
5. Save the script and test it.

The model menu picks which Claude model answers. **Opus** is the most capable, **Sonnet** is
faster and **Haiku** costs the least. **Stop** cancels a reply that is taking too long.

Each script keeps its own conversation while the Creator is open. Switching to another script tab
starts a new one.

!!! note "Your script goes to Anthropic"

    When you press Send, the open script and your message go to Anthropic to get the answer.
    Don't use the helper on scripts that contain anything private.
