"""Mode definitions for the Closure Mapping template system.

Two orthogonal mode axes, chosen in the scenario TOML file before printing:
  - output:       "recommend" | "prognose"
  - presentation: "parable_reveal" | "direct"

Printed outputs only ever show the chosen mode; no option lists appear on
facilitator or participant sheets.
"""

VALID_OUTPUT_MODES = ("recommend", "prognose")
VALID_PRESENTATION_MODES = ("parable_reveal", "direct")


def get_output_mode(mode: str, horizon: str = "", horizon_short: str = "") -> dict:
    if mode == "recommend":
        return {
            "id": "recommend",
            "noun": "recommendation",
            "noun_plural": "recommendations",
            "opening_beat4_end": "up to three recommendations",
            "speaker_instruction": "Question 2 only: the recommendation, then the card that matters most",
            "speaker_instruction_lead": "Question 2 only",
            "speaker_instruction_tail": ": the recommendation, then the card that matters most",
            "prompt2_matrix_lines": [
                "what must shift / move: ______ → ______",
                "what must be overcome: ________________",
            ],
            "prompt2_matrix_hint": "what must shift / move: __ → __ · what must be overcome?",
            "matrix_change_subhint": "our recommendation: __",
            "matrix_change_cell_line": "Our recommendation: ______________________",
            "readback_band_row2": "Our recommendation (from Q2)",
            "comparison_after_sentence": "1 minute of real-world words on the reverse",
            "kept_banner_after": "1 min real-world words (anyone can speak, never cut)",
            "notes_closing_sentence": (
                "When table writing stops at 0:37, each table facilitator copies that table’s row onto "
                "the shared matrix. The whole room then works only from the matrix, comparing the four "
                "worlds across its rows, and turns what it sees into up to three recommendations in real-world words."
            ),
            "never_cut": "orange notes, real-world words.",
            "host_prep_rows": [
                "Who receives the recommendations (name and role)",
                "What they can actually do with them (decide, fund, change a rule, or only advise)",
                "When and how participants will hear back",
                "Who will live with the unfairness we name, and are they in the room?",
            ],
            "q2_lead": "Our recommendation, in one sentence. Fill each part.",
        }
    elif mode == "prognose":
        h = horizon or "the end of the horizon"
        hs = horizon_short or h
        return {
            "id": "prognose",
            "noun": "prognosis",
            "noun_plural": "prognoses",
            "opening_beat4_end": "a prognosis of up to three sentences",
            "speaker_instruction": "Question 2 only: the prognosis, then the card that matters most",
            "speaker_instruction_lead": "Question 2 only",
            "speaker_instruction_tail": ": the prognosis, then the card that matters most",
            "prompt2_matrix_lines": [
                "what is likely to shift / move: ______ → ______",
                "what stays stuck: ________________",
            ],
            "prompt2_matrix_hint": "what is likely to shift / move: __ → __ · what stays stuck?",
            "matrix_change_subhint": "our prognosis: __",
            "matrix_change_cell_line": "Our prognosis: ______________________",
            "readback_band_row2": "Our prognosis (from Q2)",
            "comparison_after_sentence": "1 minute on “So we recommend” on the reverse",
            "kept_banner_after": "1 min on “So we recommend” (anyone can speak, never cut)",
            "notes_closing_sentence": (
                "When table writing stops at 0:37, each table facilitator copies that table’s row onto "
                "the shared matrix. The whole room then works only from the matrix, comparing the four "
                "worlds across its rows, and turns what it sees into a prognosis of up to three sentences."
            ),
            "never_cut": "orange notes, “So we recommend”.",
            "host_prep_rows": [
                "Who receives the prognosis (name and role)",
                "What they can actually do with it (plan, brief, adjust policy, or only advise)",
                "When and how participants will hear back",
                "Whose perspective is missing from this room, and how will we note it?",
            ],
            "q2_lead": f"Our prognosis for {h}, in one sentence. Fill each part.",
            "horizon": h,
            "horizon_short": hs,
        }
    raise ValueError(f"Unknown output mode: {mode!r}")


def get_presentation_mode(mode: str) -> dict:
    if mode == "parable_reveal":
        return {
            "id": "parable_reveal",
            "secret_before_040": True,
            "p1_prep_line": (
                "Before the session: read Facilitator Notes (pp. 3–4) and the Historical Reveal "
                "(p. 5, keep it to yourself), and fill in the host line below."
            ),
            "kit_for_you": (
                "this document (keep it from table facilitators until 0:40); "
                "the shared matrix at A3 (or copied onto a flip chart); pins."
            ),
            "keep_reveal_back_note": (
                "**Keep the reveal back.** Do not give this document to table facilitators before 0:40; "
                "walk them through the Table Pack only. If anyone asks before 0:40 whether the story is real, "
                "say: “Treat it as the story on your sheet.”"
            ),
            "p5_right_label": "Main facilitator only · live use",
            "slot_040_turn_line": "Turn to p. 5 and read the Historical Reveal aloud.",
            "slot_040_qa_line": " If history questions come up, use the note under the reveal.",
            "mark_scenario_cards": False,
        }
    elif mode == "direct":
        return {
            "id": "direct",
            "secret_before_040": False,
            "p1_prep_line": (
                "Before the session: read Facilitator Notes (pp. 3–4) and the Back-to-today script "
                "(p. 5), and fill in the host line below."
            ),
            "kit_for_you": (
                "this document; the shared matrix at A3 (or copied onto a flip chart); pins."
            ),
            "keep_reveal_back_note": None,
            "p5_right_label": "Live use",
            "slot_040_turn_line": "Turn to p. 5 and read the Back-to-today script aloud.",
            "slot_040_qa_line": " If questions about the scenario assumptions come up, use the note below.",
            "mark_scenario_cards": True,
        }
    raise ValueError(f"Unknown presentation mode: {mode!r}")
