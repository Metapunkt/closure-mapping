# Notes for session designers and facilitators

Extra context for people designing or running a Closure Mapping session. These notes are optional background. Every session document in `downloads/` is self-contained, so nobody needs these notes to run a session. Nothing here should be added to the printed session documents.

## Parables and a hidden reveal

A scenario can use the `parable_reveal` presentation mode. Participants then work in a plain, neutral parable, and the real setting behind it is revealed only at 0:40, from page 5 of the Main Facilitator Run Sheet and Notes.

> **In `parable_reveal` mode, do not show the reveal to participants or table facilitators in advance.** It appears only on page 5 of the Main Facilitator Run Sheet and Notes.

The parable is kept deliberately plain and culturally neutral. A story close to contemporary events tends to make people argue about the facts of the real case instead of working with the story, so the parable format exists for that reason. Choose a real setting that the expected audience is unlikely to recognise early or to hold fixed views about. No cultural or historical terms that would give the setting away should appear in the table materials; the validator checks this against the scenario's `[validation].forbidden_in_table_materials` list.

One of the four worlds can be the one closest to what really happened, with the other three as alternatives across the two axes. Some parable details may be devices rather than claims about the real setting; the facilitator-only notes under the reveal can say which.

## How to run the reveal

1. Before the session, keep the Main Facilitator document to yourself. Table facilitators work from the Table Pack only. If someone asks early whether the story is real, invite them to treat it as the story on their sheet.
2. At 0:37–0:40 the table facilitators copy their rows onto the shared matrix. Have page 5 ready before 0:40.
3. At 0:40, read the numbered reveal lines aloud, as printed. Keep to the printed text; it takes about a minute and a half.
4. If questions about the real setting come up, use the facilitator-only notes under the reveal, then return to the matrix: "Let's use the matrix; we can discuss the details afterwards."
5. Continue with the room check, the orange notes and the four speakers, and compare the four rows.

In `direct` mode there is no hidden reveal: participants work directly in the real-world domain, and 0:40–0:42 is "Back to today".

## Modes

Each scenario sets two modes in `[meta]`. Printed pages only show the chosen mode.

| Mode | Options | What changes |
|---|---|---|
| Output | `recommend` | Up to three recommendations in real-world words. Question 2 captures unfairness, with a recommendation, who carries it out, who should be able to say no, and a key card. Used when the session ends in recommendations. |
| Output | `prognose` | A prognosis of up to three sentences for a named horizon. Question 2 captures expectation, map evidence, and "we would change our view if". Used by the geopolitics 2027 session. |
| Presentation | `parable_reveal` | Participants work in a neutral parable; the real anchor is revealed at 0:40 from page 5. |
| Presentation | `direct` | Participants work directly in the real-world domain. Imagined cards are marked SCENARIO, a "Facts disputed" rescue prompt is added, and 0:40–0:42 becomes "Back to today". |

## Writing a new scenario

See `template/DESIGNER_GUIDE.md` for the full procedure. In short:

1. Copy `template/scenario_template.toml` to a new file, or start from `template/scenarios/blank_template.toml`, which is the neutral fill used for `downloads/template/`.
2. Choose one clear moment for "now", one focal question per table, and two independent 2×2 axes whose four corners are all plausible and distinct.
3. Write the Situation Brief in three parts: Context, Who is involved, The situation right now.
4. Write exactly 10 cards per world with the four-slot formula: [When / How often] + [Who or what, from where] + [active verb] + [concrete observable thing], plus a neutral 1–2 word label. Keep cards concrete and observable, with no causes or motives, and make sure the deck invites all four boxes.
5. Set the forbidden-term lists so the validator catches leaked wording.
6. Validate, then build: `python3 validate.py scenarios/<id>.toml` and `python3 build.py scenarios/<id>.toml --qc`.
7. Run a full desk simulation before using a new scenario, or a new mode combination, with a live room.

## Print tips

- Follow `0_Print_and_Assembly_Sheet.pdf` in each download set. Paper sizes: A4 for run sheets, table packs and card decks; A3 for the mats and the backup matrix; A1 for the room-scale matrix.
- Card decks print double-sided, flip on the long edge, at 100% / actual size. Print one test sheet and hold it up to the light to check that the backs line up with the fronts before printing the rest.
- Mats are A3 landscape, or A4 scaled to fit if no A3 printer is available.
- The A1 matrix is the default so people at the back of the room can read it. If A1 is not possible, use the A3 matrix or copy it onto a flip chart.
- Heavier card stock (about 200–250 gsm) makes the 42 × 30 mm cards easier to handle.
- In black and white, worlds stay distinct by number and shape: 1 circle, 2 square, 3 triangle, 4 diamond.

## Lessons from the simulations

These come from desk simulations in which one author played all the roles. They are plausible estimates, not data from live sessions.

**Original pilot scenario (full-session simulation and the Tables 2–4 simulation)**

- Participants began placing cards after the four-minute opening. A 15-minute walkthrough was enough for table facilitators, but only just; allow the full 10–15 minutes.
- The table phase fitted its timings. The whole-room close ran late, mainly because of the reveal and the comparison round, so keep questions about the reveal short and use the printed overrun cuts if needed.
- All cards could be placed. Disagreements were settled with bridges or the centre diamond, without votes. Cards about people who were absent often went to the centre, which handled "more than two boxes" well.
- Dictating and debating changed which blind spot a table found, rather than where the weight of the map lay.
- Orange notes often carried lived analogies, such as shift rotas or parents' meetings, into Question 1.
- Some participants read "Distal" as geographic distance. The axis labels DISTAL (Outward, at a distance) and DEEP (Nested, active layers) are meant to keep the meaning about distance in influence and nested layers, not geography.

**Geopolitics 2027 template test**

- The session mechanics, the map, the card formula, the 2×2 and the table phase carried over to a very different topic with little change.
- The output layer did not: the recommendation wording had to become a prognosis. This led to the output and presentation modes.
- In a real-world case, choosing ten cards is already an analysis, and dated news events tend to fill boxes A and B while C and D stay thin. Write some cards about habits, memory and quiet shifts.
- "Distal" was even more tempting to read as geography in a global topic.
- A deck built on current events dates quickly; check it before each run.
- The simulated room's three-sentence prognosis is the judgement of an invented room, not a forecast.

**Design refresh (v6.0)**

- Cards were reduced to 42 × 30 mm so they fit every slot of the locked mat, including bridges and diagonal arms.
- Each world has its own colour and monochrome mark: World 1 blue #1F4E79, World 2 green #1E6B5A, World 3 ochre #8A5A00, World 4 violet #6B3FA0.
- Run sheets gained section bands and SAY/DO markers, the matrix gained an A1 room-scale version, card backs were added, and a Print and Assembly Sheet was added.
