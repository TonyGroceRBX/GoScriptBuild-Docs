# GoScriptBuild Documentation

Documentation for GoScriptBuild, mirrored from the documentation published on [goscriptbuild.com](https://goscriptbuild.com) — the website is the single source of truth for guides and the Luau reference (the Creator's script editor also pulls the Luau reference from the website).

Main docs: **https://goscriptbuild.com/docs** · This copy: **https://tonygrocerbx.github.io/GoScriptBuild-Docs/**

## Contents

- `docs/guides/` — website guides (basics, scripting, tutorials, guilds, avatar & clothing, reference, community), generated from `gsb-web/src/docsData.json`
- `docs/luau-reference/` — Luau language reference, generated from `gsb-web/public/luau-docs/`
- `docs/assets/`, `docs/theme/` — MkDocs Material theme assets, logo and custom icons

To update the documentation, edit the sources on the website (`gsb-web/src/docsData.json` and `gsb-web/public/luau-docs/`), regenerate the Markdown pages, and push. The previous engine-internal API/contributing documentation that used to live here was retired in favour of the website docs.

## Build locally

```bash
pip install -r requirements.txt
mkdocs serve   # preview at http://127.0.0.1:8000
mkdocs build   # strict production build into site/
```

## Deploy

Pushing to `main` runs `.github/workflows/deploy-pages.yml`, which builds the site with MkDocs and deploys it to GitHub Pages.

## License

Documentation content is licensed under the same terms as the GoScriptBuild project unless otherwise noted. Brand assets, logos, names, and trademarks are not licensed for reuse.

## Contributors

<a href="https://github.com/TonyGroceRBX/GoScriptBuild-Docs/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=TonyGroceRBX/GoScriptBuild-Docs" />
</a>

Made with [contrib.rocks](https://contrib.rocks).
