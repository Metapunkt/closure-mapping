# Closure Mapping — Scenario Designer Guide

This guide explains how to author a new 60-minute Closure Mapping workshop using the reusable template system in the `template/` folder of this repository. British English throughout.

---

## 1. How the template system works

Every workshop pack is built from three layers:

1. **Fixed core (`core/`)** — never edited per session. Holds the 60-minute timeline, facilitator roles, die-based speaker selection, anonymous orange notes, the crossing-X A3 mat geometry and canonical axes (`DISTAL` / `DEEP` × `PAST` / `FUTURE`), the 4-slot card formula, the shared matrix mechanics, the four-way comparison rules (`4 nods or 1 objection, next sentence`), page structure, typography, and explanation-time limits.
2. **Modes (set in `[meta]`)** — chosen before printing. Printed pages only ever show the chosen mode; no option lists appear on participant or facilitator sheets.
   - `output = "recommend" | "prognose"`
     - **`recommend`**: produces up to three recommendations in real-world words (Question 2 captures unfairness, Prompt 3, recommendation, carried-out-with, veto, and key card).
     - **`prognose`**: produces a prognosis of up to three sentences for a named horizon (Question 2 captures expectation, map evidence, Prompt 3, "we would change our view if", and key card; Kept-Sentences Form adds "So we recommend" and "Carried out by").
   - `presentation = "parable_reveal" | "direct"`
     - **`parable_reveal`**: participants experience a culturally neutral parable; the real historical or real-world anchor sits exclusively on Main Facilitator Page 5 (0:40–0:42 Historical Reveal), kept secret until 0:40.
     - **`direct`**: participants work directly in the real-world domain, with a fixed "now" moment. Imagined cards are tagged `SCENARIO` on the decks, a "Facts disputed" rescue prompt is added, and Page 5 becomes a 2-minute **Back to today** reset at 0:40–0:42.
3. **Scenario file (`scenarios/<id>.toml`)** — one plain-text TOML file holding everything specific to your session.

---

## 2. Quick start

1. Copy `scenario_template.toml` to `scenarios/<your_id>.toml`.
2. Fill in every section (guidance below).
3. Validate without building:
   ```bash
   python3 validate.py scenarios/<your_id>.toml
   ```
4. Build all 6 printable PDFs (30 pages total: Print & Assembly Sheet, Main Facilitator, Table Pack, A1 Shared Matrix, A3 Shared Matrix + Mats, and duplex Card Decks) and render QC PNGs:
   ```bash
   python3 build.py scenarios/<your_id>.toml --qc
   ```
   Outputs land in `generated/<your_id>/` and QC images in `qc/<your_id>/`.

---

## 3. Writing a strong scenario

### Choose your "now" and focal question
Every scenario needs **one clear moment for "now"** (e.g. "June 2027, before the 10 July deadline") so `PAST (Before now)` and `FUTURE (Ahead)` on the mat have a sharp boundary. Give each table **one focal question** anchored at that moment.

### Choose two independent 2×2 axes
- **Axis 1** usually varies material conditions or pressure (e.g. *Disruption ↔ Relief*).
- **Axis 2** usually varies governance or who shapes the response (e.g. *Great-power deals ↔ Wider coalitions*).
- Check that all four corners (Worlds 1–4) are genuinely plausible and distinct, and that World 4 is not trivially "everything is solved".
- If you use **Card 6** as a per-world variable (`[per_world_card] enabled = true`), keep it short enough to print on each matrix row (`card6_matrix_summary`) and avoid making it redundant with the two main axes.

### Keep the Situation Brief crisp (3 parts)
1. **Context** — one short paragraph setting the scene and the "now".
2. **Who is involved** — 3–5 concrete actor groups with one-sentence descriptions.
3. **The situation right now** — one bold paragraph per world naming what is happening at that table's corner of the 2×2.

If your Context + Who is involved is longer than ~140 words, set `[layout] story_compact = true` so every Participant Sheet stays cleanly on 1 page.

### Author the 10 cards using the 4-slot formula (ADR-006)
Every world must have **exactly 10 cards** (numbered `1` to `10`), typically 6 shared cards plus 4 per-world cards. Every card must be a single concrete, observable fact — **no causes, no motives, no hidden "why", and no label that tells people which box (A–D) to put it in.**

Fill all four formula fields in TOML (checked by the validator):
- `when` — concrete time anchor (e.g. *"Yesterday"*, *"Every winter"*, *"In May 2027"*)
- `who` — concrete actor (e.g. *"donor governments"*)
- `what` — observable action or event (e.g. *"cut their aid spending by 23 per cent"*)
- `context_slot` — plain situational context (e.g. *"across international aid budgets"*)

Keep `label` to **1–2 words** (max 3 words, ≤ 22 characters) and `text` under **~25 words** so it fits cleanly on a 42 × 30 mm card (8 pt IBM Plex Sans Condensed). Check that your 10 cards invite all four boxes (A, B, C, D) — if all 10 are dated news events, boxes C and D can run thin.

### Tune Prompt 3 and Box D if needed
- **`[prompt3]`**: set your own `heading`, `gloss`, and **3 substantive options**. `Started before, but the decision didn’t change` and `We don’t agree` are fixed core and appended automatically.
- **`[quadrants]`** (optional): canonical quadrant names (`A · Distal Past`, etc.) are fixed core, but you may override a box description (for example, neutralising Box D to *"Quiet shifts, tendencies, or possibilities already forming within."* when emerging developments are not necessarily hopeful).

### Set forbidden terms for validation
- In `parable_reveal` mode, list every cultural, geographic, or historical term that would give away the real setting in `[validation].forbidden_in_table_materials`. The validator checks both the TOML and the generated table PDFs (Table Pack, Matrix/Mats, Card Decks) while allowing those terms on Main Facilitator Page 5.
- In `direct` mode (or any new scenario), list leftover vocabulary from earlier scenarios (words that belong to another scenario's story) in `[validation].forbidden_everywhere`.

---

## 4. Mandatory rule before a live room

**Every new scenario — and every new mode combination — must run through a full desk simulation before being used with a live room.** A template can guarantee clean print layout and zero leaked wording, but only a simulation tests whether the 10 cards balance across the four boxes, whether the 4 worlds diverge meaningfully on the shared matrix, and whether the 60-minute timing holds end to end.

---

## 5. Design settings (fixed core defaults, optional overrides)

From v6.0 (ADR-017), the visual design lives in `core/design.py` and applies automatically to every scenario:

- **Card size:** `42 × 30 mm` (`[design] card_width_mm`, `card_height_mm`), laid out in a centred 4 × 4 grid on A4 with 4 mm cutting gaps so every card fits 100% inside every locked mat slot (quadrant boxes, outer bridges, diagonal arms turned 45°, centre diamond). Card decks print **8 pages double-sided (flip on long edge)** with world-patterned backs registered 1-to-1 to the fronts.
- **World colours and monochrome marks:** World 1 blue `#1F4E79` (circle, horizontal lines), World 2 green `#1E6B5A` (square, dots), World 3 ochre `#8A5A00` (triangle, diagonal lines), World 4 violet `#6B3FA0` (diamond, crosshatch). You may override colours per scenario in `[design.world_colours]` (e.g. `1 = "#1F4E79"`); the validator enforces WCAG AA contrast (`>= 4.5:1`) for white text on each colour and each colour on its pale tint.
- **Shared matrix sizes:** `matrix_sizes = ["A1", "A3"]` by default, producing `3a_Shared_Matrix_A1.pdf` (default room-scale poster) and `3b_Shared_Matrix_and_Mats_A3.pdf` (A3 backup matrix + 4 A3 quadrant mats with locked geometry).
- **Print and Assembly Sheet:** `0_Print_and_Assembly_Sheet.pdf` is generated automatically from the scenario's world names, mode, and kit list.
- **Downloads check:** run `python3 check_regression.py` to rebuild the blank template and Geopolitics 2027 sets and confirm that the rebuilt PDFs match the committed files in `downloads/` (text and pixels).
