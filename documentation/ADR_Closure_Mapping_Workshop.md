# Architecture Decision Record: Closure Mapping

**Project:** Closure Mapping, a 60-minute workshop template  
**Owner:** Ayodele Arigbabu, Trondheim Academy of Fine Art (KiT), NTNU  
**Compiled:** 28 December 2026  
**Current built version:** v5.9 (`v5.9/`, built 29 December 2026) · **Previous versions:** v5.8 and v5.7 (preserved untouched)

This record sets out the principal design decisions behind the workshop: what prompted each one, what was settled, what was set aside, and where each decision now lives. It is a working-history document for the designer and should not be distributed with the workshop sheets (see ADR-001).

## Summary index

| ADR ID | Date | Title | Status | Target Version |
|---|---|---|---|---|
| ADR-001 | Before 7 Dec 2026 | Core pedagogical and simplicity principles | Accepted | All versions (stated from v5) |
| ADR-002 | Before 7 Dec 2026 | Participation mechanics: speaker selection, anonymous orange notes and no-vote disagreement | Accepted | v5.1 onwards |
| ADR-003 | 11–12 Dec 2026 | 2×2 scenario grid axes (Scarcity / Abundance × Dictating / Debating) | Accepted (one question Deferred) | v5.3–v5.4 onwards |
| ADR-004 | 28 Dec 2026 | Print pack architecture and cognitive-load consolidation | Accepted | v5.6 |
| ADR-005 | 28 Dec 2026 | Three-part Situation Brief and pack-wide plain-language hardening | Accepted | v5.6 |
| ADR-006 | 28 Dec 2026 | Universal bias-free four-slot card authoring formula | Accepted | v5.7 |
| ADR-007 | 28 Dec 2026 | Four-fold symmetric crossing-X mat geometry | Accepted | v5.7 |
| ADR-008 | 28 Dec 2026 | Removal of the premature "Looking Ahead" step at 0:22–0:25 | Accepted | v5.7 |
| ADR-009 | 28 Dec 2026 | Read-Back Card: natural facilitator cues, "shadow of an analysis" and foresight logic | Accepted | v5.7 |
| ADR-010 | 28 Dec 2026 | Table Answer Sheet: Question 1 and Question 2 framing upgrades | Accepted | v5.6 (Q1); v5.7 (Q2) |
| ADR-011 | 28 Dec 2026 | Final v5.7 build decisions & remaining future items | Partially Accepted (a, b, L5 Accepted & built in v5.7; c Accepted 30 Dec 2026 & built in v6.1; d direction settled by ADR-013) | v5.7 / v6.1 |
| ADR-012 | 28 Dec 2026 | Distal / Deep vertical axis and removal of the A3 mat sidebar | Accepted and built | v5.7 |
| ADR-013 | 29 Dec 2026 | Historical grounding: the original pilot parable anchored in a real historical case | Accepted; built in v5.8 | v5.8 |
| ADR-014 | 29 Dec 2026 | World 1 as actual history and a per-world variable card | Accepted; built in v5.8 | v5.8 |
| ADR-015 | 29 Dec 2026 | Fixes from the v5.8 full-session simulation | Accepted ("Fix all of them"); built in v5.9 | v5.9 |
| ADR-016 | 30 Dec 2026 | Reusable template architecture: fixed core, scenario files, and modes | Accepted ("Go ahead"); built in `/workspace/closure-template/` | Template system (v5.9 baseline) |

**Reading the statuses.** *Accepted* means the decision is settled. All v5.7 accepted decisions (ADR-006 through ADR-010, plus ADR-011a, ADR-011b, L1–L5, and ADR-012) are now built in `v5.7/`. *Proposed / Open for v5.7* marks a matter awaiting a decision. *Deferred* marks a question deliberately set aside for later.

**Locations.** All paths below are relative to `/workspace/closure-mapping-files/` unless given in full. Entries dated "Before 7 Dec 2026" group several foundational choices made during the early iterations; where a specific constituent date is on record, it is noted in the entry.

**Version trail.** `Workshop_Development_Brief_Closure_Mapping.md` and the loose top-level pack (the first iteration) → `v2/` → `v3/` → `v4_pre-rename_backup/` → `v4/` → `v5/` → `v5.1/` → `v5.2-distilled/` → `v5.3-appendix-draft/`, `v5.3-main-facilitator/`, `v5.3-table-pack/` → `v5.4/` → `v5.5/` → `v5.6/` → `v5.7/` (built 28 December 2026; build scripts in `/workspace/closure-build/v5.7/`). Design explorations for v5.7 are in `sketches/`.

---

## ADR-001 · Core pedagogical and simplicity principles

- **Status:** Accepted
- **Date:** Before 7 December 2026 (60-minute length set 4 December; simplicity gate and "depth in, plain surface, depth out" set 6 December)

### Context

The workshop is intended to bring newcomers, including second-language speakers, into an analysis of inequality and solidarity without first teaching them the Closure Mapping framework. The original brief specified 45 minutes, but the simulated test of v2 ran to about 57. Participants in the early tests found the materials exam-like and the vocabulary forbidding, and on 6 December Ayodele judged that a 36-page combined pack still felt like too much material and resembled an examination. A stable benchmark was needed against which every later edit could be judged.

### Decision

1. The workshop is a printable session of **60 minutes**.
2. **SWOT is the accessibility benchmark.** Participants should be able to begin after no more than 5 minutes of explanation, and table facilitators should be able to run a table after a walkthrough of no more than 10–15 minutes. Any fix that adds explanation time fails.
3. **"Depth in, plain surface, depth out."** Cards carry concrete story facts; participants place, move and talk; the framework remains invisible. Depth returns in the Read-Back and the Shared Matrix. Any edit that requires participants or table facilitators to understand the method in order to use it fails.
4. **"Distill, don't nuke."** Verbosity is reduced without loss of meaning.
5. **No meta-notes or author annotations** appear inside participant or facilitator workshop sheets.
6. **Earlier version folders are immutable archives.** Each revision is built in a new folder.

### Alternatives considered / rejected

- **A 45-minute session** (original brief, carried through v2). Rejected after the v2 test showed that, at a hard 45-minute stop, only one recommendation would have been produced.
- **Framework vocabulary on participant materials** (for example Deep/Distal, post hoc, anticipatory, tally, levy). Replaced in v3 by plain words.
- **Participant-facing packs that included staff material.** Set aside on 6 December in favour of minimal participant pages, with staff and facilitator pages kept apart.

### Consequences and traceability

- **Sheets:** participant materials stay minimal and free of theory; changes are measured by whether they add explanation time.
- **Facilitators:** table facilitators need only a short walkthrough. The method is carried by the cards, the mat and the prompts.
- **Participants:** nobody needs to understand Closure Mapping to take part.
- **Files:** the move to 60 minutes is recorded in `v3/06_What_Changed_From_v2`. The simplicity bars and depth-in check are recorded in `v5/06_What_Changed_From_v4` and `v5/07_Pilot_Walkthrough_Checklist`; SWOT appears as a staff-only design note in v5.1. `v5.2-distilled/` applies the distillation and separates the background material. The principle is stated in the v5.3 appendix and in `v5.6/1_Main_Facilitator_Run_Sheet_and_Notes` (p. 3). This ADR is kept outside the workshop sheets accordingly.

---

## ADR-002 · Participation mechanics: speaker selection, anonymous orange notes and no-vote disagreement

- **Status:** Accepted
- **Date:** Before 7 December 2026

### Context

Successive simulated tests exposed friction in how people took part. In v2 the group's envoy was named within thirty seconds and was usually the most fluent person; in v3, asking for "someone who has not spoken most" singled people out. Initials on cards and silent placement felt like an examination, and writers of weighty orange cards felt looked at. Reading fourteen orange cards aloud took 2:40, and there were concerns about names. Contested placements also needed a way to be held without forcing agreement.

### Decision

1. **Speaker selection.** The speaker is a volunteer or, failing that, chosen by rolling a six-sided die for seats 1–5, re-rolling on a 6. Anyone already picked or who has already spoken may decline, in which case the die is rolled again. One companion may stand with the speaker.
2. **Anonymous orange notes.** Orange notes, used for lived experience prompted by the situation, are unlimited and strictly anonymous: no names or initials anywhere. Before the Read-Back the table dots two notes. The speaker reads those two anonymously as "from our table", and the rest are pinned beside the Shared Matrix.
3. **No-vote disagreement.** Consensus is not forced and contested placements are not voted on. A card the table sees in two ways is held between those boxes. Where a reading is **"close but not the same"**, both are kept.

### Alternatives considered / rejected

- **An envoy chosen informally** (v2), and **"someone who has not spoken most"** (v3). Both were replaced by the volunteer-or-die rule in v4.
- **One pass allowed** (v4). Replaced in v5 by the repeat-landing rule (decided 6 December). Asking on the first landing as well was not adopted.
- **Initialled cards**, which v2 treated as data about who placed what. Made optional in v3 and removed altogether in v5.1.
- **Reading every orange card aloud**, or a fixed pair of printed orange cards. Replaced by unlimited orange notes, two of them dotted.
- **Voting or majority placement.** Ruled out from the first pack onwards.

### Consequences and traceability

- **Sheets:** each deck carries seat cards 1–5 and an orange-notes slip; a die, orange sticky notes and dots are required per table. Each Shared Matrix cell has a "close but not the same: keep both" box.
- **Facilitators:** a repeat landing that is declined leads to a re-roll. Offer a reading, but let the table's words prevail.
- **Participants:** anyone may decline when already chosen; lived experience enters the room without attribution; disagreement remains visible on the mat.
- **Files:** the evolution is recorded in the change notes of `v3/`, `v4/`, `v5/` and `v5.1/`. Several elements were tabled on the 6 December call and implemented together in `v5.1/`, and the first-landing question was confirmed on 7 December. v5.6 refines the wording: a decline applies to anyone "who already spoke or was already picked", and a move is proposed by saying where and why from the brief, asking "Anyone against?" once and hearing any objection briefly before the card goes between the boxes. The current form is in all four `v5.6/` files. ADR-007 and ADR-008 extend how contested cards and orange notes are placed.

---

## ADR-003 · 2×2 scenario grid axes (Scarcity / Abundance × Dictating / Debating)

- **Status:** Accepted
- **Date:** 11–12 December 2026 (grid described 11 December; resource axis renamed 12 December)

### Context

The four scenarios are variants of one shared resource story. Earlier packs labelled them "Shortage / Plenty" and "deciding alone / arguing". A clearer and more general pair of axes was wanted so that the four worlds, and the later comparison between them, could be read unambiguously.

### Decision

1. The resource axis is renamed from Shortage/Plenty to **Scarcity / Abundance**. The governance axis is **Dictating / Debating** (one party decides alone / people argue it out together).
2. The four worlds are:
   - **World 1:** Scarcity · Dictating
   - **World 2:** Scarcity · Debating
   - **World 3:** Abundance · Dictating
   - **World 4:** Abundance · Debating
3. The **original pilot story** is retained as a shared placeholder context while the mechanics are hardened, and is to be replaced later by a real-world context (see ADR-011(d)).

**Related question · Deferred (11 December 2026).** Whether the same 2×2 grid could also replace the four-row Shared Matrix for the final whole-room comparison. Until this is revisited, the four-row matrix remains in use and is read across the two axes.

**Exploratory observation · Unconfirmed (12 December 2026).** A possible correlation between the four layers of the systems-thinking iceberg model and the four Closure Map quadrants. No pairing has been confirmed, and it has not been decided whether the iceberg model will play any part in the workshop.

### Alternatives considered / rejected

- **"Shortage / Plenty" and "deciding alone / arguing"** (v3–v5.2). Superseded by the axis names above.
- **"Scarcity / Abundance" against "solidarity absent / present"** (first pack and v2). The earlier governance wording was dropped in v3 because the title printed the answer.
- **Using the 2×2 grid in place of the Shared Matrix.** Not rejected; deferred.

### Consequences and traceability

- **Sheets:** mat headers, deck headers, participant sheets and matrix rows carry the axis labels.
- **Facilitators:** the whole-room comparison runs Scarcity against Abundance (rows 1 and 3, 2 and 4) and Dictating against Debating (rows 1 and 2, 3 and 4). The worlds are alternatives and are never mixed.
- **Participants:** each table works in one clearly named world.
- **Files:** the new names appear on the `v5.3-table-pack/` sheets and in the v5.3 facilitator material. They reach the mats, decks and matrix in `v5.4/` and are carried through `v5.5/` and `v5.6/`.

---

## ADR-004 · Print pack architecture and cognitive-load consolidation (v5.6)

- **Status:** Accepted
- **Date:** 28 December 2026

### Context

The material had been spread across many separate files. On 7 December Ayodele found 18 files excessive and asked for them to be combined. On 28 December the pack was reorganised around who holds each document and whether it is used before or during the session, then refined through v5.3, v5.4 and v5.5 into v5.6.

### Decision

The pack consists of four documents:

| File | Contents |
|---|---|
| `1_Main_Facilitator_Run_Sheet_and_Notes` | One four-page A4 document combining the Main Facilitator Run Sheet, the Kept-Sentences Recording Form (on the reverse) and the Facilitator Notes. |
| `2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets` | The Table Facilitator Run Sheet with the Read-Back Card on its back, followed for each world by a Participant Sheet printed in several copies and a single loose Table Answer Sheet. |
| `3_Shared_Matrix_and_Mats_A3` | The A3 Shared Matrix and the four mats. |
| `4_Card_Decks_All_Worlds` | The four card decks. |

Every sheet carries a prominent, consistent title. Participant Sheets are marked for 3–5 copies per table and Table Answer Sheets as one loose copy per table.

### Alternatives considered / rejected

- **Many separate files per world and role** (`v5.2-distilled/`). Consolidated.
- **A five-page background appendix as a separate document** (`v5.2-distilled/packs/`). Its essentials were folded into the two-page Facilitator Notes.
- **Answers on the back of each Participant Sheet** (up to v5.1). Replaced by one loose Table Answer Sheet per table.
- **Mats and decks bundled inside the table pack** (`v5.2-distilled/packs/`). From v5.4, A3 material and decks are separate files, so each can be printed in its own format.

### Consequences and traceability

- **Sheets:** the main facilitator works from a single document. The Read-Back Card has a shaded lower band, filled at 0:37 from the Table Answer Sheet; the card has two between-box slots (from v5.4). From v5.5 the matrix mirrors both slots, the card and matrix each have a centre slot, and the Kept-Sentences Form has an objection line.
- **Facilitators:** titles and copy counts show who receives what. Holding back the Table Answer Sheet prevents premature solution-seeking.
- **Participants:** each has their own Situation Brief, while the table shares one answer sheet, so competing drafts are avoided.
- **Files:** developed in `v5.3-main-facilitator/`, `v5.3-table-pack/`, `v5.4/` and `v5.5/`, and settled in `v5.6/`. Supporting simulations are in `/workspace/closure-simulation/v5.3-run/` and `/workspace/closure-simulation/v5.4-run/`.

---

## ADR-005 · Three-part Situation Brief and pack-wide plain-language hardening (v5.6)

- **Status:** Accepted; the Box A wording is superseded by ADR-012.
- **Date:** 28 December 2026

### Context

Up to v5.5, each Participant Sheet opened with a word box and a single narrative paragraph that combined background, actors and the events later restated on the cards. The word "count" had long caused confusion (in the v3 test some heard it as a nobleman). "Harm" carried an evaluative charge, and the "STILL TALKING ABOUT IT" line markers added a further item to the table.

### Decision

1. **Situation Brief.** Every Participant Sheet follows a strict three-part structure:
   1. **Context** (shared across worlds)
   2. **Who is involved** (shared across worlds)
   3. **The situation right now** (specific to the world)
2. **Actor wording.** Each actor group in "Who is involved" is defined in one plain sentence that says who they are and what they do.
3. **Pack-wide terminology.**
   - The ambiguous bare word "count" is replaced by a clearer story term.
   - The **"STILL TALKING ABOUT IT"** line markers are removed.
   - **"Harm"** is removed throughout. "Only after the harm" and "Starting before the harm" become **"Only reacting afterwards"** and **"Starting before decisions are made"**. The explanatory line becomes **"Working things out together before decisions are made, not only reacting afterwards."**
   - Box A reads: **"What from outside, and from before, is shaping the decision? A rule made elsewhere, or something from last season."**

### Alternatives considered / rejected

- **The word box followed by a continuous story** (to v5.5). Replaced by the three-part brief.
- **The harm-based options** (v5–v5.5). Replaced as above.
- **Printed line markers** (ON THE LINE in v3; STILL TALKING ABOUT IT from v4). Removed; the card itself sits between the two boxes.
- **The earlier Box A gloss**, "A rule made elsewhere, last season, the count as written." Replaced.

### Consequences and traceability

- **Sheets:** all four v5.6 documents use the new terminology. Event-level detail now lives on the cards rather than in a repeated narrative, which raises the importance of card legibility (ADR-006).
- **Facilitators:** the same five options appear on the Read-Back Card, the Table Answer Sheet and the Shared Matrix.
- **Participants:** a shorter brief makes clear who is involved and what is happening at this moment.
- **Files:** implemented in all four files in `v5.6/`. The preceding form is in `v5.5/`.
- **Points to note for v5.7:**
  - The facilitator's Box A text in `1_Main_Facilitator_Run_Sheet_and_Notes` (p. 3) prints only the first sentence.
  - Both run sheets still refer to the old "word box" and "story".
  - The explanatory line above sits inside the "Looking Ahead" block that ADR-008 removes, so a new home for it needs to be chosen.

---

## ADR-006 · Universal bias-free four-slot card authoring formula

- **Status:** Accepted
- **Date:** 28 December 2026

### Context

Live testing of the v5.6 World 1 deck, notably `SHORT`, `HUNGRY`, `SILENCES` and `BLOCKS`, showed participants labouring over placements. Cards describing static states of being gave no legible sign of when something happens or where it comes from, and judgement-verb labels encoded the facilitator's own interpretation.

### Decision

Each card is written to the formula:

**[When / How often] + [Who or what, from where] + [active verb] + [concrete observable thing]**

accompanied by a **neutral one- or two-word noun label**, for example `COUNCIL VETO`, `AID BUDGETS` and `TRADE PACT` in the Geopolitics 2027 decks.

Static states of being belong in the Situation Brief, and the **"why"** of an event is kept off the cards.

### Alternatives considered / rejected

- **Retaining the hook-word labels** introduced in v5.1 (`DECIDES`, `BLOCKS`, `SILENCES` and so on). Rejected because they pre-judge the card.
- **Cards stating a condition**, such as a group already being short of something. Conditions are kept in the brief, and cards record an observable action.
- **Explanatory "why" clauses on cards.** Excluded, so that the table supplies its own interpretation.

### Consequences and traceability

- **Sheets:** all four decks need rewriting. The Facilitator Notes' account of the decks, the table facilitator's "Listen for" notes, the blank-card instruction ("One word for what it does") and the references to a card's "hook word" will need to follow.
- **Facilitators:** labels no longer anticipate the reading.
- **Participants:** each card gives a time and an origin, which makes placement more tractable.
- **Scenario designers:** the formula is transferable to any scenario context.
- **Validation and files:** validated in the blind test of Table 1 during the live walkthrough of 28 December and in the simulation of Tables 2–4. Sample cards are shown in `sketches/a3_chamfered_mat_mockup.png`, and complete rewritten ten-card decks for Worlds 2–4 are in Part 1 of `sketches/tables_2_3_4_simulation.md`. v5.6 (`v5.6/4_Card_Decks_All_Worlds.pdf`) still carries the old cards; the formula is to be built into v5.7. One deck slot remains open (ADR-011(b)).

---

## ADR-007 · Four-fold symmetric crossing-X mat geometry

- **Status:** Accepted; geometry retained. The right-hand sidebar layout is superseded by ADR-012.
- **Date:** 28 December 2026

### Context

A standard 2×2 grid offers edges between neighbouring boxes but no unambiguous bridge between diagonal opposites (A↔D and B↔C). The v5.4 simulation recorded a card contested between B and C that had no printed line. A flat central square also conflated a disagreement between two diagonal boxes with one spread across three or more.

### Decision

The mat adopts a locked four-fold symmetric crossing-X geometry:

- A **275 × 275 mm square mat** with a **right-hand sidebar**, laid out on A3 landscape (420 × 297 mm). The sidebar holds the table question and the rules. *(Layout superseded by ADR-012: the square map is now centred, with no sidebar.)*
- **Four chamfered quadrant boxes**, A, B, C and D.
- **Four outer shaded bridges:** A↔B, C↔D, A↔C and B↔D.
- **Two diagonal corridors**, A↔D and B↔C, crossing in a true X from chamfer to chamfer.
- A **central diamond** marked **"Can't decide / 3+ boxes"**.
- **Perpendicular axis arrows** running across every pathway.
- Outer bridges of about **59 × 45 mm** and diagonal arms of about **55 × 42 mm**, matched within about **6%**.

### Alternatives considered / rejected

- **Wrapping a ring of diagonal strips around a large central diamond.** Rejected because it departed from Ayodele's hand-drawn crossing-X sketch.
- **Placing a diagonal card on the nearest corner of the centre box** (v3–v5). That rule had already been removed in v5.1.
- **Encoding the diagonal by tilting the card**, or adding two separate named diagonal slots (`sketches/diamond_centre_sketch`). Neither was carried forward.
- **Interim crossings with uneven proportions** (`faithful_x_sketch`, `faithful_x_sketch_v2`, `symmetric_x_sketch`, `symmetric_x_wide_bridges`, `symmetric_x_bigger_diagonals`). Superseded by the matched version.

### Consequences and traceability

- **Sheets:** the four A3 mats are redrawn, and the table question moves from the centre of the mat to the sidebar.
- **Facilitators:** references to "the line between" boxes on the run sheets, the Read-Back Card and the Shared Matrix will need to read as bridges.
- **Participants:** every pair of boxes has its own place, and the centre is reserved for cards that cannot be settled between two boxes or that fit three or more. ADR-002's no-vote principle is unchanged.
- **Validation and files:** the locked geometry is `sketches/symmetric_x_matched.png` (source `symmetric_x_matched.html`). In the simulation of Tables 2–4 (`sketches/tables_2_3_4_simulation.md`), C↔D, B↔C, A↔D and the centre diamond each caught genuine disagreement without a vote. v5.6 still uses the plain grid; the new geometry is to be built into v5.7.

---

## ADR-008 · Removal of the premature "Looking Ahead" step at 0:22–0:25

- **Status:** Accepted
- **Date:** 28 December 2026

### Context

The live walkthrough of Table 1 showed that three minutes was too short to introduce a new sheet, write a forward-looking sentence and dot two orange notes. More fundamentally, asking "what could people start now?" interrupted the purely diagnostic phase before the Read-Back and duplicated Question 2.

### Decision

1. **"Looking Ahead"** is removed from 0:22–0:25.
2. That window is used only to **read the anonymous orange notes aloud**, **place them on the mat** alongside the deck cards, and **dot two** for the whole room.
3. The **Table Answer Sheet is held back until Read-Back / 0:30**. Showing its five checkboxes during Read-Back Prompt 3 reduces the load on working memory.

### Alternatives considered / rejected

- **Keeping "Looking Ahead" as a separate step** before the Read-Back. It was introduced in v4 after being cut short as a late question, and in v5.1 it remained a warm-up with no matrix column. Rejected for the reasons above.
- **Adding the "Looking Ahead" line to the matrix's Change cell** (raised as an alternative in v5.1 and never adopted).

### Consequences and traceability

- **Sheets:** the block leaves the Table Answer Sheet. The timing lines on both run sheets, the Participant Sheet footer ("looking ahead 3"), the mat footer and the deck slip all need updating. The ADR-005 explanatory line that sat in this block needs rehousing.
- **Facilitators:** the table facilitator no longer hands out the answer sheet at 0:22. The v5.7 run sheet will need to state precisely when the sheet is turned over and how the five options are made visible during Prompt 3.
- **Participants:** diagnosis is completed before any recommendation is asked for, and orange notes enter the Read-Back as part of the map.
- **Files:** the step remains in `v5.6/`. The revised sequence is applied in `sketches/tables_2_3_4_simulation.md` and is to be built into v5.7. The objective embedded in the old question ("everyone who lives with the decision has a say, and can say no") is carried in the simulation into Prompt 2 (ADR-009).

---

## ADR-009 · Read-Back Card: natural facilitator cues, "shadow of an analysis" and foresight logic

- **Status:** Accepted
- **Date:** 28 December 2026

### Context

The live Read-Back test revealed two failure modes:

- (a) Fill-in-the-blank scripts such as "I may have this wrong. Most of the weight looks like it's in …" sounded like a robotic teleprompter and pushed facilitators to invent causes.
- (b) A purely open "What do you make of that?" gave participants too little scaffolding.

### Decision

1. Read-Back prompts are rewritten as **natural facilitator cues**. The facilitator names what is physically on the mat and offers a brief, tentative **"shadow of an analysis"**, held lightly so that participants can confirm, refine or push back against it.
2. **Prompt 2 (Change) follows foresight logic.** The map is never coaxed or steered towards a pre-decided objective. Instead, the table is asked what the completed map is telling it would need to be done or overcome for the session's objective to become possible in that world.

### Alternatives considered / rejected

- **The scripted prompt form** in use since v3 and carried in v5.6. Replaced by cues.
- **A wholly unscaffolded question.** Rejected as offering too little support.
- **The v5.6 Prompt 2**, "Could anything move from … to …, and would that change the decision?" Replaced by the foresight framing.

### Consequences and traceability

- **Sheets:** the Read-Back Card is rewritten. Its "from box __ to box __" slot and the corresponding Shared Matrix header will need to change with it.
- **Facilitators:** they speak from what they see and present readings as tentative. The table's words still prevail (ADR-002).
- **Participants:** they receive enough of a starting point to respond to without being led towards a predetermined conclusion.
- **Files:** the earlier form is on p. 2 of `v5.6/2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets`. The cues and foresight framing are trialled in `sketches/tables_2_3_4_simulation.md`, where each table drew its answer from its own map. To be built into v5.7.

---

## ADR-010 · Table Answer Sheet: Question 1 and Question 2 framing upgrades

- **Status:** Accepted
- **Date:** 28 December 2026

### Context

Both questions on the Table Answer Sheet were tied to the original pilot story. Before v5.6, Question 1 asked who was not at the place where the story's decision was made. During the live Table 1 test, Ayodele also found that the two sides in Question 2 should describe positions of disadvantage and advantage rather than roles specific to that story.

### Decision

1. **Question 1** (settled 28 December and built into v5.6): **"Who is left out of this decision who should be there, and what do they know?"**
2. **Question 2** (settled 28 December for v5.7): on the "between" line, "people with too little / people holding the keys or the plenty" becomes **"who is badly affected / who is in a privileged or entitled position"**, so that the framing remains universal once the placeholder context is replaced.

### Alternatives considered / rejected

- **"Who is not at the door / table who should be, and what do they know?"** (v5.1–v5.5). Superseded.
- **"People with too little / people holding the keys or the plenty"** (in use since v3). Superseded for v5.7.
- **Tick boxes for the two sides**, removed in v5.1 in favour of write-in lines.

### Consequences and traceability

- **Sheets:** Question 1 is identical across all four Table Answer Sheets. The new Question 2 wording is to be applied to those sheets in v5.7. The real-world lines of the Kept-Sentences Form may need to be aligned with it.
- **Facilitators:** one formulation serves every world and any future context.
- **Participants:** the questions ask about exclusion and position in general terms.
- **Validation and files:** Question 1 is in `v5.6/2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets`. In the live Table 1 test it surfaced a lacking or inconsequential local leadership; in the simulation of Tables 2–4 it surfaced absent groups and continuing shortage amid abundance. Both formulations are used in `sketches/tables_2_3_4_simulation.md`.

---

## ADR-011 · Final v5.7 build decisions & remaining future items

- **Status:** Partially Accepted — (a), (b), and Table Answer Sheet hand-out timing (L5) **Accepted and built in v5.7** (28 December 2026); (c) **Accepted (30 December 2026, built in v6.1)**; (d) direction settled by ADR-013 (29 December 2026)
- **Date:** 28 December 2026

### Context

The live Table 1 test and the simulation of Tables 2–4 left four matters unresolved. None is settled. The simulation was written by one author role-playing whole tables, so its findings are indications rather than evidence from real participants.

### Decision

Settled and built into `v5.7/` on 28 December 2026:

- **(a) Veto wording — Accepted (built in v5.7).** Question 2 and the Kept-Sentences Recording Form now read **"who should be able to say no to this plan"** (with `Can they say no now? ☐ yes ☐ not yet`), resolving the confusion between who *holds* a veto now and who *should* hold one.
- **(b) Deck slot across Worlds 1–4 — Accepted (built in v5.7).** Two cards about a group's shortage are merged into one card, and a standalone past-event card is included as the 10th card across all four worlds.
- **(L5) Table Answer Sheet hand-out timing — Accepted (built in v5.7).** The Table Answer Sheet is held until **0:25** and put out at the start of Read-Back so participants can view the five checkboxes simultaneously during Prompt 3.

Remaining open for post-v5.7 iterations:

- **(c) The "Mixed" option on Prompt 3 — Open.** Whether it needs sharpening so that it does not blur "starts before the decision" with "changes the decision" (kept as "Mixed" in v5.7).
  - **Update — Accepted (30 December 2026, built in v6.1).** The option "Mixed" is renamed **"Started before, but the decision didn’t change"** wherever it appears as that Prompt 3 option: the Read-Back Card, the Table Answer Sheet and the Shared Matrix (A1 and A3), in the template core (`core/schema.py`) and so in every scenario, including the original pilot scenario, geopolitics 2027 and the blank template. Earlier version folders keep "Mixed".
- **(d) Replacement context — Open on 28 December 2026; direction settled by ADR-013 on 29 December 2026.** The original pilot parable is kept on the surface and anchored underneath in a real historical episode. See ADR-013.

### Alternatives considered / rejected

Nothing below has been rejected; these are the options on the table.

- **(a)** Retain "who can say no to this plan", or adopt the "should" form. v3 and v4 used a related form, "who must be able to say no", after "who can say no" was read as descriptive.
- **(b)** A standalone past-event card plus the merged shortage card, which gives Box A an observable past event of its own but removes a dedicated card for the group's shortage; or a separate card for that shortage without the past-event card, which keeps each v5.6 fact on its own card.
- **(c)** Retain "Mixed" unchanged, or clarify it. If clarified, ADR-001 limits how much explanation may be added.
- **(d)** A real-world context has not been chosen. Table 1's finding about local leadership suggests the role of local leadership should be made explicit.

### Consequences and traceability

- **Sheets:** (a) affects the Table Answer Sheet and the Kept-Sentences Form; (b) affects all four decks; (c) affects the Read-Back Card, the Table Answer Sheet and the Shared Matrix; (d) affects every document once a context is chosen.
- **Facilitators and participants:** resolving (a) to (c) before the v5.7 build would keep the pack consistent. (d) can follow later, since ADR-006 and ADR-010 were designed to outlast the placeholder.
- **Files:** items (a) to (c) are documented in Parts 1 and 6 of `sketches/tables_2_3_4_simulation.md`. Item (d) follows from ADR-003 and the live Table 1 test. The current wording is in `v5.6/`.

---

## ADR-012 · Distal / Deep vertical axis and removal of the A3 mat sidebar

- **Status:** Accepted and built in v5.7
- **Date:** 28 December 2026
- **Supersedes:** the right-hand sidebar layout in ADR-007, the Box A wording in ADR-005, and the earlier geographic axis and quadrant wording.

### Context

After reviewing the first v5.7 mat preview, Ayodele made two revisions. The mat and the facilitator notes described the vertical axis as "From outside" at the top and "Among the people here" or "Local" at the bottom. The right-hand sidebar also placed the map off-centre and added rule text to the mat.

### Decision

1. **Locked vertical axis.** Top: **DISTAL (Outward, at a distance)**. Bottom: **DEEP (Nested, active layers)**. The horizontal axis reads **PAST (Before now)** on the left and **FUTURE (Ahead)** on the right.
2. **Quadrant wording** follows `Closure_Map_Improved_Exposition.docx`, in plain language, and is identical on the mats, the Participant Sheets and the Facilitator Notes:
   - **A · Distal Past (What we received):** Past events, rules, or history held at a distance that still shape today.
   - **B · Distal Future (What is projected):** Plans, pressures, or possible futures on the horizon, not yet here.
   - **C · Deep Past (What still operates):** Habits, memory, unspoken norms, and power relations repeating beneath the surface.
   - **D · Deep Future (What is taking shape):** Quiet shifts, latent strengths, or new ways of working together already forming within.
3. **No sidebar on the four A3 World Mats.** The locked four-fold symmetric crossing-X map is centred on the 420 × 297 mm A3 landscape sheet, with only a quiet title strip at the top (World number, 2×2 label, world name) and a quiet Version 5.7 footer. This gives the map room to breathe and removes clutter.

### Alternatives considered / rejected

- **"From outside" / "Among the people here" / "Local".** Rejected because Distal and Deep are not about geographic provenance. Distal is outward extension, or something held at a distance: what is received and what is projected. Deep is inward, recursive depth, made of nested, active layers: what still operates and what is already taking shape.
- **Retaining the right-hand sidebar.** Rejected to leave the mat uncluttered. The placement and moving rules remain on the Table Facilitator Run Sheet and the Main Facilitator Run Sheet.

### Consequences and traceability

- The world-specific table question, previously printed only in the sidebar, is now printed in full on each Participant Sheet. Each Participant Sheet also carries the four quadrant descriptions and a short bridge rule.
- The Table Facilitator's prompt for quiet Boxes A and B now asks what has been received or projected.
- Story wording that happens to use "outside" remains, because it describes the story rather than the axis.
- Files: `v5.7/1_Main_Facilitator_Run_Sheet_and_Notes` (.docx, .pdf), `v5.7/2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets` (.docx, .pdf), `v5.7/3_Shared_Matrix_and_Mats_A3.pdf`; build scripts in `/workspace/closure-build/v5.7/`. v5.6 and earlier versions are unchanged.

---

## ADR-013 · Historical grounding: the original pilot parable anchored in a real historical case

- **Status:** Accepted (29 December 2026). **Built in v5.8** (29 December 2026), in the new folder `v5.8/`, after Ayodele approved the build.
- **Date:** 29 December 2026
- **Relates to:** ADR-003 (original pilot story kept as placeholder context), ADR-005 (three-part Situation Brief), ADR-006 (four-slot card formula), ADR-011(d) (replacement context, previously open).

*This entry records the design decision for the original pilot scenario in neutral terms.*

### Context

On 29 December 2026 Ayodele raised two points. First, the resource story should stay close to everyday life so that participants stay honest rather than drifting into abstraction. Second, the story could be anchored in a real historical moment, so that each table plays through its scenario asking what could have been done differently, giving a clear path from the historical case to the three recommendations.

Ayodele decided to **keep the parable format**. A story too close to contemporary realities could lead people to litigate current events instead of engaging with the narrative. The historical situation should therefore map as closely as possible onto the pilot story and be grafted onto it. For a largely Norwegian audience, the case should be located somewhere less familiar, so that participants have less reason to bring preconceived notions or to litigate facts. A Norwegian case was set aside for that reason.

### Decision

1. **Historical anchor.** The original pilot parable is anchored in a real historical episode of shortage and relief, chosen because it is unfamiliar to the expected audience.
2. **Fidelity to the record.** The historical record was verified on 29 December 2026, and the story wording was corrected where earlier descriptions did not match it.
3. **One actual-history table, three counterfactuals.** One of the four tables plays the actual historical conditions. The other three vary the conditions across **Scarcity / Abundance × Dictating / Debating**. **World 1 (Scarcity · Dictating)** was confirmed as the actual historical table on 29 December 2026 (ADR-014).
4. **Cultural neutrality.** Participant-facing materials carry **no terms, place names or cultural markers** of the historical case. They stay in plain, universal English, so the room experiences a parable until the reveal.
5. **Reveal at 0:40.** The real historical episode, which table matched it, and what happened are revealed only at **0:40**, when the room moves into the Four-Way Comparison. The reveal is printed **only on the Main Facilitator Run Sheet**, so that neither participants nor table facilitators see it earlier.
6. **Historical honesty in the reveal.** The reveal should not present the historical response as a simple failure where the sources do not support that reading.

### Alternatives considered / rejected

- **Replacing the parable with a contemporary real-world resource.** Set aside by Ayodele: too close to current realities, it invites litigating reality rather than engaging with the story.
- **A Norwegian case.** Set aside: a Norwegian audience might recognise it early or turn the reveal into correcting local history.
- **Cases whose scale or politics could overwhelm the reveal.** Not chosen, because they could pull the last part of the session away from forward-looking recommendations.
- **An earlier description of the case that the sources did not support.** Withdrawn after verification.

### Consequences and traceability

- The graft proposal, with verified sources, the world mapping, the brief and card graft tables, the cultural-neutrality check and the draft reveal, is kept with the private working material.
- Proposed changes were small: story wording was aligned with the verified record, and one rule card was flagged for a decision because the real response differed from the card; this was settled on 29 December 2026 (ADR-014).
- No file in `v5.7/` or any earlier version folder was changed.
- **Built in v5.8 (29 December 2026).** The corrected wording is applied across the decks, the Situation Briefs, the Table Facilitator Run Sheet's Listen-for prompts and the Facilitator Notes. The 0:40 Historical Reveal is printed as the approved eight lines in a titled box on its own final page (p. 5) of the Main Facilitator Run Sheet and Notes, because page 1 had no room for it without pushing the run sheet onto a second page. The Main Facilitator document therefore has 5 pages; the other three files keep 10, 5 and 4 pages. No cue to the reveal was added to the 0:40 row of page 1, for the same reason.

---

## ADR-014 · World 1 as actual history and a per-world variable card

- **Status:** Accepted (29 December 2026, 00:29–00:31 CET). **Built in v5.8** (29 December 2026), in the new folder `v5.8/`.
- **Date:** 29 December 2026
- **Relates to:** ADR-003 (scenario grid), ADR-005 (three-part Situation Brief), ADR-006 (four-slot card formula), ADR-013 (historical grounding). Resolves the open card-6 question in ADR-013.

### Context

In the real historical response, help went towards the places in need, and burdens there were lifted or postponed. The single v5.7 card 6, shared by all four decks, described a burden imposed on the community. On 29 December 2026 Ayodele agreed that World 1 would be the actual-history table and reflect how the response was handled, and proposed placing the harshest version of the burden, imposed from a faraway authority and applied to the letter, in one of the other worlds. The allocation below was approved the same day.

### Decision

1. **World 1 is actual history.** **World 1 (Scarcity · Dictating)** is confirmed as the actual-history table and reflects how the response was handled. Worlds 2, 3 and 4 are counterfactuals.
2. **Card 6 differs by world.** World 1's card 6 shows the burden lifted and help arriving. Worlds 2 and 4 (Debating) show a reduced burden agreed with the people affected. World 3 (Abundance · Dictating) shows the full burden taken even from plenty.
3. **World 1 friction.** World 1 retains a historical friction in how people in need were graded, under which some could be left out. This is stated in part 3 of World 1's Situation Brief.
4. **One distant rule.** The distant rule is present in every world; only the way it is applied changes.

### Reasons

- World 1 must stay faithful to the real response.
- The rigid distant rule becomes a counterfactual in World 3 (Abundance · Dictating). It shows that plenty does not fix distribution under rigid rule from a distant authority.

### Alternatives considered / rejected

- **Retaining the same card 6 in all four worlds.** Rejected because it contradicts the real response in World 1.
- **Removing the card altogether.** Rejected because the distant rule carries part of the story's inequality and gives the four worlds a common point of comparison.
- **The harshest version in World 2 or World 4.** Not chosen. World 3 isolates the combination of abundance and rigid decision from above, leaving Worlds 2 and 4 to show a milder application where the people affected have a say.

### Consequences and traceability

- In v5.8, six cards are the same in every deck (cards 1–5 and card 7), and cards 6 and 8–10 vary. Each deck still has ten cards. This amends R6.14 for v5.8 only; v5.7 is unchanged.
- The shared Context and setting lines of the Situation Brief become general enough to fit all four versions of card 6. The Facilitator Notes record the world-specific cards.
- All four cards follow ADR-006 and contain no cultural terms of the historical case. The words "mild" and "harsh" describe the design only and are not printed on the cards.
- The 0:40 Historical Reveal remains eight lines; line 5 adds a short contrast between the real response and World 3.
- Requirements: PRD section 6.4, R6.21, R6.24, R6.26 and R6.27; acceptance criteria A20, A22 and A23.
- No file in `v5.7/` or any earlier version folder was changed.
- **Built in v5.8 (29 December 2026).** Card 6 differs by world; World 1's Situation Brief carries the grading sentence; the shared Context and setting lines use the general wording; the Facilitator Notes list six shared cards and list card 6 among the cards that change between worlds.

*The template generalises this decision as the optional `[per_world_card]` slot. In Geopolitics 2027, card 6 is each world's version of the trade truce.*

---

## ADR-015 · Fixes from the v5.8 full-session simulation

- **Status:** Accepted (29 December 2026). Ayodele reviewed the v5.8 stress-test simulation and said "Fix all of them." **Built in v5.9** (29 December 2026), in the new folder `v5.9/`.
- **Date:** 29 December 2026
- **Reason:** The v5.8 full-session simulation (`sketches/v5.8_full_session_simulation.md`) found that the table phase and the story disguise held, but the whole-room close overran: the simulated session ended at about 1:03 and needed two cuts. The Historical Reveal had no cue on page 1 of the live run sheet and no time of its own; speaker instructions differed between documents; the shared matrix hid the per-world card 6 and the tables' recommendations; and several smaller gaps forced facilitators to improvise.

### Context

The simulation ranked 14 issues. Two were high (reveal cue and time; close overrun and mismatched speaker instructions), six medium, and the rest low or low–medium. Against A1–A23, 16 criteria passed, 6 partly passed and 1 failed (A15, end-to-end timing).

### Decision

1. **Reveal cue and time.** The 0:40 row on page 1 of the Main Facilitator Run Sheet now reads "Historical Reveal. Turn to p. 5 and read the Historical Reveal aloud." and has a two-minute slot, 0:40–0:42. The preparation line at the top of page 1 now includes the Historical Reveal (p. 5, keep it to yourself).
2. **Rebalanced timeline.** Table phase unchanged (0:00–0:40). Whole room: 0:40–0:42 Historical Reveal (2 min); 0:42–0:43 This room, now (1); 0:43–0:45 Orange notes (2); 0:45–0:48 Four speakers (3, about 45 seconds each); 0:48–0:57 Four-way comparison and kept sentences (9); 0:57–0:59 Three real-world questions (2); 0:59–1:00 Close (1). The two minutes for the reveal come from the speakers (4 → 3 min, made possible by the shorter, consistent speaker instruction) and the comparison (10 → 9 min). 0:22–0:25 stays orange notes only; the Table Answer Sheet is handed out at 0:25; matrix copying stays at 0:37–0:40. To fit page 1 on one page, its timeline text is set at 9.5 pt instead of 10 pt.
3. **Speaker instruction.** Identical everywhere: "Question 2 only: the recommendation, then the card that matters most." It appears on the main run sheet, and in the Question 2 heading and the footer of all four Table Answer Sheets.
4. **Undotted orange notes.** Table facilitators bring their tables' undotted orange notes to the matrix at 0:37–0:40, so no pinning is needed during the whole-room orange-note slot.
5. **Matrix.** Each row of the shared matrix preprints its world's card 6 in a few plain words. The Change cell of each row has a line "Our recommendation:", and the Read-Back Card's shaded band gains "Our recommendation (from Q2)". Every cell keeps "close but not the same: keep both".
6. **Card 6 differs between worlds.** "One story, four worlds" (Facilitator Notes) now says that two main things change, and that card 6 also differs. The matrix footer adds that card 6 differs between worlds and asks the room to check each world's card 6, printed on its row.
7. **World 1 detail.** World 1's Listen-for note names the grading list in the brief and says a blank card may record it. The table facilitator run sheet says blank cards may be used during silent placement or later during talk and move. The six blank cards per deck are kept.
8. **Questions after the reveal.** Page 5 gains a facilitator-only note, not read aloud unless asked: some details are simplified and are part of the parable; the real response should not be presented as a simple failure; then return to the matrix, with questions about the history discussed after the session. The 0:48 comparison row adds "Back to the history: ask what the reveal changes for row 1, World 1, the world closest to what happened."
9. **Card 6 and Distal.** The card 6 texts for Worlds 1 and 3 are reworded. Wording that invited a geographic reading of Distal ("distant office") is removed everywhere, and the concrete local actor is named instead. The axis labels Distal and Deep are unchanged.
10. **Matrix copying.** Table facilitators may copy straight onto the shared matrix or onto a flip-chart copy, stated on the table run sheet, the Read-Back Card, the main run sheet and the matrix banner. The two fixed bridge slots on the matrix and the Read-Back Card are replaced by one open bridges area.
11. **Minor fixes.** A method for choosing the two orange notes to dot (anyone may suggest a note; ask once whether anyone wants a different note carried; if there is no agreement, carry the two suggested first). World 1's brief matches its card about the morning's decision. "4 nods" is defined as one nod from each table's speaker. Sentences 1 and 2 are taken in table order, and sentence 3 is invited from whichever row has not yet contributed, so no table is left out. World 4's Listen-for note no longer refers to the matrix or to World 3. The Facilitator Notes say not to give the main facilitator document to table facilitators before 0:40, and give a reply if asked whether the story is real: "Treat it as the story on your sheet." The card-deck note now says each card states one concrete, observable fact from that world. The 0:04–0:15 row reads "Tables: Situation Brief; place the 10 cards quietly."

### Decisions taken where the records did not specify

- The time for the reveal was taken from the speakers and the comparison, not from the table phase, because the simulation found no slack at the tables.
- The three real-world questions keep their two minutes, although the simulation read them in about one; this leaves a small buffer.
- A Listen-for comparison in World 4 with a World 3 card was deleted rather than moved, because the comparison row already asks the room to read across rows.
- Sentence order: the simulation offered rotating the starting table or inviting the third sentence from a row not yet used. The second was chosen because it guarantees that an unused row is heard.
- Because page 3 of the Main Facilitator document had no room for the paragraph under "The map" after the new reveal-secrecy note was added, that paragraph now opens page 4 under the heading "The map (continued)". The top and bottom margins of that document were reduced from 8 mm to 6 mm.
- The recommendation line sits in the Change column, and card 6 is printed in the row header, to keep the matrix uncluttered.

### Consequences and traceability

- v5.9 keeps the page counts of v5.8: file 1, 5 pages A4; file 2, 10 pages A4; file 3, 5 pages A3 landscape; file 4, 4 pages A4. Every footer reads Version 5.9.
- The locked mat geometry and wording are unchanged; the four mats are identical to v5.8 apart from the version footer.
- R6.24's card texts for World 1 and World 3 are amended by item 9 above; the labels are unchanged.
- No file in `v5.8/`, `v5.7/` or any earlier version folder was changed.


---

## ADR-016 · Reusable template architecture: fixed core, scenario files, and modes

- **Status:** Accepted (30 December 2026). Ayodele reviewed the three-layer plan and approved ("Go ahead"). **Built in `/workspace/closure-template/`** (30 December 2026). `v5.9/` and all earlier version folders remain untouched.
- **Date:** 30 December 2026
- **Reason:** The geopolitics 2027 template stress test (`sketches/template_test_geopolitics_2027.md`, 29 December 2026) scored v5.9 at **6 out of 10** for template-readiness: of 52 elements, 25 were generic, 8 were swappable content, and 19 were hybrids concentrated between Read-Back Prompt 2 and the close. A literal swap under the PRD's old rule (R6.15) failed because the output layer encoded solidarity recommendations and a disguised parable.

### Context

The stress test identified eight top leaks from the original pilot test case into supposedly generic structure:
1. Question 2 and the Kept-Sentences Recording Form could only record a recommendation about an unfairness with a veto line.
2. Read-Back Prompt 2 fixed "the session's objective" as everyone who lives with the decision having a say and being able to say no.
3. Read-Back Prompt 3 and the third Shared Matrix column ("Working it out together") measured Anticipatory Solidarity.
4. Question 1 assumed one bounded decision and an excluded party (despite R6.17 calling it context-neutral).
5. The close ("This room, now", three real-world questions, "the final check") carried fairness framing and vocabulary from the original pilot story.
6. The 0:40–0:42 Historical Reveal slot and the "real-world words" minute assumed a disguised parable needing translation back to reality.
7. Box D's description ("latent strengths, or new ways of working together") leaned hopeful rather than neutral.
8. Rescue prompts covered quiet A and B boxes, with no prompt for quiet C and D or disputed real-world facts.

At the same time, v5.9 had locked in a battle-tested 60-minute workshop engine. Refactoring it into a template had to preserve v5.9 without losing a single word, margin, or rule.

### Decision

1. **Three-layer architecture in `/workspace/closure-template/`:**
   - **Fixed core (`core/`):** 60-minute timeline and roles, die-based speaker selection, anonymous orange notes, crossing-X A3 mat geometry and canonical axes (`DISTAL` / `DEEP` × `PAST` / `FUTURE`) and quadrant names (A–D), four-slot card formula (ADR-006), shared matrix mechanics, four-way comparison mechanics ("4 nods or 1 objection, next sentence"), facilitator guardrails, Read-Back Prompt 1, page structure, typography, footers, and explanation-time limits.
   - **Scenario file (`scenarios/<id>.toml`):** one human-editable TOML file per session (chosen because Python 3.13 includes `tomllib` in the standard library and TOML avoids YAML's implicit-typing footguns and Python's code-execution risks). Holds meta/modes, objective, 2×2 axes, optional per-world Card 6, optional quadrant description overrides, three-part Situation Brief and cast, Worlds 1–4, 10 cards per world (with explicit 4-slot fields), Prompt 3 heading/gloss/3 substantive options, Q1 and closing questions, Page 5 reveal/return-to-today script, optional extra rescue prompts, optional compact layout toggle, and validation forbidden-term lists.
   - **Modes (`core/modes.py`):** two orthogonal switches chosen in `[meta]` before printing:
     - `output = "recommend" | "prognose"` — swaps Q2, Read-Back Prompt 2 matrix lines, Read-Back shaded band, Shared Matrix Change column, Kept-Sentences Recording Form, Host Prep rows, comparison follow-up minute, and overrun "Never cut" strip as one coherent set.
     - `presentation = "parable_reveal" | "direct"` — swaps the 0:40–0:42 Page 5 script and Page 1 cue (Historical Reveal with pre-0:40 secrecy vs Back to today), optional `SCENARIO` badges on imagined deck cards, and default direct-mode rescue prompts.
   - Printed sheets only ever show the chosen mode; no option lists appear on facilitator or participant documents.
2. **Pre-build and post-build validation (`validate.py`, `core/schema.py`):** checks 10 cards per world (1–10), all 4 ADR-006 formula fields (`when`, `who`, `what`, `context_slot`), label length, required slots per mode, forbidden-term lists (separating `forbidden_in_table_materials` from `forbidden_everywhere`, plus core jargon), and post-build PDF page counts (5 / 10 / 5 / 4) and generated-PDF term scans.
3. **Designer kit:** `DESIGNER_GUIDE.md` and a commented blank `scenario_template.toml`, stating the mandatory rule that every new scenario or mode combination must run through a desk simulation before a live room.
4. **Strict regression rule:** the original pilot scenario (`recommend` + `parable_reveal`, `Version 5.9`) must reproduce the v5.9 pack with zero text differences across all 6 files and exact page-count and visual parity across all 24 pages.
5. **Second-scenario proof:** `scenarios/geopolitics_2027.toml` (`prognose` + `direct`, sourced strictly from `sketches/template_test_geopolitics_2027.md`) must build cleanly, pass validation, keep exact page counts, and contain zero leftovers from the original pilot story.

### Alternatives considered / rejected

- **YAML scenario files:** rejected because `pyyaml` is not installed in the box Python environment and YAML's unquoted-value coercion (`NO` → `false`, colons in prose) creates unnecessary traps for non-programmer designers.
- **Python dict files per scenario (extending `content_v59.py`):** rejected because non-programmer designers can break syntax or introduce logic into content files.
- **Printing mode options inline on facilitator sheets:** rejected under ADR-001 (cognitive-load consolidation); modes are resolved at build time before printing.

### Consequences and traceability

- The original pilot scenario reproduces all 6 v5.9 files with **0 text diff lines** (`pdftotext -layout` on all 4 PDFs and `python-docx` extraction on both `.docx` files) and **0 differing pixels** across all 24 pages at 150 DPI.
- `scenarios/geopolitics_2027.toml` builds all 6 files cleanly (5 / 10 / 5 / 4 pages) with 0 validation errors, 0 warnings, and 0 leftovers from the original pilot story.
- Supersedes PRD R6.15 and amends R6.17 (see PRD Section 11).
- No file in `v5.9/` or any earlier version folder (either `closure-mapping-files/` or `closure-build/`) was modified.

---

## ADR-017 · Design refresh built into template core (v6.0)

- **Status:** Accepted and built in v6.0 (30 December 2026). Ayodele reviewed the 14-page design-refresh mockups (`sketches/design-refresh/`) and approved all four design choices (42 × 30 mm cards, violet for World 4, A1 default + A3 matrix, double-sided card decks with backs).
- **Date:** 30 December 2026
- **Reason:** Visual and physical inspection of v5.9 found that the 63.0 × 45.2 mm cards did not physically fit on the mat's outer bridges, diagonal corridors, or centre diamond; worlds were only colour-coded on the matrix and not on participant sheets, answer sheets, mats, or decks; facilitator run sheets were dense monochrome blocks hard to scan live; the A3 matrix had small (~8.5–9 pt) header hints for room-scale reading; the Table Answer Sheet left the bottom fifth empty while cramping handwriting lines; and the pack lacked a one-page print and assembly checklist for its double-sided sheets.

### Card-fit measurements (locked A3 mat geometry)

Measured from v5.9 PDFs without altering the locked crossing-X mat geometry:
- Quadrant boxes A–D: `83.4 × 83.4 mm` (inner corner chamfered)
- Outer bridges A–B / C–D: `45.8 × 35.1 mm`; A–C / B–D: `35.1 × 45.8 mm`
- Diagonal arms (4): `42.8 × 32.4 mm` along the diagonal (smallest slot)
- Centre diamond: `60.5 × 60.5 mm` bounding box, turned 45° (`42.8 mm` sides)

Share of card area inside its slot at true print scale:
- **v5.9 card (`63.0 × 45.2 mm`):** Quadrant box 100%, outer bridge **56.5%**, diagonal arm **47.5%**, centre diamond **60.1%** (overlapped neighbouring boxes and hid mat labels).
- **v6.0 card (`42.0 × 30.0 mm`):** Quadrant box **100%**, outer bridge **100%**, diagonal arm **100%** (turned 45°), centre diamond **100%** (turned 45°).

### Decision

1. **Card size (`42 × 30 mm`):** Adopted as the core default (`core/design.py`), laid out in a centred 4 × 4 grid on A4 with 4 mm cutting gaps (10 deck cards + 6 blank cards, plus Seat Cards 1–5 and Orange Notes below). Full v5.9 card text is preserved in 8 pt IBM Plex Sans Condensed Regular with 9.5 pt Condensed Bold labels.
2. **World colour and monochrome mark system:** Adopted across Participant Sheets, Table Answer Sheets, mat title strips (leaving mat geometry untouched), card fronts/backs, the Shared Matrix, and the Table Facilitator Listen-for table:
   - World 1: `#1F4E79` blue · circle · horizontal lines (8.66:1 vs white)
   - World 2: `#1E6B5A` green · square · dots (6.35:1 vs white)
   - World 3: `#8A5A00` ochre · triangle · diagonal lines (5.93:1 vs white)
   - World 4: `#6B3FA0` violet · diamond · crosshatch (7.38:1 vs white; chosen over berry `#93305F` which collapsed to ΔE 0.7 against World 2 under deuteranomaly).
   Colours are core defaults overridable per scenario in `[design.world_colours]`, with WCAG AA contrast (`>= 4.5:1`) enforced by the validator.
3. **Shared Matrix at A1 default + A3 backup:** `3a_Shared_Matrix_A1.pdf` (1 page A1 landscape, 841 × 594 mm, legible at 3–4 m) is the default room-scale poster; `3b_Shared_Matrix_and_Mats_A3.pdf` (5 pages A3 landscape) supplies the half-scale A3 matrix plus the four A3 quadrant mats. The sixteen repeated "close but not the same: keep both" checkboxes are consolidated to one per world row header.
4. **Double-sided card decks:** `4_Card_Decks_All_Worlds.pdf` is now 8 pages A4 (4 duplex front/back pairs, flip on long edge). Because the 4 × 4 card grid is horizontally centred (`x0 = 15 mm`, `right = 15 mm`), long-edge flipping registers every back to 0.0 mm of its front, with a 0.8 mm colour bleed outside the dashed cut lines.
5. **Run sheets, Answer Sheet, and Print & Assembly Sheet:**
   - Main Facilitator p. 1 and Table Facilitator p. 1 gain three shaded phase bands, an 11.5 pt bold tabular time column, pale italic quote panels with `SAY` chips, and `DO` markers, while keeping Main Facilitator p. 1 strictly on one A4 sheet (Kept-Sentences Form on p. 2).
   - Table Answer Sheet uses the previously empty bottom space for five 10 mm Question 1 writing lines, roomier Question 2 fill-in lines, 5 mm tick boxes, and 9.5 pt upright sans hints (in both `recommend` and `prognose` modes).
   - New `0_Print_and_Assembly_Sheet.pdf` (1 page A4) generated automatically from the scenario's world names, mode, and kit list, documenting duplex long-edge flip settings.
6. **Preserved v5.9 core and content-equivalence check:** The v5.9-reproducing core and its regression checks were preserved with the original pilot scenario, and passed with 0 text diffs and 24/24 exact pixel matches against v5.9. A content-equivalence check verified 0 missing/extra content words between v6.0 and v5.9. These baseline files are kept with the private working material; in this repository, `check_regression.py` rebuilds the blank template and Geopolitics 2027 sets and compares them with `downloads/`.

### Consequences and traceability

- All 6 v6.0 PDFs of the original pilot scenario (30 pages total) were built into `/workspace/closure-mapping-files/v6.0/`.
- `scenarios/geopolitics_2027.toml` (`prognose` + `direct`) is rebuilt with the same core into `/workspace/closure-template/generated/geopolitics_2027/` (30 pages, 0 errors, 0 warnings).
- Validator (`core/schema.py` + `validate.py`) enforces card fit against the smallest locked mat slot (`42.8 × 32.4 mm`), WCAG AA contrast (`>= 4.5:1`), paper sizes (A4 / A1 / A3), and duplex page pairing.
- PRD Section 12 and acceptance criteria A26–A29 added; no file in `v5.9/` or any earlier version folder was modified.
