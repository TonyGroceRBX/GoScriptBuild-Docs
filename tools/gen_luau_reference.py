#!/usr/bin/env python3
"""Write docs/luau-reference/*.md from the website's Luau reference.

The website keeps the reference as JSON (gsb-web: public/luau-docs/*.json);
it is the source. Run this after that folder changes:

    python3 tools/gen_luau_reference.py <gsb-web>/public/luau-docs docs/luau-reference
"""
import json
import re
import sys
from pathlib import Path

INTRO = ("The Luau language reference, as published with the website "
         "documentation and the Creator script editor.")


def prose(text):
    """Plain text from the JSON, escaped so Markdown shows it as written."""
    text = text.replace("\\", "\\\\")
    text = re.sub(r"([`*_\[\]])", r"\\\1", text)
    return text.replace("<", "&lt;")


def cell(text):
    return prose(text).replace("|", "\\|").replace("\n", " ")


def indent(text, pad):
    return text.replace("\n", "\n" + pad)


def yaml_title(title):
    if re.search(r"[:#'\"\[\]{}&*!|>%@`]", title) or title != title.strip():
        return json.dumps(title)
    return title


def block(b):
    kind, value = b.get("t"), b.get("v")
    if kind == "p":
        return prose(value)
    if kind == "h":
        return "## " + prose(value)
    if kind == "code":
        fence = "~~~~" if "```" in value else "```"
        return f"{fence}{b.get('lang', '')}\n{value}\n{fence}"
    if kind == "note":
        return "!!! note\n\n    " + indent(prose(value), "    ")
    if kind == "ul":
        return "\n".join("- " + indent(prose(i), "  ") for i in value)
    if kind == "ol":
        return "\n".join("1. " + indent(prose(i), "   ") for i in value)
    if kind == "table":
        rows = [b["head"]] + b["rows"]
        lines = ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
        lines.insert(1, "|" + " --- |" * len(b["head"]))
        return "\n".join(lines)
    raise SystemExit(f"unknown block type: {kind!r}")


def page(doc):
    parts = [f"---\ntitle: {yaml_title(doc['title'])}\n---", f"# {prose(doc['title'])}"]
    parts += [block(b) for b in doc["blocks"]]
    parts.append("---")
    parts.append(f"Adapted from the [Luau documentation]({doc['siteUrl']}) under the "
                 "MIT License. See [License](index.md#license).")
    return "\n\n".join(parts) + "\n"


def index(entries, attribution):
    parts = ["---\ntitle: Luau Reference\n---", "# Luau Reference", INTRO]
    categories = []
    for e in entries:
        if e["cat"] not in categories:
            categories.append(e["cat"])
    for cat in categories:
        parts.append("## " + cat)
        parts.append("\n".join(f"- [{prose(e['title'])}]({e['slug']}.md) — {prose(e['summary'])}"
                               for e in entries if e["cat"] == cat))
    parts.append("## License")
    parts.append(f"These pages are an adapted copy of the [Luau documentation]({attribution['home']}) "
                 f"([source]({attribution['repo']})), used under the MIT License:")
    parts.append("```text\n" + attribution["licenseText"].strip() + "\n```")
    return "\n\n".join(parts) + "\n"


def main(src, out):
    src, out = Path(src), Path(out)
    entries = json.loads((src / "index.json").read_text())
    attribution = json.loads((src / "attribution.json").read_text())
    for e in entries:
        doc = json.loads((src / f"{e['slug']}.json").read_text())
        (out / f"{e['slug']}.md").write_text(page(doc))
    (out / "index.md").write_text(index(entries, attribution))
    print(f"wrote {len(entries)} pages and index.md to {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
