# Basileous for Chrome

> Dark and light themes for Google Chrome in the Basileous palette — sharp, angular, no nonsense.

| Dark | Light |
|------|-------|
| ![Basileous Dark](docs/preview-dark.png) | ![Basileous Light](docs/preview-light.png) |

## Install

Chrome Web Store listings for **Basileous Dark** and **Basileous Light** are coming soon. Until then, load a theme from source in under a minute:

1. Download or clone this repository.
2. Open `chrome://extensions` and switch on **Developer mode** (top right).
3. Click **Load unpacked** and pick `Theme/dark` or `Theme/light`.

Full instructions, including how to switch back and how to build the store packages, are in [INSTALL.md](INSTALL.md) and at <https://basileous.com/chrome>.

Works in any Chromium-based browser that supports Chrome themes (Chrome, Brave, Edge).

## Palette

| | Dark | Light |
|---|---|---|
| Accent (blood) | `#ff4d6d` | `#d6234a` |
| Selection (oxblood) | `#3f1820` | `#f2d0d6` |
| Background (stain / stained cream) | `#150c0d` | `#f8f3f3` |
| Foreground | `#eee6e8` | `#1c1415` |
| Muted | `#958a8c` | `#6f6466` |

How the palette maps onto Chrome:

| Chrome surface | Palette key |
|---|---|
| Tab strip (`frame`) | `darker_background` |
| Unfocused window / background tabs | `dark_background` |
| Selected tab, toolbar, new tab page | `background` |
| Text | `foreground` |
| Background tab text | `muted` |
| Bookmarks bar text | `light_foreground` |
| New tab page links | `accent` |

The same palette powers the rest of the Basileous theme line — see [basileous.com](https://basileous.com).

## Repository layout

```
palettes/        Canonical Basileous Dark / Light palettes (TOML)
scripts/build.py Generates Theme/* from the palettes and zips releases
Theme/dark/      Basileous Dark — manifest.json + icons (load this unpacked)
Theme/light/     Basileous Light — manifest.json + icons
releases/        Packaged .zip builds for the Chrome Web Store
docs/            Screenshots, website copy, store listing copy + promo tiles
INSTALL.md       Install and build instructions
```

## Contributing

Issues and pull requests are welcome. Don't hand-edit `Theme/*/manifest.json`: change the mapping in `scripts/build.py` (or the palette in `palettes/`), run `python3 scripts/build.py --package`, and commit the regenerated files. Bump `VERSION` in the script when you change either theme.

## Team

- [afterdamage](https://github.com/afterdamage) — author and maintainer

## License

[MIT](LICENSE)
