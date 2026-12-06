#!/usr/bin/env python3
"""Generate the Basileous Chrome themes from palettes/*.toml.

    python3 scripts/build.py            # regenerate Theme/dark and Theme/light
    python3 scripts/build.py --package  # ...and zip them into releases/

Needs Python 3.11+ (tomllib) and Pillow (for the icons).
"""
from __future__ import annotations

import argparse
import json
import re
import tomllib
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
VERSION = "1.0"

META = {
    "dark": {
        "name": "Basileous Dark",
        "description": "Basileous Dark — stained near-black with oxblood selection "
        "and a blood-red accent. Sharp, angular, no nonsense.",
        # White Google logo on the new tab page.
        "ntp_logo_alternate": 1,
    },
    "light": {
        "name": "Basileous Light",
        "description": "Basileous Light — stained cream with oxblood selection "
        "and a blood-red accent. Sharp, angular, no nonsense.",
        "ntp_logo_alternate": 0,
    },
}


def rgb(hex_colour: str) -> list[int]:
    h = hex_colour.lstrip("#")
    return [int(h[i : i + 2], 16) for i in (0, 2, 4)]


def theme_colours(p: dict, variant: str) -> dict:
    dark = variant == "dark"
    return {
        # Window frame (tab strip)
        "frame": rgb(p["darker_background"]),
        "frame_inactive": rgb(p["dark_background"]),
        # Unselected tabs
        "background_tab": rgb(p["dark_background"]),
        "background_tab_inactive": rgb(p["dark_background"]),
        # Selected tab + toolbar (they are the same surface in Chrome)
        "toolbar": rgb(p["background"]),
        "toolbar_text": rgb(p["foreground"]),
        "toolbar_button_icon": rgb(p["foreground"] if dark else p["light_foreground"]),
        "tab_text": rgb(p["foreground"]),
        "tab_background_text": rgb(p["muted"]),
        "tab_background_text_inactive": rgb(p["muted"]),
        "bookmark_text": rgb(p["light_foreground"]),
        # Address bar. Current Chrome derives this from "toolbar" and ignores these
        # two keys; they are kept for older versions and other Chromium browsers.
        "omnibox_background": rgb(p["dark_background"] if dark else p["lighter_background"]),
        "omnibox_text": rgb(p["foreground"]),
        # New tab page
        "ntp_background": rgb(p["background"]),
        "ntp_text": rgb(p["foreground"]),
        "ntp_link": rgb(p["accent"]),
        "ntp_header": rgb(p["accent"]),
    }


def manifest(p: dict, variant: str) -> dict:
    meta = META[variant]
    return {
        "manifest_version": 3,
        "name": meta["name"],
        "version": VERSION,
        "description": meta["description"],
        "homepage_url": "https://basileous.com/chrome",
        "icons": {str(s): f"icons/icon{s}.png" for s in (16, 32, 48, 128)},
        "theme": {
            "colors": theme_colours(p, variant),
            "properties": {"ntp_logo_alternate": meta["ntp_logo_alternate"]},
        },
    }


def draw_icon(p: dict, size: int) -> Image.Image:
    """A sharp blood-red shard on the theme background. Drawn at 8x, then downsampled."""
    s = size * 8
    img = Image.new("RGB", (s, s), tuple(rgb(p["background"])))
    d = ImageDraw.Draw(img)
    # Thin oxblood frame
    w = max(s // 16, 8)
    d.rectangle([0, 0, s - 1, s - 1], outline=tuple(rgb(p["selection"])), width=w)
    # Tall rhombus (the shard)
    cx, cy = s / 2, s / 2
    hw, hh = s * 0.24, s * 0.38
    d.polygon([(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)], fill=tuple(rgb(p["accent"])))
    return img.resize((size, size), Image.LANCZOS)


def build(variant: str) -> Path:
    p = tomllib.loads((ROOT / "palettes" / f"{variant}.toml").read_text())
    out = ROOT / "Theme" / variant
    (out / "icons").mkdir(parents=True, exist_ok=True)
    text = json.dumps(manifest(p, variant), indent=2, ensure_ascii=False)
    # Keep [r, g, b] triples on one line so the file stays readable.
    text = re.sub(r"\[\s*(\d+),\s*(\d+),\s*(\d+)\s*\]", r"[\1, \2, \3]", text)
    (out / "manifest.json").write_text(text + "\n")
    for size in (16, 32, 48, 128):
        draw_icon(p, size).save(out / "icons" / f"icon{size}.png", optimize=True)
    return out


def package(variant: str, src: Path) -> Path:
    rel = ROOT / "releases"
    rel.mkdir(exist_ok=True)
    zpath = rel / f"basileous-{variant}-{VERSION}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            # Skip the cache Chrome writes when the folder is loaded unpacked.
            if f.is_file() and f.name != "Cached Theme.pak":
                z.write(f, f.relative_to(src).as_posix())
    return zpath


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--package", action="store_true", help="also write release zips")
    args = ap.parse_args()
    for variant in ("dark", "light"):
        src = build(variant)
        print(f"built   {src.relative_to(ROOT)}")
        if args.package:
            print(f"packed  {package(variant, src).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
