# bsFusion brand

The bsFusion logo set: the isometric machine, the name in Nunito 900, published by Polos AB.

| File | Use |
|---|---|
| `logo-light.svg`, `logo-dark.svg` (+ `@2x.png`) | Product logo on light or dark backgrounds: site, About view, App Store listing |
| `logo-stacked.svg` (+ `-512.png`, `-1024.png`), `logo-stacked-light.svg` (+ PNGs) | The machine with the name under it, square: the App Store bundle page (slate tile) and light pages (transparent) |
| `logo-lineart-light.svg`, `logo-lineart-dark.svg` (+ `@2x.png`) | One-color logo: print, documents, Polos AB material |
| `icon.svg`, `icon-<size>.png`, `app-store-icon-120.png` | App and add-in icon |
| `icon-lineart.svg` | One-color icon |
| `addin-icons/<View>.svg` | The add-in's view icons (toolbar and palettes), one per view; the add-in's PNG sizes are rendered from them |
| `addin-icons/<View>.png` | A 256x256 PNG of each view icon, for the Autodesk App Store listing (per-command Ribbon/Toolbar Icon: png, max 2 MB) |
| `favicon.svg`, `favicon.ico`, `favicon-<size>.png`, `apple-touch-icon.png` | Browser tab and bookmarks (the simplified machine, readable at 16 px) |

The artwork lives in `tools/logo_artwork.py`; `tools/export_logos.py` writes every file here from it (the text as outlines, so no font is needed to show them). `tools/preview.html` shows the set in use. `tools/addin_icons.py` writes the view icons (and `addin-icons/preview.html`).
