#!/usr/bin/env python3
"""Render high-whitespace, minimalist light/dark profile hero & subtle divider SVGs for Menghua-ovo."""

from __future__ import annotations

import html
import pathlib

FONT_STACK = "system-ui,-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif"

WING_BODY = (
    "M 29,83.5 C 62,102.5 107,94.5 148,129.5 L 188,174.5 L 165,207.5 "
    "C 149,176.5 109,172.5 82,155.5 C 53,136.5 40,111.5 29,83.5 Z "
    "M 48,129.5 Q 61,161.5 73,180.5 C 89,205.5 119,213.5 159,210.5 L 142,180.5 "
    "L 130,183.5 Q 91,180.5 71,157.5 Q 58,144.5 48,129.5 Z "
    "M 141,76.5 Q 174,93.5 195,142.5 L 175,122.5 Q 161,98.5 141,76.5 Z "
    "M 171,223.5 C 114,218.5 71,247.5 53,319.5 Q 71,304.5 105,291.5 "
    "C 135,279.5 158,258.5 171,223.5 Z "
    "M 173,251.5 Q 159,289.5 122,311.5 L 95,339.5 L 129,320.5 Q 163,299.5 173,251.5 Z "
    "M 387,83.5 C 354,102.5 309,94.5 268,129.5 L 228,174.5 L 251,207.5 "
    "C 267,176.5 307,172.5 334,155.5 C 363,136.5 376,111.5 387,83.5 Z "
    "M 368,129.5 Q 355,161.5 343,180.5 C 327,205.5 297,213.5 257,210.5 L 274,180.5 "
    "L 286,183.5 Q 325,180.5 345,157.5 Q 358,144.5 368,129.5 Z "
    "M 275,76.5 Q 242,93.5 221,142.5 L 241,122.5 Q 255,98.5 275,76.5 Z "
    "M 245,223.5 C 302,218.5 345,247.5 363,319.5 Q 345,304.5 311,291.5 "
    "C 281,279.5 258,258.5 245,223.5 Z "
    "M 243,251.5 Q 257,289.5 294,311.5 L 321,339.5 L 287,320.5 Q 253,299.5 243,251.5 Z "
    "M 195,283.5 L 208,297.5 L 221,283.5 L 208,328.5 Z"
)
WING_CORE = (
    "M 208,145.5 C 215,176.5 221,193.5 247,205.5 "
    "C 224,216.5 216,235.5 208,276.5 C 200,235.5 192,216.5 169,205.5 "
    "C 195,193.5 201,176.5 208,145.5 Z"
)


def render_profile_hero(mode: str) -> str:
    """Clean, generous-whitespace hero (520x124): pure white / dark slate + mint butterfly accent."""
    dark = mode == "dark"
    pid = f"ph_{mode[0]}_"
    if not dark:
        bg = "#ffffff"
        stroke = "#dbece8"
        glow_color, glow_op = "#2dd4bf", "0.15"
        accent_bar = "#0f9d8a"
        title_fg = "#0f172a"
        zh_fg = "#1e293b"
        en_fg = "#64748b"
        w1, w2, core = "#14b8a6", "#0284c7", "#f59e0b"
        wing_op = "0.94"
    else:
        bg = "#0d1117"
        stroke = "#21262d"
        glow_color, glow_op = "#14b8a6", "0.18"
        accent_bar = "#2dd4bf"
        title_fg = "#f0f6fc"
        zh_fg = "#c9d1d9"
        en_fg = "#8b949e"
        w1, w2, core = "#5eead4", "#38bdf8", "#fbbf24"
        wing_op = "0.95"

    title_txt = "梦华 · Menghua-ovo"
    zh_txt = "欧加底层控充 · Linux 内核模块 · 高通画质与桌面工具"
    en_txt = "OPLUS Charging · Linux Kernel Modules · Qualcomm Graphics"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="520" height="124" viewBox="0 0 520 124" fill="none">
  <defs>
    <radialGradient id="{pid}glow" cx="458" cy="62" r="92" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{glow_color}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{glow_color}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="518" height="122" rx="16" fill="{bg}" stroke="{stroke}" stroke-width="1.2"/>
  <rect x="1" y="1" width="518" height="122" rx="16" fill="url(#{pid}glow)"/>
  <rect x="22" y="28" width="4" height="68" rx="2" fill="{accent_bar}"/>
  <text x="38" y="50" fill="{title_fg}" font-family="{FONT_STACK}" font-size="23" font-weight="700">{html.escape(title_txt)}</text>
  <text x="38" y="77" fill="{zh_fg}" font-family="{FONT_STACK}" font-size="14.5" font-weight="500">{html.escape(zh_txt)}</text>
  <text x="38" y="99" fill="{en_fg}" font-family="{FONT_STACK}" font-size="12.5">{html.escape(en_txt)}</text>
  <g transform="translate(402, 10) scale(0.255)" opacity="{wing_op}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>
</svg>
"""


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    for mode in ("light", "dark"):
        (assets_dir / f"profile-hero-{mode}.svg").write_text(
            render_profile_hero(mode), encoding="utf-8", newline="\n"
        )
    print("rendered profile-hero light/dark")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
