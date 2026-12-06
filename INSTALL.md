# Installing Basileous for Chrome

## Chrome Web Store (recommended)

Store listings for Basileous Dark and Basileous Light are coming soon. Once they are live, open the listing and click **Add to Chrome** — the theme applies immediately.

## Load from source

1. Download this repository (**Code → Download ZIP**, then unzip) or clone it:
   ```sh
   git clone https://github.com/afterdamage/basileous-chrome
   ```
2. Open `chrome://extensions` and switch on **Developer mode** (top right).
3. Click **Load unpacked** and choose the `Theme/dark` or `Theme/light` folder.

The theme stays installed across restarts. Keep the folder where it is — Chrome reads the theme from it. Chrome only holds one theme at a time, so loading the other variant replaces the first.

The same steps work in Brave (`brave://extensions`) and Edge (`edge://extensions`).

## Switch back to the default theme

**Settings → Appearance → Theme → Reset to default**, or open the Customize Chrome side panel on the new tab page and pick another theme.

## Build the packages

Needs Python 3.11+ and Pillow (`pip install pillow`).

```sh
python3 scripts/build.py --package
```

This regenerates `Theme/dark` and `Theme/light` from `palettes/*.toml` and writes `releases/basileous-dark-<version>.zip` and `releases/basileous-light-<version>.zip`.

## Publish to the Chrome Web Store

1. Register at the [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole) (one-time registration fee).
2. **New item** → upload `releases/basileous-dark-<version>.zip`. Repeat for the light zip — each theme is its own item.
3. Fill in the listing from [`docs/store/LISTING.md`](docs/store/LISTING.md) — descriptions, category, screenshots and promo tiles are all ready there.
4. Submit for review. To update later, bump `VERSION` in `scripts/build.py`, rebuild, and upload the new zip to the existing item.

## Customising

Chrome themes can only recolour surfaces; they cannot change shapes, fonts or corner radii. The colour keys are set in `theme_colours()` in `scripts/build.py`. Recent versions of Chrome work out the address-bar colour from the toolbar colour themselves, so `omnibox_background` only takes effect in older versions and some other Chromium browsers. Chrome also keeps its own look for incognito windows regardless of theme.
