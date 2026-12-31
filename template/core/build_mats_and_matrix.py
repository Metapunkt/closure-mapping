"""Build 3a_Shared_Matrix_A1.pdf (1p A1 landscape) and 3b_Shared_Matrix_and_Mats_A3.pdf (5p A3 landscape)."""

from __future__ import annotations
import os
import re
from .design import (
    base_css, esc, get_matrix_sizes, get_world_styles, html_to_pdf, shape_svg,
)
from .modes import get_output_mode
from .schema import get_prompt3_options, get_quads4, get_world_label


def _matrix_section_html(sc: dict, wstyles: dict[int, dict[str, str]], scale: float) -> str:
    """Render the Shared Matrix <section>. scale=1.0 for A1, scale=0.5 for A3."""
    meta = sc["meta"]
    title = meta["title"]
    version = meta["version"]
    out_mode = get_output_mode(meta["output"], meta.get("horizon", ""), meta.get("horizon_short", ""))
    p3_heading = sc["prompt3"]["heading"]
    p3_opts = get_prompt3_options(sc)
    pwc = sc.get("per_world_card", {})
    pwc_enabled = bool(pwc.get("enabled", False))
    axes = sc["axes"]

    rec_label = f"Our {out_mode['noun']}:"
    page_cls = "a1l" if scale >= 0.9 else "a3l"
    col_w = f"{136 * scale:.1f}mm"

    rows_html = []
    for n in range(1, 5):
        w = sc["worlds"][str(n)]
        st = wstyles[n]
        w_label = get_world_label(sc, n).replace(" · ", ", ")
        mk = shape_svg(st["shape"], fill="#fff", css_class="mk")
        pwc_html = ""
        if pwc_enabled:
            row_kicker = pwc.get("row_kicker", f"Card {pwc.get('card_number', 6)}:")
            pwc_html = (
                f'<div class="tax">'
                f'<div class="tk">{esc(row_kicker)}</div>'
                f'<div>{esc(w["card6_matrix_summary"])}</div>'
                f'</div>'
            )
        rows_html.append(f"""
      <tr>
        <td class="rh" style="background:{st['colour']}">
          <div class="wn">{mk}<span class="big">{n}</span><span class="wl2">World {n}</span></div>
          <div class="ws">{esc(w_label)}</div>
          {pwc_html}
          <div class="kb"><span class="cb"></span><span>close but not the same: keep both</span></div>
        </td>
        <td class="mc"></td>
        <td class="mc"><div class="rec">{esc(rec_label)}</div><div class="recline"></div></td>
        <td class="mc"></td>
        <td class="mc"></td>
      </tr>""")

    pwc_footer = ""
    if pwc_enabled and pwc.get("matrix_note"):
        note = esc(pwc["matrix_note"])
        note = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", note)
        pwc_footer = f" {note}"

    return f"""
<section class="page {page_cls} matrix-page">
  <div class="banner">
    <div><div class="kicker">SHARED MATRIX · THE ROOM SEES IT FROM 0:40</div><h1>Our four maps, side by side</h1></div>
    <div class="right">Table facilitators copy their own row from the read-back card at 0:37–0:40, straight onto this sheet or a flip chart.</div>
  </div>
  <table class="m">
    <colgroup><col style="width:{col_w}"><col><col><col><col></colgroup>
    <thead><tr>
      <th class="tc"><div class="ct">Table</div></th>
      <th><div class="ct">Weight and emptiness</div><div class="hint">most weight in box __ · nearly empty: __<br>bridges (outer or diagonal): list each pair __ ↔ __<br>in the centre diamond: ____<br>who is missing (question 1 of the sheet)</div></th>
      <th><div class="ct">Change</div><div class="hint">{esc(out_mode["prompt2_matrix_hint"])}<br>{esc(out_mode["matrix_change_subhint"])}</div></th>
      <th><div class="ct">{esc(p3_heading)}</div><div class="hint">{esc(" · ".join(p3_opts))} · or their own words</div></th>
      <th><div class="ct">Card that matters most</div><div class="hint">label or words of the card</div></th>
    </tr></thead>
    <tbody>
      {"".join(rows_html)}
    </tbody>
  </table>
  <div class="read"><strong>Read across:</strong> {esc(axes["axis1_pole1"])} vs {esc(axes["axis1_pole2"])} — rows 1 and 3, and rows 2 and 4, show {esc(axes["axis1_compare_effect"])}. {esc(axes["axis2_pole1"])} vs {esc(axes["axis2_pole2"])} — rows 1 and 2, and rows 3 and 4, show {esc(axes["axis2_compare_effect"])}.{pwc_footer} <strong>The filled matrix is the record of the session.</strong></div>
  <div class="mfoot">{esc(title)} · Shared matrix · {esc(version)}</div>
</section>
"""


def _matrix_css(scale: float) -> str:
    s = scale
    return f"""
.matrix-page {{ padding: {24*s:.2f}mm {28*s:.2f}mm 0 {28*s:.2f}mm; }}
.banner {{ background: var(--navy); color: #fff; border-radius: {3.0*s:.2f}mm; padding: {7.0*s:.2f}mm {12*s:.2f}mm {7.6*s:.2f}mm {12*s:.2f}mm; display: flex; justify-content: space-between; align-items: flex-end; }}
.banner .kicker {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: {21.0*s:.2f}pt; letter-spacing: 0.09em; color: #D5DEE6; }}
.banner h1 {{ font-family: "IBM Plex Sans"; font-weight: 650; font-size: {52*s:.2f}pt; line-height: 1.08; margin-top: {2*s:.2f}mm; }}
.banner .right {{ font-family: "IBM Plex Sans"; font-size: {26*s:.2f}pt; line-height: 1.3; text-align: right; max-width: {300*s:.2f}mm; color: #fff; }}
table.m {{ width: 100%; border-collapse: separate; border-spacing: 0; margin-top: {10*s:.2f}mm; table-layout: fixed; border: {0.6*s:.2f}mm solid #8C99A3; }}
table.m th {{ background: #EEF2F5; text-align: left; vertical-align: top; padding: {5.2*s:.2f}mm {6.4*s:.2f}mm {5.6*s:.2f}mm {6.4*s:.2f}mm; border-bottom: {1.0*s:.2f}mm solid #8C99A3; border-right: {0.5*s:.2f}mm solid #B7C1C8; }}
table.m th.tc {{ width: {136*s:.2f}mm; vertical-align: middle; }}
.ct {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: {32*s:.2f}pt; color: var(--navy); line-height: 1.15; }}
th.tc .ct {{ font-size: {30*s:.2f}pt; color: var(--ink); }}
.hint {{ font-family: "IBM Plex Sans"; font-size: {23.0*s:.2f}pt; line-height: 1.32; color: #2E3942; margin-top: {2.4*s:.2f}mm; }}
table.m td {{ border-bottom: {0.5*s:.2f}mm solid #B7C1C8; border-right: {0.5*s:.2f}mm solid #B7C1C8; vertical-align: top; height: {85.0*s:.2f}mm; }}
td.rh {{ color: #fff; padding: {5.2*s:.2f}mm {6*s:.2f}mm {4.8*s:.2f}mm {6.8*s:.2f}mm; position: relative; }}
.wn {{ display: flex; align-items: center; gap: {4*s:.2f}mm; }}
.wn span.big {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: {60*s:.2f}pt; line-height: 1; }}
.wn span.wl2 {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: {26*s:.2f}pt; margin-left: {1.0*s:.2f}mm; }}
.mk {{ width: {13.0*s:.2f}mm; height: {13.0*s:.2f}mm; flex: none; }}
.ws {{ font-family: "IBM Plex Sans"; font-size: {24*s:.2f}pt; font-weight: 500; margin-top: {1.6*s:.2f}mm; }}
.tax {{ margin-top: {3.6*s:.2f}mm; background: rgba(255,255,255,0.14); border-radius: {2*s:.2f}mm; padding: {2*s:.2f}mm {3.2*s:.2f}mm {2.4*s:.2f}mm {3.2*s:.2f}mm; font-family: "IBM Plex Sans"; font-size: {21.0*s:.2f}pt; line-height: 1.25; }}
.tax .tk {{ font-weight: 700; font-size: {19.0*s:.2f}pt; letter-spacing: 0.02em; }}
.kb {{ margin-top: {3.6*s:.2f}mm; display: flex; gap: {3.2*s:.2f}mm; align-items: flex-start; font-family: "IBM Plex Sans"; font-size: {19.0*s:.2f}pt; line-height: 1.2; }}
.kb .cb {{ flex: none; width: {8.4*s:.2f}mm; height: {8.4*s:.2f}mm; border: {0.8*s:.2f}mm solid #fff; background: #fff; border-radius: {1.0*s:.2f}mm; }}
td.mc {{ background: #fff; padding: {5.0*s:.2f}mm {6*s:.2f}mm; position: relative; }}
.rec {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: {23.0*s:.2f}pt; color: var(--ink2); position: absolute; left: {6*s:.2f}mm; bottom: {17.0*s:.2f}mm; }}
.recline {{ position: absolute; left: {6*s:.2f}mm; right: {6*s:.2f}mm; bottom: {8*s:.2f}mm; border-bottom: {0.6*s:.2f}mm solid #8C99A3; }}
.read {{ margin-top: {8*s:.2f}mm; font-size: {25.0*s:.2f}pt; line-height: 1.35; }}
.read strong {{ font-family: "IBM Plex Sans"; }}
.mfoot {{ position: absolute; right: {28*s:.2f}mm; bottom: {10*s:.2f}mm; text-align: right; font-family: "IBM Plex Sans"; font-size: {19.0*s:.2f}pt; color: #5A6670; }}
"""


def _mat_page_html(sc: dict, wstyles: dict[int, dict[str, str]], n: int) -> str:
    """Render one A3 quadrant mat page. Locked SVG geometry is 100% unchanged from v5.9."""
    meta = sc["meta"]
    title = meta["title"]
    version = meta["version"]
    quads4 = get_quads4(sc)
    st = wstyles[n]
    col = st["colour"]
    qa, qb, qc, qd = [desc for _, _, desc in quads4]
    ta, tb, tc, td = [name for _, name, _ in quads4]
    wlabel = get_world_label(sc, n)
    place = sc["worlds"][str(n)]["place"]
    mk = shape_svg(st["shape"], fill=col, css_class="mat-mk")

    return f"""
<section class="page a3l mat-page">
  <div class="mat-title-wrap">
    <div class="mat-title" style="border-bottom-color:{col};">
      {mk}
      <span class="mat-num" style="color:{col};">{n}</span>
      <span class="mat-world" style="color:{col};">World {n}</span>
      <span class="mat-sep">·</span><span>{esc(wlabel)}</span>
      <span class="mat-sep">·</span><span>{esc(place)}</span>
    </div>
  </div>
  <div class="mat-left">
    <svg class="mat-svg" viewBox="-189.394 -23 978.788 646" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="arr-{n}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="#1F2933"/>
        </marker>
      </defs>

      <!-- Axis labels -->
      <text x="300" y="-6" text-anchor="middle" font-size="15" font-weight="700" fill="#2F4B5C">DISTAL <tspan font-size="13" font-weight="400">(Outward, at a distance)</tspan></text>
      <text x="300" y="613" text-anchor="middle" font-size="15" font-weight="700" fill="#2F4B5C">DEEP <tspan font-size="13" font-weight="400">(Nested, active layers)</tspan></text>
      <text x="-5" y="297" text-anchor="end" font-size="15" font-weight="700" fill="#2F4B5C">PAST</text>
      <text x="-5" y="315" text-anchor="end" font-size="12.5" fill="#2F4B5C">(Before now)</text>
      <text x="605" y="297" text-anchor="start" font-size="15" font-weight="700" fill="#2F4B5C">FUTURE</text>
      <text x="605" y="315" text-anchor="start" font-size="12.5" fill="#2F4B5C">(Ahead)</text>

      <!-- 1. FOUR IDENTICAL OUTER BRIDGES (112 x 86) -->
      <rect x="244" y="40" width="112" height="86" fill="#CBE4F9" stroke="#2B6CB0" stroke-width="1.6"/>
      <rect x="244" y="474" width="112" height="86" fill="#CBE4F9" stroke="#2B6CB0" stroke-width="1.6"/>
      <rect x="40" y="244" width="86" height="112" fill="#CBE4F9" stroke="#2B6CB0" stroke-width="1.6"/>
      <rect x="474" y="244" width="86" height="112" fill="#CBE4F9" stroke="#2B6CB0" stroke-width="1.6"/>

      <!-- 2. TWO MATCHED DIAGONAL CORRIDORS (crossing X from chamfer to chamfer) -->
      <polygon points="244,170 430,356 356,430 170,244" fill="#CBE4F9" stroke="#2B6CB0" stroke-width="1.6"/>
      <polygon points="356,170 430,244 244,430 170,356" fill="#CBE4F9" stroke="#2B6CB0" stroke-width="1.6"/>

      <!-- 3. FOUR IDENTICAL CHAMFERED QUADRANT BOXES -->
      <polygon points="40,40 244,40 244,170 170,244 40,244" fill="#FFFFFF" stroke="#1F2933" stroke-width="2.4"/>
      <polygon points="356,40 560,40 560,244 430,244 356,170" fill="#FFFFFF" stroke="#1F2933" stroke-width="2.4"/>
      <polygon points="40,356 170,356 244,430 244,560 40,560" fill="#FFFFFF" stroke="#1F2933" stroke-width="2.4"/>
      <polygon points="430,356 560,356 560,560 356,560 356,430" fill="#FFFFFF" stroke="#1F2933" stroke-width="2.4"/>

      <!-- 4. PERPENDICULAR AXIS ARROWS -->
      <line x1="300" y1="12" x2="300" y2="588" stroke="#1F2933" stroke-width="1.8" marker-start="url(#arr-{n})" marker-end="url(#arr-{n})"/>
      <line x1="12" y1="300" x2="588" y2="300" stroke="#1F2933" stroke-width="1.8" marker-start="url(#arr-{n})" marker-end="url(#arr-{n})"/>

      <!-- 5. CENTRAL DIAMOND (exact intersection: vertices at +/- 74 from 300,300) -->
      <polygon points="300,226 374,300 300,374 226,300" fill="#FFFFFF" fill-opacity="0.93" stroke="#1F2933" stroke-width="2.4"/>

      <!-- 6. QUADRANT HEADERS + PROMPTS -->
      <foreignObject x="48" y="46" width="188" height="108">
        <div xmlns="http://www.w3.org/1999/xhtml" class="q-head">
          <div class="q-title-row"><span class="q-letter" style="color:{col};">A</span> <span class="q-name">{esc(ta.split(" (")[0])}</span></div>
          <div class="q-gloss">({esc(ta.split(" (", 1)[1])}</div>
          <div class="q-desc">{esc(qa)}</div>
        </div>
      </foreignObject>
      <foreignObject x="364" y="46" width="188" height="100">
        <div xmlns="http://www.w3.org/1999/xhtml" class="q-head">
          <div class="q-title-row"><span class="q-letter" style="color:{col};">B</span> <span class="q-name">{esc(tb.split(" (")[0])}</span></div>
          <div class="q-gloss">({esc(tb.split(" (", 1)[1])}</div>
          <div class="q-desc">{esc(qb)}</div>
        </div>
      </foreignObject>
      <foreignObject x="48" y="450" width="188" height="104">
        <div xmlns="http://www.w3.org/1999/xhtml" class="q-head q-bottom">
          <div class="q-title-row"><span class="q-letter" style="color:{col};">C</span> <span class="q-name">{esc(tc.split(" (")[0])}</span></div>
          <div class="q-gloss">({esc(tc.split(" (", 1)[1])}</div>
          <div class="q-desc">{esc(qc)}</div>
        </div>
      </foreignObject>
      <foreignObject x="364" y="450" width="188" height="104">
        <div xmlns="http://www.w3.org/1999/xhtml" class="q-head q-bottom">
          <div class="q-title-row"><span class="q-letter" style="color:{col};">D</span> <span class="q-name">{esc(td.split(" (")[0])}</span></div>
          <div class="q-gloss">({esc(td.split(" (", 1)[1])}</div>
          <div class="q-desc">{esc(qd)}</div>
        </div>
      </foreignObject>

      <!-- Outer bridge labels -->
      <rect x="276" y="67.5" width="48" height="14" rx="1.5" fill="#CBE4F9"/>
      <text x="300" y="79" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="5" stroke-linejoin="round">A ↔ B</text>
      <rect x="267" y="87.5" width="66" height="11" rx="1.5" fill="#CBE4F9"/>
      <text x="300" y="96" text-anchor="middle" font-size="9.5" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="4" stroke-linejoin="round">seen both ways</text>

      <rect x="276" y="502.5" width="48" height="14" rx="1.5" fill="#CBE4F9"/>
      <text x="300" y="514" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="5" stroke-linejoin="round">C ↔ D</text>
      <rect x="267" y="522.5" width="66" height="11" rx="1.5" fill="#CBE4F9"/>
      <text x="300" y="531" text-anchor="middle" font-size="9.5" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="4" stroke-linejoin="round">seen both ways</text>

      <rect x="59" y="282.5" width="48" height="14" rx="1.5" fill="#CBE4F9"/>
      <text x="83" y="294" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="5" stroke-linejoin="round">A ↔ C</text>
      <rect x="50" y="302.5" width="66" height="11" rx="1.5" fill="#CBE4F9"/>
      <text x="83" y="311" text-anchor="middle" font-size="9.5" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="4" stroke-linejoin="round">seen both ways</text>

      <rect x="493" y="282.5" width="48" height="14" rx="1.5" fill="#CBE4F9"/>
      <text x="517" y="294" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="5" stroke-linejoin="round">B ↔ D</text>
      <rect x="484" y="302.5" width="66" height="11" rx="1.5" fill="#CBE4F9"/>
      <text x="517" y="311" text-anchor="middle" font-size="9.5" fill="#1E4E8C" paint-order="stroke" stroke="#CBE4F9" stroke-width="4" stroke-linejoin="round">seen both ways</text>

      <!-- Diagonal arm labels -->
      <text x="235" y="239" text-anchor="middle" font-size="13" font-weight="700" fill="#1E4E8C" transform="rotate(45 235 239)">A ↔ D</text>
      <text x="365" y="369" text-anchor="middle" font-size="13" font-weight="700" fill="#1E4E8C" transform="rotate(45 365 369)">A ↔ D</text>
      <text x="365" y="239" text-anchor="middle" font-size="13" font-weight="700" fill="#1E4E8C" transform="rotate(-45 365 239)">B ↔ C</text>
      <text x="235" y="369" text-anchor="middle" font-size="13" font-weight="700" fill="#1E4E8C" transform="rotate(-45 235 369)">B ↔ C</text>

      <!-- Central diamond label -->
      <text x="300" y="289" text-anchor="middle" font-size="12" font-weight="700" fill="#1F2933">Can’t decide</text>
      <text x="300" y="305" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1F2933">3+ boxes</text>
      <text x="300" y="321" text-anchor="middle" font-size="10" fill="#5A6670">no vote</text>
    </svg>
  </div>
  <div class="mat-footer">{esc(title)}  ·  Mat {n}  ·  {esc(version)}</div>
</section>
"""


def build_mats_and_matrix(sc: dict, out_dir: str, tmp_dir: str) -> tuple[str, str]:
    """Build A1 Shared Matrix (default) and A3 Shared Matrix + 4 Quadrant Mats."""
    os.makedirs(tmp_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    wstyles = get_world_styles(sc)
    sizes = get_matrix_sizes(sc)

    # 1. A1 Shared Matrix (default room-scale poster)
    a1_pdf = os.path.join(out_dir, "3a_Shared_Matrix_A1.pdf")
    if "A1" in sizes:
        html_a1 = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<style>
{base_css(wstyles)}
@page {{ size: 841mm 594mm; margin: 0; }}
{_matrix_css(1.0)}
</style></head>
<body>
{_matrix_section_html(sc, wstyles, 1.0)}
</body></html>
"""
        html_to_pdf(html_a1, a1_pdf, os.path.join(tmp_dir, "shared_matrix_a1.html"))

    # 2. A3 Shared Matrix (p.1) + 4 A3 Quadrant Mats (pp.2-5)
    a3_pdf = os.path.join(out_dir, "3b_Shared_Matrix_and_Mats_A3.pdf")
    a3_sections = []
    if "A3" in sizes:
        a3_sections.append(_matrix_section_html(sc, wstyles, 0.5))
    for n in range(1, 5):
        a3_sections.append(_mat_page_html(sc, wstyles, n))

    html_a3 = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<style>
{base_css(wstyles)}
@page {{ size: 420mm 297mm; margin: 0; }}
{_matrix_css(0.5)}
.mat-page {{ padding: 0; position: relative; }}
.mat-title-wrap {{ position: absolute; top: 4.2mm; left: 12mm; right: 12mm; display: flex; justify-content: center; }}
.mat-title {{ display: inline-flex; align-items: center; gap: 2.8mm; padding-bottom: 1.2mm; border-bottom: 0.45mm solid #2F4B5C; font-family: "IBM Plex Sans", sans-serif; font-size: 14.5pt; font-weight: 500; color: #3B4650; line-height: 1; }}
.mat-mk {{ width: 5.2mm; height: 5.2mm; flex: none; }}
.mat-num {{ font-size: 21pt; font-weight: 700; line-height: 0.95; }}
.mat-world {{ font-size: 15pt; font-weight: 700; }}
.mat-sep {{ color: #8A949C; }}
.mat-left {{ position: absolute; left: 10mm; top: 16.5mm; width: 400mm; height: 264mm; display: flex; align-items: center; justify-content: center; }}
.mat-svg {{ width: 400mm; height: 264mm; display: block; }}
.q-head {{ font-family: "IBM Plex Sans", Helvetica, Arial, sans-serif; line-height: 1.18; }}
.q-bottom {{ height: 104px; padding-bottom: 4px; display: flex; flex-direction: column; justify-content: flex-end; }}
.q-title-row {{ display: flex; align-items: baseline; gap: 5px; margin-bottom: 4px; }}
.q-letter {{ font-size: 21px; font-weight: 800; line-height: 1; }}
.q-name {{ font-size: 13px; font-weight: 700; color: #1F2328; line-height: 1.15; }}
.q-gloss {{ font-size: 12px; font-weight: 600; color: #2F4B5C; line-height: 1.15; margin-bottom: 4px; }}
.q-desc {{ font-family: "Source Serif Pro", Georgia, serif; font-size: 11px; font-style: italic; color: #2D3748; line-height: 1.22; }}
.mat-footer {{ position: absolute; left: 12mm; right: 12mm; bottom: 5mm; height: 5mm; font-family: "IBM Plex Sans", sans-serif; font-size: 9pt; color: #5A6670; text-align: center; line-height: 5mm; }}
</style></head>
<body>
{"".join(a3_sections)}
</body></html>
"""
    html_to_pdf(html_a3, a3_pdf, os.path.join(tmp_dir, "shared_matrix_and_mats_a3.html"))
    return a1_pdf, a3_pdf
