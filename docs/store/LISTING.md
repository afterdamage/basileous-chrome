# Chrome Web Store listing — copy and assets

Dashboard: https://chrome.google.com/webstore/devconsole
Each theme is a separate item. Do Dark first, then repeat for Light.

## 1. Upload

**Add new item** → upload `releases/basileous-dark-1.0.zip` (then `releases/basileous-light-1.0.zip`).
The name, summary and icon come from the zip automatically.

## 2. Store listing tab

**Description** (Dark):

```
Basileous Dark is a stained near-black theme for Chrome with oxblood tones and a blood-red accent. It is part of Basileous, one palette shared across editors, terminals, desktops and browsers.

• Tab strip, toolbar and new tab page in the Basileous Dark palette
• Quiet, low-glare background tabs and a white Google logo on the new tab page
• Same colours as the Basileous themes for Firefox, VS Code, Neovim, Ghostty, Alacritty, KDE Plasma and more

Prefer light? Install Basileous Light.

Open source (MIT): https://github.com/afterdamage/basileous-chrome
More Basileous themes: https://basileous.com
```

**Description** (Light):

```
Basileous Light is a stained-cream theme for Chrome with soft oxblood tones and a blood-red accent. It is part of Basileous, one palette shared across editors, terminals, desktops and browsers.

• Tab strip, toolbar and new tab page in the Basileous Light palette
• Warm, low-contrast chrome that stays readable in daylight
• Same colours as the Basileous themes for Firefox, VS Code, Neovim, Ghostty, Alacritty, KDE Plasma and more

Prefer dark? Install Basileous Dark.

Open source (MIT): https://github.com/afterdamage/basileous-chrome
More Basileous themes: https://basileous.com
```

| Field | Value |
|---|---|
| Category | Themes |
| Language | English |
| Store icon (128×128) | `Theme/<variant>/icons/icon128.png` |
| Screenshot (1280×800) | `docs/preview-<variant>.png` |
| Small promo tile (440×280) | `docs/store/promo-small-<variant>.png` |
| Marquee promo tile (1400×560) | `docs/store/promo-marquee-<variant>.png` |
| Official URL | none (or basileous.com once verified in Search Console) |
| Homepage URL | https://basileous.com/chrome |
| Support URL | https://github.com/afterdamage/basileous-chrome/issues |
| Mature content | No |

## 3. Privacy tab

| Field | Value |
|---|---|
| Single purpose | Changes the colours of the Chrome interface to the Basileous Dark (or Light) palette. |
| Permissions | None requested — nothing to justify |
| Remote code | No, I am not using remote code |
| Data usage | Tick nothing; certify the three disclosures (no selling, no unrelated use, no creditworthiness) |
| Privacy policy URL | Not required (no data collected); optional: https://github.com/afterdamage/basileous-chrome |

## 4. Distribution tab

Free · Public · All regions

## 5. Submit for review

Click **Submit for review**. Themes with no permissions usually clear review quickly. Once live, put the store links into `README.md`, `INSTALL.md` and `docs/website-page.md`.
