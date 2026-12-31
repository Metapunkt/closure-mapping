"""Shared design tokens, world colour/shape system, WCAG contrast, card-fit geometry, and HTML->PDF renderer."""

from __future__ import annotations
import os
import re
import subprocess
from typing import Any

CORE_DIR = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.path.join(CORE_DIR, "fonts")

# Approved card dimensions (ADR-017): 42 x 30 mm fits wholly inside every locked mat slot.
DEFAULT_CARD_WIDTH_MM = 42.0
DEFAULT_CARD_HEIGHT_MM = 30.0

# Locked A3 mat slot dimensions (measured from v5.9 locked geometry, mm).
MAT_SLOTS_MM = {
    "quadrant_box": (83.4, 83.4),
    "outer_bridge": (45.8, 35.1),
    "diagonal_arm": (42.8, 32.4),  # smallest slot
    "centre_diamond": (42.8, 42.8),  # 45-degree rotated square
}
SMALLEST_SLOT_MM = MAT_SLOTS_MM["diagonal_arm"]  # (42.8, 32.4)

# Approved world colour and monochrome mark system (ADR-017).
DEFAULT_WORLD_STYLES: dict[int, dict[str, str]] = {
    1: {
        "colour": "#1F4E79",
        "tint": "#E8EEF4",
        "dark": "#173A5C",
        "name": "blue",
        "shape": "circle",
        "pattern": "lines",
        "pattern_label": "horizontal lines",
    },
    2: {
        "colour": "#1E6B5A",
        "tint": "#E9F1EE",
        "dark": "#17493E",
        "name": "green",
        "shape": "square",
        "pattern": "dots",
        "pattern_label": "dots",
    },
    3: {
        "colour": "#8A5A00",
        "tint": "#F6EFE2",
        "dark": "#5E3D00",
        "name": "ochre",
        "shape": "triangle",
        "pattern": "diagonal",
        "pattern_label": "diagonal lines",
    },
    4: {
        "colour": "#6B3FA0",
        "tint": "#EFEAF6",
        "dark": "#4A2A70",
        "name": "violet",
        "shape": "diamond",
        "pattern": "crosshatch",
        "pattern_label": "crosshatch",
    },
}

DEFAULT_MATRIX_SIZES = ("A1", "A3")


def mix_with_white(hex_col: str, ratio_white: float) -> str:
    h = hex_col.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    f = lambda v: int(round(v + (255 - v) * ratio_white))
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"


def darken(hex_col: str, factor: float = 0.72) -> str:
    h = hex_col.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    f = lambda v: max(0, int(round(v * factor)))
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"


def relative_luminance(hex_col: str) -> float:
    h = hex_col.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    la, lb = sorted([relative_luminance(hex_a), relative_luminance(hex_b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def get_card_size_mm(sc: dict[str, Any]) -> tuple[float, float]:
    des = sc.get("design", {})
    w = float(des.get("card_width_mm", DEFAULT_CARD_WIDTH_MM))
    h = float(des.get("card_height_mm", DEFAULT_CARD_HEIGHT_MM))
    return (w, h)


def get_matrix_sizes(sc: dict[str, Any]) -> list[str]:
    des = sc.get("design", {})
    sizes = des.get("matrix_sizes", list(DEFAULT_MATRIX_SIZES))
    return [str(s).upper() for s in sizes]


def get_world_styles(sc: dict[str, Any]) -> dict[int, dict[str, str]]:
    """Return world style dict for Worlds 1..4, applying any scenario overrides."""
    overrides = sc.get("design", {}).get("world_colours", {})
    out: dict[int, dict[str, str]] = {}
    for n in range(1, 5):
        st = dict(DEFAULT_WORLD_STYLES[n])
        ov = overrides.get(str(n))
        if isinstance(ov, str) and ov.strip():
            col = ov.strip()
            if not col.startswith("#"):
                col = "#" + col
            st["colour"] = col.upper()
            st["tint"] = mix_with_white(col, 0.88)
            st["dark"] = darken(col, 0.72)
        elif isinstance(ov, dict):
            if ov.get("colour"):
                col = ov["colour"].strip()
                if not col.startswith("#"):
                    col = "#" + col
                st["colour"] = col.upper()
                st["tint"] = ov.get("tint", mix_with_white(col, 0.88))
                st["dark"] = ov.get("dark", darken(col, 0.72))
            for k in ("shape", "pattern", "pattern_label", "name"):
                if ov.get(k):
                    st[k] = str(ov[k])
        out[n] = st
    return out


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def fmt_inline(text: str) -> str:
    """Escape HTML and convert **bold** and ~~italic~~ markers."""
    s = esc(text)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"~~(.+?)~~", r"<i>\1</i>", s)
    return s


def shape_svg(shape: str, fill: str = "#fff", css_class: str = "mk", style: str = "") -> str:
    cls = f' class="{css_class}"' if css_class else ""
    st = f' style="{style}"' if style else ""
    if shape == "circle":
        inner = f'<circle cx="10" cy="10" r="8" fill="{fill}"/>'
    elif shape == "square":
        inner = f'<rect x="2.5" y="2.5" width="15" height="15" fill="{fill}"/>'
    elif shape == "triangle":
        inner = f'<polygon points="10,1.5 19,17.5 1,17.5" fill="{fill}"/>'
    else:  # diamond
        inner = f'<polygon points="10,0.5 19.5,10 10,19.5 0.5,10" fill="{fill}"/>'
    return f'<svg{cls}{st} viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def back_pattern_svg_def(pat_id: str, pattern: str, tint: str) -> str:
    """Return an SVG <pattern> definition for a card back."""
    if pattern == "lines":
        return (
            f'<pattern id="{pat_id}" width="10" height="3.2" patternUnits="userSpaceOnUse">'
            f'<line x1="0" y1="1.6" x2="10" y2="1.6" stroke="{tint}" stroke-width="0.22"/>'
            f'</pattern>'
        )
    elif pattern == "dots":
        return (
            f'<pattern id="{pat_id}" width="3.2" height="3.2" patternUnits="userSpaceOnUse">'
            f'<circle cx="1.6" cy="1.6" r="0.45" fill="{tint}"/>'
            f'</pattern>'
        )
    elif pattern == "diagonal":
        return (
            f'<pattern id="{pat_id}" width="3.6" height="3.6" patternUnits="userSpaceOnUse">'
            f'<path d="M-1,4.6 l5.6,-5.6 M-1,1 l2,-2 M2.6,4.6 l2,-2" stroke="{tint}" stroke-width="0.22"/>'
            f'</pattern>'
        )
    else:  # crosshatch
        return (
            f'<pattern id="{pat_id}" width="4.0" height="4.0" patternUnits="userSpaceOnUse">'
            f'<path d="M0,4 L4,0 M0,0 L4,4" stroke="{tint}" stroke-width="0.18"/>'
            f'</pattern>'
        )


def font_face_css() -> str:
    fd = "file://" + FONTS_DIR
    return f"""
@font-face {{ font-family: "IBM Plex Sans"; src: url("{fd}/IBMPlexSans-var.ttf") format("truetype"); font-weight: 100 900; }}
@font-face {{ font-family: "IBM Plex Sans"; src: url("{fd}/IBMPlexSans-Italic-var.ttf") format("truetype"); font-weight: 100 900; font-style: italic; }}
@font-face {{ font-family: "Plex Cond"; src: url("{fd}/IBMPlexSansCondensed-Regular.ttf") format("truetype"); font-weight: 400; }}
@font-face {{ font-family: "Plex Cond"; src: url("{fd}/IBMPlexSansCondensed-SemiBold.ttf") format("truetype"); font-weight: 600; }}
@font-face {{ font-family: "Plex Cond"; src: url("{fd}/IBMPlexSansCondensed-Bold.ttf") format("truetype"); font-weight: 700; }}
@font-face {{ font-family: "Source Serif Pro"; src: url("{fd}/SourceSerifPro-Regular.ttf") format("truetype"); font-weight: 400; }}
@font-face {{ font-family: "Source Serif Pro"; src: url("{fd}/SourceSerifPro-Bold.ttf") format("truetype"); font-weight: 700; }}
@font-face {{ font-family: "Source Serif Pro"; src: url("{fd}/SourceSerifPro-Semibold.ttf") format("truetype"); font-weight: 600; }}
@font-face {{ font-family: "Source Serif Pro"; src: url("{fd}/SourceSerifPro-It.ttf") format("truetype"); font-weight: 400; font-style: italic; }}
"""


def base_css(world_styles: dict[int, dict[str, str]]) -> str:
    wvars = " ".join(f"--w{n}: {world_styles[n]['colour']};" for n in range(1, 5))
    return font_face_css() + f"""
:root {{
  --ink: #1C2329;
  --ink2: #3B4650;
  --muted: #55616B;
  --rule: #C9D1D7;
  --navy: #243B4F;
  {wvars}
  --say-bg: #EEF3F7; --say-bar: #243B4F;
  --amber-bg: #FBF4E6; --amber-line: #C9A35A; --amber-ink: #5E4310;
  --tables: #E8EEF3; --handoff: #F6EBD6; --whole: #E6EFEA;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ color: var(--ink); font-family: "Source Serif Pro", serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.sans {{ font-family: "IBM Plex Sans", sans-serif; }}
.page {{ position: relative; overflow: hidden; background: white; page-break-after: always; break-after: page; }}
.page:last-child {{ page-break-after: auto; break-after: auto; }}
.a4 {{ width: 210mm; height: 297mm; }}
.a3l {{ width: 420mm; height: 297mm; }}
.a1l {{ width: 841mm; height: 594mm; }}
.hdr {{ background: var(--navy); color: #fff; padding: 3.2mm 5mm 3.4mm 5mm; display: flex; justify-content: space-between; align-items: flex-end; }}
.hdr .kicker {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: 8pt; letter-spacing: 0.09em; color: #D5DEE6; text-transform: uppercase; }}
.hdr h1 {{ font-family: "IBM Plex Sans"; font-weight: 650; font-size: 21pt; line-height: 1.1; margin-top: 0.8mm; letter-spacing: -0.005em; }}
.hdr .right {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: 10pt; color: #fff; text-align: right; padding-bottom: 1mm; }}
.foot {{ position: absolute; left: 12mm; right: 12mm; bottom: 5mm; text-align: center; font-family: "IBM Plex Sans"; font-size: 7.5pt; color: #5A6670; }}
.cb {{ display: inline-block; width: 3.6mm; height: 3.6mm; border: 0.35mm solid #3B4650; border-radius: 0.4mm; vertical-align: -0.6mm; background: #fff; }}
"""


def html_to_pdf(html_str: str, out_pdf: str, tmp_html: str) -> str:
    os.makedirs(os.path.dirname(os.path.abspath(tmp_html)), exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html_str)
    subprocess.run(
        [
            "google-chrome",
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={out_pdf}",
            "--print-to-pdf-no-header",
            f"file://{os.path.abspath(tmp_html)}",
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return out_pdf
