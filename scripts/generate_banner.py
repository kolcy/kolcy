"""Generate the profile hero banner.

The banner is a dark, self-contained SVG so it reads well on both GitHub themes.
Run: python scripts/generate_banner.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "hero-kolcy.svg"

FONT_SANS = "'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', 'Segoe UI', sans-serif"
FONT_SERIF = "'Noto Serif SC', 'Songti SC', 'STSong', 'SimSun', Georgia, serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"

WIDTH = 1200
HEIGHT = 360


def svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="hero-title hero-desc">
  <title id="hero-title">kolcy — Java 后端 / RAG / AI Agents</title>
  <desc id="hero-desc">深蓝与铜色的个人主页横幅：kolcy，Java 后端方向，关注 RAG 与 AI Agents。37 条离线测试、135 帧确定性轨迹与软件著作权 2025SR2541132。</desc>

  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0A1422"/>
      <stop offset="0.52" stop-color="#0E1D32"/>
      <stop offset="1" stop-color="#09121E"/>
    </linearGradient>

    <radialGradient id="coolGlow" cx="0.83" cy="0.28" r="0.62">
      <stop offset="0" stop-color="#4EA9D6" stop-opacity="0.19"/>
      <stop offset="0.48" stop-color="#4EA9D6" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#4EA9D6" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="warmGlow" cx="0.97" cy="0.95" r="0.52">
      <stop offset="0" stop-color="#D9A089" stop-opacity="0.15"/>
      <stop offset="0.55" stop-color="#D9A089" stop-opacity="0.04"/>
      <stop offset="1" stop-color="#D9A089" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="topSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.12"/>
      <stop offset="0.35" stop-color="#FFFFFF" stop-opacity="0.02"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#E6C4B2" stop-opacity="0.34"/>
      <stop offset="0.42" stop-color="#7896B6" stop-opacity="0.18"/>
      <stop offset="1" stop-color="#7CC7E0" stop-opacity="0.16"/>
    </linearGradient>

    <linearGradient id="nameRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#D9A089" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#D9A089" stop-opacity="0"/>
    </linearGradient>

    <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M36 0H0V36" fill="none" stroke="#B9D0E8" stroke-opacity="0.065" stroke-width="1"/>
    </pattern>

    <linearGradient id="gridFade" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.9"/>
      <stop offset="0.55" stop-color="#FFFFFF" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.05"/>
    </linearGradient>
    <mask id="gridMask">
      <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#gridFade)"/>
    </mask>

    <radialGradient id="moon" cx="0.38" cy="0.34" r="0.76">
      <stop offset="0" stop-color="#F1C4A9" stop-opacity="0.48"/>
      <stop offset="0.55" stop-color="#D9A089" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#D9A089" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="peakBack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#D9A089" stop-opacity="0.26"/>
      <stop offset="0.55" stop-color="#7A8EA5" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#0B1626" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="peakFront" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#132A44"/>
      <stop offset="1" stop-color="#0A1422" stop-opacity="0.96"/>
    </linearGradient>

    <linearGradient id="ridgeLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#D9A089" stop-opacity="0.10"/>
      <stop offset="0.55" stop-color="#E8B9A2" stop-opacity="0.58"/>
      <stop offset="1" stop-color="#7CC7E0" stop-opacity="0.26"/>
    </linearGradient>

    <linearGradient id="route" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0" stop-color="#63B5D5" stop-opacity="0.45"/>
      <stop offset="0.55" stop-color="#9DD9ED"/>
      <stop offset="1" stop-color="#F1C4A9"/>
    </linearGradient>

    <radialGradient id="summitGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#F1C4A9" stop-opacity="0.55"/>
      <stop offset="0.45" stop-color="#D9A089" stop-opacity="0.18"/>
      <stop offset="1" stop-color="#D9A089" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="statRule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#D9A089" stop-opacity="0.55"/>
      <stop offset="0.6" stop-color="#AFC5DB" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#AFC5DB" stop-opacity="0"/>
    </linearGradient>

    <filter id="softBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3"/>
    </filter>
  </defs>

  <!-- Panel -->
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="28" fill="url(#bg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="28" fill="url(#coolGlow)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="28" fill="url(#warmGlow)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="28" fill="url(#grid)" mask="url(#gridMask)" opacity="0.7"/>
  <rect x="1" y="1" width="1198" height="2" rx="1" fill="url(#topSheen)"/>

  <!-- Right-side illustration: an abstract climb, built from quiet geometry. -->
  <g>
    <circle cx="996" cy="151" r="121" fill="url(#moon)"/>
    <circle cx="996" cy="151" r="126" fill="none" stroke="#C9D8E8" stroke-opacity="0.12"/>
    <circle cx="996" cy="151" r="151" fill="none" stroke="#C9D8E8" stroke-opacity="0.055" stroke-dasharray="2 8"/>
    <circle cx="996" cy="151" r="45" fill="none" stroke="#D9A089" stroke-opacity="0.085"/>

    <!-- distant ridge -->
    <path d="M770 302 L884 154 L946 224 L1014 107 L1112 229 L1178 302 Z" fill="url(#peakBack)"/>
    <path d="M770 302 L884 154 L946 224 L1014 107 L1112 229 L1178 302" fill="none" stroke="url(#ridgeLine)" stroke-width="1.2" stroke-linejoin="round"/>
    <path d="M884 154 L901 196 L884 214 L862 231" fill="none" stroke="#E3B49D" stroke-opacity="0.16" stroke-width="1"/>
    <path d="M1014 107 L998 158 L1018 174 L1030 190" fill="none" stroke="#E3B49D" stroke-opacity="0.24" stroke-width="1"/>
    <path d="M1112 229 L1098 210 L1080 219" fill="none" stroke="#E3B49D" stroke-opacity="0.12" stroke-width="1"/>

    <!-- foreground ridge -->
    <path d="M796 302 L900 204 L959 258 L1042 166 L1154 302 Z" fill="url(#peakFront)"/>
    <path d="M796 302 L900 204 L959 258 L1042 166 L1154 302" fill="none" stroke="#9CB8D1" stroke-opacity="0.22" stroke-width="1.1" stroke-linejoin="round"/>

    <!-- quiet contour marks, like a map's elevation lines -->
    <g fill="none" stroke="#D9A089" stroke-opacity="0.18" stroke-width="1">
      <path d="M853 276 C 899 263, 932 265, 970 276"/>
      <path d="M879 250 C 915 241, 944 244, 980 257"/>
      <path d="M918 274 C 949 262, 979 263, 1013 277"/>
      <path d="M978 225 C 1004 218, 1032 227, 1058 241"/>
      <path d="M1024 199 C 1046 197, 1068 203, 1091 216"/>
    </g>

    <!-- route to the summit -->
    <path d="M842 292 C 865 262, 860 235, 889 222 S 924 250, 950 243 S 976 180, 999 157 S 1007 130, 1014 107" fill="none" stroke="#6BB9D7" stroke-opacity="0.20" stroke-width="8" stroke-linecap="round" filter="url(#softBlur)"/>
    <path d="M842 292 C 865 262, 860 235, 889 222 S 924 250, 950 243 S 976 180, 999 157 S 1007 130, 1014 107" fill="none" stroke="url(#route)" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>
    <g fill="#B9E4F2">
      <circle cx="842" cy="292" r="3.1"/>
      <circle cx="868" cy="245" r="3.1"/>
      <circle cx="889" cy="222" r="3.6"/>
      <circle cx="921" cy="243" r="3.1"/>
      <circle cx="950" cy="243" r="3.6"/>
      <circle cx="974" cy="187" r="3.1"/>
      <circle cx="999" cy="157" r="3.6"/>
    </g>
    <circle cx="1014" cy="107" r="26" fill="url(#summitGlow)"/>
    <circle cx="1014" cy="107" r="11" fill="none" stroke="#F1C4A9" stroke-opacity="0.32" stroke-width="1.2"/>
    <circle cx="1014" cy="107" r="5.2" fill="#F1C4A9"/>
    <circle cx="996" cy="111" r="1.6" fill="#B9E4F2" opacity="0.6"/>
    <circle cx="1050" cy="98" r="1.2" fill="#C9D8E8" opacity="0.5"/>
    <circle cx="1087" cy="132" r="1.4" fill="#C9D8E8" opacity="0.35"/>
  </g>

  <!-- Location microtype -->
  <g font-family="{FONT_MONO}" fill="#8197AC">
    <text x="1140" y="53" text-anchor="end" font-size="11.5" letter-spacing="1.4">32.06° N / 118.80° E</text>
    <line x1="1050" y1="65" x2="1140" y2="65" stroke="#96AEC6" stroke-opacity="0.18"/>
    <text x="1140" y="83" text-anchor="end" font-size="10.5" letter-spacing="2.2" fill="#D9A089" fill-opacity="0.78">NANJING, CN</text>
  </g>

  <!-- Intro -->
  <g>
    <line x1="64" y1="61" x2="101" y2="61" stroke="#D9A089" stroke-opacity="0.85" stroke-width="1.4"/>
    <text x="116" y="66" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" letter-spacing="2.6" fill="#D9A089">JAVA BACKEND · RAG · AI AGENTS</text>

    <text x="57" y="159" font-family="Georgia, 'Times New Roman', serif" font-size="108" font-style="italic" fill="#F2F6FA" letter-spacing="0.2">kolcy</text>

    <text x="64" y="209" font-family="{FONT_SERIF}" font-size="27" font-weight="500" fill="#E4EDF5">把检索做准，把系统做稳。</text>

    <circle cx="69" cy="238" r="3.6" fill="#D9A089"/>
    <text x="84" y="244" font-family="{FONT_SANS}" font-size="16" fill="#8FA4B9">南京 · 计算机科学与技术 · 2028 届 · 可实习</text>
  </g>

  <!-- Evidence strip -->
  <g>
    <line x1="64" y1="276" x2="700" y2="276" stroke="url(#statRule)" stroke-width="1"/>

    <g font-family="{FONT_MONO}">
      <text x="64" y="313" font-size="25" font-weight="600" fill="#F2F6FA">37</text>
      <text x="64" y="334" font-size="10.5" letter-spacing="1.5" fill="#7F95AA">OFFLINE TESTS</text>

      <line x1="194" y1="292" x2="194" y2="336" stroke="#B8CBDD" stroke-opacity="0.14"/>

      <text x="222" y="313" font-size="25" font-weight="600" fill="#F2F6FA">135</text>
      <text x="222" y="334" font-size="10.5" letter-spacing="1.5" fill="#7F95AA">FRAMES · DETERMINISTIC</text>

      <line x1="418" y1="292" x2="418" y2="336" stroke="#B8CBDD" stroke-opacity="0.14"/>

      <text x="446" y="312" font-size="19.5" font-weight="600" fill="#F2F6FA" letter-spacing="0.2">2025SR2541132</text>
      <text x="446" y="334" font-size="10.5" letter-spacing="1.5" fill="#7F95AA">SOFTWARE COPYRIGHT</text>
    </g>
  </g>

  <!-- Quiet closure -->
  <text x="996" y="334" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" letter-spacing="2.4" fill="#6F859B">ABOVE THE CLOUDS</text>

  <!-- Frame -->
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="28" fill="none" stroke="url(#border)" stroke-width="1.5"/>
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg(), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
