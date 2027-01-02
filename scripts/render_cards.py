#!/usr/bin/env python3
"""Render mobile-friendly light/dark SVG hero, section pills, project cards & footer for Menghua-ovo."""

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
    ("C / Kernel", "#eab308"),
    ("Android / Java", "#22c55e"),
    ("Python", "#3b82f6"),
    ("KernelSU", "#14b8a6"),
    ("WebUI", "#0ea5e9"),
]

SECTIONS: list[dict[str, Any]] = [
    {
        "slug": "featured",
        "text": "Featured · 精选开源项目",
        "style": "tempo",
        "icon": "wing",
    },
    {
        "slug": "android",
        "text": "Android Kernel · 欧加与一加底层",
        "style": "tempo",
        "icon": "wing",
    },
    {
        "slug": "utilities",
        "text": "Tablet & Desktop · 平板与桌面",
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
        "tag_pill": "梦华萤律 · 主力",
        "desc_en": "All-in-one OPLUS charging & tuning: 5-KMI cvchg.ko, Rust daemon & App",
        "desc_zh": "欧加系恒压控充与调校主力模块（Ace 5 Pro 深度定制，日常必装）",
        "stacks": [
            ("Rust", "#f97316"),
            ("C (Kernel)", "#eab308"),
            ("Java", "#f59e0b"),
            ("WebUI", "#0ea5e9"),
        ],
        "fallback_ver": "V3.5.2",
        "fallback_dl": 1435,
    },
    {
        "slug": "ace5pro-dtbo-tweaker",
        "repo": "ace5pro-dtbo-tweaker",
        "theme": "dtbo_manga",
        "title": "ace5pro-dtbo-tweaker",
        "tag_pill": "萤律 DTBO · 进阶",
        "desc_en": "Offline Ace 5 Pro DTBO unlocker: 5A PPS, 7A UFCS & 144/218 Hz OC",
        "desc_zh": "Ace 5 Pro 离线硬件破限（5A PPS / 7A UFCS / 双模高刷，禁回锁 BL）",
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
        "tag_pill": "独立侧载 · 纯开源",
        "desc_en": "Standalone pure-source KernelSU preinit LZ4KDS + SDDC ZRAM (C15–17)",
        "desc_zh": "Ace 5 Pro 独立纯开源 LZ4KDS 内存压缩模块（与梦华萤律二选一）",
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
        "tag_pill": "平板 HDR",
        "desc_en": "Systemless Qualcomm SGSR, HTP G-FRC & FP32 HDR for Xiaoxin Pad Pro GT",
        "desc_zh": "小新平板 Pro GT 原生高通超分、硬件插帧与 HDR/VPP 视效增强",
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
        "tag_pill": "海克斯 · 桌面工具",
        "desc_en": "Portable Windows helper for LoL CN Blue Essence shopping & chest opener",
        "desc_zh": "LOL 国服蓝色精粹商店双通道批量购与盲盒一键开箱桌面工具",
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
    """Calibrated glyph width estimate matched against live custom system fonts."""
    w = 0.0
    for ch in text:
        code = ord(ch)
        if code > 0x2E7F:
            w += 1.04
        elif ch in " ilI.,:;!'|/·":
            w += 0.36
        elif ch in "()-_+=<>–—":
            w += 0.48
        elif ch in "MW@#%&":
            w += 0.82
        elif ch.isupper():
            w += 0.68
        else:
            w += 0.61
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
    """Top nested hero card (680x248): mobile-first large typography + embedded glass sub-card."""
    dark = mode == "dark"
    pid = f"hero_{mode[0]}_"
    if not dark:
        bg_stops = '<stop offset="0" stop-color="#ecfdf5"/><stop offset="0.52" stop-color="#f0f9ff"/><stop offset="1" stop-color="#fefce8"/>'
        stroke = "#99f6e4"
        g1, g2 = ("#2dd4bf", "0.22"), ("#fde68a", "0.24")
        w1, w2, core = "#14b8a6", "#0284c7", "#f59e0b"
        arc1, arc2 = "#0d9488", "#f59e0b"
        title_fg, sub_fg = "#0f172a", "#334155"
        inner_bg, inner_op, inner_stroke = "#ffffff", "0.80", "#99f6e4"
        div_stroke = "#ccfbf1"
        en_fg, zh_fg = "#334155", "#1e293b"
        st_bg, st_stroke, st_fg = "#ffffff", "#cbd5e1", "#1e293b"
        wm_op, fg_op = "0.10", "0.90"
    else:
        bg_stops = '<stop offset="0" stop-color="#081226"/><stop offset="0.55" stop-color="#0d213a"/><stop offset="1" stop-color="#0b2a34"/>'
        stroke = "#1e4e68"
        g1, g2 = ("#14b8a6", "0.22"), ("#f59e0b", "0.22")
        w1, w2, core = "#5eead4", "#38bdf8", "#fbbf24"
        arc1, arc2 = "#5eead4", "#fbbf24"
        title_fg, sub_fg = "#f8fafc", "#cbd5e1"
        inner_bg, inner_op, inner_stroke = "#0b2238", "0.82", "#1f4f6e"
        div_stroke = "#193e59"
        en_fg, zh_fg = "#cbd5e1", "#e2e8f0"
        st_bg, st_stroke, st_fg = "#0f2942", "#235272", "#e2e8f0"
        wm_op, fg_op = "0.13", "0.95"

    title_txt = "梦华 · Menghua-ovo"
    sub_txt = "Android Root 模块与 Windows 工具作者 · 梦华萤律"
    en_txt = "OPLUS/OnePlus charging, Linux kernel modules, DTBO & Qualcomm graphics."
    zh_txt = "专注欧加/一加恒压控充、Linux 内核模块、DTBO 硬件破限与高通画质增强。"

    assert 28 + est_px(title_txt, 27.5) <= 536.0, "profile hero title too wide"
    assert 28 + est_px(sub_txt, 15.0) <= 536.0, "profile hero subtitle too wide"
    assert 40 + est_px(en_txt, 13.0) <= 640.0, "profile hero EN bio too wide"
    assert 40 + est_px(zh_txt, 13.8) <= 640.0, "profile hero ZH bio too wide"

    # 6 enlarged tech stack pills inside glass sub-card
    st_parts: list[str] = []
    sx = 40.0
    for label, dot in HERO_STACKS:
        pw = max(62.0, est_px(label, 12.5) + 32.0)
        esc = html.escape(label)
        st_parts.append(
            f'    <rect x="{sx:.1f}" y="189" width="{pw:.1f}" height="27" rx="13.5" '
            f'fill="{st_bg}" fill-opacity="0.92" stroke="{st_stroke}" stroke-width="1"/>\n'
            f'    <circle cx="{sx + 12.5:.1f}" cy="202.5" r="3.6" fill="{dot}"/>\n'
            f'    <text x="{sx + 22.0:.1f}" y="207.0" fill="{st_fg}">{esc}</text>'
        )
        sx += pw + 8.0
    assert sx - 8.0 <= 642.0, f"profile hero stack pills overflow: {sx - 8.0:.1f}"
    stacks_xml = "\n".join(st_parts)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="680" height="248" viewBox="0 0 680 248" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="680" y2="248" gradientUnits="userSpaceOnUse">{bg_stops}</linearGradient>
    <radialGradient id="{pid}g1" cx="560" cy="68" r="195" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g1[0]}" stop-opacity="{g1[1]}"/>
      <stop offset="1" stop-color="{g1[0]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}g2" cx="630" cy="28" r="145" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g2[0]}" stop-opacity="{g2[1]}"/>
      <stop offset="1" stop-color="{g2[0]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>

  <!-- Outer aurora card -->
  <rect x="1" y="1" width="678" height="246" rx="22" fill="url(#{pid}bg)" stroke="{stroke}" stroke-width="1.5"/>
  <rect x="1" y="1" width="678" height="246" rx="22" fill="url(#{pid}g1)"/>
  <rect x="1" y="1" width="678" height="246" rx="22" fill="url(#{pid}g2)"/>

  <!-- Subtle aurora orbit arcs & watermark -->
  <path d="M 410,140 C 460,56 548,20 670,28" stroke="{arc1}" stroke-opacity="0.18" stroke-width="1.4" stroke-dasharray="5 5"/>
  <path d="M 450,144 C 500,76 575,48 672,58" stroke="{arc2}" stroke-opacity="0.22" stroke-width="1.1"/>
  <g transform="translate(476, -34) scale(0.54)" opacity="{wm_op}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>

  <!-- Crisp foreground Firefly emblem on top-right -->
  <g transform="translate(550, 9) scale(0.24)" opacity="{fg_op}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>
  <circle cx="542" cy="30" r="2.3" fill="{core}" fill-opacity="0.72"/>
  <circle cx="654" cy="86" r="2.0" fill="{w1}" fill-opacity="0.72"/>

  <!-- Top hero typography -->
  <text x="28" y="49" fill="{title_fg}" font-family="{FONT_STACK}" font-size="27.5" font-weight="700" letter-spacing="0.2">{html.escape(title_txt)}</text>
  <text x="28" y="79" fill="{sub_fg}" font-family="{FONT_STACK}" font-size="15" font-weight="400">{html.escape(sub_txt)}</text>

  <!-- Embedded glass sub-card (大卡套小卡: bilingual bio + enlarged stack pills) -->
  <rect x="22" y="102" width="636" height="128" rx="16" fill="{inner_bg}" fill-opacity="{inner_op}" stroke="{inner_stroke}" stroke-width="1.2"/>
  <text x="40" y="132" fill="{en_fg}" font-family="{FONT_STACK}" font-size="13" font-weight="400">{html.escape(en_txt)}</text>
  <text x="40" y="158" fill="{zh_fg}" font-family="{FONT_STACK}" font-size="13.8" font-weight="500">{html.escape(zh_txt)}</text>
  <line x1="40" y1="174" x2="640" y2="174" stroke="{div_stroke}" stroke-width="1.1"/>
  <g font-family="{FONT_STACK}" font-size="12.5" font-weight="600">
{stacks_xml}
  </g>
</svg>
"""


def render_section_pill(sec: dict[str, Any], mode: str) -> str:
    """Compact section heading pill (height=28, rendered at height=24) matching tempo-eco-badge aesthetic."""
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
    width = int(round(max(210.0, est_px(text, 11.8) + 64.0)))
    assert width <= 295, f"section pill '{sec['slug']}' too wide: {width}"
    height = 28
    rx = height / 2.0

    if sec["icon"] == "wing":
        icon_xml = f"""  <g transform="translate(11, 4.0) scale(0.048)">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
    else:
        icon_xml = f"""  <polygon points="19.5,7.2 26.2,14 19.5,20.8 12.8,14" fill="url(#{pid}wg)" stroke="{core}" stroke-width="1.15" stroke-linejoin="round"/>
  <polygon points="19.5,10.5 22.6,14 19.5,17.5 16.4,14" fill="#ffffff" fill-opacity="0.4"/>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="{width}" y2="{height}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{s0}"/><stop offset="1" stop-color="{s1}"/>
    </linearGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>
  <rect x="0.75" y="0.75" width="{width - 1.5:.2f}" height="{height - 1.5:.2f}" rx="{rx - 0.75:.2f}" fill="url(#{pid}bg)" stroke="{stroke}" stroke-width="1.2"/>
{icon_xml}
  <text x="36" y="18.2" fill="{fg}" font-family="{FONT_STACK}" font-size="11.8" font-weight="600" letter-spacing="0.2">{esc}</text>
  <circle cx="{width - 13}" cy="{height / 2:.1f}" r="2.5" fill="{dot}"/>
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
                "desc_zh": "#1e293b",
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
                "stack_op": "0.88",
                "stack_stroke": "#cbd5e1",
                "stack_fg": "#334155",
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
            "desc_zh": "#e2e8f0",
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
                "desc_en": "#3c404b",
                "desc_zh": "#1f222a",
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
            "desc_en": "#bcc2d0",
            "desc_zh": "#e5e7ef",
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
                "desc_en": "#2d4c6b",
                "desc_zh": "#153250",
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
            "desc_zh": "#e0f2fe",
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
                "desc_en": "#515154",
                "desc_zh": "#2c2c2e",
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
            "desc_en": "#aeaeb2",
            "desc_zh": "#e5e5ea",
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
            "desc_en": "#2a4768",
            "desc_zh": "#152c48",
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
        "desc_zh": "#e2e8f0",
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
  <path d="M 465,152 C 512,86 582,52 670,60" stroke="{arc1}" stroke-opacity="0.17" stroke-width="1.4" stroke-dasharray="5 5"/>
  <path d="M 500,154 C 544,104 600,76 672,86" stroke="{arc2}" stroke-opacity="0.20" stroke-width="1.1"/>
  <g transform="translate(534, 10) scale(0.35)" opacity="{0.14 if dark else 0.12}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        icon = f"""
  <rect x="20" y="22" width="54" height="54" rx="15" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.3"/>
  <g transform="translate(24.7, 27.2) scale(0.107)">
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
  <rect x="1.5" y="1.5" width="673" height="149" rx="18" fill="url(#{pid}dots)"/>
  <g stroke="{wing_fill}" stroke-opacity="{0.11 if dark else 0.08}" stroke-width="1.2">
    <line x1="590" y1="80" x2="668" y2="20"/><line x1="596" y1="84" x2="670" y2="56"/>
    <line x1="596" y1="90" x2="670" y2="114"/><line x1="584" y1="96" x2="654" y2="146"/>
  </g>
  <g transform="translate(534, 12) scale(0.34)" opacity="{0.14 if dark else 0.10}">
    <path fill="{wing_fill}" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        icon = f"""
  <rect x="22" y="24" width="54" height="54" rx="14" fill="{'#060709' if dark else '#18191e'}"/>
  <rect x="20" y="22" width="54" height="54" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.8"/>
  <rect x="21" y="23" width="52" height="52" rx="13" fill="url(#{pid}dots)"/>
  <g transform="translate(24.7, 27.2) scale(0.107)">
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
  <rect x="546" y="42" width="104" height="92" rx="16" stroke="{line}" stroke-opacity="{0.22 if dark else 0.20}" stroke-width="1.3" stroke-dasharray="6 4"/>
  <g stroke="{pin}" stroke-opacity="{0.26 if dark else 0.22}" stroke-width="2" stroke-linecap="round">
    <line x1="574" y1="33" x2="574" y2="40"/><line x1="598" y1="33" x2="598" y2="40"/><line x1="622" y1="33" x2="622" y2="40"/>
    <line x1="574" y1="136" x2="574" y2="143"/><line x1="598" y1="136" x2="598" y2="143"/><line x1="622" y1="136" x2="622" y2="143"/>
    <line x1="536" y1="68" x2="544" y2="68"/><line x1="536" y1="88" x2="544" y2="88"/><line x1="536" y1="108" x2="544" y2="108"/>
    <line x1="652" y1="68" x2="660" y2="68"/><line x1="652" y1="88" x2="660" y2="88"/><line x1="652" y1="108" x2="660" y2="108"/>
  </g>
  <g transform="translate(538, 28) scale(0.29)" opacity="{0.14 if dark else 0.13}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        icon = f"""
  <rect x="20" y="22" width="54" height="54" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.4"/>
  <rect x="27" y="29" width="40" height="40" rx="8" stroke="#38bdf8" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="4 2.5"/>
  <g transform="translate(26.5, 29) scale(0.098)">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>"""
        return extra_defs, decor, icon

    if theme == "tb710_apple":
        acc = "#0a84ff" if dark else "#0071e3"
        extra_defs = f"""
    <linearGradient id="{pid}hdr" x1="20" y1="22" x2="74" y2="76" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{acc}"/><stop offset="0.55" stop-color="#30d158"/><stop offset="1" stop-color="#ff9f0a"/>
    </linearGradient>"""
        decor = f"""
  <g stroke="{acc}" stroke-opacity="{0.15 if dark else 0.10}" stroke-width="1.1">
    <rect x="556" y="54" width="96" height="68" rx="12"/>
    <rect x="566" y="64" width="76" height="48" rx="8" stroke-dasharray="4 4"/>
    <line x1="556" y1="88" x2="652" y2="88" stroke-opacity="{0.10 if dark else 0.08}"/>
    <line x1="604" y1="54" x2="604" y2="122" stroke-opacity="{0.10 if dark else 0.08}"/>
  </g>
  <circle cx="634" cy="64" r="22" fill="#ff9f0a" fill-opacity="{0.08 if dark else 0.07}"/>"""
        icon = f"""
  <rect x="20" y="22" width="54" height="54" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.3"/>
  <rect x="29" y="33" width="36" height="25" rx="5" stroke="url(#{pid}hdr)" stroke-width="2.2"/>
  <path d="M 37 64 H 57" stroke="{acc}" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 40 46 L 45 41 L 50 46 L 56 40" stroke="url(#{pid}hdr)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>"""
        return extra_defs, decor, icon

    # lol_hextech
    blue = "#38bdf8" if dark else "#0284c7"
    gold = "#fbbf24" if dark else "#d97706"
    extra_defs = f"""
    <linearGradient id="{pid}gem" x1="33" y1="28" x2="61" y2="70" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#e0f2fe"/><stop offset="0.45" stop-color="#38bdf8"/><stop offset="1" stop-color="#0284c7"/>
    </linearGradient>"""
    decor = f"""
  <g stroke="{gold}" stroke-opacity="{0.22 if dark else 0.20}" stroke-width="1.2">
    <polygon points="604,40 644,88 604,136 564,88"/>
    <polygon points="604,52 633,88 604,124 575,88" stroke="{blue}" stroke-opacity="{0.26 if dark else 0.22}"/>
  </g>
  <polygon points="604,64 621,88 604,112 587,88" fill="url(#{pid}gem)" fill-opacity="{0.18 if dark else 0.16}"/>"""
    icon = f"""
  <rect x="20" y="22" width="54" height="54" rx="14" fill="{pal['icon_bg']}" stroke="{pal['icon_stroke']}" stroke-width="1.4"/>
  <polygon points="47,29 61,49 47,69 33,49" fill="url(#{pid}gem)" stroke="{gold}" stroke-width="1.6" stroke-linejoin="round"/>
  <polygon points="47,36 54,49 47,62 40,49" fill="#ffffff" fill-opacity="0.35"/>"""
    return extra_defs, decor, icon


def render_project_card(proj: dict[str, Any], ver: str, downloads: int, mode: str) -> str:
    theme = proj["theme"]
    pal = theme_palette(theme, mode)
    pid = f"{proj['slug'].replace('-', '_')}_{mode[0]}_"
    extra_defs, decor, icon = render_theme_decor_and_icon(theme, mode, pid, pal)

    is_manga = pal["shadow"] is not None
    w, h = 680, 156
    rx, ry = (1, 1)
    rw, rh = (674, 150) if is_manga else (678, 154)
    corner = 18 if is_manga else 20

    shadow_rect = (
        f'  <rect x="5" y="5" width="{rw}" height="{rh}" rx="{corner}" fill="{pal["shadow"]}"/>\n'
        if is_manga
        else ""
    )

    stops_xml = "".join(
        f'<stop offset="{off}" stop-color="{col}"/>' for col, off in pal["bg_stops"]
    )

    title_raw = proj["title"]
    tag_raw = proj["tag_pill"]
    desc_en_raw = proj["desc_en"]
    desc_zh_raw = proj["desc_zh"]
    dl_raw = fmt_downloads(downloads)

    title_text = html.escape(title_raw)
    tag_text = html.escape(tag_raw)
    desc_en = html.escape(desc_en_raw)
    desc_zh = html.escape(desc_zh_raw)
    ver_text = html.escape(ver)
    dl_text = html.escape(dl_raw)

    # Right-aligned dynamic version & download pills (enlarged 12px)
    right_edge = 654.0 if is_manga else 658.0
    dl_w = max(68.0, est_px(dl_raw, 12.0) + 22.0)
    ver_w = max(66.0, est_px(ver, 12.0) + 22.0)
    dl_x = right_edge - dl_w
    ver_x = dl_x - 7.0 - ver_w

    # Left title + category tag pill with hard anti-collision check
    title_x = 88.0
    if len(title_raw) > 24:
        title_size = 18.5
    elif len(title_raw) > 16:
        title_size = 20.5
    else:
        title_size = 21.0
    title_w = est_px(title_raw, title_size)
    tag_w = max(70.0, est_px(tag_raw, 11.8) + 20.0)
    tag_x = title_x + title_w + 11.0
    assert (
        tag_x + tag_w <= ver_x - 12.0
    ), f"card '{proj['slug']}' tag overlaps version pill: {tag_x + tag_w:.1f} vs {ver_x - 12.0:.1f}"

    # Descriptions hard width check
    assert (
        title_x + est_px(desc_en_raw, 12.6) <= right_edge - 4.0
    ), f"card '{proj['slug']}' EN desc too wide: {title_x + est_px(desc_en_raw, 12.6):.1f}"
    assert (
        title_x + est_px(desc_zh_raw, 14.4) <= right_edge - 4.0
    ), f"card '{proj['slug']}' ZH desc too wide: {title_x + est_px(desc_zh_raw, 14.4):.1f}"

    # Bottom 4 stack pills (enlarged 12px Bold, height 25px, no redundant View Repo)
    stack_parts: list[str] = []
    sx = 88.0
    for label, dot_color in proj["stacks"]:
        pw = max(60.0, est_px(label, 12.0) + 32.0)
        esc_label = html.escape(label)
        stack_parts.append(
            f'    <rect x="{sx:.1f}" y="116" width="{pw:.1f}" height="25" rx="12.5" '
            f'fill="{pal["stack_bg"]}" fill-opacity="{pal["stack_op"]}" '
            f'stroke="{pal["stack_stroke"]}" stroke-width="1"/>\n'
            f'    <circle cx="{sx + 12.0:.1f}" cy="128.5" r="3.4" fill="{dot_color}"/>\n'
            f'    <text x="{sx + 21.5:.1f}" y="132.8" fill="{pal["stack_fg"]}">{esc_label}</text>'
        )
        sx += pw + 8.0
    assert sx - 8.0 <= right_edge, f"card '{proj['slug']}' stacks overflow: {sx - 8.0:.1f}"
    stacks_xml = "\n".join(stack_parts)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">{stops_xml}</linearGradient>
    <radialGradient id="{pid}g1" cx="585" cy="42" r="200" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{pal['glow1'][0]}" stop-opacity="{pal['glow1'][1]}"/>
      <stop offset="1" stop-color="{pal['glow1'][0]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}g2" cx="100" cy="140" r="160" gradientUnits="userSpaceOnUse">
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
  <text x="{title_x:.0f}" y="43" fill="{pal['title']}" font-family="{FONT_STACK}" font-size="{title_size}" font-weight="700" letter-spacing="0.1">{title_text}</text>
  <rect x="{tag_x:.1f}" y="24.5" width="{tag_w:.1f}" height="24" rx="12" fill="{pal['tag_bg']}" fill-opacity="{pal['tag_op']}" stroke="{pal['tag_stroke']}" stroke-width="1.1"/>
  <text x="{tag_x + tag_w / 2:.1f}" y="40.5" text-anchor="middle" fill="{pal['tag_fg']}" font-family="{FONT_STACK}" font-size="11.8" font-weight="600">{tag_text}</text>

  <!-- Right-top release & download pills -->
  <rect x="{ver_x:.1f}" y="24" width="{ver_w:.1f}" height="25" rx="12.5" fill="{pal['ver_bg']}" stroke="{pal['ver_stroke']}" stroke-width="1"/>
  <text x="{ver_x + ver_w / 2:.1f}" y="40.6" text-anchor="middle" fill="{pal['ver_fg']}" font-family="{MONO_STACK}" font-size="12" font-weight="700">{ver_text}</text>
  <rect x="{dl_x:.1f}" y="24" width="{dl_w:.1f}" height="25" rx="12.5" fill="{pal['dl_bg']}" fill-opacity="{pal['dl_op']}" stroke="{pal['dl_stroke']}" stroke-width="1"/>
  <text x="{dl_x + dl_w / 2:.1f}" y="40.6" text-anchor="middle" fill="{pal['dl_fg']}" font-family="{MONO_STACK}" font-size="12" font-weight="600">{dl_text}</text>

  <!-- Bilingual description (enlarged for mobile readability) -->
  <text x="{title_x:.0f}" y="73" fill="{pal['desc_en']}" font-family="{FONT_STACK}" font-size="12.6" font-weight="400">{desc_en}</text>
  <text x="{title_x:.0f}" y="98" fill="{pal['desc_zh']}" font-family="{FONT_STACK}" font-size="14.4" font-weight="500">{desc_zh}</text>

  <!-- Tech stack pills -->
  <g font-family="{FONT_STACK}" font-size="12" font-weight="600">
{stacks_xml}
  </g>
</svg>
"""


def render_footer_card(mode: str) -> str:
    dark = mode == "dark"
    pid = f"footer_{mode[0]}_"
    if not dark:
        stops = '<stop offset="0" stop-color="#ecfdf5"/><stop offset="0.52" stop-color="#f0f9ff"/><stop offset="1" stop-color="#fefce8"/>'
        stroke = "#99f6e4"
        g1, g2 = ("#2dd4bf", "0.20"), ("#fde68a", "0.22")
        title_fg, en_fg, zh_fg = "#0f172a", "#334155", "#1e293b"
        w1, w2, core = "#14b8a6", "#0284c7", "#f59e0b"
        pill_bg, pill_stroke, pill_fg = "#ffffff", "#99f6e4", "#0f766e"
    else:
        stops = '<stop offset="0" stop-color="#081226"/><stop offset="0.55" stop-color="#0d213a"/><stop offset="1" stop-color="#0b2a34"/>'
        stroke = "#1e4e68"
        g1, g2 = ("#14b8a6", "0.22"), ("#f59e0b", "0.18")
        title_fg, en_fg, zh_fg = "#f8fafc", "#cbd5e1", "#e2e8f0"
        w1, w2, core = "#5eead4", "#38bdf8", "#fbbf24"
        pill_bg, pill_stroke, pill_fg = "#0f2942", "#235a78", "#99f6e4"

    title_txt = "Contact & Feedback · 交流与反馈"
    pill_txt = "一键导出脱敏诊断包优先"
    en_txt = "Include device, OS, version & repro steps (attach diagnostic bundle for Tempo)."
    zh_txt = "反馈请附机型、系统与版本号及复现步骤（梦华萤律可在诊断页导出脱敏诊断包）。"

    pill_x = 26.0 + est_px(title_txt, 18.0) + 14.0
    pill_w = max(156.0, est_px(pill_txt, 11.8) + 22.0)
    assert pill_x + pill_w <= 560.0, f"footer pill overlaps wing: {pill_x + pill_w:.1f}"
    assert 26.0 + est_px(en_txt, 12.6) <= 650.0, "footer EN text too wide"
    assert 26.0 + est_px(zh_txt, 13.6) <= 650.0, "footer ZH text too wide"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="680" height="118" viewBox="0 0 680 118" fill="none">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="680" y2="118" gradientUnits="userSpaceOnUse">{stops}</linearGradient>
    <radialGradient id="{pid}g1" cx="590" cy="56" r="185" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g1[0]}" stop-opacity="{g1[1]}"/>
      <stop offset="1" stop-color="{g1[0]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}g2" cx="100" cy="108" r="155" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{g2[0]}" stop-opacity="{g2[1]}"/>
      <stop offset="1" stop-color="{g2[0]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{pid}wg" x1="40" y1="80" x2="376" y2="330" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{w1}"/><stop offset="1" stop-color="{w2}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="678" height="116" rx="20" fill="url(#{pid}bg)" stroke="{stroke}" stroke-width="1.35"/>
  <rect x="1" y="1" width="678" height="116" rx="20" fill="url(#{pid}g1)"/>
  <rect x="1" y="1" width="678" height="116" rx="20" fill="url(#{pid}g2)"/>
  <g transform="translate(552, 0) scale(0.28)" opacity="{0.18 if dark else 0.14}">
    <path fill="url(#{pid}wg)" d="{WING_BODY}"/>
    <path fill="{core}" d="{WING_CORE}"/>
  </g>
  <text x="26" y="38" fill="{title_fg}" font-family="{FONT_STACK}" font-size="18" font-weight="700">{html.escape(title_txt)}</text>
  <rect x="{pill_x:.1f}" y="20" width="{pill_w:.1f}" height="24" rx="12" fill="{pill_bg}" fill-opacity="0.88" stroke="{pill_stroke}" stroke-width="1.1"/>
  <text x="{pill_x + pill_w / 2:.1f}" y="36" text-anchor="middle" fill="{pill_fg}" font-family="{FONT_STACK}" font-size="11.8" font-weight="600">{html.escape(pill_txt)}</text>
  <text x="26" y="69" fill="{en_fg}" font-family="{FONT_STACK}" font-size="12.6">{html.escape(en_txt)}</text>
  <text x="26" y="96" fill="{zh_fg}" font-family="{FONT_STACK}" font-size="13.6" font-weight="500">{html.escape(zh_txt)}</text>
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
