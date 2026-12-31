"""Build 2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf (10 pages A4 portrait)."""

from __future__ import annotations
import os
from .design import (
    base_css, esc, fmt_inline, get_world_styles, html_to_pdf, shape_svg,
)
from .modes import get_output_mode
from .schema import get_prompt3_options, get_quads4, get_rescue_prompts

OVERVIEW = (
    "Today, 60 minutes. Place 7 min · speaker 1 · talk and move 6 · orange notes 3 · "
    "your map 5 · our answers 7 · then 20 min all together."
)


def build_table_pack(sc: dict, out_dir: str, tmp_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(tmp_dir, exist_ok=True)

    meta = sc["meta"]
    title = meta["title"]
    version = meta["version"]
    out_mode = get_output_mode(meta["output"], meta.get("horizon", ""), meta.get("horizon_short", ""))
    quads4 = get_quads4(sc)
    p3 = sc["prompt3"]
    p3_opts = get_prompt3_options(sc)
    qs = sc["questions"]
    rescue = get_rescue_prompts(sc)
    wstyles = get_world_styles(sc)
    compact = bool(sc.get("layout", {}).get("story_compact", False))

    def foot(page_num: int) -> str:
        return f'<div class="foot">{esc(title)} · Table Pack: Run Sheet, Stories and Speaker Sheets · {esc(version)} · page {page_num}</div>'

    # ======================= PAGE 1: TABLE FACILITATOR RUN SHEET =======================
    p2_parenthetical = (
        "(what the map says must shift or be overcome, without steering)"
        if out_mode["id"] == "recommend"
        else "(what the map says is likely to shift or stay stuck, without steering)"
    )
    noun = out_mode["noun"]
    rescue_rows = "".join(
        f'<div class="row"><span class="k">{esc(lab)}</span><span class="say"><span class="chip say">SAY</span><span class="q">{esc(q)}</span></span></div>'
        for lab, q in rescue
    )
    lf_rows = []
    for n in range(1, 5):
        w = sc["worlds"][str(n)]
        st = wstyles[n]
        mk = shape_svg(st["shape"], fill="#fff", css_class="lfm")
        lf_rows.append(
            f'<tr>'
            f'<td class="wn" style="background:{st["colour"]}">{mk}World {n}</td>'
            f'<td class="wl">{esc(w["axis1"])} · {esc(w["axis2"])}</td>'
            f'<td>{esc(w["listen_for"])}</td>'
            f'</tr>'
        )

    tf_compact_cls = " tf-compact" if len(rescue) > 3 else ""

    p1 = f"""
<section class="page a4 tf1{tf_compact_cls}">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · All worlds</div><h1>Table Facilitator Run Sheet</h1></div>
    <div class="right">1 COPY PER TABLE</div>
  </div>
  <div class="prep">0:04 to 0:40 · One table, one world. You keep it moving; the table decides.</div>

  <table class="run">
    <tr><th class="t">Time</th><th>Say / Do <span class="hleg"><span class="chip say">SAY</span>words read aloud<span class="chip do" style="margin-left:4mm">DO</span>what you do</span></th></tr>
    <tr class="sec before"><td colspan="2">Before the table starts</td></tr>
    <tr class="before"><td class="time">Before</td><td class="body">Seat cards 1–5 in front of the chairs. Mat, cards, die, orange notes and dots on the table. <b>Hold the Table Answer Sheet until 0:25.</b></td></tr>

    <tr class="sec tables"><td colspan="2">At the table<span class="rng">0:04–0:37</span></td></tr>
    <tr class="tables"><td class="time">0:04–0:08</td><td class="body">One person reads the Situation Brief aloud. Explain any word if asked.</td></tr>
    <tr class="tables"><td class="time">0:08–0:15</td><td class="body"><span class="lead">Place.</span> Deal the 10 cards, two each or in pairs; everyone places at once, quietly. <b>Blank cards</b> may be used now, during silent placement, or later during talk and move, for something in the brief the deck missed. Point to the orange notes when someone shares a story from their own life.</td></tr>
    <tr class="tables"><td class="time">0:15–0:16</td><td class="body"><span class="lead">Speaker.</span> A volunteer, or roll the die for a seat card (1 to 5); on a 6, roll again. If the die lands on someone who already spoke or was already picked, they may decline and roll again. One other person may stand with the speaker.</td></tr>
    <tr class="tables"><td class="time">0:16–0:22</td><td class="body"><span class="lead">Talk and move.</span> Anyone may propose moving a card: say where and why from the brief, then ask <span class="say"><span class="chip say">SAY</span><span class="q">“Anyone against?”</span></span> once. <b>No objection — move it.</b> If someone disagrees, hear why briefly; if the table still sees it two ways, place it on the bridge between those two boxes (outer or diagonal), or in the centre diamond if pulled more than two ways. <b>No vote.</b> Jot quietly on the Read-Back Card.</td></tr>
    <tr class="tables"><td class="time">0:22–0:25</td><td class="body"><span class="lead">Orange notes.</span> Read any orange notes aloud anonymously, place them on the mat alongside the deck cards, and put a sticky dot on the <b>2 orange notes</b> the table will carry to the whole room. <b>Choosing the two:</b> anyone may suggest a note. Ask once whether anyone wants a different note carried; if there is no agreement, carry the two suggested first.</td></tr>
    <tr class="tables"><td class="time">0:25–0:30</td><td class="body"><span class="lead">Read-back (overleaf).</span> Put out the Table Answer Sheet at 0:25 so everyone can see the five checkboxes during Prompt 3. Use the 3 cues overleaf in your own words: name what is physically on the mat, offer a brief, light shadow of an analysis, and let the table build on it or push back. Prompt 2 uses foresight logic {esc(p2_parenthetical)}. <b>Their words win; close but not the same = keep both.</b></td></tr>
    <tr class="tables"><td class="time">0:30–0:37</td><td class="body"><span class="lead">Our answers.</span> The table fills in Question 1 and Question 2 on the Table Answer Sheet. At 0:35: <span class="say"><span class="chip say">SAY</span><span class="q">“Two minutes: Question 2 now.”</span></span> At 0:37: <span class="say"><span class="chip say">SAY</span><b>“Stop.”</b></span></td></tr>

    <tr class="sec handoff"><td colspan="2">Hand-off<span class="rng">0:37–0:40</span></td></tr>
    <tr class="handoff"><td class="time">0:37–0:40</td><td class="body"><span class="lead">Copy your row.</span> Copy the Read-Back Card, including its shaded bottom band (who is missing, our {esc(noun)} and the card that matters most), onto your world’s row of the shared matrix, one cell per arrow. Copy straight onto the matrix, or onto a flip-chart copy of it. <b>Bring your table’s undotted orange notes</b> to the matrix for the whole room.</td></tr>
    <tr class="handoff"><td class="time">0:40</td><td class="body"><span class="lead">Hand off.</span> The speaker takes the <b>Table Answer Sheet and the 2 dotted orange notes</b> to the whole room. Hand the Read-Back Card to the main facilitator. The table facilitator brings the undotted orange notes.</td></tr>
  </table>

  <div class="two">
    <div class="ifs">
      <div class="h">If this happens (to the whole table, never a named person)</div>
      {rescue_rows}
    </div>
    <div class="dont">
      <div class="h">Do not:</div>
      <div>move a card · fill an empty box · ask anyone to defend a card · tick or score aloud · say thin, missed or wrong.</div>
    </div>
  </div>

  <div class="listen">
    <div class="h">Listen for (by world)</div>
    <table class="lf">{"".join(lf_rows)}</table>
  </div>
  {foot(1)}
</section>
"""

    # ======================= PAGE 2: READ-BACK CARD =======================
    p3_cue = (
        f"Point to the five options on the Table Answer Sheet ({p3['gloss']}). "
        f"Ask which fits best here — or let the table say it in its own words."
    )
    p2_mlines = "".join(f'<div class="rbm-ln">{esc(line)}</div>' for line in out_mode["prompt2_matrix_lines"])
    p3_mlines = "".join(f'<div class="rbm-ln"><span class="cb"></span>{esc(opt)}</div>' for opt in p3_opts)
    world_pills = "".join(
        f'<span class="wpill" style="border-color:{wstyles[n]["colour"]};color:{wstyles[n]["colour"]}">{n}</span>'
        for n in range(1, 5)
    )

    p2 = f"""
<section class="page a4 rb-page">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · All worlds</div><h1>Read-Back Card</h1></div>
    <div class="right"><div class="r2">Back of the run sheet</div><div>1 COPY PER TABLE</div></div>
  </div>
  <div class="rb-sub">
    <div class="l">Jot quietly during the talk · use these 3 cues at 0:25</div>
    <div class="r">World {world_pills}</div>
  </div>

  <div class="rb-band">DURING READ-BACK · 0:25–0:30 (TABLE ANSWER SHEET OUT ON TABLE)</div>
  <p class="rb-intro"><b>Your map, in your words.</b> Use each cue in your own natural words — never as a script. Offer a brief, light shadow of an analysis and let the table build on it or push back. What the table says goes in the box below, and it wins.</p>

  <table class="rb-t">
    <tr>
      <td class="rbl"><div class="rbt">1 · Weight &amp; emptiness</div><div class="rbc">Name where the cards clustered, what stayed thin, and any cards on a bridge or in the centre diamond. Offer a brief, tentative shadow of an analysis — held lightly — and ask the table to build on it or push back.</div></td>
      <td class="rbm">
        <div class="rbm-h">→ matrix: weight and emptiness</div>
        <div class="rbm-ln">weight in box: ________ &nbsp;&nbsp; cards: ________</div>
        <div class="rbm-ln">looks nearly empty: ____________________</div>
        <div class="rbm-ln">bridges (outer or diagonal), as many as there are:</div>
        <div class="rbm-ln">____ ↔ ____ &nbsp; ____ ↔ ____ &nbsp; ____ ↔ ____</div>
        <div class="rbm-ln">____ ↔ ____ &nbsp; ____ ↔ ____ &nbsp; ____ ↔ ____</div>
        <div class="rbm-ln">in the centre diamond (3+ boxes): ________</div>
      </td>
    </tr>
    <tr>
      <td class="rbl"><div class="rbt">2 · Change (foresight logic)</div><div class="rbc">{esc(sc["objective"]["prompt2_cue"])}</div></td>
      <td class="rbm">
        <div class="rbm-h">→ matrix: change</div>
        {p2_mlines}
      </td>
    </tr>
    <tr>
      <td class="rbl"><div class="rbt">3 · {esc(p3["heading"])}</div><div class="rbc">{esc(p3_cue)}</div></td>
      <td class="rbm">
        <div class="rbm-h">→ matrix: {esc(p3["heading"].lower())}</div>
        <div class="rbm-it">the table ticks its choice in question 2</div>
        {p3_mlines}
      </td>
    </tr>
  </table>

  <div class="rb-own">
    <div class="rb-oh"><b>What the table says, in its own words</b> <i>Close to yours but not the same? Keep both.</i></div>
    <div class="rb-wl"></div>
    <div class="rb-wl"></div>
  </div>

  <div class="rb-rem">Offer a light shadow of an analysis; their words win; close but not the same = keep both.</div>

  <div class="rb-band gold">ADD AT 0:37 · FROM TABLE ANSWER SHEET</div>
  <table class="rb-add">
    <tr><td class="al">Who is missing (from Q1)</td><td class="aw"><div class="awl"></div></td><td class="at">→ matrix: Weight and emptiness</td></tr>
    <tr><td class="al">{esc(out_mode["readback_band_row2"])}</td><td class="aw"><div class="awl"></div></td><td class="at">→ matrix: Change</td></tr>
    <tr><td class="al">Card that matters most (from Q2)</td><td class="aw"><div class="awl"></div></td><td class="at">→ matrix: Card that matters most</td></tr>
  </table>
  <div class="rb-copy">Then copy this card straight onto your table’s row of the shared matrix (or a flip-chart copy), one cell per arrow, and hand it in.</div>
  {foot(2)}
</section>
"""

    # ======================= PAGES 3–10: WORLDS 1–4 =======================
    world_pages = []
    for n in range(1, 5):
        w = sc["worlds"][str(n)]
        st = wstyles[n]
        col = st["colour"]
        tint = st["tint"]
        dark = st["dark"]
        mk = shape_svg(st["shape"], fill="#fff", css_class="mk")

        who_html = "".join(
            f'<li><b>{esc(a["name"])}</b> {esc(a["description"])}</li>'
            for a in sc["brief"]["who"]
        )
        p_page_num = 2 + (n - 1) * 2 + 1
        a_page_num = p_page_num + 1
        comp_cls = " ps-compact" if compact else ""

        # Participant Sheet
        ps = f"""
<section class="page a4 ps{comp_cls}" style="--wc:{col};--wt:{tint};--wd:{dark};">
  <div class="hdr whdr">
    <div><div class="kicker">{esc(title)} · Participants</div>
      <h1>{mk}<span class="big">{n}</span><span>Participant Sheet, World {n}</span></h1></div>
    <div class="right">PRINT 3–5 COPIES PER TABLE</div>
  </div>
  <div class="wsub"><div class="l">Situation Brief · {esc(w["axis1"])} and {esc(w["axis2"])}</div><div class="r">Deck {n} · Mat {n}</div></div>
  <div class="today">{fmt_inline(sc["objective"]["participant_opener"])}</div>
  <h2 class="psh"><span class="n">1</span><span>Context</span></h2>
  <p class="psb">{esc(sc["brief"]["context"])}</p>
  <h2 class="psh"><span class="n">2</span><span>Who is involved</span></h2>
  <ul class="who">{who_html}</ul>
  <h2 class="psh"><span class="n">3</span><span>The situation right now</span></h2>
  <div class="sit">{esc(w["now"])}</div>
  <div class="tq"><b>4 · Your table’s question:</b> <b>{esc(w["question"])}</b></div>
  <div class="mh"><span class="t">Your mat</span><span class="s">Seen two ways: bridge. Pulled three or more ways: centre diamond. No vote.</span></div>
  <table class="pmat">
    <tr><th></th><th>PAST (Before now)</th><th>FUTURE (Ahead)</th></tr>
    <tr><td class="ax"><b>DISTAL</b><span>(Outward, at a distance)</span></td>
      <td><b class="q">A · {esc(quads4[0][1])}</b>{esc(quads4[0][2])}</td>
      <td><b class="q">B · {esc(quads4[1][1])}</b>{esc(quads4[1][2])}</td></tr>
    <tr><td class="ax"><b>DEEP</b><span>(Nested, active layers)</span></td>
      <td><b class="q">C · {esc(quads4[2][1])}</b>{esc(quads4[2][2])}</td>
      <td><b class="q">D · {esc(quads4[3][1])}</b>{esc(quads4[3][2])}</td></tr>
  </table>
  <div class="pstrip">{esc(OVERVIEW)}</div>
  {foot(p_page_num)}
</section>
"""

        # Table Answer Sheet
        opts_html = "".join(f'<label><span class="cb"></span>{esc(opt)}</label>' for opt in p3_opts)
        if out_mode["id"] == "recommend":
            q2_fields = f"""
    <div class="fl"><span class="lab">The unfairness is</span><span class="ln"></span><span class="hint">what kind of unfairness, in your own words</span></div>
    <div class="fl"><span class="lab">between</span> <span>who is badly affected:</span><span class="ln"></span></div>
    <div class="fl"><span>and who is in a privileged or entitled position:</span><span class="ln"></span></div>
    <div class="wot"><span class="lab">{esc(p3["heading"])} here</span><span class="hint">tick during Read-Back Prompt 3 ({esc(p3["gloss"])}):</span>
      <div class="opts">{opts_html}</div>
    </div>
    <div class="fl"><span class="lab">We recommend</span><span class="ln"></span><span class="hint">what should happen</span></div>
    <div class="fl"><span class="lab">carried out with</span><span class="ln"></span><span class="hint">which people</span></div>
    <div class="fl"><span class="lab">who should be able to say no to this plan</span><span class="ln"></span><span class="yn">Can they say no now? <label><span class="cb"></span>yes</label><label><span class="cb"></span>not yet</label></span></div>
    <div class="fl"><span class="lab">The card that matters most for this</span><span class="ln"></span><span class="hint">its label or its words</span></div>"""
        else:
            h = esc(out_mode["horizon"])
            q2_fields = f"""
    <div class="fl"><span class="lab">In this world, by {h} we expect</span><span class="ln"></span></div>
    <div class="fl"><span class="ln"></span></div>
    <div class="fl"><span class="lab">because the map shows</span><span class="ln"></span></div>
    <div class="fl"><span class="ln"></span></div>
    <div class="wot"><span class="lab">{esc(p3["heading"])} here</span><span class="hint">tick during Read-Back Prompt 3 ({esc(p3["gloss"])}):</span>
      <div class="opts">{opts_html}</div>
    </div>
    <div class="fl"><span class="lab">We would change our view if</span><span class="ln"></span></div>
    <div class="fl"><span class="lab">The card that matters most for this</span><span class="ln"></span><span class="hint">its label or its words</span></div>"""

        ans = f"""
<section class="page a4 ans" style="--wc:{col};--wt:{tint};--wd:{dark};">
  <div class="hdr whdr">
    <div><div class="kicker">{esc(title)} · One table, one world</div>
      <h1>{mk}<span class="big">{n}</span><span>Table Answer Sheet, World {n}</span></h1></div>
    <div class="right">1 LOOSE COPY PER TABLE</div>
  </div>
  <div class="wsub"><div class="l">Speaker’s Sheet · {esc(w["axis1"])} and {esc(w["axis2"])}</div><div class="r">Held by table facilitator until 0:25; speaker takes to whole room at 0:40</div></div>

  <div class="spk">
    <div class="t"><b>Speaker:</b> a volunteer, or the die picks a seat card (1 to 5); on a 6, roll again. If the die lands on someone who already spoke or was already picked, they may decline and roll again. One other person may stand with the speaker.</div>
    <div class="seat"><span>Speaker’s seat number:</span><span class="line"></span></div>
  </div>

  <h2 class="oa">Our answers <span>Two questions. Plain words are best. Short answers are fine.</span></h2>

  <div class="q">
    <div class="qh">Question 1 <span class="qt">{esc(qs["q1"])}</span></div>
    <div class="wl"></div><div class="wl"></div><div class="wl"></div><div class="wl"></div><div class="wl"></div>
  </div>

  <div class="q2">
    <div class="qh">Question 2</div>
    <div class="note">In the whole room, the speaker reads {esc(out_mode["speaker_instruction"])}.</div>
    <div class="intro">{esc(out_mode["q2_lead"])}</div>
    {q2_fields}
  </div>

  <div class="stop">Stop writing at 0:37. At 0:40, the speaker takes this sheet and the 2 dotted orange notes to the whole room and reads {esc(out_mode["speaker_instruction"])}.</div>
  {foot(a_page_num)}
</section>
"""
        world_pages.append(ps)
        world_pages.append(ans)

    html = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<style>
{base_css(wstyles)}
@page {{ size: 210mm 297mm; margin: 0; }}
.page {{ padding: 6mm 9mm 0 9mm; }}

/* Shared header tweaks */
.hdr {{ border-radius: 1.2mm; padding: 2.2mm 5mm 2.4mm 5mm; }}
.hdr h1 {{ font-size: 19.5pt; }}
.prep {{ margin: 1.9mm 0 1.7mm 0; padding: 1.15mm 3mm; background: #F3F5F7; border-left: 1mm solid #8A98A4; font-family: "IBM Plex Sans"; font-weight: 600; font-size: 9.8pt; line-height: 1.3; }}

/* Page 1: Table Facilitator Run Sheet */
table.run {{ width: 100%; border-collapse: collapse; }}
table.run th {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: 8pt; letter-spacing: 0.08em; text-transform: uppercase; color: #fff; background: var(--navy); text-align: left; padding: 1.2mm 2mm; }}
table.run th.t {{ width: 24mm; }}
.hleg {{ float: right; font-weight: 500; letter-spacing: 0; text-transform: none; font-size: 8pt; color: #E3EAF0; }}
table.run td {{ vertical-align: top; padding: 0.85mm 2mm 0.9mm 2mm; border-bottom: 0.2mm solid #DDE3E7; }}
td.time {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 11.5pt; color: var(--navy); white-space: nowrap; letter-spacing: -0.01em; font-variant-numeric: tabular-nums; }}
td.body {{ font-size: 9.45pt; line-height: 1.23; }}
.lead {{ font-family: "IBM Plex Sans"; font-weight: 700; }}
tr.sec td {{ padding: 0.65mm 2mm; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 8.6pt; letter-spacing: 0.07em; text-transform: uppercase; border-bottom: none; }}
tr.sec td .rng {{ font-weight: 600; letter-spacing: 0.02em; margin-left: 2mm; text-transform: none; font-size: 8.9pt; }}
tr.sec.before td {{ background: #ECEFF1; color: #37434C; border-left: 1.4mm solid #6B7A85; }}
tr.sec.tables td {{ background: var(--tables); color: #1E3A52; border-left: 1.4mm solid #2F5573; }}
tr.sec.handoff td {{ background: var(--handoff); color: #5E4310; border-left: 1.4mm solid #B0842E; }}
tr.before td.time {{ box-shadow: inset 1.4mm 0 0 #6B7A85; }}
tr.tables td.time {{ box-shadow: inset 1.4mm 0 0 #2F5573; }}
tr.handoff td.time {{ box-shadow: inset 1.4mm 0 0 #B0842E; }}
tr.tables td {{ background: #FBFCFD; }}
tr.handoff td {{ background: #FEFBF5; }}
tr.before td {{ background: #FCFCFD; }}
.say {{ background: var(--say-bg); border-left: 0.8mm solid var(--say-bar); padding: 0.25mm 1.5mm 0.35mm 1.5mm; border-radius: 0 0.8mm 0.8mm 0; }}
.say .q {{ font-style: italic; }}
.chip {{ display: inline-block; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 6.5pt; letter-spacing: 0.08em; padding: 0.15mm 1.1mm 0.2mm 1.1mm; border-radius: 0.7mm; vertical-align: 0.35mm; margin-right: 1.2mm; line-height: 1.35; }}
.chip.say {{ background: #243B4F; color: #fff; }}
.chip.do {{ background: #fff; color: #3B4650; border: 0.3mm solid #8A98A4; }}
.hleg .chip.say {{ background: #DCE6EE; color: #1B3144; }}
.hleg .chip.do {{ background: transparent; color: #fff; border-color: #B9C6D1; }}
.two {{ display: flex; gap: 3mm; margin-top: 2mm; }}
.ifs {{ flex: 1.28; border: 0.3mm solid #C9D1D7; border-radius: 1mm; padding: 1.3mm 2.4mm 1.5mm 2.4mm; font-size: 9.2pt; line-height: 1.28; }}
.ifs .h, .dont .h {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.3pt; margin-bottom: 0.4mm; }}
.ifs .row {{ display: flex; gap: 1.4mm; margin-top: 0.45mm; align-items: baseline; }}
.ifs .k {{ font-family: "IBM Plex Sans"; font-weight: 700; white-space: nowrap; }}
.dont {{ flex: 0.72; border: 0.35mm solid #C58B8B; background: #FBF3F3; border-radius: 1mm; padding: 1.3mm 2.4mm; font-family: "IBM Plex Sans"; font-size: 9.2pt; line-height: 1.3; }}
.listen {{ margin-top: 2mm; }}
.listen .h {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.8pt; margin-bottom: 0.7mm; }}
table.lf {{ width: 100%; border-collapse: collapse; }}
table.lf td {{ vertical-align: top; padding: 0.85mm 2mm; border-bottom: 0.2mm solid #E1E6EA; font-size: 8.9pt; line-height: 1.24; }}
table.lf td.wn {{ width: 23mm; color: #fff; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.5pt; white-space: nowrap; }}
table.lf td.wl {{ width: 39mm; font-family: "IBM Plex Sans"; font-size: 8.8pt; color: var(--ink2); }}
.lfm {{ width: 3mm; height: 3mm; vertical-align: -0.45mm; margin-right: 1.3mm; }}
.tf-compact table.run td {{ padding: 0.65mm 2mm 0.7mm 2mm; }}
.tf-compact td.body {{ font-size: 9.2pt; line-height: 1.19; }}
.tf-compact .ifs {{ font-size: 8.8pt; line-height: 1.22; }}
.tf-compact table.lf td {{ padding: 0.7mm 2mm; font-size: 8.7pt; }}

/* Page 2: Read-Back Card */
.rb-page {{ padding: 6.5mm 10.5mm 0 10.5mm; }}
.rb-page .hdr .r2 {{ font-size: 8.8pt; font-weight: 500; opacity: 0.9; margin-bottom: 0.6mm; }}
.rb-sub {{ display: flex; justify-content: space-between; align-items: center; background: #EEF2F5; border-left: 1.2mm solid var(--navy); padding: 1.6mm 3.5mm; margin-top: 2mm; font-family: "IBM Plex Sans"; }}
.rb-sub .l {{ font-weight: 700; font-size: 10.5pt; color: var(--navy); }}
.rb-sub .r {{ font-weight: 600; font-size: 9.5pt; color: var(--navy); display: flex; align-items: center; gap: 1.6mm; }}
.wpill {{ display: inline-flex; align-items: center; justify-content: center; width: 5.2mm; height: 5.2mm; border-radius: 50%; border: 0.45mm solid; font-weight: 700; font-size: 9pt; background: #fff; }}
.rb-band {{ background: var(--navy); color: #fff; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.8pt; letter-spacing: 0.04em; padding: 1.4mm 3.5mm; border-radius: 0.8mm; margin-top: 2.4mm; }}
.rb-band.gold {{ background: #8A6A2F; }}
.rb-intro {{ font-size: 9.5pt; line-height: 1.3; margin-top: 1.6mm; }}
.rb-intro b {{ font-family: "IBM Plex Sans"; color: var(--navy); font-size: 10.2pt; }}
table.rb-t {{ width: 100%; border-collapse: collapse; margin-top: 2mm; }}
table.rb-t td {{ border: 0.25mm solid #C9D1D7; padding: 2.2mm 3mm; vertical-align: top; }}
td.rbl {{ width: 49%; }}
td.rbm {{ width: 51%; background: #F7F8FA; }}
.rbt {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 10.5pt; color: var(--navy); margin-bottom: 1mm; }}
.rbc {{ font-size: 9.6pt; line-height: 1.3; }}
.rbm-h {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.4pt; color: var(--navy); margin-bottom: 1.2mm; }}
.rbm-it {{ font-style: italic; font-size: 8.8pt; color: var(--muted); margin-bottom: 1mm; }}
.rbm-ln {{ font-family: "IBM Plex Sans"; font-size: 9.4pt; line-height: 1.42; }}
.rbm-ln .cb {{ margin-right: 1.6mm; }}
.rb-own {{ margin-top: 2.4mm; border: 0.45mm solid var(--navy); border-radius: 1mm; padding: 2mm 3.5mm 2.5mm 3.5mm; }}
.rb-oh {{ font-family: "IBM Plex Sans"; font-size: 10.2pt; color: var(--navy); }}
.rb-oh i {{ font-family: "Source Serif Pro"; font-size: 9.3pt; color: var(--ink2); margin-left: 3mm; }}
.rb-wl {{ border-bottom: 0.3mm solid #7C8891; height: 8mm; }}
.rb-rem {{ margin-top: 2mm; background: var(--amber-bg); border: 0.35mm solid var(--amber-line); border-radius: 0.8mm; padding: 1.4mm 3mm; text-align: center; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.8pt; color: var(--amber-ink); }}
table.rb-add {{ width: 100%; border-collapse: collapse; margin-top: 1.2mm; }}
table.rb-add td {{ background: #FBF6EA; border: 0.25mm solid #C9B98A; padding: 2.2mm 3mm; vertical-align: middle; font-family: "IBM Plex Sans"; }}
table.rb-add td.al {{ font-weight: 700; font-size: 10pt; width: 70mm; }}
table.rb-add td.aw {{ width: 54mm; }}
.awl {{ border-bottom: 0.3mm solid #7C8891; height: 5.5mm; }}
table.rb-add td.at {{ font-weight: 700; font-size: 9.5pt; color: #6E5424; }}
.rb-copy {{ margin-top: 1.8mm; text-align: center; font-family: "IBM Plex Sans"; font-size: 9.2pt; color: var(--muted); }}

/* World-coloured Participant & Answer sheet headers */
.ps, .ans {{ padding: 7mm 11mm 0 11mm; }}
.whdr {{ border-radius: 1.2mm 1.2mm 0 0; background: var(--wc); padding: 3mm 5mm 3.2mm 5mm; align-items: center; }}
.whdr .kicker {{ color: rgba(255,255,255,0.88); }}
.whdr h1 {{ font-size: 20.5pt; display: flex; align-items: center; gap: 3mm; }}
.whdr .big {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 29pt; line-height: 0.9; }}
.whdr .mk {{ width: 6.8mm; height: 6.8mm; flex: none; }}
.whdr .right {{ font-size: 10.2pt; }}
.wsub {{ display: flex; justify-content: space-between; align-items: center; background: var(--wt); border-left: 1.6mm solid var(--wc); padding: 1.8mm 4mm; font-family: "IBM Plex Sans"; }}
.wsub .l {{ font-weight: 700; font-size: 11.2pt; color: var(--wd); }}
.wsub .r {{ font-size: 9.3pt; color: var(--ink2); text-align: right; max-width: 72mm; }}

/* Participant Sheet body */
.ps {{ font-size: 11.4pt; }}
.today {{ margin-top: 3mm; font-size: 10.4pt; line-height: 1.36; }}
.today b {{ font-weight: 700; }}
h2.psh {{ font-family: "IBM Plex Sans"; font-size: 12.2pt; margin-top: 3.3mm; color: var(--wc); display: flex; align-items: center; gap: 2.5mm; }}
h2.psh .n {{ display: inline-flex; align-items: center; justify-content: center; width: 5.8mm; height: 5.8mm; border-radius: 50%; background: var(--wc); color: #fff; font-size: 9.8pt; }}
p.psb {{ margin-top: 1.1mm; line-height: 1.35; }}
ul.who {{ list-style: none; margin-top: 1.5mm; background: #F5F7F8; border-radius: 1mm; padding: 1.8mm 4mm 2mm 4mm; }}
ul.who li {{ position: relative; padding-left: 4.5mm; line-height: 1.32; margin-top: 1.1mm; }}
ul.who li:first-child {{ margin-top: 0; }}
ul.who li::before {{ content: ""; position: absolute; left: 0.6mm; top: 2mm; width: 1.8mm; height: 1.8mm; border-radius: 50%; background: var(--wc); }}
ul.who b {{ font-family: "IBM Plex Sans"; font-weight: 700; }}
.sit {{ margin-top: 1.6mm; border: 0.4mm solid var(--amber-line); background: var(--amber-bg); border-radius: 1mm; padding: 2.2mm 4mm; font-weight: 700; font-size: 11.8pt; line-height: 1.34; }}
.tq {{ margin-top: 2.8mm; border: 0.4mm solid var(--wc); border-radius: 1mm; padding: 2.1mm 4mm; font-family: "IBM Plex Sans"; font-size: 11.2pt; line-height: 1.34; }}
.mh {{ margin-top: 3.2mm; display: flex; align-items: baseline; gap: 3mm; }}
.mh .t {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 12.2pt; color: var(--wc); }}
.mh .s {{ font-size: 9.4pt; color: var(--ink2); }}
table.pmat {{ width: 100%; border-collapse: collapse; margin-top: 1.5mm; }}
table.pmat th {{ background: var(--wc); color: #fff; font-family: "IBM Plex Sans"; font-weight: 600; font-size: 9.8pt; padding: 1.25mm 3mm; text-align: left; }}
table.pmat td {{ border: 0.25mm solid #C9D1D7; vertical-align: top; padding: 1.5mm 3mm; font-size: 9.4pt; line-height: 1.27; }}
table.pmat td.ax {{ width: 34mm; background: #F1F4F7; font-family: "IBM Plex Sans"; }}
table.pmat td.ax b {{ display: block; font-size: 9.4pt; }}
table.pmat td.ax span {{ font-size: 8.4pt; color: var(--ink2); }}
table.pmat td b.q {{ font-family: "IBM Plex Sans"; font-weight: 700; display: block; margin-bottom: 0.35mm; }}
.pstrip {{ margin-top: 2.8mm; background: #F3F5F7; border-radius: 1mm; padding: 1.5mm 3mm; text-align: center; font-family: "IBM Plex Sans"; font-size: 8.7pt; color: var(--ink2); }}

/* Compact Participant Sheet (for longer briefs like geopolitics_2027) */
.ps-compact {{ font-size: 10.2pt; padding: 6mm 10.5mm 0 10.5mm; }}
.ps-compact .today {{ margin-top: 2mm; font-size: 9.5pt; line-height: 1.28; }}
.ps-compact h2.psh {{ font-size: 11pt; margin-top: 2.1mm; }}
.ps-compact h2.psh .n {{ width: 5.2mm; height: 5.2mm; font-size: 9pt; }}
.ps-compact p.psb {{ margin-top: 0.8mm; line-height: 1.28; }}
.ps-compact ul.who {{ padding: 1.4mm 3.5mm; margin-top: 1mm; }}
.ps-compact ul.who li {{ line-height: 1.24; margin-top: 0.7mm; }}
.ps-compact .sit {{ padding: 1.8mm 3.5mm; font-size: 10.5pt; line-height: 1.26; margin-top: 1.1mm; }}
.ps-compact .tq {{ padding: 1.6mm 3.5mm; font-size: 10.4pt; margin-top: 2mm; }}
.ps-compact .mh {{ margin-top: 2.2mm; }}
.ps-compact table.pmat td {{ padding: 1.2mm 2.6mm; font-size: 9pt; line-height: 1.22; }}
.ps-compact .pstrip {{ margin-top: 2mm; padding: 1.2mm 3mm; }}

/* Table Answer Sheet body */
.spk {{ display: flex; gap: 5mm; margin-top: 2.8mm; padding: 2.1mm 4mm; background: #F5F7F8; border-radius: 1mm; }}
.spk .t {{ flex: 1; font-family: "IBM Plex Sans"; font-size: 9.9pt; line-height: 1.32; }}
.spk .seat {{ width: 58mm; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 10.3pt; display: flex; align-items: center; gap: 2mm; border-left: 0.3mm solid #C9D1D7; padding-left: 4mm; }}
.spk .seat .line {{ flex: 1; border-bottom: 0.35mm solid #3B4650; height: 5mm; }}
h2.oa {{ font-family: "IBM Plex Sans"; font-size: 13pt; margin-top: 3.8mm; display: flex; align-items: baseline; gap: 3mm; }}
h2.oa span {{ font-family: "Source Serif Pro"; font-weight: 400; font-size: 10.5pt; color: var(--ink2); }}
.q {{ margin-top: 2.4mm; }}
.qh {{ font-family: "IBM Plex Sans"; font-size: 12pt; font-weight: 700; color: var(--wc); }}
.qh .qt {{ color: var(--ink); font-weight: 700; font-size: 11.4pt; margin-left: 2.5mm; }}
.wl {{ border-bottom: 0.3mm solid #7C8891; height: 10mm; }}
.q2 {{ margin-top: 3.8mm; border: 0.45mm solid var(--wc); border-radius: 1.2mm; padding: 2.8mm 4mm 3.2mm 4mm; }}
.q2 .note {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: 10.4pt; margin: 0.6mm 0 1.5mm 0; }}
.intro {{ font-size: 10.5pt; margin-bottom: 1.1mm; }}
.fl {{ display: flex; align-items: flex-end; gap: 2mm; margin-top: 3.5mm; font-size: 10.8pt; }}
.fl .lab {{ font-family: "IBM Plex Sans"; font-weight: 700; white-space: nowrap; }}
.fl .ln {{ flex: 1; border-bottom: 0.3mm solid #7C8891; height: 6.4mm; }}
.fl .hint {{ font-family: "IBM Plex Sans"; font-size: 9.5pt; color: #3B4650; white-space: nowrap; padding-bottom: 0.4mm; }}
.wot {{ margin-top: 3mm; }}
.wot .lab {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 10.8pt; }}
.wot .hint {{ font-family: "IBM Plex Sans"; font-size: 9.5pt; color: #3B4650; margin-left: 2mm; }}
.opts {{ display: flex; flex-wrap: wrap; gap: 2mm 6.5mm; margin-top: 1.8mm; font-family: "IBM Plex Sans"; font-size: 10.8pt; }}
.opts label {{ display: flex; align-items: center; gap: 2mm; }}
.opts .cb, .yn .cb {{ width: 5mm; height: 5mm; border: 0.45mm solid #2B3942; border-radius: 0.6mm; }}
.yn {{ display: flex; align-items: center; gap: 2mm; font-family: "IBM Plex Sans"; font-size: 10.3pt; white-space: nowrap; }}
.yn label {{ display: flex; align-items: center; gap: 1.6mm; margin-left: 1.5mm; }}
.stop {{ margin-top: 4.5mm; border: 0.35mm solid var(--amber-line); background: var(--amber-bg); border-radius: 1mm; padding: 2.1mm 5mm; text-align: center; font-family: "IBM Plex Sans"; font-weight: 600; font-size: 10.3pt; line-height: 1.34; color: #3E2E0C; }}
.foot {{ bottom: 4.2mm; }}
</style></head>
<body>
{p1}{p2}{"".join(world_pages)}
</body></html>
"""

    out_pdf = os.path.join(out_dir, "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf")
    tmp_html = os.path.join(tmp_dir, "table_pack.html")
    return html_to_pdf(html, out_pdf, tmp_html)
