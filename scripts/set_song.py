#!/usr/bin/env python3
"""
set_song.py
===========
Updates the minimal dark & light Song of the Day SVG cards:
  - assets/song-of-the-day-dark.svg
  - assets/song-of-the-day-light.svg
and optionally updates the song URL in README.md.

Usage:
  python3 scripts/set_song.py "Veridis Quo" "Daft Punk · Discovery" --url "https://open.spotify.com/track/2VEZx7NWsZ1D0eJ4uv5Fym"
"""

import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DARK_SVG = ROOT / "assets" / "song-of-the-day-dark.svg"
LIGHT_SVG = ROOT / "assets" / "song-of-the-day-light.svg"
README_PATH = ROOT / "README.md"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "border": "#30363d",
        "art_bg1": "#161b22",
        "art_bg2": "#1f2937",
        "vinyl": "#0d1117",
        "accent": "#58a6ff",
        "accent_soft": "#1f6feb",
        "title": "#e6edf3",
        "sub": "#8b949e",
        "tag_bg": "#161b22",
        "tag_text": "#8b949e",
        "btn_bg": "#161b22",
    },
    "light": {
        "bg": "#ffffff",
        "border": "#d0d7de",
        "art_bg1": "#f6f8fa",
        "art_bg2": "#eaeef2",
        "vinyl": "#24292f",
        "accent": "#0969da",
        "accent_soft": "#0969da",
        "title": "#1f2328",
        "sub": "#59636e",
        "tag_bg": "#f6f8fa",
        "tag_text": "#59636e",
        "btn_bg": "#f6f8fa",
    },
}


def render_svg(title: str, artist: str, theme_name: str) -> str:
    t = THEMES[theme_name]
    safe_title = html.escape(title)
    safe_artist = html.escape(artist)
    return f'''<svg width="480" height="92" viewBox="0 0 480 92" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Song of the Day — {safe_title} by {safe_artist}">
  <defs>
    <linearGradient id="art-{theme_name}" x1="16" y1="14" x2="80" y2="78" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['art_bg1']}"/>
      <stop offset="100%" stop-color="{t['art_bg2']}"/>
    </linearGradient>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>

  <rect x="0.75" y="0.75" width="478.5" height="90.5" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>

  <!-- Minimal Vinyl Cover -->
  <g transform="translate(16, 14)">
    <rect width="64" height="64" rx="10" fill="url(#art-{theme_name})" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="32" cy="32" r="22" fill="{t['vinyl']}" stroke="{t['accent']}" stroke-opacity="0.4" stroke-width="1.2"/>
    <circle cx="32" cy="32" r="14" stroke="{t['sub']}" stroke-opacity="0.25" stroke-width="1"/>
    <circle cx="32" cy="32" r="6.5" fill="{t['accent']}"/>
    <circle cx="32" cy="32" r="2.2" fill="{t['bg']}"/>
  </g>

  <!-- Track Metadata -->
  <text x="96" y="29" fill="{t['tag_text']}" font-size="10" font-weight="600" letter-spacing="0.8" class="mono">SONG OF THE DAY</text>
  <text x="96" y="52" fill="{t['title']}" font-size="17" font-weight="600" class="sans">{safe_title}</text>
  <text x="96" y="71" fill="{t['sub']}" font-size="12.5" font-weight="400" class="sans">{safe_artist}</text>

  <!-- Minimal Play Action -->
  <g transform="translate(422, 26)">
    <circle cx="20" cy="20" r="19" fill="{t['btn_bg']}" stroke="{t['border']}" stroke-width="1.2"/>
    <path d="M16.5 13.5 L27.5 20 L16.5 26.5 Z" fill="{t['accent']}"/>
  </g>
</svg>
'''


def main() -> None:
    parser = argparse.ArgumentParser(description="Update dark & light Song of the Day SVG cards.")
    parser.add_argument("title", help="Song title")
    parser.add_argument("artist", help="Artist (and optionally album)")
    parser.add_argument("--url", help="Optional Spotify/YouTube link to update in README.md")
    args = parser.parse_args()

    DARK_SVG.write_text(render_svg(args.title, args.artist, "dark"), encoding="utf-8")
    LIGHT_SVG.write_text(render_svg(args.title, args.artist, "light"), encoding="utf-8")
    print(f"Updated {DARK_SVG.name} and {LIGHT_SVG.name}")

    if README_PATH.exists():
        readme = README_PATH.read_text(encoding="utf-8")
        changed = False
        if args.url:
            pattern = r'(<!-- SONG_LINK_START -->\s*<a href=")[^"]+(")'
            readme, count = re.subn(pattern, rf'\g<1>{args.url}\g<2>', readme)
            changed = changed or bool(count)
        alt_pattern = r'(alt="Song of the Day — )[^"]+(")'
        readme, alt_count = re.subn(
            alt_pattern,
            rf'\g<1>{html.escape(args.title)} by {html.escape(args.artist)}\g<2>',
            readme,
        )
        changed = changed or bool(alt_count)
        if changed:
            README_PATH.write_text(readme, encoding="utf-8")
            print(f"Updated song metadata in {README_PATH.name}")


if __name__ == "__main__":
    main()
