"""Generate the profile tech-stack strip.

Icons come from Simple Icons (https://simpleicons.org, CC0 1.0).
Run: python scripts/generate_stack.py
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "stack.svg"
ICONS = ROOT / "assets" / "icons"

FONT_SANS = "'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', 'Segoe UI', sans-serif"

WIDTH = 1200
HEIGHT = 206

# (icon slug, visible label, icon color)
ITEMS = [
    ("java", "Java", "#F89820"),
    ("springboot", "Spring Boot", "#6DB33F"),
    ("mysql", "MySQL", "#5A9BC8"),
    ("redis", "Redis", "#FF5A4F"),
    ("apachemaven", "Maven", "#E05C77"),
    ("python", "Python", "#6AA8D8"),
    ("csharp", "C#", "#A98AE6"),
    ("ollama", "Ollama", "#E4EDF5"),
    ("git", "Git", "#F05032"),
    ("linux", "Linux", "#FCC624"),
]

MARGIN_X = 40
GAP_X = 20
CHIP_W = 208
CHIP_H = 64
ROW_Y = (30, 112)
ROW_X = [MARGIN_X + i * (CHIP_W + GAP_X) for i in range(5)]


def icon_path(slug: str) -> str:
    text = (ICONS / f"{slug}.svg").read_text(encoding="utf-8")
    match = re.search(r'<path[^>]*\bd="([^"]+)"', text)
    if not match:
        raise RuntimeError(f"No path found in {slug}.svg")
    return match.group(1)


def chip(item: tuple[str, str, str], x: int, y: int) -> str:
    slug, label, color = item
    path = icon_path(slug)
    return f'''    <g>
      <rect x="{x}" y="{y}" width="{CHIP_W}" height="{CHIP_H}" rx="15" fill="url(#chipFill)" stroke="#22364C"/>
      <rect x="{x + 1}" y="{y + 1}" width="{CHIP_W - 2}" height="{CHIP_H - 2}" rx="14" fill="none" stroke="#FFFFFF" stroke-opacity="0.025"/>
      <g transform="translate({x + 18},{y + 16}) scale(1.3333)">
        <path d="{path}" fill="{color}"/>
      </g>
      <text x="{x + 64}" y="{y + 40}" font-family="{FONT_SANS}" font-size="20" font-weight="500" fill="#DCE7F2">{label}</text>
    </g>'''


def svg() -> str:
    chips = []
    for index, item in enumerate(ITEMS):
        row, col = divmod(index, 5)
        chips.append(chip(item, ROW_X[col], ROW_Y[row]))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="技术栈：Java、Spring Boot、MySQL、Redis、Maven、Python、C#、Ollama、Git、Linux">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0D1B2E"/>
      <stop offset="0.55" stop-color="#0C1727"/>
      <stop offset="1" stop-color="#09121E"/>
    </linearGradient>
    <linearGradient id="chipFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#112239"/>
      <stop offset="1" stop-color="#0C192B"/>
    </linearGradient>
    <linearGradient id="border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#E6C4B2" stop-opacity="0.28"/>
      <stop offset="0.5" stop-color="#7896B6" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#7CC7E0" stop-opacity="0.14"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.86" cy="0.22" r="0.7">
      <stop offset="0" stop-color="#4EA9D6" stop-opacity="0.12"/>
      <stop offset="1" stop-color="#4EA9D6" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M36 0H0V36" fill="none" stroke="#B9D0E8" stroke-opacity="0.045"/>
    </pattern>
  </defs>

  <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="22" fill="url(#bg)"/>
  <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="22" fill="url(#grid)"/>
  <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="22" fill="url(#glow)"/>

{chr(10).join(chips)}

  <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="22" fill="none" stroke="url(#border)" stroke-width="1.5"/>
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg(), encoding="utf-8", newline="\n")
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
