#!/usr/bin/env python3
"""Render custom-themed light/dark SVG hero, section pills, project cards & footer for Menghua-ovo."""

from __future__ import annotations

import argparse
import html
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request
from typing import Any

OWNER = "Menghua-ovo"
FONT_STACK = "system-ui,-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif"
MONO_STACK = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"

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

HERO_STACKS: list[tuple[str, str]] = [
    ("Rust", "#f97316"),
    ("C / Linux Kernel", "#eab308"),
    ("Android / Java", "#22c55e"),
    ("Python", "#3b82f6"),
    ("KernelSU", "#14b8a6"),
    ("WebUI", "#0ea5e9"),
]

SECTIONS: list[dict[str, Any]] = [
    {
        "slug": "featured",
        "text": "Featured Projects · 精选开源项目",
        "style": "tempo",
        "icon": "wing",
    },
    {
        "slug": "android",
        "text": "Android Kernel & Power · 欧加 / 一加底层与控充",
        "style": "tempo",
        "icon": "wing",
    },
    {
        "slug": "utilities",
        "text": "Tablet & Desktop Utilities · 平板画质与桌面工具",
        "style": "cool",
        "icon": "diamond",
    },
]

PROJECTS: list[dict[str, Any]] = [
    {
        "slug": "menghua-tempo",
        "repo": "menghua-tempo",
        "theme": "tempo",
        "title": "menghua-tempo",
        "tag_pill": "梦华萤律 · 主力推荐",
        "desc_en": "All-in-one OPLUS/OnePlus charging & tuning suite: 5-KMI cvchg.ko, pure-std Rust daemon & App",
        "desc_zh": "欧加系恒压控充与系统调校主力模块（一加 Ace 5 Pro 深度定制，日常装这一个就够）",
        "stacks": [
            ("Rust", "#f97316"),
            ("C (Kernel)", "#eab308"),
            ("Java", "#f59e0b"),
            ("WebUI", "#0ea5e9"),
        ],
        "fallback_ver": "V3.5.2",
        "fallback_dl": 1431,
    },
    {
        "slug": "ace5pro-dtbo-tweaker",
        "repo": "ace5pro-dtbo-tweaker",
        "theme": "dtbo_manga",
        "title": "ace5pro-dtbo-tweaker",
        "tag_pill": "萤律 DTBO · 进阶可选",
        "desc_en": "Offline on-device DTBO unlocker for Ace 5 Pro: 5A PPS, 7A UFCS & ADFR ≤144 / AD296 218 Hz OC",
        "desc_zh": "一加 Ace 5 Pro 离线硬件破限工坊（5A PPS / 7A UFCS / 双模高刷超频，刷后严禁回锁 BL）",
        "stacks": [
            ("Android", "#22c55e"),
            ("DTBO", "#e11d48"),
            ("Python", "#3b82f6"),
            ("Shell", "#10b981"),
        ],
        "fallback_ver": "v2.0.1",
        "fallback_dl": 240,
    },
    {
        "slug": "ace5pro-lz4kds-zram",
        "repo": "ace5pro-lz4kds-zram",
        "theme": "lz4kds_chip",
        "title": "ace5pro-lz4kds-zram",
        "tag_pill": "独立侧载 · 纯开源 CI",
        "desc_en": "Standalone pure-source KernelSU preinit LZ4KDS + SDDC ZRAM module for Ace 5 Pro (ColorOS 15–17)",
        "desc_zh": "Ace 5 Pro 独立纯开源 LZ4KDS + SDDC 内存压缩模块（与梦华萤律内置方案二选一）",
        "stacks": [
            ("C (Kernel)", "#eab308"),
            ("KernelSU", "#14b8a6"),
            ("Shell", "#22c55e"),
            ("CI", "#38bdf8"),
        ],
        "fallback_ver": "v1.1.2",
        "fallback_dl": 20,
    },
    {
        "slug": "tb710fu-magicos10-gpp-enhance",
        "repo": "tb710fu-magicos10-gpp-enhance",
        "theme": "tb710_apple",
        "title": "tb710fu-magicos10-gpp-enhance",
        "tag_pill": "平板画质 · HDR",
        "desc_en": "Systemless Qualcomm G-FRC interpolation, GLES 3.2 SGSR upscaling & FP32 HDR for Xiaoxin Pad Pro GT",
        "desc_zh": "联想小新平板 Pro GT（TB710FU / MagicOS 10）原生超分、插帧与 HDR/VPP 视效增强模块",
        "stacks": [
            ("C / NDK", "#64748b"),
            ("GLES 3.2", "#0071e3"),
            ("Java", "#f59e0b"),
            ("KernelSU", "#30d158"),
        ],
        "fallback_ver": "v1.2.0",
        "fallback_dl": 9,
    },
    {
        "slug": "lol-blue-essence-shop",
        "repo": "lol-blue-essence-shop",
        "theme": "lol_hextech",
        "title": "lol-blue-essence-shop",
        "tag_pill": "海克斯蓝粹 · 桌面工具",
        "desc_en": "Portable Windows helper for LoL CN Blue Essence Emporium batch shopping & loot-box opening",
        "desc_zh": "英雄联盟国服蓝色精粹商店批量购买与神秘盲盒一键开箱工具（道聚城 + LCU 双通道）",
        "stacks": [
            ("Python", "#3b82f6"),
            ("PySide6", "#10b981"),
            ("LCU API", "#ef4444"),
            ("Windows", "#0ea5e9"),
        ],
        "fallback_ver": "v2.8.5",
        "fallback_dl": 134,
    },
]


def est_px(text: str, font_size: float) -> float:
    """Generous glyph width estimate safe for wide / stylized custom system fonts."""
    w = 0.0
    for ch in text:
        code = ord(ch)
        if code > 0x2E7F:
            w += 1.08
        elif ch in " ilI.,:;!'|/·":
            w += 0.44
        elif ch in "()-_+=<>":
            w += 0.54
        elif ch in "MW@#%&":
            w += 0.92
        elif ch.isupper():
            w += 0.80
        else:
            w += 0.75
    return w * font_size


def fmt_downloads(n: int) -> str:
    if n >= 1000:
        return f"{n / 1000:.1f}k ↓"
    return f"{n} ↓"


def fetch_release_stats(repo: str, token: str | None) -> tuple[str | None, int | None]:
    url = f"https://api.github.com/repos/{OWNER}/{repo}/releases?per_page=100"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "menghua-profile-card-renderer",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        print(f"[warn] failed to fetch {repo}: {exc}", file=sys.stderr)
        return None, None
    if not isinstance(data, list) or not data:
        return None, 0
    latest = str(data[0].get("tag_name") or "").strip() or None
    total_dl = 0
    for rel in data:
        for asset in rel.get("assets") or []:
            total_dl += int(asset.get("download_count") or 0)
    return latest, total_dl


def render_profile_hero(mode: str) -> str:
    """Top nested hero card: preserves original banner + embedded glass intro & stack sub-card."""
    dark = mode == "dark"
    pid = f"hero_{mode[0]}_"
    if not dark:
        bg_stops = '<stop offset="0" stop-color="#ecfdf5"/><stop offset="0.52" stop-color="#f0f9ff"/><stop offset="1" stop-color="#fefce8"/>'
        stroke = "#99f6e4"
        g1, g2 = ("#2dd4bf", "0.22"), ("#fde68a", "0.24")
        w1, w2, core = "#14b8a6", "#0284c7", "#f59e0b"
        arc1, arc2 = "#0d9488", "#f59e0b"
        title_fg, sub_fg = "#0f172a", "#334155"
        cap_bg, cap_stroke, cap_fg = "#ffffff", "#99f6e4", "#0f766e"
        inner_bg, inner_op, inner_stroke = "#ffffff", "0.78", "#99f6e4"
        div_stroke = "#ccfbf1"
        en_fg, zh_fg = "#334155", "#475569"
        st_bg, st_stroke, st_fg = "#ffffff", "#cbd5e1", "#1e293b"
        wm_op, fg_op = "0.11", "0.88"
    else:
        bg_stops = '<stop offset="0" stop-color="#081226"/><stop offset="0.55" stop-color="#0d213a"/><stop offset="1" stop-color="#0b2a34"/>'
        stroke = "#1e4e68"
        g1, g2 = ("#14b8a6", "0.22"), ("#f59e0b", "0.22")
        w1, w2, core = "#5eead4", "#38bdf8", "#fbbf24"
        arc1, arc2 = "#5eead4", "#fbbf24"
        title_fg, sub_fg = "#f8fafc", "#cbd5e1"
        cap_bg, cap_stroke, cap_fg = "#0f2942", "#235a78", "#99f6e4"
        inner_bg, inner_op, inner_stroke = "#0b2238", "0.80", "#1f4f6e"
        div_stroke = "#193e59"
        en_fg, zh_fg = "#cbd5e1", "#94a3b8"
        st_bg, st_stroke, st_fg = "#0f2942", "#235272", "#e2e8f0"
        wm_op, fg_op = "0.14", "0.94"

    # Capability pills (preserving original 4 pills with comfortable padding)
    cap_pills = [
        "梦华萤律 · 欧加系控充",
        "Rust + 5-KMI 内核钩子",
        "萤律 DTBO · ZRAM 侧载",
        "TB710FU & PC 工具",
    ]
    cap_parts: list[str] = []
    cx = 40.0
    for txt in cap_pills:
        pw = max(124.0, est_px(txt, 11.4) + 22.0)
        esc = html.escape(txt)
        cap_parts.append(
            f'    <rect x="{cx:.1f}" y="114" width="{pw:.1f}" height="28" rx="14" '
            f'fill="{cap_bg}" fill-opacity="0.86" stroke="{cap_stroke}" stroke-width="1.1"/>\n'
            f'    <text x="{cx + pw / 2:.1f}" y="132" text-anchor="middle" fill="{cap_fg}">{esc}</text>'
        )
        cx += pw + 9.0
    caps_xml = "\n".join(cap_parts)

    # Embedded sub-card tech stack pills (6 pills inside glass sub-card)
    st_parts: list[str] = []
    sx = 46.0
    for label, dot in HERO_STACKS:
        pw = max(62.0, est_px(label, 11.2) + 32.0)
        esc = html.escape(label)
        st_parts.append(
            f'    <rect x="{sx:.1f}" y="251" width="{pw:.1f}" height="24" rx="12" '
            f'fill="{st_bg}" fill-opacity="0.92" stroke="{st_stroke}" stroke-width="1"/>\n'
            f'    <circle cx="{sx + 12:.1f}" cy="263" r="3.4" fill="{dot}"/>\n'
            f'    <text x="{sx + 21:.1f}" y="267" fill="{st_fg}">{esc}</text>'
        )
        sx += pw + 8.0
    stacks_xml = "\n".join(st_parts)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="310" viewBox="0 0 880 310" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="880" y2="310" gradientUnits="userSpaceOnUse">{bg_stops}</linearGradient>
    <radialGradient id="{pid}g1" cx="720" cy="88" r="230" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g1[0]}" stop-opacity="{g1[1]}"/>
      <stop offset="1" stop-color="{g1[0]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}g2" cx="810" cy="36" r="170" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g2[0]}" stop-opacity="{g2[1]}"/>
      <stop offset="1" stop-color="{g2[0]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>

  <!-- Outer hero card -->
  <rect x="1" y="1" width="878" height="308" rx="24" fill="url(#{pid}bg)" stroke="{stroke}" stroke-width="1.5"/>
  <rect x="1" y="1" width="878" height="308" rx="24" fill="url(#{pid}g1)"/>
  <rect x="1" y="1" width="878" height="308" rx="24" fill="url(#{pid}g2)"/>

  <!-- Subtle aurora orbit arcs & watermark -->
  <path d="M 560,180 C 615,82 720,34 868,42" stroke="{arc1}" stroke-opacity="0.18" stroke-width="1.5" stroke-dasharray="5 5"/>
  <path d="M 605,184 C 660,108 748,70 872,82" stroke="{arc2}" stroke-opacity="0.22" stroke-width="1.2"/>
  <g transform="translate(650, -30) scale(0.62)" opacity="{wm_op}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>

  <!-- Crisp foreground Firefly emblem on top-right -->
  <g transform="translate(718, 22) scale(0.30)" opacity="{fg_op}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>
  <circle cx="702" cy="48" r="2.5" fill="{core}" fill-opacity="0.72"/>
  <circle cx="846" cy="122" r="2.2" fill="{w1}" fill-opacity="0.72"/>
  <circle cx="680" cy="126" r="1.8" fill="{w2}" fill-opacity="0.58"/>

  <!-- Preserved top banner typography & 4 capability pills -->
  <text x="40" y="56" fill="{title_fg}" font-family="{FONT_STACK}" font-size="26" font-weight="700" letter-spacing="0.3">梦华 · Menghua-ovo</text>
  <text x="40" y="88" fill="{sub_fg}" font-family="{FONT_STACK}" font-size="14" font-weight="400">Android Root 模块与 Windows 工具开发者 ｜ 代表作：梦华萤律（Menghua Tempo）</text>
  <g font-family="{FONT_STACK}" font-size="11.4" font-weight="600">
{caps_xml}
  </g>

  <!-- Embedded glass sub-card (大卡套小卡: bilingual bio + tech stack pills) -->
  <rect x="26" y="162" width="828" height="128" rx="18" fill="{inner_bg}" fill-opacity="{inner_op}" stroke="{inner_stroke}" stroke-width="1.2"/>
  <text x="46" y="191" fill="{en_fg}" font-family="{FONT_STACK}" font-size="11.8" font-weight="400">Independent Android low-level developer &amp; Windows utility maker — OPLUS/OnePlus charging, kernel modules, DTBO &amp; graphics.</text>
  <text x="46" y="214" fill="{zh_fg}" font-family="{FONT_STACK}" font-size="12.2" font-weight="400">独立 Android 底层模块与 Windows 桌面小工具作者，专注欧加 / 一加恒压控充、Linux 内核模块、DTBO 硬件调校与高通图形管线增强。</text>
  <line x1="46" y1="234" x2="834" y2="234" stroke="{div_stroke}" stroke-width="1.1"/>
  <g font-family="{FONT_STACK}" font-size="11.2" font-weight="600">
{stacks_xml}
  </g>
</svg>
"""


def render_section_pill(sec: dict[str, Any], mode: str) -> str:
    """Section heading pill matching tempo-eco-badge aesthetic (rounded gradient capsule + icon + dot)."""
    dark = mode == "dark"
    pid = f"sec_{sec['slug']}_{mode[0]}_"
    is_cool = sec["style"] == "cool"
    if not dark:
        if not is_cool:
            s0, s1 = "#ecfdf5", "#fefce8"
            stroke, fg, dot = "#99f6e4", "#0f766e", "#f59e0b"
            w1, w2, core = "#0d9488", "#0284c7", "#f59e0b"
        else:
            s0, s1 = "#eff6ff", "#fefce8"
            stroke, fg, dot = "#93c5fd", "#0369a1", "#f59e0b"
            w1, w2, core = "#0284c7", "#38bdf8", "#f59e0b"
    else:
        if not is_cool:
            s0, s1 = "#0d2238", "#112f38"
            stroke, fg, dot = "#1e4e68", "#99f6e4", "#fbbf24"
            w1, w2, core = "#5eead4", "#38bdf8", "#fbbf24"
        else:
            s0, s1 = "#0b1e36", "#13293d"
            stroke, fg, dot = "#1f496e", "#7dd3fc", "#fbbf24"
            w1, w2, core = "#38bdf8", "#60a5fa", "#fbbf24"

    text = sec["text"]
    esc = html.escape(text)
    width = int(round(max(240.0, est_px(text, 12.2) + 76.0)))
    height = 32
    rx = height / 2.0

    if sec["icon"] == "wing":
        icon_xml = f"""  <g transform="translate(13, 5.2) scale(0.053)">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
    else:
        icon_xml = f"""  <polygon points="22,8.5 29.5,16 22,23.5 14.5,16" fill="url(#{pid}wg)" stroke="{core}" stroke-width="1.2" stroke-linejoin="round"/>
  <polygon points="22,12 25.5,16 22,20 18.5,16" fill="#ffffff" fill-opacity="0.4"/>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="{width}" y2="{height}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{s0}"/><stop offset="1" stop-color="{s1}"/>
    </linearGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>
  <rect x="0.75" y="0.75" width="{width - 1.5:.2f}" height="{height - 1.5:.2f}" rx="{rx - 0.75:.2f}" fill="url(#{pid}bg)" stroke="{stroke}" stroke-width="1.25"/>
{icon_xml}
  <text x="41" y="20.4" fill="{fg}" font-family="{FONT_STACK}" font-size="12.2" font-weight="600" letter-spacing="0.2">{esc}</text>
  <circle cx="{width - 15}" cy="{height / 2:.1f}" r="2.7" fill="{dot}"/>
</svg>
"""


def theme_palette(theme: str, mode: str) -> dict[str, Any]:
    dark = mode == "dark"
    if theme == "tempo":
        if not dark:
            return {
                "bg_stops": [("#ecfdf5", "0"), ("#f0f9ff", "0.52"), ("#fefce8", "1")],
                "glow1": ("#2dd4bf", "0.20"),
                "glow2": ("#fde68a", "0.22"),
                "stroke": "#99f6e4",
                "stroke_w": "1.35",
                "shadow": None,
                "title": "#0f172a",
                "desc_en": "#334155",
                "desc_zh": "#475569",
                "tag_bg": "#ffffff",
                "tag_op": "0.88",
                "tag_stroke": "#99f6e4",
                "tag_fg": "#0f766e",
                "ver_bg": "#0f9d8a",
                "ver_stroke": "#0f9d8a",
                "ver_fg": "#ffffff",
                "dl_bg": "#ffffff",
                "dl_op": "0.88",
                "dl_stroke": "#a7f3d0",
                "dl_fg": "#047857",
                "stack_bg": "#ffffff",
                "stack_op": "0.86",
                "stack_stroke": "#cbd5e1",
                "stack_fg": "#334155",
                "hint_fg": "#0f766e",
                "icon_bg": "#ffffff",
                "icon_stroke": "#99f6e4",
            }
        return {
            "bg_stops": [("#081226", "0"), ("#0d213a", "0.55"), ("#0b2a34", "1")],
            "glow1": ("#14b8a6", "0.22"),
            "glow2": ("#f59e0b", "0.18"),
            "stroke": "#1e4e68",
            "stroke_w": "1.35",
            "shadow": None,
            "title": "#f8fafc",
            "desc_en": "#cbd5e1",
            "desc_zh": "#94a3b8",
            "tag_bg": "#0f2942",
            "tag_op": "0.90",
            "tag_stroke": "#235a78",
            "tag_fg": "#99f6e4",
            "ver_bg": "#0f9d8a",
            "ver_stroke": "#2dd4bf",
            "ver_fg": "#ffffff",
            "dl_bg": "#0f2942",
            "dl_op": "0.90",
            "dl_stroke": "#1e4e68",
            "dl_fg": "#5eead4",
            "stack_bg": "#0f243b",
            "stack_op": "0.90",
            "stack_stroke": "#1e3a5f",
            "stack_fg": "#cbd5e1",
            "hint_fg": "#5eead4",
            "icon_bg": "#0c2238",
            "icon_stroke": "#235a78",
        }

    if theme == "dtbo_manga":
        if not dark:
            return {
                "bg_stops": [("#f8f7f2", "0"), ("#f6f5ef", "0.55"), ("#f1efe6", "1")],
                "glow1": ("#e11d48", "0.06"),
                "glow2": ("#18191e", "0.03"),
                "stroke": "#18191e",
                "stroke_w": "1.8",
                "shadow": "#18191e",
                "title": "#141519",
                "desc_en": "#2c2f38",
                "desc_zh": "#4b4f5c",
                "tag_bg": "#ffffff",
                "tag_op": "1",
                "tag_stroke": "#18191e",
                "tag_fg": "#e11d48",
                "ver_bg": "#18191e",
                "ver_stroke": "#18191e",
                "ver_fg": "#ffffff",
                "dl_bg": "#ffffff",
                "dl_op": "1",
                "dl_stroke": "#18191e",
                "dl_fg": "#141519",
                "stack_bg": "#ffffff",
                "stack_op": "1",
                "stack_stroke": "#18191e",
                "stack_fg": "#141519",
                "hint_fg": "#e11d48",
                "icon_bg": "#faf8f2",
                "icon_stroke": "#18191e",
            }
        return {
            "bg_stops": [("#14151b", "0"), ("#101115", "0.55"), ("#181a22", "1")],
            "glow1": ("#fb4b6b", "0.14"),
            "glow2": ("#ffffff", "0.03"),
            "stroke": "#424656",
            "stroke_w": "1.6",
            "shadow": "#050608",
            "title": "#f4f5f9",
            "desc_en": "#cbd0dc",
            "desc_zh": "#9399aa",
            "tag_bg": "#1e2028",
            "tag_op": "1",
            "tag_stroke": "#fb4b6b",
            "tag_fg": "#fb4b6b",
            "ver_bg": "#f1f2f6",
            "ver_stroke": "#f1f2f6",
            "ver_fg": "#121317",
            "dl_bg": "#1e2028",
            "dl_op": "1",
            "dl_stroke": "#424656",
            "dl_fg": "#e5e7ef",
            "stack_bg": "#1c1e26",
            "stack_op": "1",
            "stack_stroke": "#393d4c",
            "stack_fg": "#e2e5ee",
            "hint_fg": "#fb4b6b",
            "icon_bg": "#181a20",
            "icon_stroke": "#52576b",
        }

    if theme == "lz4kds_chip":
        if not dark:
            return {
                "bg_stops": [("#eff6ff", "0"), ("#e0f2fe", "0.55"), ("#f0fdfa", "1")],
                "glow1": ("#0ea5e9", "0.16"),
                "glow2": ("#2dd4bf", "0.16"),
                "stroke": "#7dd3fc",
                "stroke_w": "1.35",
                "shadow": None,
                "title": "#0c2238",
                "desc_en": "#1e3a5f",
                "desc_zh": "#3b5b7a",
                "tag_bg": "#ffffff",
                "tag_op": "0.88",
                "tag_stroke": "#7dd3fc",
                "tag_fg": "#0369a1",
                "ver_bg": "#0284c7",
                "ver_stroke": "#0284c7",
                "ver_fg": "#ffffff",
                "dl_bg": "#ffffff",
                "dl_op": "0.88",
                "dl_stroke": "#bae6fd",
                "dl_fg": "#0369a1",
                "stack_bg": "#ffffff",
                "stack_op": "0.88",
                "stack_stroke": "#bae6fd",
                "stack_fg": "#0f2942",
                "hint_fg": "#0284c7",
                "icon_bg": "#0b2238",
                "icon_stroke": "#38bdf8",
            }
        return {
            "bg_stops": [("#061224", "0"), ("#0b2238", "0.55"), ("#14374c", "1")],
            "glow1": ("#38bdf8", "0.20"),
            "glow2": ("#5eead4", "0.16"),
            "stroke": "#1f4f6e",
            "stroke_w": "1.35",
            "shadow": None,
            "title": "#f0f9ff",
            "desc_en": "#bae6fd",
            "desc_zh": "#8ec5e0",
            "tag_bg": "#0a253d",
            "tag_op": "0.92",
            "tag_stroke": "#29698f",
            "tag_fg": "#7dd3fc",
            "ver_bg": "#0284c7",
            "ver_stroke": "#38bdf8",
            "ver_fg": "#ffffff",
            "dl_bg": "#0a253d",
            "dl_op": "0.92",
            "dl_stroke": "#225a7c",
            "dl_fg": "#99f6e4",
            "stack_bg": "#0a2035",
            "stack_op": "0.92",
            "stack_stroke": "#1d4a68",
            "stack_fg": "#e0f2fe",
            "hint_fg": "#38bdf8",
            "icon_bg": "#081c2f",
            "icon_stroke": "#38bdf8",
        }

    if theme == "tb710_apple":
        if not dark:
            return {
                "bg_stops": [("#ffffff", "0"), ("#f5f5f7", "0.55"), ("#eef4ff", "1")],
                "glow1": ("#0071e3", "0.11"),
                "glow2": ("#30d158", "0.09"),
                "stroke": "#d2d2d7",
                "stroke_w": "1.3",
                "shadow": None,
                "title": "#1d1d1f",
                "desc_en": "#424245",
                "desc_zh": "#6e6e73",
                "tag_bg": "#ffffff",
                "tag_op": "0.92",
                "tag_stroke": "#bfdbfe",
                "tag_fg": "#0071e3",
                "ver_bg": "#0071e3",
                "ver_stroke": "#0071e3",
                "ver_fg": "#ffffff",
                "dl_bg": "#ffffff",
                "dl_op": "0.92",
                "dl_stroke": "#d2d2d7",
                "dl_fg": "#1d1d1f",
                "stack_bg": "#ffffff",
                "stack_op": "0.92",
                "stack_stroke": "#d2d2d7",
                "stack_fg": "#1d1d1f",
                "hint_fg": "#0071e3",
                "icon_bg": "#ffffff",
                "icon_stroke": "#d2d2d7",
            }
        return {
            "bg_stops": [("#0c0c0f", "0"), ("#121216", "0.55"), ("#151924", "1")],
            "glow1": ("#0a84ff", "0.17"),
            "glow2": ("#30d158", "0.10"),
            "stroke": "#2c2c34",
            "stroke_w": "1.3",
            "shadow": None,
            "title": "#f5f5f7",
            "desc_en": "#c7c7cc",
            "desc_zh": "#8e8e93",
            "tag_bg": "#1a1f2e",
            "tag_op": "0.92",
            "tag_stroke": "#1e40af",
            "tag_fg": "#60a5fa",
            "ver_bg": "#0a84ff",
            "ver_stroke": "#38bdf8",
            "ver_fg": "#ffffff",
            "dl_bg": "#1c1c21",
            "dl_op": "0.95",
            "dl_stroke": "#2c2c34",
            "dl_fg": "#d1d1d6",
            "stack_bg": "#18181d",
            "stack_op": "0.95",
            "stack_stroke": "#2c2c34",
            "stack_fg": "#e5e5ea",
            "hint_fg": "#0a84ff",
            "icon_bg": "#18181f",
            "icon_stroke": "#2c2c36",
        }

    # lol_hextech
    if not dark:
        return {
            "bg_stops": [("#eff6ff", "0"), ("#e0f2fe", "0.52"), ("#fefce8", "1")],
            "glow1": ("#0284c7", "0.15"),
            "glow2": ("#f59e0b", "0.18"),
            "stroke": "#93c5fd",
            "stroke_w": "1.35",
            "shadow": None,
            "title": "#0c2340",
            "desc_en": "#1e3a5f",
            "desc_zh": "#475569",
            "tag_bg": "#ffffff",
            "tag_op": "0.88",
            "tag_stroke": "#fcd34d",
            "tag_fg": "#b45309",
            "ver_bg": "#0369a1",
            "ver_stroke": "#0369a1",
            "ver_fg": "#ffffff",
            "dl_bg": "#ffffff",
            "dl_op": "0.88",
            "dl_stroke": "#bae6fd",
            "dl_fg": "#0369a1",
            "stack_bg": "#ffffff",
            "stack_op": "0.88",
            "stack_stroke": "#bfdbfe",
            "stack_fg": "#1e3a5f",
            "hint_fg": "#0369a1",
            "icon_bg": "#ffffff",
            "icon_stroke": "#93c5fd",
        }
    return {
        "bg_stops": [("#071426", "0"), ("#0c2340", "0.55"), ("#162a3a", "1")],
        "glow1": ("#38bdf8", "0.20"),
        "glow2": ("#fbbf24", "0.18"),
        "stroke": "#1f496e",
        "stroke_w": "1.35",
        "shadow": None,
        "title": "#f8fafc",
        "desc_en": "#cbd5e1",
        "desc_zh": "#94a3b8",
        "tag_bg": "#1a2538",
        "tag_op": "0.92",
        "tag_stroke": "#b45309",
        "tag_fg": "#fcd34d",
        "ver_bg": "#0284c7",
        "ver_stroke": "#38bdf8",
        "ver_fg": "#ffffff",
        "dl_bg": "#0f2942",
        "dl_op": "0.90",
        "dl_stroke": "#1f496e",
        "dl_fg": "#7dd3fc",
        "stack_bg": "#0e2238",
        "stack_op": "0.92",
        "stack_stroke": "#1e3a5f",
        "stack_fg": "#e2e8f0",
        "hint_fg": "#fbbf24",
        "icon_bg": "#0a1e34",
        "icon_stroke": "#295e8a",
    }


def render_theme_decor_and_icon(
    theme: str, mode: str, pid: str, pal: dict[str, Any]
) -> tuple[str, str, str]:
    dark = mode == "dark"

    if theme == "tempo":
        w1, w2 = ("#5eead4", "#38bdf8") if dark else ("#14b8a6", "#0284c7")
        core = "#fbbf24" if dark else "#f59e0b"
        arc1 = "#5eead4" if dark else "#0d9488"
        arc2 = "#fbbf24" if dark else "#f59e0b"
        extra_defs = f"""
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>"""
        decor = f"""
  <path d="M 620,130 C 675,64 755,30 868,38" stroke="{arc1}" stroke-opacity="0.18" stroke-width="1.4" stroke-dasharray="5 5"/>
  <path d="M 660,130 C 712,82 778,56 870,66" stroke="{arc2}" stroke-opacity="0.20" stroke-width="1.1"/>
  <g transform="translate(722, -6) scale(0.36)" opacity="{0.14 if dark else 0.12}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        icon = f"""
  <rect x="22" y="24" width="52" height="52" rx="15" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.3"/>
  <g transform="translate(26.5, 29) scale(0.103)">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        return extra_defs, decor, icon

    if theme == "dtbo_manga":
        dot_color = "#ffffff" if dark else "#141519"
        dot_op = "0.065" if dark else "0.075"
        wing_fill = "#e5e7ef" if dark else "#18191e"
        core = "#fb4b6b" if dark else "#e11d48"
        extra_defs = f"""
    <pattern id="{pid}dots" width="12" height="12" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="1.15" fill="{dot_color}" fill-opacity="{dot_op}"/>
      <circle cx="9" cy="9" r="1.15" fill="{dot_color}" fill-opacity="{dot_op}"/>
    </pattern>"""
        decor = f"""
  <rect x="1.5" y="1.5" width="873" height="125" rx="18" fill="url(#{pid}dots)"/>
  <g stroke="{wing_fill}" stroke-opacity="{0.11 if dark else 0.08}" stroke-width="1.2">
    <line x1="780" y1="64" x2="868" y2="12"/><line x1="786" y1="68" x2="870" y2="44"/>
    <line x1="786" y1="74" x2="870" y2="96"/><line x1="774" y1="80" x2="854" y2="124"/>
  </g>
  <g transform="translate(722, -4) scale(0.35)" opacity="{0.14 if dark else 0.10}">
    <path fill="{wing_fill}" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        icon = f"""
  <rect x="24" y="26" width="52" height="52" rx="14" fill="{'#060709' if dark else '#18191e'}"/>
  <rect x="22" y="24" width="52" height="52" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.8"/>
  <rect x="23" y="25" width="50" height="50" rx="13" fill="url(#{pid}dots)"/>
  <g transform="translate(26.5, 29) scale(0.103)">
    <path fill="{wing_fill}" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        return extra_defs, decor, icon

    if theme == "lz4kds_chip":
        pin = "#5eead4" if dark else "#0284c7"
        line = "#38bdf8" if dark else "#0ea5e9"
        core = "#fbbf24" if dark else "#f59e0b"
        extra_defs = f"""
    <linearGradient id="{pid}wg" x1="60" y1="110" x2="430" y2="390" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ecfeff"/><stop offset="0.5" stop-color="#5eead4"/><stop offset="1" stop-color="#0ea5e9"/>
    </linearGradient>"""
        decor = f"""
  <rect x="726" y="18" width="124" height="96" rx="18" stroke="{line}" stroke-opacity="{0.22 if dark else 0.20}" stroke-width="1.3" stroke-dasharray="6 4"/>
  <g stroke="{pin}" stroke-opacity="{0.28 if dark else 0.24}" stroke-width="2" stroke-linecap="round">
    <line x1="758" y1="8" x2="758" y2="16"/><line x1="788" y1="8" x2="788" y2="16"/><line x1="818" y1="8" x2="818" y2="16"/>
    <line x1="758" y1="116" x2="758" y2="124"/><line x1="788" y1="116" x2="788" y2="124"/><line x1="818" y1="116" x2="818" y2="124"/>
    <line x1="714" y1="44" x2="724" y2="44"/><line x1="714" y1="66" x2="724" y2="66"/><line x1="714" y1="88" x2="724" y2="88"/>
    <line x1="852" y1="44" x2="862" y2="44"/><line x1="852" y1="66" x2="862" y2="66"/><line x1="852" y1="88" x2="862" y2="88"/>
  </g>
  <g transform="translate(724, 2) scale(0.31)" opacity="{0.14 if dark else 0.13}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        icon = f"""
  <rect x="22" y="24" width="52" height="52" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.4"/>
  <rect x="29" y="31" width="38" height="38" rx="8" stroke="#38bdf8" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="4 2.5"/>
  <g transform="translate(28, 30.5) scale(0.095)">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        return extra_defs, decor, icon

    if theme == "tb710_apple":
        acc = "#0a84ff" if dark else "#0071e3"
        extra_defs = f"""
    <linearGradient id="{pid}hdr" x1="22" y1="24" x2="74" y2="76" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{acc}"/><stop offset="0.55" stop-color="#30d158"/><stop offset="1" stop-color="#ff9f0a"/>
    </linearGradient>"""
        decor = f"""
  <g stroke="{acc}" stroke-opacity="{0.15 if dark else 0.10}" stroke-width="1.1">
    <rect x="742" y="24" width="104" height="72" rx="12"/>
    <rect x="752" y="34" width="84" height="52" rx="8" stroke-dasharray="4 4"/>
    <line x1="742" y1="60" x2="846" y2="60" stroke-opacity="{0.10 if dark else 0.08}"/>
    <line x1="794" y1="24" x2="794" y2="96" stroke-opacity="{0.10 if dark else 0.08}"/>
  </g>
  <circle cx="830" cy="36" r="24" fill="#ff9f0a" fill-opacity="{0.08 if dark else 0.07}"/>"""
        icon = f"""
  <rect x="22" y="24" width="52" height="52" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.3"/>
  <rect x="31" y="35" width="34" height="24" rx="5" stroke="url(#{pid}hdr)" stroke-width="2.2"/>
  <path d="M 38 64 H 58" stroke="{acc}" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 41 47 L 46 42 L 51 47 L 56 41" stroke="url(#{pid}hdr)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>"""
        return extra_defs, decor, icon

    # lol_hextech
    blue = "#38bdf8" if dark else "#0284c7"
    gold = "#fbbf24" if dark else "#d97706"
    extra_defs = f"""
    <linearGradient id="{pid}gem" x1="34" y1="30" x2="62" y2="70" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#e0f2fe"/><stop offset="0.45" stop-color="#38bdf8"/><stop offset="1" stop-color="#0284c7"/>
    </linearGradient>"""
    decor = f"""
  <g stroke="{gold}" stroke-opacity="{0.22 if dark else 0.20}" stroke-width="1.2">
    <polygon points="802,16 846,66 802,116 758,66"/>
    <polygon points="802,28 834,66 802,104 770,66" stroke="{blue}" stroke-opacity="{0.26 if dark else 0.22}"/>
  </g>
  <polygon points="802,42 820,66 802,90 784,66" fill="url(#{pid}gem)" fill-opacity="{0.18 if dark else 0.16}"/>"""
    icon = f"""
  <rect x="22" y="24" width="52" height="52" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.4"/>
  <polygon points="48,31 61,50 48,69 35,50" fill="url(#{pid}gem)" stroke="{gold}" stroke-width="1.5" stroke-linejoin="round"/>
  <polygon points="48,37 54,50 48,63 42,50" fill="#ffffff" fill-opacity="0.35"/>"""
    return extra_defs, decor, icon


def render_project_card(proj: dict[str, Any], ver: str, downloads: int, mode: str) -> str:
    theme = proj["theme"]
    pal = theme_palette(theme, mode)
    pid = f"{proj['slug'].replace('-', '_')}_{mode[0]}_"
    extra_defs, decor, icon = render_theme_decor_and_icon(theme, mode, pid, pal)

    is_manga = pal["shadow"] is not None
    w, h = 880, 132
    rx, ry = (1, 1)
    rw, rh = (874, 126) if is_manga else (878, 130)
    corner = 18 if is_manga else 20

    shadow_rect = (
        f'  <rect x="5" y="5" width="{rw}" height="{rh}" rx="{corner}" fill="{pal["shadow"]}"/>\n'
        if is_manga
        else ""
    )

    stops_xml = "".join(
        f'<stop offset="{off}" stop-color="{col}"/>' for col, off in pal["bg_stops"]
    )

    title_text = html.escape(proj["title"])
    tag_text = html.escape(proj["tag_pill"])
    desc_en = html.escape(proj["desc_en"])
    desc_zh = html.escape(proj["desc_zh"])
    ver_text = html.escape(ver)
    dl_text = html.escape(fmt_downloads(downloads))

    # Right-aligned version & downloads pills (generous width for wide fonts)
    right_edge = 854.0 if is_manga else 858.0
    dl_w = max(66.0, est_px(fmt_downloads(downloads), 11.0) + 22.0)
    ver_w = max(62.0, est_px(ver, 11.0) + 22.0)
    dl_x = right_edge - dl_w
    ver_x = dl_x - 8.0 - ver_w

    # Left title + well-spaced tag pill (clamped so it never collides with right pills)
    title_x = 90.0
    title_size = 17.5 if len(proj["title"]) > 24 else 18.0
    title_w = est_px(proj["title"], title_size)
    tag_w = max(108.0, est_px(proj["tag_pill"], 11.0) + 26.0)
    tag_x = min(title_x + title_w + 18.0, ver_x - 14.0 - tag_w)

    # Bottom stack pills with generous padding for wide custom fonts
    stack_parts: list[str] = []
    sx = 90.0
    for label, dot_color in proj["stacks"]:
        pw = max(60.0, est_px(label, 11.0) + 32.0)
        esc_label = html.escape(label)
        stack_parts.append(
            f'    <rect x="{sx:.1f}" y="99" width="{pw:.1f}" height="22" rx="11" '
            f'fill="{pal["stack_bg"]}" fill-opacity="{pal["stack_op"]}" '
            f'stroke="{pal["stack_stroke"]}" stroke-width="1"/>\n'
            f'    <circle cx="{sx + 11.5:.1f}" cy="110" r="3.2" fill="{dot_color}"/>\n'
            f'    <text x="{sx + 20.5:.1f}" y="113.8" fill="{pal["stack_fg"]}">{esc_label}</text>'
        )
        sx += pw + 8.0
    stacks_xml = "\n".join(stack_parts)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">{stops_xml}</linearGradient>
    <radialGradient id="{pid}g1" cx="760" cy="40" r="220" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{pal['glow1'][0]}" stop-opacity="{pal['glow1'][1]}"/>
      <stop offset="1" stop-color="{pal['glow1'][0]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}g2" cx="120" cy="120" r="180" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{pal['glow2'][0]}" stop-opacity="{pal['glow2'][1]}"/>
      <stop offset="1" stop-color="{pal['glow2'][0]}" stop-opacity="0"/>
    </radialGradient>{extra_defs}
  </defs>
{shadow_rect}  <rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="{corner}" fill="url(#{pid}bg)" stroke="{pal['stroke']}" stroke-width="{pal['stroke_w']}"/>
  <rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="{corner}" fill="url(#{pid}g1)"/>
  <rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="{corner}" fill="url(#{pid}g2)"/>
{decor}
{icon}

  <!-- Title & category pill -->
  <text x="{title_x:.0f}" y="42" fill="{pal['title']}" font-family="{FONT_STACK}" font-size="{title_size}" font-weight="700" letter-spacing="0.15">{title_text}</text>
  <rect x="{tag_x:.1f}" y="24.5" width="{tag_w:.1f}" height="22" rx="11" fill="{pal['tag_bg']}" fill-opacity="{pal['tag_op']}" stroke="{pal['tag_stroke']}" stroke-width="1.1"/>
  <text x="{tag_x + tag_w / 2:.1f}" y="39.3" text-anchor="middle" fill="{pal['tag_fg']}" font-family="{FONT_STACK}" font-size="11" font-weight="600">{tag_text}</text>

  <!-- Right-top release & download pills -->
  <rect x="{ver_x:.1f}" y="24" width="{ver_w:.1f}" height="22" rx="11" fill="{pal['ver_bg']}" stroke="{pal['ver_stroke']}" stroke-width="1"/>
  <text x="{ver_x + ver_w / 2:.1f}" y="38.8" text-anchor="middle" fill="{pal['ver_fg']}" font-family="{MONO_STACK}" font-size="11" font-weight="700">{ver_text}</text>
  <rect x="{dl_x:.1f}" y="24" width="{dl_w:.1f}" height="22" rx="11" fill="{pal['dl_bg']}" fill-opacity="{pal['dl_op']}" stroke="{pal['dl_stroke']}" stroke-width="1"/>
  <text x="{dl_x + dl_w / 2:.1f}" y="38.8" text-anchor="middle" fill="{pal['dl_fg']}" font-family="{MONO_STACK}" font-size="11" font-weight="600">{dl_text}</text>

  <!-- Bilingual description -->
  <text x="{title_x:.0f}" y="66.5" fill="{pal['desc_en']}" font-family="{FONT_STACK}" font-size="11.8" font-weight="400">{desc_en}</text>
  <text x="{title_x:.0f}" y="86.5" fill="{pal['desc_zh']}" font-family="{FONT_STACK}" font-size="12.2" font-weight="400">{desc_zh}</text>

  <!-- Tech stack pills -->
  <g font-family="{FONT_STACK}" font-size="11" font-weight="600">
{stacks_xml}
  </g>

  <text x="{right_edge:.1f}" y="114" text-anchor="end" fill="{pal['hint_fg']}" fill-opacity="0.82" font-family="{FONT_STACK}" font-size="11.2" font-weight="600">View Repo →</text>
</svg>
"""


def render_footer_card(mode: str) -> str:
    dark = mode == "dark"
    pid = f"footer_{mode[0]}_"
    if not dark:
        stops = '<stop offset="0" stop-color="#ecfdf5"/><stop offset="0.52" stop-color="#f0f9ff"/><stop offset="1" stop-color="#fefce8"/>'
        stroke = "#99f6e4"
        g1, g2 = ("#2dd4bf", "0.20"), ("#fde68a", "0.22")
        title, en_fg, zh_fg = "#0f172a", "#334155", "#475569"
        w1, w2, core = "#14b8a6", "#0284c7", "#f59e0b"
        pill_bg, pill_stroke, pill_fg = "#ffffff", "#99f6e4", "#0f766e"
    else:
        stops = '<stop offset="0" stop-color="#081226"/><stop offset="0.55" stop-color="#0d213a"/><stop offset="1" stop-color="#0b2a34"/>'
        stroke = "#1e4e68"
        g1, g2 = ("#14b8a6", "0.22"), ("#f59e0b", "0.18")
        title, en_fg, zh_fg = "#f8fafc", "#cbd5e1", "#94a3b8"
        w1, w2, core = "#5eead4", "#38bdf8", "#fbbf24"
        pill_bg, pill_stroke, pill_fg = "#0f2942", "#235a78", "#99f6e4"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="106" viewBox="0 0 880 106" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="880" y2="106" gradientUnits="userSpaceOnUse">{stops}</linearGradient>
    <radialGradient id="{pid}g1" cx="760" cy="52" r="210" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g1[0]}" stop-opacity="{g1[1]}"/>
      <stop offset="1" stop-color="{g1[0]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}g2" cx="120" cy="96" r="170" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g2[0]}" stop-opacity="{g2[1]}"/>
      <stop offset="1" stop-color="{g2[0]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="878" height="104" rx="20" fill="url(#{pid}bg)" stroke="{stroke}" stroke-width="1.35"/>
  <rect x="1" y="1" width="878" height="104" rx="20" fill="url(#{pid}g1)"/>
  <rect x="1" y="1" width="878" height="104" rx="20" fill="url(#{pid}g2)"/>
  <g transform="translate(744, -6) scale(0.30)" opacity="{0.18 if dark else 0.14}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>
  <text x="30" y="34" fill="{title}" font-family="{FONT_STACK}" font-size="16" font-weight="700">Contact &amp; Feedback · 交流与反馈</text>
  <rect x="342" y="17" width="184" height="22" rx="11" fill="{pill_bg}" fill-opacity="0.88" stroke="{pill_stroke}" stroke-width="1.1"/>
  <text x="434" y="31.5" text-anchor="middle" fill="{pill_fg}" font-family="{FONT_STACK}" font-size="11" font-weight="600">一键导出脱敏诊断包优先</text>
  <text x="30" y="61" fill="{en_fg}" font-family="{FONT_STACK}" font-size="11.5">For issues, include device model, OS/kernel build, version &amp; repro steps (attach diagnostic bundle for Menghua Tempo).</text>
  <text x="30" y="83" fill="{zh_fg}" font-family="{FONT_STACK}" font-size="12.2">提 Issue 反馈请附机型与系统版本、模块与 App 版本及复现步骤（梦华萤律可在诊断页一键导出脱敏诊断包）。</text>
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="Use fallback stats without GitHub API")
    args = parser.parse_args()

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

    for mode in ("light", "dark"):
        (assets_dir / f"profile-hero-{mode}.svg").write_text(
            render_profile_hero(mode), encoding="utf-8", newline="\n"
        )
    print("rendered profile-hero light/dark")

    for sec in SECTIONS:
        for mode in ("light", "dark"):
            (assets_dir / f"section-{sec['slug']}-{mode}.svg").write_text(
                render_section_pill(sec, mode), encoding="utf-8", newline="\n"
            )
    print(f"rendered {len(SECTIONS)} section pills light/dark")

    for proj in PROJECTS:
        ver = proj["fallback_ver"]
        dl = int(proj["fallback_dl"])
        if not args.offline:
            live_ver, live_dl = fetch_release_stats(proj["repo"], token)
            if live_ver:
                ver = live_ver
            if live_dl is not None:
                dl = live_dl
        for mode in ("light", "dark"):
            svg = render_project_card(proj, ver, dl, mode)
            out = assets_dir / f"card-{proj['slug']}-{mode}.svg"
            out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"rendered {proj['slug']}: {ver} / {dl} downloads")

    for mode in ("light", "dark"):
        out = assets_dir / f"footer-card-{mode}.svg"
        out.write_text(render_footer_card(mode), encoding="utf-8", newline="\n")
    print("rendered footer-card light/dark")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
