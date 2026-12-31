"""Build 4_Card_Decks_All_Worlds.pdf (8 pages A4 portrait, 4 duplex front/back pairs)."""

from __future__ import annotations
import os
from .design import (
    back_pattern_svg_def, base_css, esc, get_card_size_mm, get_world_styles,
    html_to_pdf, mix_with_white, shape_svg,
)
from .modes import get_presentation_mode
from .schema import get_world_cards, get_world_label


def _card_front_html(
    n: int,
    st: dict[str, str],
    cw: float,
    ch: float,
    x: float,
    y: float,
    card_num: int | None = None,
    label: str = "",
    text: str = "",
    is_scenario: bool = False,
    blank: bool = False,
) -> str:
    col = st["colour"]
    mk = shape_svg(st["shape"], fill="#fff", css_class="", style="width:1.6mm;height:1.6mm;display:block;")
    scen_html = '<span class="scen">SCENARIO</span>' if is_scenario else ""
    if blank:
        body = (
            f'<div class="ck" style="color:{col}">DECK {n} · BLANK CARD</div>'
            f'<div class="bdesc">Something the deck missed. A short 1–2 word label, then one concrete fact from the brief.</div>'
            f'<div class="blines"><div class="bl"></div><div class="bl"></div><div class="bl"></div></div>'
        )
    else:
        up = label.upper()
        ls = 9.5 if len(up) <= 15 else (8.8 if len(up) <= 19 else 8.2)
        body = (
            f'<div class="ck" style="color:{col}">DECK {n} · CARD {card_num}</div>'
            f'<div class="clab" style="color:{col};font-size:{ls}pt">{esc(up)}</div>'
            f'<div class="ctxt">{esc(text)}</div>'
        )
    return (
        f'<div class="card" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{cw:.2f}mm;height:{ch:.2f}mm;">'
        f'<div class="cstrip" style="background:{col}">'
        f'<div class="cstrip-l">{scen_html}</div>'
        f'<div class="cstrip-r">{mk}<span>{n}</span></div>'
        f'</div>'
        f'<div class="cbody">{body}</div>'
        f'</div>'
    )


def _card_back_svg(n: int, st: dict[str, str], cw: float, ch: float, x: float, y: float, bleed: float = 0.8) -> str:
    col = st["colour"]
    tint = mix_with_white(col, 0.25)
    pat_id = f"pat-w{n}"
    bx = x - bleed
    by = y - bleed
    bw = cw + 2 * bleed
    bh = ch + 2 * bleed
    cx = bw / 2.0
    cy = bh / 2.0
    pw, ph = 25.0, 17.0
    px, py = cx - pw / 2.0, cy - ph / 2.0

    # Shape inside white panel (world-coloured)
    sx, sy, sr = cx - 5.2, cy - 1.4, 2.2
    if st["shape"] == "circle":
        sh_el = f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="{sr:.2f}" fill="{col}"/>'
    elif st["shape"] == "square":
        sh_el = f'<rect x="{sx-sr:.2f}" y="{sy-sr:.2f}" width="{2*sr:.2f}" height="{2*sr:.2f}" fill="{col}"/>'
    elif st["shape"] == "triangle":
        sh_el = f'<polygon points="{sx:.2f},{sy-sr*1.1:.2f} {sx+sr*1.1:.2f},{sy+sr*0.85:.2f} {sx-sr*1.1:.2f},{sy+sr*0.85:.2f}" fill="{col}"/>'
    else:
        sh_el = f'<polygon points="{sx:.2f},{sy-sr*1.15:.2f} {sx+sr*1.15:.2f},{sy:.2f} {sx:.2f},{sy+sr*1.15:.2f} {sx-sr*1.15:.2f},{sy:.2f}" fill="{col}"/>'

    return (
        f'<svg class="cback" style="left:{bx:.2f}mm;top:{by:.2f}mm;width:{bw:.2f}mm;height:{bh:.2f}mm;" '
        f'viewBox="0 0 {bw:.2f} {bh:.2f}" xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="0" y="0" width="{bw:.2f}" height="{bh:.2f}" fill="{col}"/>'
        f'<rect x="0" y="0" width="{bw:.2f}" height="{bh:.2f}" fill="url(#{pat_id})"/>'
        f'<rect x="{px:.2f}" y="{py:.2f}" width="{pw:.2f}" height="{ph:.2f}" rx="0.8" fill="#FFFFFF"/>'
        f'{sh_el}'
        f'<text x="{cx + 2.2:.2f}" y="{cy + 1.8:.2f}" text-anchor="middle" '
        f'font-family="IBM Plex Sans" font-weight="700" font-size="10.2" fill="{col}">{n}</text>'
        f'<text x="{cx:.2f}" y="{cy + 6.4:.2f}" text-anchor="middle" '
        f'font-family="IBM Plex Sans" font-weight="700" font-size="2.3" letter-spacing="0.18" fill="{col}">DECK {n}</text>'
        f'</svg>'
    )


def build_decks(sc: dict, out_dir: str, tmp_dir: str) -> str:
    os.makedirs(tmp_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    meta = sc["meta"]
    title = meta["title"]
    version = meta["version"]
    pres = get_presentation_mode(meta["presentation"])
    wstyles = get_world_styles(sc)
    cw, ch = get_card_size_mm(sc)

    # Centred 4x4 grid on A4 (210 x 297 mm) -> exact 1-to-1 long-edge duplex registration!
    gx, gy = 4.0, 4.0
    total_w = 4 * cw + 3 * gx
    x0 = (210.0 - total_w) / 2.0
    y0 = 28.0

    # Shared SVG pattern defs (hidden svg at top of body)
    pat_defs = "".join(
        back_pattern_svg_def(f"pat-w{n}", wstyles[n]["pattern"], mix_with_white(wstyles[n]["colour"], 0.25))
        for n in range(1, 5)
    )

    pages_html = []
    for n in range(1, 5):
        st = wstyles[n]
        col = st["colour"]
        cs = get_world_cards(sc, n)
        wlabel = get_world_label(sc, n)
        place = sc["worlds"][str(n)]["place"]
        hdr_mk = shape_svg(st["shape"], fill="#fff", css_class="", style="width:5.2mm;height:5.2mm;flex:none;")

        front_cards = []
        back_cards = []
        slots: list[int | str] = list(range(1, 11)) + ["blank"] * 6
        for idx, slot in enumerate(slots):
            c_idx, r_idx = idx % 4, idx // 4
            fx = x0 + c_idx * (cw + gx)
            fy = y0 + r_idx * (ch + gy)
            # Mirrored X for long-edge duplex flip: 210 - fx - cw
            bx = 210.0 - fx - cw
            by = fy
            if slot == "blank":
                front_cards.append(_card_front_html(n, st, cw, ch, fx, fy, blank=True))
            else:
                card_obj = cs[int(slot)]
                is_scen = bool(pres["mark_scenario_cards"] and card_obj.get("is_scenario"))
                front_cards.append(
                    _card_front_html(
                        n, st, cw, ch, fx, fy,
                        card_num=int(slot),
                        label=card_obj["label"],
                        text=card_obj["text"],
                        is_scenario=is_scen,
                        blank=False,
                    )
                )
            back_cards.append(_card_back_svg(n, st, cw, ch, bx, by))

        # Seat cards & Orange notes row below the 4x4 grid
        extras_y = y0 + 4 * ch + 3 * gy + 8.0
        seat_strips = "".join(
            f'<div class="sstrip">SEAT {i}</div>' for i in range(1, 6)
        )

        front_page = f"""
<section class="page a4">
  <div class="dhdr" style="background:{col}">
    <div class="dhdr-l">
      {hdr_mk}
      <span class="dbig">{n}</span>
      <div>
        <div class="dkick">{esc(title)} · Card deck, world {n} · {esc(version)}</div>
        <div class="dsub">Deck {n} · World {n} · {esc(wlabel)} · {esc(place)} · cut on the dashed lines</div>
      </div>
    </div>
  </div>
  {"".join(front_cards)}
  <div class="extras" style="top:{extras_y:.2f}mm;">
    <div class="ebox">
      <div class="etitle">SEAT CARDS · one each, for the die</div>
      {seat_strips}
    </div>
    <div class="ebox orange">
      <div class="otitle">ORANGE NOTES · keep on the table</div>
      <div class="op1">Something from your own life or work that the brief brings to mind? Write it on an orange note, no name needed. As many as you like.</div>
      <div class="op2">Stick it beside the box or card it speaks to. Read aloud anonymously and dot 2 orange notes at 0:22–0:25.</div>
    </div>
  </div>
  <div class="foot">{esc(title)} · Card deck, world {n} · {esc(version)}</div>
</section>
"""

        back_page = f"""
<section class="page a4">
  {"".join(back_cards)}
  <div class="foot">{esc(title)} · Card deck backs, world {n} (double-sided, flip on long edge) · {esc(version)}</div>
</section>
"""
        pages_html.append(front_page)
        pages_html.append(back_page)

    html = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<style>
{base_css(wstyles)}
@page {{ size: 210mm 297mm; margin: 0; }}
.dhdr {{ position: absolute; left: 15mm; right: 15mm; top: 8mm; height: 14mm; border-radius: 1.2mm; color: #fff; padding: 0 4mm; display: flex; align-items: center; }}
.dhdr-l {{ display: flex; align-items: center; gap: 3mm; }}
.dbig {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 22pt; line-height: 1; }}
.dkick {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: 7pt; opacity: 0.9; }}
.dsub {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9pt; margin-top: 0.5mm; }}
.card {{ position: absolute; border: 0.22mm dashed #8A949C; background: #fff; overflow: hidden; display: flex; flex-direction: column; }}
.cstrip {{ height: 2.3mm; padding: 0 1.4mm; display: flex; align-items: center; justify-content: space-between; color: #fff; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 5.8pt; line-height: 1; }}
.cstrip-l {{ display: flex; align-items: center; }}
.cstrip-r {{ display: flex; align-items: center; gap: 0.9mm; }}
.scen {{ font-size: 4.8pt; letter-spacing: 0.06em; background: rgba(255,255,255,0.22); padding: 0.15mm 0.8mm; border-radius: 0.4mm; }}
.cbody {{ flex: 1; padding: 0.9mm 1.7mm 0.7mm 1.7mm; display: flex; flex-direction: column; }}
.ck {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 5.3pt; letter-spacing: 0.03em; line-height: 1.1; }}
.clab {{ font-family: "Plex Cond"; font-weight: 700; line-height: 1.05; margin-top: 0.45mm; }}
.ctxt {{ font-family: "Plex Cond"; font-weight: 400; font-size: 8.0pt; line-height: 1.12; color: #1C2329; margin-top: 0.65mm; }}
.bdesc {{ font-family: "Plex Cond"; font-weight: 400; font-size: 6.7pt; line-height: 1.1; color: #4A5560; margin-top: 0.5mm; }}
.blines {{ margin-top: auto; padding-bottom: 0.6mm; }}
.bl {{ border-bottom: 0.22mm dotted #8A949C; height: 4.4mm; }}
.cback {{ position: absolute; display: block; }}
.extras {{ position: absolute; left: 15mm; right: 15mm; display: flex; justify-content: center; gap: 8mm; }}
.ebox {{ width: 63mm; height: 45mm; border: 0.25mm dashed #8A949C; padding: 1.8mm 2.8mm; background: #fff; display: flex; flex-direction: column; }}
.ebox.orange {{ background: #FBF1E3; }}
.etitle {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 6.3pt; color: #5A6670; margin-bottom: 1.1mm; }}
.sstrip {{ flex: 1; border: 0.22mm dashed #9AA3AA; background: #fff; display: flex; align-items: center; justify-content: center; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 8.8pt; color: #1C2329; margin-top: -0.22mm; }}
.otitle {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 6.8pt; color: #B46910; margin-bottom: 2mm; }}
.op1 {{ font-family: "Source Serif Pro"; font-size: 7.9pt; line-height: 1.15; color: #1C2329; margin-bottom: 2mm; }}
.op2 {{ font-family: "IBM Plex Sans"; font-size: 7.0pt; line-height: 1.15; color: #5A6670; }}
.foot {{ bottom: 4.5mm; }}
</style></head>
<body>
<svg width="0" height="0" style="position:absolute"><defs>{pat_defs}</defs></svg>
{"".join(pages_html)}
</body></html>
"""

    out_pdf = os.path.join(out_dir, "4_Card_Decks_All_Worlds.pdf")
    tmp_html = os.path.join(tmp_dir, "card_decks.html")
    return html_to_pdf(html, out_pdf, tmp_html)
