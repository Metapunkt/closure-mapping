"""Build 1_Main_Facilitator_Run_Sheet_and_Notes.pdf (5 pages A4 portrait)."""

from __future__ import annotations
import os
from .design import (
    base_css, esc, fmt_inline, get_world_styles, html_to_pdf, shape_svg,
)
from .modes import get_output_mode, get_presentation_mode
from .schema import get_quads4


def build_main_facilitator(sc: dict, out_dir: str, tmp_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(tmp_dir, exist_ok=True)

    meta = sc["meta"]
    title = meta["title"]
    version = meta["version"]
    out_mode = get_output_mode(meta["output"], meta.get("horizon", ""), meta.get("horizon_short", ""))
    pres = get_presentation_mode(meta["presentation"])
    quads4 = get_quads4(sc)
    axes = sc["axes"]
    qs = sc["questions"]
    rev = sc["reveal"]
    pwc = sc.get("per_world_card", {})
    pwc_enabled = bool(pwc.get("enabled", False))
    wstyles = get_world_styles(sc)

    def foot(page_num: int) -> str:
        return f'<div class="foot">{esc(title)} · Main Facilitator Run Sheet and Notes · {esc(version)} · page {page_num}</div>'

    # ======================= PAGE 1: RUN SHEET =======================
    beats = [
        sc["objective"]["opening_beat1"],
        sc["objective"]["opening_beat2"],
        "Everyone **places their cards at the same time**. Anyone may propose moving a card: say where and why from the brief, then ask **“Anyone against?”** once. No objection — move it. If someone disagrees, hear why briefly; if the table still sees it two ways, place it on the bridge between those two boxes (outer or diagonal), or in the centre diamond if pulled more than two ways. No vote. If the story reminds you of your own life, write an **orange note, no name needed**.",
        f"Your table facilitator will **read your map back** to you, and you answer **two questions**. In the **last 20 minutes** we put the four worlds **side by side** and turn them into **{out_mode['opening_beat4_end']}**.",
    ]
    beats_html = "".join(
        f'<li><span class="n">{k}</span><span>{fmt_inline(b)}</span></li>'
        for k, b in enumerate(beats, 1)
    )

    if pwc_enabled and pwc.get("comparison_note"):
        comp_tail = esc(pwc["comparison_note"])
    else:
        comp_tail = f"Check each table’s {esc(out_mode['noun'])}."

    cut1 = qs.get("overrun_cut1", "Read the three real-world questions from the matrix (no talk)")
    cut2 = qs.get("overrun_cut2", "Skip the final check (keep the carry-forward and say-back)")

    p1 = f"""
<section class="page a4 p1">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · 60 minutes</div><h1>Main Facilitator Run Sheet</h1></div>
    <div class="right">Live use</div>
  </div>
  <div class="prep">{esc(pres["p1_prep_line"])}</div>

  <table class="run">
    <tr><th class="t">Time</th><th>Say / Do <span class="hleg"><span class="chip say">SAY</span>words read aloud<span class="chip do" style="margin-left:4mm">DO</span>what you do</span></th></tr>
    <tr class="sec tables"><td colspan="2">Opening and tables<span class="rng">0:00–0:37</span></td></tr>
    <tr class="tables"><td class="time">0:00–0:04</td><td class="body">
      <span class="lead">Opening.</span> Four short beats, spoken:
      <div class="say"><span class="chip say">SAY</span>
        <ol class="beats">{beats_html}</ol>
        <div style="margin-top:0.5mm"><span class="lead">Host (or you):</span> <span class="q">“These go to ________, who can ________, and you will hear back by ________.”</span></div>
      </div>
      <div><span class="chip do">DO</span><b>Take one question.</b></div>
    </td></tr>
    <tr class="tables"><td class="time">0:04–0:15</td><td class="body"><span class="lead">Tables:</span> Situation Brief; place the 10 cards quietly.</td></tr>
    <tr class="tables"><td class="time">0:15–0:25</td><td class="body"><span class="lead">Tables:</span> pick the speaker; talk and move; read, place, and dot two orange notes.</td></tr>
    <tr class="tables"><td class="time">0:25–0:37</td><td class="body"><span class="lead">Tables:</span> hand out Table Answer Sheet at 0:25; read-back; two questions. <b>Stop at 0:37, finished or not.</b></td></tr>

    <tr class="sec handoff"><td colspan="2">Hand-off<span class="rng">0:37–0:42</span></td></tr>
    <tr class="handoff"><td class="time">0:37–0:40</td><td class="body">Table facilitators copy their rows straight onto the matrix, or a flip-chart copy, and bring their undotted orange notes; put it where the room can see it. <b>Start at 0:40 regardless; add a late row when it arrives.</b></td></tr>
    <tr class="handoff"><td class="time">0:40–0:42</td><td class="body"><span class="lead">{esc(rev["slot_label"])}</span> <b>{esc(pres["slot_040_turn_line"])}</b>{esc(pres["slot_040_qa_line"])}</td></tr>

    <tr class="sec whole"><td colspan="2">Whole room<span class="rng">0:42–1:00</span></td></tr>
    <tr class="whole"><td class="time">0:42–0:43</td><td class="body"><span class="lead">This room, now.</span> Ask once, and accept silence:
      <div class="say"><span class="chip say">SAY</span><span class="q">“{esc(qs["room_check_prompt"])}”</span></div>
      <div class="checks">{esc(qs["room_check_label"])} <span class="cb"></span>in this room <span class="cb"></span>partly <span class="cb"></span>not in this room</div>
    </td></tr>
    <tr class="whole"><td class="time">0:43–0:45</td><td class="body"><span class="lead">Orange notes.</span> Each speaker reads their table’s two dotted notes, <b>“from our table”</b> · no names · don’t point to a writer. The undotted notes are already beside the matrix.</td></tr>
    <tr class="whole"><td class="time">0:45–0:48</td><td class="body"><span class="lead">Four speakers, rows 1 to 4.</span> <b>{esc(out_mode["speaker_instruction_lead"])}</b>{esc(out_mode["speaker_instruction_tail"])} · about 45 seconds each.</td></tr>
    <tr class="whole"><td class="time">0:48–0:57</td><td class="body"><span class="lead">Four-way comparison.</span> 1 minute: read across the matrix. <b>{esc(axes["axis1_pole1"])} vs {esc(axes["axis1_pole2"])}:</b> rows 1 vs 3, 2 vs 4. <b>{esc(axes["axis2_pole1"])} vs {esc(axes["axis2_pole2"])}:</b> rows 1 vs 2, 3 vs 4. {comp_tail}
      <div>{fmt_inline(qs["back_to_reality_line"])}</div>
      <div>Then up to three sentences: about 2 minutes each, then {esc(out_mode["comparison_after_sentence"])}. Take sentences 1 and 2 in table order; invite sentence 3 from whichever row has not yet contributed.</div>
      <div class="rules"><b>Matrix only</b> · <b>4 nods (one from each table’s speaker) = keep</b> · <b>1 objection = note and move on</b> · <b>near-miss = keep both</b></div>
    </td></tr>
    <tr class="whole"><td class="time">0:57–0:59</td><td class="body"><span class="lead">{esc(qs["closing_questions_title"])}</span> Read aloud (do not rush to answer):
      <div class="say"><span class="chip say">SAY</span><span class="q">“{esc(qs["closing_questions"])}”</span></div>
    </td></tr>
    <tr class="whole"><td class="time">0:59–1:00</td><td class="body"><span class="lead">Close.</span> <b>{esc(qs["close_check_label"])}</b> {fmt_inline(qs["close_check_text"])} <b>Carry forward?</b> Ask once; declining is fine. <b>Say the kept sentences back.</b>
      <div>Keep unplaced cards, undotted orange notes and objections with the matrix. <b>The filled matrix is the record.</b></div>
    </td></tr>
  </table>

  <div class="cut">
    <div class="l"><div class="h">If behind, cut in this order:</div>
      1. {esc(cut1)}<br>
      2. {esc(cut2)}<br>
      3. Only if more than 3 minutes behind at 0:50: keep two sentences, not three.</div>
    <div class="r"><div>Never cut:</div><div>{esc(out_mode["never_cut"])}</div></div>
  </div>
  {foot(1)}
</section>
"""

    # ======================= PAGE 2: KEPT-SENTENCES FORM =======================
    sent_blocks = []
    for n in range(1, 4):
        if out_mode["id"] == "recommend":
            inner = """
      <div class="ks-fl"><span class="lab">We recommend</span><span class="ln"></span></div>
      <div class="ks-fl"><span class="lab">Carried out with</span><span class="ln"></span></div>
      <div class="ks-fl"><span class="lab">Who should be able to say no</span><span class="ln"></span><span class="yn">Can they say no now? <span class="cb"></span>yes <span class="cb"></span>not yet</span></div>
      <div class="ks-fl"><span class="lab">Objection (if any):</span><span class="ln"></span></div>
      <div class="ks-sub">
        <div class="ks-sh">In the real world:</div>
        <div class="ks-fl"><span class="lab">Who is badly affected</span><span class="ln"></span></div>
        <div class="ks-fl"><span class="lab">Who is in a privileged or entitled position</span><span class="ln"></span></div>
        <div class="ks-fl"><span class="lab">So we recommend</span><span class="ln"></span></div>
      </div>"""
        else:
            hs = esc(out_mode["horizon_short"])
            inner = f"""
      <div class="ks-fl"><span class="lab">In {hs} we expect</span><span class="ln"></span></div>
      <div class="ks-fl"><span class="ln"></span></div>
      <div class="ks-fl"><span class="lab">We would change our view if</span><span class="ln"></span></div>
      <div class="ks-fl"><span class="lab">Objection (if any):</span><span class="ln"></span></div>
      <div class="ks-sub">
        <div class="ks-sh">What follows:</div>
        <div class="ks-fl"><span class="lab">So we recommend</span><span class="ln"></span></div>
        <div class="ks-fl"><span class="lab">Carried out by</span><span class="ln"></span></div>
      </div>"""
        sent_blocks.append(f"""
  <div class="ks-card">
    <div class="ks-top">
      <span class="ks-num">Sentence {n}</span>
      <span class="ks-meta">· from row ______</span>
      <span class="ks-chks"><span class="cb"></span>4 nods: kept <span class="cb"></span>1 objection (note) <span class="cb"></span>near-miss w/ row ______</span>
    </div>
    {inner}
  </div>""")

    p2 = f"""
<section class="page a4 p2">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · Whole room</div><h1>Kept-Sentences Recording Form</h1></div>
    <div class="right">Live use · reverse of the run sheet</div>
  </div>
  <div class="prep">0:48–0:57 · Up to three sentences from the shared matrix (sentences 1–2 in table order; sentence 3 from a row not yet used) · After each kept sentence: {esc(out_mode["kept_banner_after"])}.</div>
  {"".join(sent_blocks)}
  {foot(2)}
</section>
"""

    # ======================= PAGE 3: FACILITATOR NOTES =======================
    hp_rows = "".join(
        f'<tr><td class="hpl">{esc(s)}</td><td class="hpr"></td></tr>'
        for s in out_mode["host_prep_rows"]
    )
    keep_note_html = (
        f'<p class="np">{fmt_inline(pres["keep_reveal_back_note"])}</p>'
        if pres["keep_reveal_back_note"]
        else ""
    )

    def wbadge(wn: int) -> str:
        st = wstyles[wn]
        mk = shape_svg(st["shape"], fill="#fff", css_class="", style="width:3.2mm;height:3.2mm;vertical-align:-0.5mm;margin-right:1.2mm;")
        return f'<span class="wbadge" style="background:{st["colour"]}">{mk}World {wn}</span>'

    p3 = f"""
<section class="page a4 p3">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · Before the session</div><h1>Facilitator Notes</h1></div>
    <div class="right">Pre-session</div>
  </div>

  <h2 class="nh">Before the session</h2>
  <table class="nt">
    <tr><td class="nk">Per table</td><td>the mat (A3 landscape, or A4 scaled to fit); the card deck, cut up; a six-sided die; a pad of orange sticky notes and sticky dots; 3–5 Situation Briefs for that world; 1 loose Table Answer Sheet (held until 0:25); the read-back card; the table facilitator run sheet; pens.</td></tr>
    <tr><td class="nk">For you</td><td>{esc(pres["kit_for_you"])}</td></tr>
  </table>
  <p class="np"><b>Host prep.</b> The host fills this in before the session. If a line cannot be filled honestly, say so in the opening.</p>
  {keep_note_html}
  <table class="nt hp">{hp_rows}</table>

  <h2 class="nh">What the session is for</h2>
  <p class="np">{fmt_inline(sc["objective"]["notes_what_for"])}</p>
  <p class="np"><b>Depth in, plain surface, depth out.</b> The method is built into the cards, the mat and the prompts. Participants only read, place, move and talk, and nobody needs to understand the method to take part. The depth comes back out in the read-back and the shared matrix.</p>

  <h2 class="nh">{esc(axes["worlds_heading"])}</h2>
  <p class="np">{fmt_inline(axes["worlds_intro"])}</p>
  <table class="nt grid22">
    <tr>
      <th style="width:42mm"></th>
      <th>{esc(axes["axis2_pole1"])}<br><span class="thsub">{esc(axes["axis2_pole1_gloss"])}</span></th>
      <th>{esc(axes["axis2_pole2"])}<br><span class="thsub">{esc(axes["axis2_pole2_gloss"])}</span></th>
    </tr>
    <tr>
      <td class="nk">{esc(axes["axis1_pole1"])}<br><span class="tdsub">{esc(axes["axis1_pole1_gloss"])}</span></td>
      <td class="wc">{wbadge(1)}</td>
      <td class="wc">{wbadge(2)}</td>
    </tr>
    <tr>
      <td class="nk">{esc(axes["axis1_pole2"])}<br><span class="tdsub">{esc(axes["axis1_pole2_gloss"])}</span></td>
      <td class="wc">{wbadge(3)}</td>
      <td class="wc">{wbadge(4)}</td>
    </tr>
  </table>
  <p class="np">{fmt_inline(axes["worlds_outro"])}</p>

  <h2 class="nh">The map</h2>
  <table class="nt map22">
    <tr><th style="width:42mm"></th><th>PAST (Before now)</th><th>FUTURE (Ahead)</th></tr>
    <tr>
      <td class="nk">DISTAL<br><span class="tdsub">(Outward, at a distance)</span></td>
      <td><div class="qt">A · {esc(quads4[0][1])}</div><div>{esc(quads4[0][2])}</div></td>
      <td><div class="qt">B · {esc(quads4[1][1])}</div><div>{esc(quads4[1][2])}</div></td>
    </tr>
    <tr>
      <td class="nk">DEEP<br><span class="tdsub">(Nested, active layers)</span></td>
      <td><div class="qt">C · {esc(quads4[2][1])}</div><div>{esc(quads4[2][2])}</div></td>
      <td><div class="qt">D · {esc(quads4[3][1])}</div><div>{esc(quads4[3][2])}</div></td>
    </tr>
  </table>
  {foot(3)}
</section>
"""

    # ======================= PAGE 4: FACILITATOR NOTES (CONTINUED) =======================
    shared_labels = " · ".join(card["label"].upper() for card in sc["cards"]["shared"])
    shared_count = sc["cards"].get("notes_shared_heading", f"{len(sc['cards']['shared'])} cards:")
    changed_html = "".join(f"<p>{fmt_inline(line)}</p>" for line in sc["cards"]["notes_changed_lines"])
    watch_html = "".join(f"<li>{fmt_inline(b)}</li>" for b in sc["cards"]["notes_watch_bullets"])

    p3_gloss = sc["prompt3"]["gloss"]
    p2_notes_clause = (
        "must shift or be overcome"
        if out_mode["id"] == "recommend"
        else "is likely to shift or stay stuck"
    )
    ideas = [
        "**The table makes the map.** Facilitators never move a card, fill an empty box, ask anyone to defend a card, or tick anything aloud.",
        "**Every move rests on the brief.** Anyone may propose moving a card: say where and why from the brief, then ask “Anyone against?” once. No objection — move it. If someone disagrees, hear why briefly; if the table still sees it two ways, place it on the bridge between those two boxes (outer or diagonal), or in the centre diamond if pulled more than two ways. No vote.",
        "**What is missing counts.** An empty box can be an answer, and a card that fits nowhere, or more than two boxes, stays in the central diamond.",
        "**Lived experience stays anonymous.** Orange notes: as many as people like, no names. At 0:22–0:25, read them aloud anonymously, place them on the mat alongside the deck cards, and dot the two the table will carry to the whole room.",
        f"**Read-back: natural cues, shadow of an analysis, and foresight logic.** Hand out the Table Answer Sheet at 0:25 so everyone can see the five checkboxes during Prompt 3 ({p3_gloss}). Use the three cues in your own words: name what is physically on the mat, offer a brief, tentative shadow of an analysis — held lightly — and let the table build on it or push back. On Prompt 2, never coax the map toward a pre-decided objective; hold the completed map up against the objective and ask what the map tells the table {p2_notes_clause}. The table’s words win; close but not the same, keep both.",
        "**The speaker is chosen fairly.** A volunteer, or the die picks a seat (1 to 5, roll again on a 6); if the die lands on someone who already spoke or was already picked, they may decline and roll again.",
    ]
    ideas_html = "".join(
        f'<li><span class="in">{i}</span><span>{fmt_inline(t)}</span></li>'
        for i, t in enumerate(ideas, 1)
    )

    p4 = f"""
<section class="page a4 p4">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · Before the session</div><h1>Facilitator Notes (continued)</h1></div>
    <div class="right">Pre-session</div>
  </div>

  <h2 class="nh">The map (continued)</h2>
  <p class="np">Distal and Deep are not about where something happens. Distal: what we received and what is projected. Deep: what still operates and what is already taking shape. <b>Bridges and centre diamond:</b> four outer bridges (A–B, C–D, A–C, B–D) and two crossing diagonal corridors (A–D, B–C) hold cards seen two ways; the central diamond holds cards pulled three or more ways (or fitting nowhere). No vote.</p>

  <h2 class="nh">How the card decks work, and what to listen for</h2>
  <p class="np">Each deck has ten cards, and each card states one concrete, observable fact from that world. The label in capitals names what the card is about, not which box it belongs in. There is no right box and no answer sheet, so ask what the brief says and never steer a card.</p>
  <table class="nt decks2">
    <tr><th style="width:50%">The same in every deck</th><th style="width:50%">What changes between worlds</th></tr>
    <tr>
      <td>
        <p>{esc(shared_count)}</p>
        <p class="slabels">{esc(shared_labels)}</p>
        <p class="snote">Blank cards are for something in the brief the deck missed, used during silent placement or talk and move: a short 1–2 word label, then one concrete fact from the brief.</p>
      </td>
      <td class="clines">{changed_html}</td>
    </tr>
  </table>
  <ul class="nbul">{watch_html}</ul>

  <h2 class="nh">How a table works</h2>
  <ol class="nideas">{ideas_html}</ol>
  <p class="np">{fmt_inline(out_mode["notes_closing_sentence"])}</p>
  {foot(4)}
</section>
"""

    # ======================= PAGE 5: REVEAL / BACK TO TODAY =======================
    sec_cue = (
        f'<span class="rv-sec">{esc(rev["secrecy_cue"])}</span>'
        if rev.get("secrecy_cue")
        else ""
    )
    rev_lines_html = "".join(
        f'<li><span class="rn">{k}</span><span>{fmt_inline(t)}</span></li>'
        for k, t in enumerate(rev["lines"], 1)
    )
    qa_html = "".join(f"<li>{fmt_inline(t)}</li>" for t in rev["qa_bullets"])

    p5 = f"""
<section class="page a4 p5">
  <div class="hdr">
    <div><div class="kicker">{esc(title)} · Whole room</div><h1>{esc(rev["band_title"])}</h1></div>
    <div class="right">{esc(pres["p5_right_label"])}</div>
  </div>

  <div class="rv-box">
    <div class="rv-head"><span class="rv-cue">{esc(rev["read_aloud_cue"])}</span>{sec_cue}</div>
    <ol class="rv-list">{rev_lines_html}</ol>
  </div>

  <div class="qa-box">
    <div class="qa-head">{esc(rev["qa_heading"])}</div>
    <ul class="qa-list">{qa_html}</ul>
  </div>
  {foot(5)}
</section>
"""

    html = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<style>
{base_css(wstyles)}
@page {{ size: 210mm 297mm; margin: 0; }}
.page {{ padding: 6mm 9.5mm 0 9.5mm; }}
.p1 {{ padding: 5.5mm 9mm 0 9mm; }}
.hdr {{ border-radius: 1.2mm; padding: 2.2mm 5mm 2.4mm 5mm; }}
.hdr h1 {{ font-size: 19pt; }}
.p1 .hdr {{ padding: 2mm 5mm 2.2mm 5mm; }}
.p1 .hdr h1 {{ font-size: 19pt; }}
.prep {{ margin: 1.8mm 0 1.6mm 0; padding: 1.1mm 3mm; background: #F3F5F7; border-left: 1mm solid #8A98A4; font-family: "IBM Plex Sans"; font-weight: 500; font-size: 9.4pt; line-height: 1.28; }}

/* Page 1 run table */
table.run {{ width: 100%; border-collapse: collapse; }}
table.run th {{ font-family: "IBM Plex Sans"; font-weight: 600; font-size: 8pt; letter-spacing: 0.08em; text-transform: uppercase; color: #fff; background: var(--navy); text-align: left; padding: 1.2mm 2mm; }}
table.run th.t {{ width: 25mm; }}
.hleg {{ float: right; font-weight: 500; letter-spacing: 0; text-transform: none; font-size: 8pt; color: #E3EAF0; }}
table.run td {{ vertical-align: top; padding: 0.78mm 2mm 0.82mm 2mm; border-bottom: 0.2mm solid #DDE3E7; }}
td.time {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 11.5pt; color: var(--navy); white-space: nowrap; letter-spacing: -0.01em; font-variant-numeric: tabular-nums; }}
td.body {{ font-size: 9.45pt; line-height: 1.21; }}
td.body b, td.body strong {{ font-weight: 700; }}
.lead {{ font-family: "IBM Plex Sans"; font-weight: 700; }}
tr.sec td {{ padding: 0.62mm 2mm; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 8.5pt; letter-spacing: 0.07em; text-transform: uppercase; border-bottom: none; }}
tr.sec td .rng {{ font-weight: 600; letter-spacing: 0.02em; margin-left: 2mm; text-transform: none; font-size: 8.8pt; }}
tr.sec.tables td {{ background: var(--tables); color: #1E3A52; border-left: 1.4mm solid #2F5573; }}
tr.sec.handoff td {{ background: var(--handoff); color: #5E4310; border-left: 1.4mm solid #B0842E; }}
tr.sec.whole td {{ background: var(--whole); color: #1D4D3C; border-left: 1.4mm solid #2E7066; }}
tr.tables td.time {{ box-shadow: inset 1.4mm 0 0 #2F5573; }}
tr.handoff td.time {{ box-shadow: inset 1.4mm 0 0 #B0842E; }}
tr.whole td.time {{ box-shadow: inset 1.4mm 0 0 #2E7066; }}
tr.tables td {{ background: #FBFCFD; }}
tr.handoff td {{ background: #FEFBF5; }}
tr.whole td {{ background: #FBFDFC; }}
.say {{ background: var(--say-bg); border-left: 0.8mm solid var(--say-bar); padding: 0.45mm 1.8mm 0.55mm 1.8mm; margin: 0.35mm 0 0.45mm 0; border-radius: 0 0.8mm 0.8mm 0; }}
.say .q {{ font-style: italic; }}
.chip {{ display: inline-block; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 6.5pt; letter-spacing: 0.08em; padding: 0.15mm 1.1mm 0.2mm 1.1mm; border-radius: 0.7mm; vertical-align: 0.35mm; margin-right: 1.2mm; line-height: 1.35; }}
.chip.say {{ background: #DCE6EE; color: #1B3144; }}
.say .chip.say {{ background: #243B4F; color: #fff; }}
.chip.do {{ background: #fff; color: #3B4650; border: 0.3mm solid #8A98A4; }}
.hleg .chip.do {{ background: transparent; color: #fff; border-color: #B9C6D1; }}
ol.beats {{ list-style: none; }}
ol.beats li {{ display: flex; gap: 1.5mm; margin-top: 0.25mm; }}
ol.beats li .n {{ font-family: "IBM Plex Sans"; font-weight: 700; color: var(--navy); min-width: 2.8mm; }}
.checks {{ font-family: "IBM Plex Sans"; font-size: 9.4pt; margin-top: 0.5mm; }}
.checks .cb {{ margin: 0 1mm 0 2.5mm; }}
.rules {{ font-family: "IBM Plex Sans"; font-size: 9pt; color: var(--navy); margin-top: 0.4mm; }}
.cut {{ margin-top: 1.4mm; border: 0.35mm solid var(--amber-line); background: var(--amber-bg); display: flex; border-radius: 1mm; }}
.cut .l {{ flex: 1; padding: 1.0mm 3mm 1.1mm 3mm; font-size: 9.3pt; line-height: 1.22; }}
.cut .l .h {{ font-family: "IBM Plex Sans"; font-weight: 700; }}
.cut .r {{ width: 58mm; border-left: 0.3mm solid var(--amber-line); padding: 1.6mm 3mm; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.3pt; color: var(--amber-ink); display: flex; flex-direction: column; justify-content: center; }}
.p1 .foot {{ bottom: 2.6mm; }}

/* Page 2: Kept-Sentences */
.ks-card {{ margin-top: 3.5mm; border: 0.35mm solid #B8C2CA; border-top: 1.1mm solid var(--navy); border-radius: 1mm; padding: 2.4mm 3.6mm 2.8mm 3.6mm; }}
.ks-top {{ display: flex; align-items: baseline; flex-wrap: wrap; gap: 2mm; font-family: "IBM Plex Sans"; margin-bottom: 1.8mm; }}
.ks-num {{ font-weight: 700; font-size: 12pt; color: var(--navy); }}
.ks-meta {{ font-size: 10pt; }}
.ks-chks {{ font-size: 9.5pt; margin-left: auto; }}
.ks-chks .cb {{ margin: 0 1mm 0 2.8mm; }}
.ks-fl {{ display: flex; align-items: flex-end; gap: 2mm; margin-top: 2.6mm; font-family: "IBM Plex Sans"; font-size: 10pt; }}
.ks-fl .lab {{ font-weight: 700; white-space: nowrap; }}
.ks-fl .ln {{ flex: 1; border-bottom: 0.3mm solid #7C8891; height: 5.2mm; }}
.ks-fl .yn {{ font-size: 9.5pt; white-space: nowrap; }}
.ks-fl .yn .cb {{ margin: 0 1mm 0 2mm; }}
.ks-sub {{ margin-top: 2.6mm; background: #F2F6F5; border-left: 1.3mm solid #1E6B5A; padding: 1.8mm 3mm 2.4mm 3mm; border-radius: 0 0.8mm 0.8mm 0; }}
.ks-sh {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 10pt; color: #1E6B5A; margin-bottom: 0.5mm; }}

/* Pages 3-4: Notes */
h2.nh {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 11.2pt; color: var(--navy); margin-top: 3.4mm; margin-bottom: 1.2mm; }}
p.np {{ font-size: 9.5pt; line-height: 1.28; margin-top: 1.3mm; }}
table.nt {{ width: 100%; border-collapse: collapse; margin-top: 1.2mm; font-size: 9.4pt; line-height: 1.26; }}
table.nt th {{ background: var(--navy); color: #fff; font-family: "IBM Plex Sans"; font-weight: 600; font-size: 9.4pt; padding: 1.2mm 2.4mm; text-align: left; border: 0.25mm solid #B8C2CA; }}
table.nt td {{ border: 0.25mm solid #C9D1D7; padding: 1.1mm 2.4mm; vertical-align: top; }}
table.nt td.nk {{ background: #F1F4F7; font-family: "IBM Plex Sans"; font-weight: 700; width: 25mm; }}
.thsub {{ font-weight: 400; font-size: 8.6pt; color: #DCE4EB; }}
.tdsub {{ font-weight: 400; font-size: 8.6pt; color: var(--muted); }}
table.hp td.hpl {{ font-family: "IBM Plex Sans"; font-size: 9pt; width: 92mm; }}
table.hp td.hpr {{ height: 6mm; }}
table.grid22 th {{ text-align: center; }}
table.grid22 td.wc {{ text-align: center; vertical-align: middle; padding: 2mm; }}
.wbadge {{ display: inline-flex; align-items: center; color: #fff; font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9.8pt; padding: 1mm 3mm; border-radius: 0.9mm; }}
table.map22 .qt {{ font-family: "IBM Plex Sans"; font-weight: 700; color: var(--navy); font-size: 9.4pt; margin-bottom: 0.4mm; }}
table.decks2 p {{ margin-top: 0.8mm; }}
table.decks2 p:first-child {{ margin-top: 0; }}
.slabels {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 9pt; color: var(--navy); line-height: 1.25; }}
.snote {{ font-size: 8.9pt; color: var(--ink2); }}
ul.nbul {{ list-style: none; margin-top: 1.8mm; }}
ul.nbul li {{ position: relative; padding-left: 4mm; font-size: 9.4pt; line-height: 1.28; margin-top: 1.1mm; }}
ul.nbul li::before {{ content: "•"; position: absolute; left: 0.6mm; color: var(--navy); font-family: "IBM Plex Sans"; font-weight: 700; }}
ol.nideas {{ list-style: none; margin-top: 1.2mm; }}
ol.nideas li {{ display: flex; gap: 2mm; font-size: 9.35pt; line-height: 1.26; margin-top: 1.2mm; }}
ol.nideas li .in {{ font-family: "IBM Plex Sans"; font-weight: 700; color: var(--navy); min-width: 3.5mm; }}

/* Page 5: Reveal */
.rv-box {{ margin-top: 5mm; background: var(--amber-bg); border: 0.5mm solid var(--amber-line); border-radius: 1.4mm; padding: 4.5mm 5.5mm; }}
.rv-head {{ margin-bottom: 3mm; }}
.rv-cue {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 12.5pt; color: var(--amber-ink); }}
.rv-sec {{ font-family: "IBM Plex Sans"; font-style: italic; font-size: 10.5pt; color: var(--muted); margin-left: 4mm; }}
ol.rv-list {{ list-style: none; }}
ol.rv-list li {{ display: flex; gap: 3mm; font-size: 12.2pt; line-height: 1.35; margin-top: 3mm; }}
ol.rv-list li .rn {{ font-family: "IBM Plex Sans"; font-weight: 700; color: var(--amber-ink); min-width: 4.5mm; }}
.qa-box {{ margin-top: 6mm; background: #F3F6F8; border: 0.4mm solid var(--navy); border-radius: 1.4mm; padding: 3.8mm 5.5mm; }}
.qa-head {{ font-family: "IBM Plex Sans"; font-weight: 700; font-size: 10.8pt; color: var(--navy); margin-bottom: 2mm; }}
ul.qa-list {{ list-style: none; }}
ul.qa-list li {{ position: relative; padding-left: 4.5mm; font-size: 10.5pt; line-height: 1.34; margin-top: 1.8mm; }}
ul.qa-list li::before {{ content: "•"; position: absolute; left: 0.8mm; color: var(--navy); font-family: "IBM Plex Sans"; font-weight: 700; }}
</style></head>
<body>
{p1}{p2}{p3}{p4}{p5}
</body></html>
"""

    out_pdf = os.path.join(out_dir, "1_Main_Facilitator_Run_Sheet_and_Notes.pdf")
    tmp_html = os.path.join(tmp_dir, "main_facilitator.html")
    return html_to_pdf(html, out_pdf, tmp_html)
