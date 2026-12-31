# Product Requirements Document: Closure Mapping Workshop (v5.7)

## 1. Document Control & Purpose

| Field | Value |
|---|---|
| Product | Closure Mapping Workshop |
| Target version | v5.7 (built; revised 28 December 2026 under ADR-012). **v5.8 built 29 December 2026** in `v5.8/` (ADR-013, ADR-014); this filename is kept as is. **v5.9 built 29 December 2026** in `v5.9/` (ADR-015); see §10. |
| Date | 28 December 2026 |
| Owner | Ayodele Arigbabu, Trondheim Academy of Fine Art (KiT), NTNU |
| Companion record | [`ADR_Closure_Mapping_Workshop.md`](ADR_Closure_Mapping_Workshop.md) |
| Baseline pack | `v5.6/` (immutable archive) |
| Design sources | `sketches/symmetric_x_matched.png` (locked mat geometry), `sketches/tables_2_3_4_simulation.md` (rewritten decks and upgraded flow, trialled) |
| Build location | A new folder, `v5.7/`. No file in `v5.6/` or any earlier version folder is to be modified (ADR-001). |

**Purpose.** This document specifies the requirements for building v5.7 of the Closure Mapping workshop. It translates the decisions recorded in ADR-001 to ADR-010 into buildable requirements and lists the open decisions in ADR-011 that must be settled, or explicitly carried, before release. Every requirement carries the identifier of the ADR entry it implements.

**Framing.** Closure Mapping is a 60-minute, printable, four-quadrant diagnostic and sense-making workshop. Four tables each work in one of four variant "worlds" of a shared story, mapping ten story cards onto a quadrant mat. Each table then reads its map back, answers two questions and contributes one row to a Shared Matrix. The whole room compares the four rows and distils up to three Kept Sentences. The workshop forms part of a PhD project in Artistic Research at NTNU KiT. The original pilot story remains a placeholder context while the mechanics are hardened (ADR-003). On 29 December 2026 the direction for grounding that story was settled (ADR-013): the parable stays on the surface and is anchored underneath in a real historical case. The grounding was built on 29 December 2026 as v5.8 in `v5.8/`, after Ayodele approved the build. This repository holds the generic template and the Geopolitics 2027 example; the original pilot scenario is kept separately.

**Requirement conventions.** Requirements are numbered by section (for example R3.4). "Must" marks a release condition. Items marked **[Open: ADR-011(x)]** depend on a decision not yet taken.

---

## 2. Users, Roles & Non-Negotiable Simplicity Bars

### 2.1 Roles

| Role | Holds | Responsibility |
|---|---|---|
| **Participants** (3–5 per table, four tables) | One Situation Brief each; seat card | Read the brief, place and move cards, write anonymous orange notes, talk, answer the two questions. |
| **Table Facilitators** (one per table) | Table Facilitator Run Sheet, Read-Back Card, Table Answer Sheet (held back) | Keep one table moving from 0:04 to 0:40; run the Read-Back; copy the table's row onto the Shared Matrix. |
| **Main Facilitator** | Main Facilitator Run Sheet and Notes, Kept-Sentences Form | Open the session, keep time, run the whole-room close from 0:40 to 1:00, record kept sentences and objections. |
| **Host / Recipient of the record** | Host preparation lines | States before the session who receives the outcome, what they can do with it and when participants will hear back; receives the record at 1:00. |
| **Speaker** (one per table, with optional companion) | Table Answer Sheet and 2 dotted orange notes | Represents the table in the whole room; reads the two dotted orange notes and Question 2. |

### 2.2 Simplicity bars (ADR-001)

| ID | Requirement | Source |
|---|---|---|
| R2.1 | The session lasts **60 minutes**. | ADR-001 |
| R2.2 | Participants must be able to begin after **no more than 5 minutes** of explanation. | ADR-001 |
| R2.3 | A table facilitator must be able to run a table after a walkthrough of **no more than 10–15 minutes**. SWOT is the accessibility benchmark. Any change that adds explanation time fails. | ADR-001 |
| R2.4 | **"Depth in, plain surface, depth out."** Cards carry concrete story facts; participants read, place, move and talk; the framework stays invisible and returns in the Read-Back and the Shared Matrix. Any edit that requires participants or table facilitators to understand the method fails. | ADR-001 |
| R2.5 | **"Distill, don't nuke."** Verbosity is reduced without loss of meaning. | ADR-001 |
| R2.6 | **No meta-notes or author annotations** appear inside participant or facilitator workshop sheets. The ADR and this PRD stay outside the pack. | ADR-001 |
| R2.7 | **Earlier version folders are immutable archives.** v5.7 is built in a new folder. | ADR-001 |
| R2.8 | Materials must remain usable by newcomers, including second-language speakers, and must not feel exam-like. | ADR-001 |

---

## 3. Workshop Architecture & 60-Minute Run-of-Show (0:00–1:00)

### 3.1 Structure

Four tables, one world each (ADR-003). Table work runs from 0:04 to 0:40; the whole room opens and closes the session. The v5.7 flow differs from v5.6 in one structural respect: the "Looking Ahead" step at 0:22–0:25 is removed and that window is given to the orange notes (ADR-008).

### 3.2 Timing table (v5.7)

| Time | Phase | Who | Required content | Source |
|---|---|---|---|---|
| **0:00–0:04** | Whole-room opening | Main Facilitator; Host | Four spoken beats: (1) the purpose of the session, in the scenario's own words; (2) one story, four worlds, no right answers, read the Situation Brief; (3) simultaneous placement, brief-grounded moves with "Anyone against?" once, contested cards on a bridge, no vote, anonymous orange notes; (4) Read-Back, two questions, then 20 minutes comparing the four worlds into up to three recommendations. **Host accountability line:** "These go to ________, who can ________, and you will hear back by ________." One question taken. | ADR-001, ADR-002, ADR-005 |
| **0:04–0:08** | Story & Situation Brief | Tables | Someone reads the three-part Situation Brief aloud. A word is explained only if asked. | ADR-005 |
| **0:08–0:15** | Silent placement | Tables | The 10 cards are dealt, two each or in pairs; everyone places at once, quietly. The table facilitator points to the orange notes when someone shares a story from their own life. | ADR-002, ADR-006 |
| **0:15–0:16** | Speaker selection | Tables | A volunteer; failing that, a six-sided die picks a seat 1–5, re-rolled on a 6. Anyone who already spoke or was already picked may decline, and the die is rolled again. One companion may stand with the speaker. | ADR-002 |
| **0:16–0:22** | Talk & Move | Tables | Anyone may propose moving a card: say where and why from the brief, then ask **"Anyone against?"** once. No objection: move it. If someone disagrees, hear why briefly; if the table still sees it two ways, the card goes on the **bridge** between those two boxes, including the **outer bridges** and the **diagonal corridors** A↔D and B↔C. A card contested across three or more boxes, or that fits nowhere, goes in the **centre diamond**. **No vote.** The table facilitator jots quietly on the Read-Back Card. | ADR-002, ADR-007 |
| **0:22–0:25** | **Orange notes only** | Tables | The anonymous orange notes are read aloud, placed on the mat alongside the deck cards, and **two are dotted** for the whole room. **No "Looking Ahead" step. The Table Answer Sheet is not handed out.** | ADR-008 |
| **0:25–0:30** | Read-Back | Table Facilitator | Three natural facilitator cues in order, each a light **"shadow of an analysis"** that the table may confirm, refine or reject. Prompt 2 follows **foresight logic**. For Prompt 3 the **five checkboxes are visible** to the table. The table's words win; close but not the same, keep both. | ADR-009, ADR-008, ADR-002 |
| **0:30–0:37** | Table Answer Sheet | Tables | The table completes Question 1 and Question 2. **At 0:35:** "Two minutes: Question 2 now." **At 0:37:** "Stop." Finished or not. | ADR-010 |
| **0:37–0:40** | Copy rows onto Shared Matrix | Table Facilitators | Each table facilitator adds "who is missing" (Q1) and "the card that matters most" (Q2) to the shaded band of the Read-Back Card and copies the row onto the Shared Matrix, one cell per arrow. The matrix is placed where the room can see it. The whole room starts at 0:40 regardless; a late row is added when it arrives. | ADR-004 |
| **0:40** | Hand-off | Speaker | The speaker takes the Table Answer Sheet and the 2 dotted orange notes to the whole room. The Read-Back Card goes to the main facilitator. | ADR-004 |
| **0:40–0:41** | This room, now | Main Facilitator | Ask once, and accept silence: the scenario's room-check question, for example "Is anyone here who has lived something like this, and would like that noted?" Record whether the people who will live with the unfairness are ☐ in this room ☐ partly ☐ not in this room. | ADR-001 |
| **0:41–0:43** | Orange notes | Speakers | Each speaker reads the table's two dotted orange notes as "from our table": no names, and no pointing to a writer. The rest are pinned beside the matrix. | ADR-002 |
| **0:43–0:47** | Four speakers, rows 1–4 | Speakers | **Question 2 only**: the recommendation, then the card that matters most. Under one minute each. | ADR-010 |
| **0:47–0:57** | Four-way comparison | Whole room | One minute reading across the matrix: **Scarcity vs Abundance** (rows 1 vs 3, 2 vs 4) and **Dictating vs Debating** (rows 1 vs 2, 3 vs 4). Then up to **three candidate sentences in table order**, about two minutes each, followed by one minute of real-world words. **Matrix only · 4 nods = keep · 1 objection = note and move on · near-miss = keep both.** | ADR-003, ADR-002 |
| **0:57–0:59** | Three real-world questions | Main Facilitator | Asked aloud; nothing is written. (1) Biggest unfairness barriers today? (from the kept sentences) (2) Whose voices, knowledge and priorities are left out? (weight and emptiness column) (3) How can the agenda be set by and with those most affected? (working-it-out-together column) | ADR-001 |
| **0:59–1:00** | Close | Main Facilitator | **Final check:** if every kept sentence could be done *for* people, name who must be in the next conversation. **Carry forward:** ask once; declining is fine. Read the kept sentences back. Keep unplaced cards, undotted orange notes and objections with the matrix. The filled matrix is the record, handed to the host. | ADR-001 |

### 3.3 Phase requirements

| ID | Requirement | Source |
|---|---|---|
| R3.1 | The opening beat 2 must refer to the **Situation Brief**, not the "word box" or "story" (see §8). | ADR-005 |
| R3.2 | Every reference to placing a contested card "on the line between" two boxes must read as placing it **on the bridge** between them, and must cover the diagonal corridors. | ADR-007 |
| R3.3 | No workshop document may mention "Looking Ahead" or instruct anyone to hand out the Table Answer Sheet at 0:22. | ADR-008 |
| R3.4 | At 0:22–0:25 the table facilitator reads the orange notes aloud anonymously, the table places them on the mat, and two are dotted. | ADR-008 |
| R3.5 | The Table Answer Sheet is held back until the Read-Back / 0:30. The run sheet must state the exact moment it is turned over and how its five options are made visible during Prompt 3 (see §8, loose end 5). | ADR-008 |
| R3.6 | Table writing stops at 0:37 whether or not the sheet is finished. | ADR-001 |
| R3.7 | The worlds are alternatives and are never mixed; the comparison reads across the two axes only. | ADR-003 |

### 3.4 Overrun cut-order fallback strip

Printed on the Main Facilitator Run Sheet, as in v5.6:

| Order | If behind, cut in this order |
|---|---|
| 1 | Read the three real-world questions from the matrix (no talk). |
| 2 | Skip the final check (keep the carry-forward and say-back). |
| 3 | Only if more than 3 minutes behind at 0:50: keep two sentences, not three. |

**Never cut:** orange notes, real-world words.

| ID | Requirement | Source |
|---|---|---|
| R3.8 | The cut-order strip and its "Never cut" note are retained unchanged in substance. | ADR-001, ADR-002 |

---

## 4. Printable Pack Bill of Materials & Document Specs

### 4.1 The four-file print pack (ADR-004)

| ID | File | Format | Required contents in v5.7 | v5.7 changes |
|---|---|---|---|---|
| R4.1 | `1_Main_Facilitator_Run_Sheet_and_Notes` | A4, **4 pages**, consolidated | p. 1 Main Facilitator Run Sheet; p. 2 Kept-Sentences Recording Form (reverse); pp. 3–4 Facilitator Notes | v5.7 timing (R3.3, R3.4); "Situation Brief" in place of "word box"/"story"; bridges in place of "line"; full Distal Past Box A text (ADR-012); deck account rewritten for noun labels (§8) |
| R4.2 | `2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets` | A4 | Table Facilitator Run Sheet with the **Read-Back Card on its back**; **4 × 3-part Situation Briefs** (Participant Sheets, 3–5 copies per table); **4 × loose Table Answer Sheets** (one per table) | Orange-notes-only 0:22–0:25; Read-Back cues rewritten (ADR-009); Q2 framing (ADR-010); footer timing strip updated; Participant Sheets print the table question and quadrant descriptions (ADR-012) |
| R4.3 | `3_Shared_Matrix_and_Mats_A3` | **A3 landscape** | Shared Matrix + **4 World Mats** | Mats redrawn to the crossing-X geometry (§5); matrix slots updated for bridges, diagonals and centre diamond; Change column header aligned with foresight Prompt 2 |
| R4.4 | `4_Card_Decks_All_Worlds` | A4, one page per deck | **4 × 10-card decks**, plus blank cards, seat cards 1–5 and the orange-notes slip | All cards rewritten to the four-slot formula (§6.3); blank-card instruction and orange-notes slip timing updated |

### 4.2 Pack-wide document requirements

| ID | Requirement | Source |
|---|---|---|
| R4.5 | Every sheet carries a prominent, consistent title and a version footer reading "Version 5.7". | ADR-004 |
| R4.6 | Participant Sheets are marked "PRINT 3–5 COPIES PER TABLE"; Table Answer Sheets are marked "1 LOOSE COPY PER TABLE". | ADR-004 |
| R4.7 | The Read-Back Card keeps its shaded lower band, filled at 0:37 from the Table Answer Sheet, and the matrix mirrors the Read-Back slots. | ADR-004 |
| R4.8 | Each Shared Matrix cell keeps a "close but not the same: keep both" box; the Kept-Sentences Form keeps its objection line. | ADR-002, ADR-004 |
| R4.9 | Participant material stays separate from facilitator material; no staff notes appear on participant pages. | ADR-001 |

### 4.3 Physical consumables per table

| Item | Quantity per table | Source |
|---|---|---|
| Seat cards 1–5 (printed on the deck sheet) | 1 set | ADR-002 |
| Six-sided die | 1 | ADR-002 |
| Orange sticky notes | 1 pad | ADR-002 |
| Sticky dots | As needed (2 per table dotted) | ADR-002 |
| Pens | 1 per participant | ADR-004 |
| Mat (A3) and cut deck | 1 each | ADR-004, ADR-007 |
| Main facilitator: Shared Matrix at A3 (or copied onto a flip chart), pins | 1 set per room | ADR-004 |

---

## 5. Mat Geometry Specification (ADR-007, ADR-012)

The locked geometry is `sketches/symmetric_x_matched.png` (source `symmetric_x_matched.html`).

### 5.1 Layout

| ID | Element | Specification |
|---|---|---|
| R5.1 | Sheet | A3 landscape, **420 × 297 mm**. |
| R5.2 | Mat | **No sidebar.** The square crossing-X map (about **213 × 213 mm**) is centred horizontally and vertically on the A3 landscape sheet. Only a quiet title strip at the top and a quiet Version 5.7 footer accompany it. The table question is printed on the Participant Sheet; the rules are on the facilitator run sheets. |
| R5.3 | Quadrants | **Four chamfered quadrant boxes**, A (top left), B (top right), C (bottom left), D (bottom right). Each inner corner is cut at 45°. |
| R5.4 | Outer bridges | **Four outer shaded bridges**: A↔B (top), C↔D (bottom), A↔C (left), B↔D (right), each about **46 × 35 mm** as printed. |
| R5.5 | Diagonal corridors | **Two diagonal corridors**, A↔D and B↔C, crossing in a true X from chamfer to chamfer; each arm about **43 × 32 mm** as printed. |
| R5.6 | Matching | Outer bridges and diagonal arms are matched in size **within about 6%**. |
| R5.7 | Centre | A **central diamond** marked **"Can't decide / 3+ boxes"**, formed by the intersection of the two diagonal corridors. |
| R5.8 | Axes | **Perpendicular axis arrows** run across every pathway: a vertical arrow through A↔B, the centre and C↔D, and a horizontal arrow through A↔C, the centre and B↔D, each double-headed. |
| R5.9 | Symmetry | The geometry is four-fold symmetric: rotating the mat by 90° maps bridges onto bridges. |
| R5.10 | Card fit | Every bridge and diagonal arm must hold a printed card (62 × 44 mm in the mockup) or allow a card to straddle it legibly. |

Reference proportions from the locked source (520-unit square, scaled uniformly): outer bridges 112 × 86 units; diagonal arm about 105 × 79 units; chamfer 74 units; centre at the midpoint.

### 5.2 Wording

| Zone | Required wording | Source |
|---|---|---|
| Header | Quiet title strip: **World *n* · [Axis 1 pole] · [Axis 2 pole] · [World setting]** (in the original pilot: Scarcity/Abundance × Dictating/Debating) | ADR-003, ADR-012 |
| Axis labels | TOP: **DISTAL (Outward, at a distance)** · BOTTOM: **DEEP (Nested, active layers)** · LEFT: **PAST (Before now)** · RIGHT: **FUTURE (Ahead)**. Distal and Deep do not describe geographic provenance. | ADR-012 |
| **A** | **A · Distal Past (What we received).** Past events, rules, or history held at a distance that still shape today. | ADR-012 |
| **B** | **B · Distal Future (What is projected).** Plans, pressures, or possible futures on the horizon, not yet here. | ADR-012 |
| **C** | **C · Deep Past (What still operates).** Habits, memory, unspoken norms, and power relations repeating beneath the surface. | ADR-012 |
| **D** | **D · Deep Future (What is taking shape).** Quiet shifts, latent strengths, or new ways of working together already forming within. | ADR-012 |
| Outer bridges and diagonal corridors | Each labelled with its pair (A ↔ B, C ↔ D, A ↔ C, B ↔ D; A ↔ D, B ↔ C). Rule: *A card the table sees in both ways sits on the bridge connecting those two boxes (including diagonals).* | ADR-007 |
| Centre diamond | *Can't decide, or it fits more than two boxes? Put it here. If a card in the centre is contested, it stays in the centre. No vote.* (Short form on the diamond: "Can't decide / 3+ boxes".) | ADR-002, ADR-007 |
| Notes | Distal reaches outward to what is received and what is projected; Deep reaches inward through nested, active layers to what still operates and what is already taking shape. Explained in the Facilitator Notes, not on the mat. | ADR-012 |
| Table question (Participant Sheet) | Each world has its own focal question, anchored at the scenario's "now" and printed on its Participant Sheet. | v5.6 |

| ID | Requirement | Source |
|---|---|---|
| R5.11 | The mat carries no rules strip and no sidebar. Its footer reads only the workshop title, "Mat *n*" and the version, for example "Closure Mapping: Blank Template · Mat 1 · Version 6.1". The same axis labels and quadrant descriptions appear on every Participant Sheet and in the Facilitator Notes. | ADR-012 |
| R5.13 | No sheet uses "from outside", "among the people here", "outside vs local" or "from elsewhere" to define the vertical axis or its boxes. Story wording that happens to use "outside" is retained. | ADR-012 |
| R5.12 | Bridge labels must remain legible, since the C↔D bridge carried the weekly argument in both debating worlds in simulation. | ADR-007 |

---

## 6. Scenario & Card Authoring Specification (ADR-003, ADR-005, ADR-006)

### 6.1 Scenario axes (ADR-003)

The original pilot scenario used Scarcity / Abundance × Dictating / Debating. Other scenarios choose their own two axes; Geopolitics 2027 uses Disruption / Relief × Great-power deals / Wider coalitions.

| | Great-power deals (major powers settle terms alone) | Wider coalitions (broader groups negotiate together) |
|---|---|---|
| **Disruption** (conflicts and route attacks intensify) | World 1 | World 2 |
| **Relief** (interim deals ease pressure) | World 3 | World 4 |

| ID | Requirement | Source |
|---|---|---|
| R6.1 | The scenario's two axis labels are used on mat headers, deck headers, Situation Briefs and matrix rows. The original pilot used "Scarcity / Abundance" and "Dictating / Debating" (ADR-003). | ADR-003 |
| R6.2 | The original pilot story is retained as the context in v5.7. The historical grounding chosen on 29 December 2026 keeps that parable on the surface (ADR-013). | ADR-003, ADR-013 |
| R6.3 | The four-row Shared Matrix remains the comparison format. Replacing it with the 2×2 grid is **Deferred**; the possible iceberg-model correlation is **Unconfirmed** and plays no part in v5.7. | ADR-003 |

### 6.2 Three-part Situation Brief (ADR-005)

| ID | Requirement |
|---|---|
| R6.4 | Every Participant Sheet follows: **1. Context** (shared across worlds) · **2. Who is involved** (shared across worlds) · **3. The situation right now** (specific to the world). |
| R6.5 | "Who is involved" defines each actor group in one plain sentence: who they are and what they do. |
| R6.6 | "The situation right now" is written separately for each world and names what is happening at that table's corner of the 2×2. |
| R6.7 | Terminology: plain, unambiguous story terms, never a bare ambiguous "count"; no **"harm"** anywhere; no "STILL TALKING ABOUT IT" markers; options read **"Only reacting afterwards"** and **"Starting before decisions are made"**. |

### 6.3 Universal four-slot card formula (ADR-006)

| ID | Requirement |
|---|---|
| R6.8 | Each card reads **[When / How often] + [Who or what, from where] + [active verb] + [concrete observable thing]**, with a **neutral one- or two-word noun label**. |
| R6.9 | No card states a static state of being; conditions belong in the Situation Brief. |
| R6.10 | No card carries a "why" clause or explanation. |
| R6.11 | No label is a judgement verb (for example the v5.6 `DECIDES`, `BLOCKS`, `SILENCES`). |
| R6.12 | Cards use plain, unambiguous story terms and never "harm". |
| R6.13 | Each deck has ten cards, blank cards for anything the deck missed, seat cards 1–5 and the orange-notes slip. The blank-card instruction must ask for a short noun label, not "one word for what it does". |
| R6.14 | Deck variation: seven cards are common to all decks; card 2 varies by resource axis; cards 5 and 6 vary by governance axis (and by the world's setting). In the planned v5.8, six cards are common to all decks, because card 6 differs by world (R6.24). |

**Example deck: Geopolitics 2027** (`template/scenarios/geopolitics_2027.toml`):

| # | Label | Card text | Worlds |
|---|---|---|---|
| 1 | `COUNCIL VETO` | Decade after decade since 1945, permanent members of the UN Security Council have used a single vote to block resolutions. | All |
| 2 | `GULF WAR` | On 28 February 2026, the United States and Israel launched an air campaign against Iran. | All |
| 3 | `AID BUDGETS` | During 2025, donor governments cut their aid spending by 23 per cent. | All |
| 4 | `THREE LEADERS` | On 19 November 2026, the presidents of the United States, China and Russia held their first three-way meeting in Shenzhen. | All |
| 5 | `TRADE PACT` | On 16 December 2026, the European Union and India signed a free trade agreement in Brussels. | All |
| 7 | `NEW CONGRESS` | In November 2026, US voters elected Democratic majorities to both houses of Congress for the term starting in January 2027. | All |
| 6 | `TARIFF LISTS` / `MEDIATION OFFER` / `LEADERS' CALL` / `JOINT REVIEW` | Each world's version of the trade truce (the per-world card 6). | 1 / 2 / 3 / 4 |
| 8–10 | per world | Cards that vary with the world's corner of the 2×2, for example `ROUTE ATTACKS`, `CLOSED SUMMIT` and `LATER BRIEFING` in World 1. | per world |

### 6.4 Historical grounding of the original pilot context (ADR-011(d), ADR-013, ADR-014)

| ID | Requirement | Source |
|---|---|---|
| R6.15 | A later real-world context must be swappable by rewriting only the Situation Briefs, card texts and labels, table questions and world subtitles. The timing, roles, mat geometry, Read-Back structure, answer-sheet schema and matrix must not change. | ADR-003, ADR-006, ADR-010 |
| R6.16 | Replacement content must satisfy the four-slot formula (R6.8–R6.12) and the three-part brief (R6.4). | ADR-005, ADR-006 |
| R6.17 | Question wording stays context-neutral ("who is left out of this decision who should be there"; "who is badly affected" / "who is in a privileged or entitled position"). | ADR-010 |
| R6.18 | A replacement brief should make the role of local leadership explicit, if relevant to the chosen context. | ADR-011(d) |

**Locked direction (29 December 2026, ADR-013, ADR-014).** The original pilot parable is kept. It is anchored underneath in a real historical episode of shortage and relief, chosen because it is unfamiliar to the expected audience. Verification corrected an earlier description of that episode. One table plays the actual historical conditions, confirmed as **World 1 (Scarcity · Dictating)**, and the other three are counterfactuals across Scarcity / Abundance × Dictating / Debating. The grounding is documented with the private working material. **No v5.7 print-pack file has been changed.**

| ID | Requirement | Source |
|---|---|---|
| R6.19 | The original pilot parable format is kept on all participant-facing materials. | ADR-013 |
| R6.20 | The story is anchored in the verified historical episode. Story wording must match the verified record, consistently across briefs, decks and Facilitator Notes. | ADR-013 |
| R6.21 | One table plays the actual historical conditions and the other three play counterfactuals across Scarcity / Abundance × Dictating / Debating. **World 1 (Scarcity · Dictating)** is the actual-history table and reflects how the relief was handled. Worlds 2, 3 and 4 are counterfactuals. | ADR-013, ADR-014 |
| R6.22 | No participant-facing or table-facilitator material contains terms, place names, personal names or other cultural markers of the historical case. | ADR-013 |
| R6.23 | The Historical Reveal is printed only on the Main Facilitator Run Sheet, at 0:40, and is never shown to participants or table facilitators before then. It must not present the historical relief as a simple failure. It is at most eight spoken lines. | ADR-013, ADR-014 |
| R6.24 | In v5.8, card 6 differs by world, following the four-slot formula (R6.8–R6.12). Every world retains a rule set by a distant authority; only its application changes. The cards are described below. | ADR-006, ADR-014 |
| R6.25 | The graft is built only after Ayodele's review, as v5.8 in a new folder. `v5.7/` stays unchanged. | ADR-001, ADR-013 |
| R6.26 | World 1 retains the historical friction of how people in need were graded. Part 3 of its Situation Brief states this. World 1's version of card 6 appears only in World 1. | ADR-014 |
| R6.27 | All v5.8 documents agree with R6.24. Parts 1 and 2 of the Situation Brief remain shared across worlds and describe the distant rule generally. The Facilitator Notes list six cards as the same in every deck and list card 6 among the cards that change between worlds. They no longer say that every table has the same card 6. | ADR-005, ADR-014 |

**v5.8 per-world card 6 (R6.24).** In the original pilot scenario, card 6 differs by world: World 1 shows the burden lifted, Worlds 2 and 4 show a reduced burden agreed with the people affected, and World 3 shows the full burden taken even from plenty. The descriptors "harsh" and "mild" are never printed on participant materials. The template generalises this as the optional `[per_world_card]` slot; in Geopolitics 2027, card 6 is each world's version of the trade truce.

---

## 7. Facilitation, Read-Back & Output Data Model (ADR-002, ADR-009, ADR-010)

### 7.1 Facilitator guardrails and rescue prompts

| ID | Requirement | Source |
|---|---|---|
| R7.1 | **Do not:** move a card · fill an empty box · ask anyone to defend a card · tick or score aloud · say thin, missed or wrong. | ADR-002 |
| R7.2 | Interventions are addressed to the whole table, never a named person. **Stuck:** "Which card haven't we talked about yet?" **Boxes A and B quiet:** "What have we received, or what is projected, that is shaping this?" **Over-talker:** "Thanks. Let's hear a different voice on this one." | ADR-001 |
| R7.3 | The table makes the map; an empty box can be an answer; orange notes are unlimited and anonymous; the table's words win. | ADR-002 |
| R7.4 | The "Listen for" notes for each world must refer to cards by their new noun labels and must not steer placement. | ADR-006 |
| R7.5 | Facilitators never vote on a placement; contested cards are held on a bridge or in the centre diamond. | ADR-002, ADR-007 |

### 7.2 Read-Back Card cue contract (ADR-009)

| Prompt | Cue requirement | Feeds matrix column | Recording slots |
|---|---|---|---|
| **1 · Weight and emptiness** | The facilitator names what is physically on the mat (boxes, bridges, diagonal corridors, centre diamond) and offers a brief, tentative reading with possible reasons, held lightly for the table to confirm, refine or push back. | Weight and emptiness | weight in box __ · cards __ · looks nearly empty __ · on the bridge __ ↔ __ (two slots, including diagonals) · in the centre diamond __ |
| **2 · Change (foresight logic)** | Ask what the completed map is telling the table would need to be done or overcome for the session's objective to become possible in that world: that everyone who lives with the decision has a say and can say no. Never coax or steer towards a pre-decided answer. | Change | what the map says would need to be done or overcome (replaces "from box __ to box __") |
| **3 · Working it out together** | Ask which of the five printed options is closest, or invite the table's own words: ☐ Not happening yet ☐ Only reacting afterwards ☐ Starting before decisions are made ☐ Mixed ☐ We don't agree. The five options must be visible to the table. **[Open: ADR-011(c)]** for "Mixed". | Working it out together | chosen option or own words; copied into Question 2 |

| ID | Requirement | Source |
|---|---|---|
| R7.6 | No fill-in-the-blank script (for example "I may have this wrong. Most of the weight looks like it's in …") remains on the card. | ADR-009 |
| R7.7 | The card keeps a space for "What the table says, in its own words" and the rule "Close to yours but not the same? Keep both." | ADR-002 |
| R7.8 | The shaded band added at 0:37 records "Who is missing (from Q1)" and "Card that matters most (from Q2)". | ADR-004 |
| R7.9 | The "shadow of an analysis" stays brief; it must not add explanation time (R2.3). | ADR-001, ADR-009 |

### 7.3 Table Answer Sheet schema (ADR-010)

| Field | Wording / format | Source |
|---|---|---|
| Header | Table Answer Sheet, World *n*; speaker's seat number ______; speaker rule printed | ADR-002 |
| Holding note | Held by the table facilitator until the Read-Back / 0:30 (exact moment per §8, loose end 5); speaker takes it to the whole room at 0:40 | ADR-008 |
| Looking Ahead block | **Removed** | ADR-008 |
| **Question 1** | *Who is left out of this decision who should be there, and what do they know?* Write-in lines. | ADR-010 |
| **Question 2** | *The speaker reads this out in the whole room. Our recommendation, in one sentence. Fill each part. "Build solidarity" or "reduce inequality" is not enough on its own: say who, and what.* | v5.6 |
| Q2 · unfairness | *The unfairness is* ______ (what kind of unfairness, in your own words) | v5.6 |
| Q2 · between | *between* **who is badly affected:** ______ *and* **who is in a privileged or entitled position:** ______ | ADR-010 |
| Q2 · working it out together | *copy from the read-back:* the five options | ADR-005 |
| Q2 · recommendation | *We recommend* ______ · *carried out with* ______ | v5.6 |
| Q2 · veto | *who can say no to this plan* ______ · *Can they say no now?* ☐ yes ☐ not yet **[Open: ADR-011(a)]** | ADR-011 |
| Q2 · key card | *The card that matters most for this* ______ (its label or its words; "hook word" removed) | ADR-006 |
| Footer | Stop writing at 0:37. At 0:40, the speaker takes this sheet and the 2 dotted orange notes to the whole room and reads Question 2 only. | v5.6 |

### 7.4 Shared Matrix schema

Four rows (Worlds 1–4) × four columns:

| Column | Required prompts in v5.7 | Source |
|---|---|---|
| **Weight and emptiness** | most weight in box __ · nearly empty: __ · on the bridge __ ↔ __ (two slots, diagonals allowed) · in the centre diamond: __ · who is missing (Question 1) | ADR-007 |
| **Change** | what the map says would need to be done or overcome (replacing "could move from __ to __ · would that change the decision?") | ADR-009 |
| **Working it out together** | Not happening yet · Only reacting afterwards · Starting before decisions are made · Mixed · We don't agree · or their own words **[Open: ADR-011(c)]** | ADR-005 |
| **Card that matters most** | label or words of the card | ADR-006 |

Each cell keeps "☐ close but not the same: keep both". The footer states the read-across rule (Scarcity vs Abundance: rows 1 and 3, 2 and 4; Dictating vs Debating: rows 1 and 2, 3 and 4) and that the filled matrix is the record.

### 7.5 Kept-Sentences Form and archive record

| ID | Requirement | Source |
|---|---|---|
| R7.10 | Up to three sentence blocks, each recording: source row; ☐ 4 nods: kept ☐ 1 objection (note) ☐ near-miss w/ row __; *We recommend* __; *Carried out with* __; the veto line and "Can they say no now?"; *Objection (if any)*; and real-world lines. | ADR-002, ADR-004 |
| R7.11 | The real-world lines of the Kept-Sentences Form are aligned with the ADR-010 framing (see §8, loose end 4). | ADR-010 |
| R7.12 | **Archive record handed to the host:** the filled Shared Matrix, the kept sentences, noted objections, the orange notes (dotted and undotted), unplaced cards, the four Table Answer Sheets and the Read-Back Cards. | ADR-001, ADR-002 |

---

## 8. v5.6 Cleanup Checklist & Open v5.7 Decisions (ADR-011)

### 8.1 v5.6 loose ends — Resolved in the v5.7 build (28 December 2026)

All five loose ends (`L1`–`L5`) plus `ADR-011(a)` (`who should be able to say no to this plan`) and `ADR-011(b)` (the deck slot: a merged shortage card plus a standalone past-event card) are now **Accepted and implemented** in `/workspace/closure-mapping-files/v5.7/`.

| # | Loose end | Where | Resolution required | Source |
|---|---|---|---|---|
| L1 | Rehome the explanatory line *"Working things out together before decisions are made, not only reacting afterwards."* | Table Answer Sheet, inside the removed Looking Ahead block | Choose a new home (for example beside the five options on the Table Answer Sheet or the Read-Back Card) without adding explanation time. | ADR-005, ADR-008 |
| L2 | Remove stale **"word box"** (and "story") references. | Both run sheets (Main Facilitator opening beat 2 and 0:04–0:15 line; Table Facilitator 0:04–0:08 line) | Replace with "Situation Brief". | ADR-005 |
| L3 | Print the **full Box A text** in the Facilitator Notes. | `1_Main_Facilitator_Run_Sheet_and_Notes`, p. 3 (prints only the first sentence) | Print the current Distal Past wording from §5.2, which supersedes the earlier Box A text. | ADR-005, ADR-012 |
| L4 | Update the **Kept-Sentences Form** real-world lines (the story-specific labels for the two sides). | `1_Main_Facilitator_Run_Sheet_and_Notes`, p. 2 | Align with "who is in a privileged or entitled position" / "who is badly affected". | ADR-010 |
| L5 | Set the **exact moment the Table Answer Sheet goes out** so the five checkboxes are visible during Read-Back Prompt 3. | Table Facilitator Run Sheet ("Before" line), Table Answer Sheet holding note | State when it is turned over (no later than Prompt 3) and how the options are shown. | ADR-008 |

Related consistency items arising from the same decisions: "Looking Ahead" in the Participant Sheet footers, the mat footer and the deck orange-notes slip ("after Looking ahead"); "on the line between" on the run sheets, Read-Back Card and Shared Matrix; "hook word" and "one word for what it does" on the Table Answer Sheet, Shared Matrix and blank cards; and the Facilitator Notes' account of the decks, which still lists the old verb labels (ADR-006, ADR-007, ADR-008).

### 8.2 Open decisions awaiting Ayodele's sign-off (ADR-011)

| Item | Question | Options on record | Affects |
|---|---|---|---|
| **(a)** | Should Question 2's "who can say no to this plan" become **"who should be able to say no to this plan"**? | Retain, or adopt the "should" form (v3–v4 used "who must be able to say no"). | Table Answer Sheet, Kept-Sentences Form |
| **(b)** | Deck slot across Worlds 1–4: keep a standalone past-event card for Box A by merging two cards about a group's shortage into one, or keep a separate card for that shortage without the past-event card? | The past-event card plus the merged shortage card, or the separate shortage card without the past-event card. | All four decks; Facilitator Notes deck account |
| **(c)** | Does **"Mixed"** on Prompt 3 need sharpening so it does not blur "starts before the decision" with "changes the decision"? | Retain unchanged, or clarify within the ADR-001 limit on added explanation. | Read-Back Card, Table Answer Sheet, Shared Matrix |
| **(d)** | Future replacement of the original pilot placeholder, including a clearer account of local leadership. | Direction settled 29 December 2026 by ADR-013: keep the parable and anchor it in a real historical episode. Grounding drafted for review (§6.4). | Every document, in the planned v5.8 build |

Items (a)–(c) should be resolved before the v5.7 build to keep the pack consistent. Until they are, the affected requirements remain marked **[Open]**. The simulation findings behind (a)–(c) come from one author role-playing whole tables and are indications, not evidence from real participants.

---

## 9. Acceptance Criteria for v5.7 Release

| # | Area | Pass criterion | Source |
|---|---|---|---|
| A1 | Archive integrity | `v5.6/` and all earlier version folders are byte-for-byte unchanged; v5.7 exists only in a new folder. | ADR-001 |
| A2 | Print layout | Exactly four files as in §4.1; file 1 is 4 pages A4; file 3 is A3 landscape; every sheet has its title, copy marking and "Version 5.7" footer; no text is clipped or overlapping in a rendered proof. | ADR-004 |
| A3 | No meta-notes | No author annotation, design rationale, ADR reference or version commentary appears inside any workshop sheet. | ADR-001 |
| A4 | Cognitive load | A newcomer can begin after ≤ 5 minutes of explanation; a table facilitator can run a table after a walkthrough of ≤ 10–15 minutes, timed in a walkthrough. | ADR-001 |
| A5 | Card formula | Every card in all four decks has a time or frequency, an actor or origin, an active verb and an observable thing, plus a neutral 1–2 word noun label; no static state, "why" clause, judgement-verb label, bare "count" or "harm". Each deck has ten cards. | ADR-006 |
| A6 | Deck decision | The card 4 / card 10 slot matches the signed-off ADR-011(b) choice, consistently across all four decks and the Facilitator Notes. | ADR-011 |
| A7 | Mat proportions | Each mat is centred on A3 landscape with no sidebar; four chamfered boxes; four outer bridges about 46 × 35 mm; diagonal arms about 43 × 32 mm; outer and diagonal sizes within about 6% of each other; central diamond; perpendicular axis arrows; geometry matches `symmetric_x_matched.png`. | ADR-007, ADR-012 |
| A8 | Mat wording | Box A–D wording, axis labels, bridge labels, centre wording and table questions match §5.2 across the mats, Participant Sheets and Facilitator Notes; no "line between" and no reference to a mat sidebar remain. | ADR-005, ADR-007, ADR-012 |
| A9 | Flow | No document mentions "Looking Ahead"; 0:22–0:25 is orange notes only; the Table Answer Sheet is not issued at 0:22; the moment it is turned over is stated and the five options are visible at Prompt 3. | ADR-008 |
| A10 | Read-Back | The three prompts are natural cues; no fill-in-the-blank script remains; Prompt 2 uses foresight logic and names no pre-decided answer; Prompt 3 lists the five options. | ADR-009 |
| A11 | Answer sheet | Question 1 reads "Who is left out of this decision who should be there, and what do they know?"; Question 2 reads "who is badly affected" / "who is in a privileged or entitled position"; the veto line matches the signed-off ADR-011(a) choice. | ADR-010, ADR-011 |
| A12 | Cross-document consistency | The five options, bridge terminology, card-label terminology, "Situation Brief" and Q2 framing are identical across run sheets, Read-Back Card, Table Answer Sheets, mats, decks, Shared Matrix and Kept-Sentences Form. A text search finds no "word box", "Looking ahead", "hook word", "on the line between", "harm" or bare "count". | ADR-005–ADR-010 |
| A13 | Cleanup | Loose ends L1–L5 are resolved and recorded. | ADR-005, ADR-008, ADR-010 |
| A14 | Open decisions | ADR-011(a)–(c) are signed off, or explicitly carried with the v5.6 wording retained and noted in the ADR. | ADR-011 |
| A15 | End-to-end timing | A full simulated or live run of all four tables and the whole-room close completes within 60 minutes, with table writing stopped at 0:37 and the whole room starting at 0:40, without using the cut-order strip except as a fallback. | ADR-001 |
| A16 | Output | The run produces a four-row Shared Matrix, up to three Kept Sentences with any objections, and the orange notes, handed to the host as the record. | ADR-001, ADR-003 |

**Criteria for the v5.8 historical-grounding build (ADR-013, ADR-014).** These do not apply to v5.7, which is unchanged. **v5.8 was built on 29 December 2026 in `v5.8/`.** A17–A19 and A21–A23 pass. A20 passes on content and placement within the Main Facilitator document: the reveal is the approved eight lines, names World 1 (Scarcity · Dictating), and appears nowhere in the Table Pack, mats, matrix or decks; because page 1 of the run sheet had no room, the box sits on its own final page (p. 5) of that document rather than in the 0:40 row.

| # | Area | Pass criterion | Source |
|---|---|---|---|
| A17 | Parable kept | Participant-facing materials still present the original pilot parable in the three-part Situation Brief. | ADR-013 |
| A18 | Fidelity to the record | Story text, cards and briefs match the verified historical record; the approved wording is used consistently across briefs, decks and Facilitator Notes. | ADR-013 |
| A19 | Cultural neutrality | A text search of all participant and table-facilitator materials finds no term, place name, personal name or cultural marker of the historical case. | ADR-013 |
| A20 | Reveal placement | The Historical Reveal appears only on the Main Facilitator Run Sheet at 0:40, matches the approved text of at most eight spoken lines, and names World 1 (Scarcity · Dictating) as the actual-history table. | ADR-013, ADR-014 |
| A21 | Archive integrity | `v5.7/` and all earlier version folders are unchanged; v5.8 exists only in a new folder. | ADR-001, ADR-013 |
| A22 | Per-world card 6 | Card 6 in each deck matches R6.24 exactly: World 1 shows the burden lifted; Worlds 2 and 4 the milder, agreed version; World 3 the full burden taken even from plenty. Each deck has ten cards, and all four versions of card 6 meet A5 and A19. | ADR-006, ADR-014 |
| A23 | Historical response and card 6 consistency | World 1's Situation Brief includes the grading sentence in R6.26. No brief, Facilitator Note or other sheet contradicts any world's card 6, and the Facilitator Notes list the six shared cards and the varying card 6 as required by R6.27. | ADR-014 |


---

## 10. v5.9 build: fixes from the v5.8 full-session simulation (ADR-015)

**v5.9 was built on 29 December 2026 in `v5.9/`**, after Ayodele said "Fix all of them" in response to `sketches/v5.8_full_session_simulation.md`. `v5.8/` and all earlier folders are unchanged. Page counts are unchanged from v5.8: file 1, 5 pages A4 (the Historical Reveal is on p. 5); file 2, 10 pages A4; file 3, 5 pages A3 landscape; file 4, 4 pages A4. Every footer reads "Version 5.9".

### 10.1 Timing table (v5.9)

The table phase (0:00–0:40) is unchanged from §3.2. The whole-room close is rebalanced:

| Time | Phase | Minutes | Required content |
|---|---|---|---|
| **0:37–0:40** | Copy rows onto Shared Matrix | 3 | Table facilitators copy straight onto the matrix, or a flip-chart copy, and bring their tables' undotted orange notes to the matrix. |
| **0:40–0:42** | **Historical Reveal** | 2 | "Turn to p. 5 and read the Historical Reveal aloud." If history questions come up, use the note under the reveal. |
| **0:42–0:43** | This room, now | 1 | As in §3.2. |
| **0:43–0:45** | Orange notes | 2 | Speakers read the dotted notes; the undotted notes are already beside the matrix. |
| **0:45–0:48** | Four speakers, rows 1–4 | 3 | **Question 2 only**: the recommendation, then the card that matters most. About 45 seconds each. |
| **0:48–0:57** | Four-way comparison and kept sentences | 9 | Read across the matrix, checking each world's card 6 (printed on its row) and each table's recommendation. **Back to the history:** ask what the reveal changes for row 1. Up to three sentences: sentences 1 and 2 in table order; sentence 3 invited from whichever row has not yet contributed. **4 nods (one from each table's speaker) = keep.** |
| **0:57–0:59** | Three real-world questions | 2 | As in §3.2. |
| **0:59–1:00** | Close | 1 | As in §3.2. |

### 10.2 Amended requirements

| ID | Amendment in v5.9 | Source |
|---|---|---|
| R3.4 | At 0:22–0:25 the table facilitator also uses a printed method to choose the two notes to dot: anyone may suggest a note; ask once whether anyone wants a different note carried; if there is no agreement, carry the two suggested first. | ADR-015 |
| R3.9 (new) | The 0:40 row of the live run sheet must cue the Historical Reveal ("Turn to p. 5…") and give it two minutes. The session must end by 1:00. | ADR-015 |
| R3.10 (new) | The speaker instruction is identical on the main run sheet and on every Table Answer Sheet (Question 2 heading and footer): "Question 2 only: the recommendation, then the card that matters most." | ADR-015 |
| R4.1 | File 1 is 5 pages A4 from v5.8: p. 5 is the Historical Reveal, main facilitator only. | ADR-013, ADR-015 |
| R4.7 | The Read-Back Card's shaded band holds "who is missing", "our recommendation" and "the card that matters most". Its bridge slots are one open bridges area. | ADR-015 |
| R6.24 | Amended card 6 texts for World 1 and World 3; Worlds 2 and 4 unchanged. | ADR-015 |
| R6.26 | World 1's brief matches its card about the morning's decision. World 1's Listen-for note names the relief list and says a blank card may record it. | ADR-015 |
| R6.28 (new) | No card, brief or Facilitator Note uses "distant office" or similar wording that invites a geographic reading of Distal; the concrete actor "the town downriver" is used instead. | ADR-012, ADR-015 |
| R6.29 (new) | Blank cards may be used during silent placement or talk and move; this is printed on the table facilitator run sheet. Six blank cards per deck are kept. | ADR-015 |
| R6.30 (new) | "One story, four worlds" and the matrix footer state that card 6 also differs between worlds and point to it. | ADR-014, ADR-015 |
| R7.x (new) | Page 5 carries a facilitator-only note for questions after the reveal, limited to facts verified in the graft document, and a line that brings the room back to the history during the comparison. The Facilitator Notes say the main facilitator document is not given to table facilitators before 0:40 and give a reply to early questions about whether the story is real. | ADR-013, ADR-015 |
| §7.4 | Each matrix row preprints its world's card 6 in plain words and has a line "Our recommendation". The two bridge slots become one open bridges area. "Close but not the same: keep both" stays in every cell. | ADR-015 |

### 10.3 Acceptance criteria re-marked for v5.9

These are desk checks of the printed v5.9 pack plus a timing walk-through against the simulation's measured durations. They are not results from a live session.

| # | v5.8 result | v5.9 result | Evidence |
|---|---|---|---|
| A1 | Pass | **Pass** | All 980 files outside `v5.9/` match the pre-build SHA-256 checksums. |
| A2 | Partial | **Pass** | Four PDFs plus two Word copies; file 1 is 5 pages, as required since the reveal page was added in v5.8; file 3 A3 landscape; Version 5.9 on every page; no clipping seen. |
| A3 | Pass | **Pass** | No meta-notes in the pack. |
| A4 | Partial | **Pass (estimated)** | The improvised procedures (dotting method, blank-card timing, matrix copying, reveal handling) are now printed. Not timed in a live walkthrough. |
| A5 | Pass | **Pass** | Reworded card 6 texts keep the four slots; ten cards per deck. |
| A6 | Pass | **Pass** | Unchanged. |
| A7 | Pass | **Pass** | Mats identical to v5.8 apart from the footer. |
| A8 | Pass | **Pass** | Unchanged. |
| A9 | Pass | **Pass** | 0:22–0:25 orange notes only; answer sheet out at 0:25. |
| A10 | Pass | **Pass** | Unchanged. |
| A11 | Pass | **Pass** | Unchanged. |
| A12 | Partial | **Pass** | Speaker instruction identical across documents; "Situation Brief and story" removed. |
| A13 | Partial | **Pass** | L2 remnant removed. |
| A14 | Pass | **Pass** | Unchanged. |
| A15 | Fail | **Pass (estimated)** | Rebalanced timeline ends at 1:00 against the simulation's durations; the comparison is the phase most at risk (see 10.4). |
| A16 | Pass | **Pass** | Matrix now also records each table's recommendation. |
| A17 | Pass | **Pass** | Parable kept. |
| A18 | Pass | **Pass** | Story wording matches the verified record. |
| A19 | Pass | **Pass** | No giveaways in files 2–4. |
| A20 | Partial | **Pass** | Reveal unchanged, on p. 5, and now cued and timed on the 0:40 row of page 1. |
| A21 | Pass | **Pass** | v5.8 and earlier unchanged. |
| A22 | Pass | **Pass** | Card 6 labels unchanged; wording amended under ADR-015. |
| A23 | Partial | **Pass** | Facilitator Notes and matrix footer now say that card 6 differs between worlds. |

### 10.4 Timing walk-through (estimated)

Using the simulation's measured durations: reveal about 2 min (0:40–0:42); "This room, now" about 1 min (to 0:43); eight dotted notes about 2 min with the undotted notes already at the matrix (to 0:45); four short speaker reports about 3 min (to 0:48); comparison reading across about 1.5–2 min and three sentences with real-world words about 9 min (to about 0:58:30–0:59); three questions about 1 min as read in the simulation (to about 1:00); close about 1 min, which would end at about 1:00–1:01 if the comparison reading takes the full 2 min. The comparison is the phase most at risk; the cut-order strip remains the fallback.


---

## 11. Reusable Template Split: Fixed Core, Scenario Specification & Modes (ADR-016)

Following the geopolitics 2027 stress test (`sketches/template_test_geopolitics_2027.md`, 29 December 2026), v5.9 was refactored on 30 December 2026 into a reusable template system in `/workspace/closure-template/`. **R6.15 is replaced** and **R6.17 is amended** by the split below. Every earlier requirement ID remains traceable.

### 11.1 Fixed Core Requirements (invariant across all sessions)

| Area | Traceable IDs | Fixed-core invariant |
|---|---|---|
| Simplicity & plain surface | R1.x, R2.x, R4.4, A3–A4 | 5-min participant start, 10–15 min procedural facilitator prep, zero meta-notes, zero forbidden academic jargon. |
| 60-minute frame & roles | §3.1–3.4, §10.1 | Exact 60-minute timeline proportions (0:00–0:40 tables, 0:40–1:00 whole room), 5 roles, overrun cut-order structure. |
| Print pack BOM & page counts | §4.1–4.3, A2 | 4 printable PDFs + 2 editable Word copies: File 1 (5 pp A4), File 2 (10 pp A4), File 3 (5 pp A3 landscape), File 4 (4 pp A4). |
| Participation mechanics | ADR-002 | Die-based speaker selection (1–5, reroll 6, decline if already spoke), anonymous orange notes (dot 2, choosing-the-two rule, undotted notes brought to matrix), no-vote card moves. |
| Mat geometry & canonical axes | §5.1–5.2, ADR-007, ADR-012 | Four-fold symmetric crossing-X A3 SVG mat, `DISTAL (Outward, at a distance)` / `DEEP (Nested, active layers)` × `PAST (Before now)` / `FUTURE (Ahead)`, canonical quadrant names A–D, outer bridges, crossing diagonals, central diamond. |
| Card authoring formula & deck grid | §6.3, R6.12 (formula only), ADR-006 | Exactly 10 cards per world (1–10), 4-slot bias-free observable-fact formula (`when`, `who`, `what`, `context_slot`), 1–2 word neutral labels, 6 blank cards + 5 seat cards + orange notes slip on a 6×3 A4 grid. |
| Facilitation & comparison engine | §7.1–7.5 (mechanics) | Guardrails ("Do not…"), Read-Back Prompt 1 ("Weight & emptiness"), "light shadow of an analysis; their words win; close but not the same = keep both", matrix read-across, "4 nods (one per table speaker) = keep; 1 objection = note and move on; near-miss = keep both", sentences 1–2 in table order + sentence 3 from unused row, filled matrix as archive record. |
| Prompt 3 trailing options | §7.2–7.4 | Five-option scale always ends with fixed core options `Mixed` and `We don’t agree`. |

### 11.2 Per-Scenario Specification Slots (swapped via `scenarios/<id>.toml`)

| Slot section | Traceable IDs now parameterised | What the scenario file supplies |
|---|---|---|
| `[meta]` | R4.x | `id`, `title`, `kicker_title`, `version`, `short_version`, `output` mode, `presentation` mode, and (for `prognose`) `horizon` and `horizon_short`. |
| `[objective]` | Opening, §7.2 (Prompt 2), Notes | `opening_beat1`, `opening_beat2`, `participant_opener`, `notes_what_for`, `prompt2_cue`. |
| `[axes]` | §6.1, ADR-003, R6.30 | Two independent 2×2 axes (pole names, glosses, comparison effects) and Facilitator Notes 2×2 heading/intro/outro. |
| `[per_world_card]` | ADR-014, R6.24, R6.30 | Optional Card 6 per-world variable (`enabled`, `row_kicker`, `matrix_note`, `comparison_note`, and per-world `card6_matrix_summary`). |
| `[brief]` & `[worlds.1..4]` | §6.2, ADR-005, R6.19–R6.23, R6.28–R6.29 | Shared `context` and `who` cast; per-world `axis1`, `axis2`, `place`, `now`, `question`, `listen_for`. |
| `[cards]` | §6.3, R6.12 (domain examples), R6.24 | Shared cards + per-world cards (total 10 per world, with 4-slot fields and optional `is_scenario`), plus Facilitator Notes deck summary. |
| `[quadrants]` *(optional)* | §5.2 | Optional box description overrides (e.g. neutralising Box D); canonical names A–D stay fixed core. |
| `[prompt3]` | §7.2–7.4, ADR-009 | Scenario-specific `heading`, `gloss`, and 3 substantive options (e.g. "Working it out together" vs "Handling the next shock"). |
| `[questions]` | R6.17 (amended), §7.3, §3.2 | `q1` wording, 0:42–0:43 `room_check_prompt` and `room_check_label`, 0:48 `back_to_reality_line`, 0:57–0:59 `closing_questions`, 0:59–1:00 `close_check_label` / `close_check_text`, overrun cut-order lines 1–2. |
| `[reveal]` | §6.4, R6.25, R7.x (p. 5) | Page 5 0:40–0:42 script (`band_title`, `slot_label`, `read_aloud_cue`, `secrecy_cue` if `parable_reveal`, numbered `lines`, facilitator-only `qa_heading` and `qa_bullets`). |
| `[rescue]` *(optional)* | §7.1 | Optional extra rescue prompts (e.g. `Boxes C and D quiet`, `Facts disputed`). |
| `[layout]` *(optional)* | §4.2 | Optional `story_compact = true` for longer Situation Briefs so each Participant Sheet stays on 1 page. |
| `[validation]` | R4.4, R6.20, A19 | `forbidden_in_table_materials` (checked on Files 2–4) and `forbidden_everywhere` (checked on Files 1–4). |

### 11.3 Mode Switches (`core/modes.py`)

Chosen in `[meta]` before printing; generated sheets only ever render the chosen mode:

- **`output = "recommend"`** *(original pilot scenario / v5.9 baseline)*: produces up to three recommendations in real-world words. Q2 captures unfairness, between (badly affected / privileged), Prompt 3, recommendation, carried-out-with, veto ("who should be able to say no / Can they say no now?"), and key card. Kept-Sentences Form includes the green "In the real world" sub-box.
- **`output = "prognose"`** *(Foresight / Geopolitics 2027)*: produces a prognosis of up to three sentences for `[meta].horizon`. Q2 captures expectation, map evidence ("because the map shows"), Prompt 3, falsifier ("We would change our view if"), and key card. Kept-Sentences Form records "In {horizon_short} we expect", "We would change our view if", "Objection (if any)", and a green "What follows" sub-box ("So we recommend" / "Carried out by").
- **`presentation = "parable_reveal"`**: culturally neutral table materials; Page 5 holds the Historical Reveal kept secret from table facilitators until 0:40; validator enforces `forbidden_in_table_materials` across Files 2–4.
- **`presentation = "direct"`**: participants work directly in the real-world domain from a fixed "now"; imagined cards carry a `SCENARIO` tag on the card decks; Page 5 holds a non-secret "Back to today" reset at 0:40–0:42; a "Facts disputed" rescue prompt is included by default.

### 11.4 Template Acceptance Criteria (added for ADR-016)

| # | Criterion | Status (30 Dec 2026) | Evidence |
|---|---|---|---|
| **A24** | **v5.9 Regression:** the original pilot scenario (`recommend` + `parable_reveal`, `Version 5.9`) reproduces the v5.9 pack with zero text differences across all 4 PDFs (`pdftotext -layout`) and both `.docx` files, and exact page-count and visual match across all 24 pages. | **Pass** | `check_regression.py`: 0 diff lines on all 6 files; 0 differing pixels on all 24 pages at 150 DPI. |
| **A25** | **Second Scenario Proof:** `scenarios/geopolitics_2027.toml` (`prognose` + `direct`, sourced strictly from `sketches/template_test_geopolitics_2027.md`) builds cleanly, passes pre- and post-build validation, keeps exact page counts (5 / 10 / 5 / 4), passes visual QC, and contains zero leftovers from the original pilot story. | **Pass** | `build.py scenarios/geopolitics_2027.toml --qc`: 0 errors, 0 warnings, exact page counts, visual QC passed. |

---

## 12. Design Refresh Requirements (v6.0 · ADR-017, 30 Dec 2026)

Built into the fixed template core (`core/`) on 30 December 2026 so every scenario receives it automatically. Original pilot pack generated as `/workspace/closure-mapping-files/v6.0/` (`Version 6.0`); geopolitics 2027 pack regenerated in `generated/geopolitics_2027/`.

### 12.1 Visual and physical requirements

| ID | Requirement | Source |
|---|---|---|
| **R12.1** | **Card fit (`42 × 30 mm`):** All deck cards and blank cards print at `42 × 30 mm` in a centred 4 × 4 grid on A4 (4 mm gaps), fitting 100% inside every locked mat slot (quadrant boxes, outer bridges, diagonal arms turned 45°, centre diamond) while keeping full card text in 8 pt IBM Plex Sans Condensed. | ADR-017 |
| **R12.2** | **World colour & monochrome mark system:** World 1 blue `#1F4E79` (circle, lines), World 2 green `#1E6B5A` (square, dots), World 3 ochre `#8A5A00` (triangle, diagonal), World 4 violet `#6B3FA0` (diamond, crosshatch) applied to Participant Sheets, Table Answer Sheets, mat title strips (mat geometry locked), card fronts/backs, Shared Matrix, and Listen-for table. Scenario-overridable; WCAG AA (`>= 4.5:1`) enforced. | ADR-017 |
| **R12.3** | **Room-scale Shared Matrix (A1 default + A3 backup):** Output `3a_Shared_Matrix_A1.pdf` (1 page A1 landscape, default) and `3b_Shared_Matrix_and_Mats_A3.pdf` (5 pages A3 landscape: A3 matrix + 4 A3 mats), with one "close but not the same: keep both" checkbox per row header. | ADR-017 |
| **R12.4** | **Duplex card decks:** `4_Card_Decks_All_Worlds.pdf` is 8 pages A4 (4 front/back pairs, long-edge flip) with 0.0 mm centre registration and 0.8 mm colour bleed on backs. | ADR-017 |
| **R12.5** | **Scannable run sheets & roomier Answer Sheet:** Main Facilitator p. 1 (strictly 1 page, Kept-Sentences Form on p. 2) and Table Facilitator p. 1 (Read-Back Card on p. 2) use three shaded phase bands, 11.5 pt bold time columns, and `SAY`/`DO` markers. Table Answer Sheet uses the full A4 page (five 10 mm Q1 lines, roomy Q2 lines, 5 mm tick boxes, 9.5 pt upright hints). | ADR-017 |
| **R12.6** | **Print and Assembly Sheet:** Every build generates `0_Print_and_Assembly_Sheet.pdf` (1 page A4) listing paper sizes, duplex long-edge flip instructions, colour/monochrome notes, cutting, kit checklists, and world-to-table assignments. | ADR-017 |

### 12.2 v6.0 Acceptance Criteria

| # | Criterion | Status (30 Dec 2026) | Evidence |
|---|---|---|---|
| **A26** | **Content equivalence with v5.9:** All v6.0 documents of the original pilot scenario preserve 100% of v5.9 wording (0 missing/extra content words outside deliberate ADR-017 visual labels, card backs, Print Sheet, version number, and matrix checkbox consolidation). | **Pass** | Content-equivalence check: 0 missing, 0 extra across all 5 document checks. |
| **A27** | **Preserved v5.9 regression:** The preserved v5.9 core and the original pilot v5.9 scenario reproduce the v5.9 pack with 0 text diffs and 24/24 exact pixel match. These baseline files are kept with the private working material. | **Pass** | Regression check at the time: 0 diff lines on all 6 files, 24/24 exact pixel match at 150 DPI. |
| **A28** | **Design validator checks:** Pre- and post-build validation enforces card fit (`<= 42.8 × 32.4 mm`), WCAG AA contrast (`>= 4.5:1`), paper sizes (A4 / A1 / A3), duplex page pairing (MF p.1–2, TP p.1–2, Decks 8 pp.), and zero forbidden terms/giveaways. | **Pass** | `build.py` on the original pilot scenario and `geopolitics_2027.toml`: 0 errors, 0 warnings. |
| **A29** | **Visual & duplex QC:** All pages rendered and inspected; embedded IBM Plex Sans / Condensed / Source Serif Pro fonts with zero fallback; simulated long-edge duplex overlay confirms exact 16-card registration; both scenarios pass with zero overflow or clipping. | **Pass** | `pdffonts`, `duplex_overlay_world1.png`, and visual Read inspection of rendered PNGs. |


---

## 13. Prompt 3 Option Rename (v6.1 · ADR-011(c), 30 Dec 2026)

ADR-011(c) is **Accepted (30 December 2026, built in v6.1)**. The fixed Prompt 3 option **"Mixed"** is renamed **"Started before, but the decision didn’t change"**.

| ID | Requirement | Source |
|---|---|---|
| **R13.1** | Wherever "Mixed" appears as the fourth Prompt 3 option, it reads **"Started before, but the decision didn’t change"**: the Read-Back Card, the Table Answer Sheet (all four worlds) and the Shared Matrix header (A1 and A3). | ADR-011(c) |
| **R13.2** | The rename lives in the template core (`core/schema.py`, `PROMPT3_FIXED_TAIL`), so it applies to every scenario: the original pilot scenario, geopolitics 2027 and the blank template. Version folders up to v6.0 are unchanged. | ADR-011(c), ADR-016 |
| **R13.3** | The longer label fits its checkbox line and the matrix header cell without overflow, clipping or page-count changes. | ADR-001, ADR-011(c) |

Built as `v6.1/` (original pilot scenario, `Version 6.1`); geopolitics 2027 and blank template sets rebuilt with the same core. Compared with v6.0, the only wording change is this rename, plus the version label on the original pilot and blank-template sets.
