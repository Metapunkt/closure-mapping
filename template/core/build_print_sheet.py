"""Build 0_Print_and_Assembly_Sheet.pdf (1 page, A4 portrait)."""

from __future__ import annotations
import os
from .design import (
    base_css, esc, get_card_size_mm, get_world_styles, html_to_pdf, shape_svg,
)
from .modes import get_presentation_mode
from .schema import get_world_label


def build_print_sheet(sc: dict, out_dir: str, tmp_dir: str) -> str:
    meta = sc["meta"]
    title = meta["title"]
    version = meta["version"]
    pres = get_presentation_mode(meta["presentation"])
    wstyles = get_world_styles(sc)
    cw, ch = get_card_size_mm(sc)

    mf_keep_note = (
        " (keep it from table facilitators until 0:40)"
        if pres["secret_before_040"]
        else ""
    )

    world_cards_html = []
    for n in range(1, 5):
        st = wstyles[n]
        wl = get_world_label(sc, n)
        mk = shape_svg(st["shape"], fill="#fff", css_class="", style="width:3.4mm;height:3.4mm;vertical-align:-0.55mm;margin-right:1mm;")
        world_cards_html.append(
            f'<div class="w" style="background:{st["colour"]}">'
            f'<b>{mk}{n} · World {n}</b>{esc(wl)}<br>Deck {n} · Mat {n}'
            f'</div>'
        )

    shape_list = ", ".join(f"{n} {wstyles[n]['shape']}" for n in range(1, 5))

    html = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<style>
{base_css(wstyles)}
@page {{ size: 210mm 297mm; margin: 0; }}
.page {{ padding: 6mm 10.5mm 0 10.5mm; height: 297mm; }}
.hdr {{ border-radius: 1.2mm; background: #1F3446; padding: 2.4mm 5mm 2.6mm 5mm; align-items: center; }}
.hdr h1 {{ font-size: 19pt; }}
.hdr .right {{ font-size: 10pt; }}
h2 {{ font-family: "IBM Plex Sans"; font-size: 11pt; margin-top: 2.6mm; color: #1F3446; display: flex; align-items: center; gap: 2.2mm; }}
h2 .n {{ display: inline-flex; align-items: center; justify-content: center; width: 5mm; height: 5mm; border-radius: 50%; background: #1F3446; color: #fff; font-size: 8.8pt; }}
table {{ width: 100%; border-collapse: collapse; margin-top: 1.2mm; font-size: 8.8pt; line-height: 1.24; }}
th {{ background: #E8EDF1; font-family: "IBM Plex Sans"; font-weight: 600; font-size: 8.4pt; text-align: left; padding: 1.0mm 2mm; border-bottom: 0.3mm solid #B8C3CB; }}
td {{ padding: 0.75mm 2mm; border-bottom: 0.2mm solid #D5DCE1; vertical-align: top; }}
td.f {{ font-family: "IBM Plex Sans"; font-weight: 600; width: 54mm; }}
td.pcol {{ width: 26mm; white-space: nowrap; }}
.kits {{ display: flex; gap: 3.5mm; margin-top: 1.3mm; align-items: stretch; }}
.kit {{ flex: 1; border: 0.35mm solid #C9D1D7; border-radius: 1.1mm; overflow: hidden; display: flex; flex-direction: column; }}
.kit .kh {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.5pt; padding: 1.1mm 2.8mm; background: #E8EDF1; color: #1F3446; }}
.kit ul {{ list-style: none; padding: 1.2mm 2.8mm 1.5mm 2.8mm; flex: 1; }}
.kit li {{ position: relative; padding-left: 4.8mm; font-size: 8.8pt; line-height: 1.24; margin-top: 0.45mm; }}
.kit li::before {{ content: ""; position: absolute; left: 0.3mm; top: 0.75mm; width: 2.7mm; height: 2.7mm; border: 0.32mm solid #3B4650; border-radius: 0.45mm; }}
.worlds {{ display: flex; gap: 2.8mm; margin-top: 1.4mm; }}
.w {{ flex: 1; border-radius: 1mm; color: #fff; padding: 1.6mm 2.4mm; font-family: "IBM Plex Sans"; font-size: 8.4pt; line-height: 1.28; }}
.w b {{ display: block; font-size: 9.6pt; margin-bottom: 0.4mm; }}
.foot {{ bottom: 4mm; }}
</style></head>
<body><div class="page a4">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · Before the session</div><h1>Print and Assembly Sheet</h1></div>
    <div class="right">{esc(version)}</div>
  </div>

  <h2><span class="n">1</span><span>What to print</span></h2>
  <table>
    <tr><th>File</th><th>Paper</th><th>Sides</th><th>Copies</th></tr>
    <tr><td class="f">1 · Main Facilitator Run Sheet &amp; Notes (5 pp.)</td><td class="pcol">A4 portrait</td><td><b>pp. 1–2 double-sided (long-edge flip):</b> Kept-Sentences Form (p. 2) on reverse of run sheet. pp. 3–5 single-sided.</td><td>1, for main facilitator{esc(mf_keep_note)}</td></tr>
    <tr><td class="f">2 · Table Pack (10 pp.)</td><td class="pcol">A4 portrait</td><td><b>pp. 1–2 double-sided (long-edge flip):</b> Read-Back Card (p. 2) on back of run sheet. pp. 3–10 single-sided.</td><td>Run sheet + Read-Back: 1/table. Participant Sheet: 3–5/table (its world). Answer Sheet: 1 loose/table.</td></tr>
    <tr><td class="f">3a · Shared Matrix, A1 (1 p., default)</td><td class="pcol">A1 landscape</td><td>Single-sided (841 × 594 mm)</td><td>1 room-scale poster (or use A3 / flip chart)</td></tr>
    <tr><td class="f">3b · Shared Matrix &amp; Mats, A3 (5 pp.)</td><td class="pcol">A3 landscape</td><td>Single-sided (420 × 297 mm)</td><td>Matrix (p. 1): 1 backup if A1 not printed. Mats (pp. 2–5): 1/table for its world (A3, or A4 fit).</td></tr>
    <tr><td class="f">4 · Card Decks, All Worlds (8 pp.)</td><td class="pcol">A4 portrait</td><td><b>Double-sided, flip on long edge</b> (100% / actual size, no scaling): fronts on odd pages, backs aligned on even pages.</td><td>1 duplex sheet per table (2 pages), for that table’s world; cut up</td></tr>
  </table>

  <h2><span class="n">2</span><span>Colour and paper</span></h2>
  <table>
    <tr><th>Item</th><th>Colour</th><th>If printed in black and white</th></tr>
    <tr><td class="f">Participant Sheets, Answer Sheets, mats, card decks</td><td>Colour, so each world keeps its colour</td><td>Distinct by number and shape ({esc(shape_list)}); card backs also carry a distinct pattern.</td></tr>
    <tr><td class="f">Run sheets, Kept-Sentences Form, Read-Back Card, matrix</td><td>Colour</td><td>Shaded sections and SAY / DO markers stay readable in grey.</td></tr>
    <tr><td class="f">Card stock</td><td colspan="2">No fixed paper weight is required; heavier card stock (e.g. 200–250 gsm) makes the {cw:.0f} × {ch:.0f} mm cards easier to handle and stops backs showing through.</td></tr>
  </table>

  <h2><span class="n">3</span><span>Cutting and assembly</span></h2>
  <table>
    <tr><td class="f">Card deck sheet ({cw:.0f} × {ch:.0f} mm)</td><td>Cut on the dashed lines: 10 deck cards, 6 blank cards, and seat cards 1–5. Keep the orange notes reminder card on the table.</td></tr>
    <tr><td class="f">Table Pack</td><td>Keep the Table Answer Sheet loose: the table facilitator holds it until 0:25.</td></tr>
  </table>

  <h2><span class="n">4</span><span>Kit contents</span></h2>
  <div class="kits">
    <div class="kit"><div class="kh">Per table</div><ul>
      <li>the mat (A3 landscape, or A4 scaled to fit)</li>
      <li>the card deck, cut up (10 cards + 6 blanks + seat cards 1–5)</li>
      <li>a six-sided die</li>
      <li>a pad of orange sticky notes and sticky dots</li>
      <li>3–5 Situation Briefs (Participant Sheets) for that world</li>
      <li>1 loose Table Answer Sheet (held until 0:25)</li>
      <li>table facilitator run sheet with Read-Back Card on reverse</li>
      <li>pens</li>
    </ul></div>
    <div class="kit"><div class="kh">For the main facilitator</div><ul>
      <li>Main Facilitator Run Sheet and Notes{esc(mf_keep_note)}</li>
      <li>the shared matrix at A1 (default poster) or A3 (or copied onto a flip chart)</li>
      <li>pins or tape, and a marker for the matrix</li>
    </ul></div>
  </div>

  <h2><span class="n">5</span><span>Which world goes to which table</span></h2>
  <div class="worlds">
    {"".join(world_cards_html)}
  </div>
  <div class="foot">{esc(title)} · Print and Assembly Sheet · {esc(version)}</div>
</div></body></html>
"""

    out_pdf = os.path.join(out_dir, "0_Print_and_Assembly_Sheet.pdf")
    tmp_html = os.path.join(tmp_dir, "print_and_assembly.html")
    return html_to_pdf(html, out_pdf, tmp_html)
