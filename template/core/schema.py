"""Scenario loader, canonical core defaults, and validator for Closure Mapping."""

from __future__ import annotations
import os
import re
import tomllib
from dataclasses import dataclass
from typing import Any
from .modes import VALID_OUTPUT_MODES, VALID_PRESENTATION_MODES
from .design import (
    SMALLEST_SLOT_MM, contrast_ratio, get_card_size_mm, get_matrix_sizes, get_world_styles,
)

# Canonical quadrant names (fixed core — ADR-007, ADR-012)
CANONICAL_QUAD_NAMES = [
    ("A", "Distal Past (What we received)"),
    ("B", "Distal Future (What is projected)"),
    ("C", "Deep Past (What still operates)"),
    ("D", "Deep Future (What is taking shape)"),
]

DEFAULT_QUAD_DESCS = {
    "A": "Past events, rules, or history held at a distance that still shape today.",
    "B": "Plans, pressures, or possible futures on the horizon, not yet here.",
    "C": "Habits, memory, unspoken norms, and power relations repeating beneath the surface.",
    "D": "Quiet shifts, latent strengths, or new ways of working together already forming within.",
}

# Fixed core Prompt 3 trailing options (Proposal 4: 3 substantive + 2 fixed)
PROMPT3_FIXED_TAIL = ["Started before, but the decision didn’t change", "We don’t agree"]

# Core forbidden jargon terms (ADR-001, R4.4 — never appear in participant/table materials)
CORE_FORBIDDEN_JARGON = [
    "metacrisis",
    "epistemic",
    "ontological",
    "hermeneutic",
    "teleological",
    "hyperobject",
    "hegemony",
    "dialectic",
    "praxis",
]

# Fixed core rescue prompts for Table Facilitator Run Sheet
CORE_RESCUE_PROMPTS = [
    ("Stuck:", "“Which card haven’t we talked about yet?”"),
    ("Boxes A and B quiet:", "“What have we received, or what is projected, that is shaping this?”"),
    ("Over-talker:", "“Thanks. Let’s hear a different voice on this one.”"),
]

DIRECT_DEFAULT_RESCUE = [
    ("Facts disputed:", "“Note the disagreement on the card. For now, work from the brief.”"),
]


def load_scenario(path: str) -> dict[str, Any]:
    with open(path, "rb") as f:
        data = tomllib.load(f)
    return data


def get_quads4(sc: dict[str, Any]) -> list[tuple[str, str, str]]:
    custom = sc.get("quadrants", {})
    out = []
    for letter, name in CANONICAL_QUAD_NAMES:
        desc = custom.get(letter, DEFAULT_QUAD_DESCS[letter])
        out.append((letter, name, desc))
    return out


def get_prompt3_options(sc: dict[str, Any]) -> list[str]:
    opts = list(sc["prompt3"]["options"])
    return opts + list(PROMPT3_FIXED_TAIL)


def get_world_cards(sc: dict[str, Any], world_num: int) -> dict[int, dict[str, Any]]:
    """Return dict mapping card number 1..10 to card dict for the given world."""
    cards: dict[int, dict[str, Any]] = {}
    for c in sc["cards"]["shared"]:
        cards[int(c["number"])] = c
    w_key = str(world_num)
    for c in sc["cards"].get("per_world", {}).get(w_key, []):
        cards[int(c["number"])] = c
    return cards


def get_world_label(sc: dict[str, Any], world_num: int) -> str:
    w = sc["worlds"][str(world_num)]
    return f"{w['axis1']} · {w['axis2']}"


def get_rescue_prompts(sc: dict[str, Any]) -> list[tuple[str, str]]:
    prompts = list(CORE_RESCUE_PROMPTS)
    if sc["meta"]["presentation"] == "direct":
        # Add direct-mode disputed-facts prompt unless scenario explicitly overrides all extra_prompts
        extra = sc.get("rescue", {}).get("extra_prompts")
        if extra is None:
            prompts.extend(DIRECT_DEFAULT_RESCUE)
        else:
            for item in extra:
                prompts.append((item["label"], item["prompt"]))
    else:
        for item in sc.get("rescue", {}).get("extra_prompts", []):
            prompts.append((item["label"], item["prompt"]))
    return prompts


def _check_terms(text: str, terms: list[str], context_label: str, errors: list[str]) -> None:
    low = text.lower()
    for term in terms:
        t = term.strip()
        if not t:
            continue
        # Match whole word/phrase case-insensitively
        pat = r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)"
        if re.search(pat, low):
            errors.append(f"Forbidden term {t!r} found in {context_label}")


def validate_scenario(sc: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Validate a loaded scenario dict. Returns (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Meta & modes
    meta = sc.get("meta")
    if not isinstance(meta, dict):
        return (["Missing [meta] section"], [])

    for req in ("id", "title", "version", "output", "presentation"):
        if not meta.get(req):
            errors.append(f"[meta].{req} is required")

    output_mode = meta.get("output")
    pres_mode = meta.get("presentation")
    if output_mode not in VALID_OUTPUT_MODES:
        errors.append(f"[meta].output must be one of {VALID_OUTPUT_MODES}, got {output_mode!r}")
    if pres_mode not in VALID_PRESENTATION_MODES:
        errors.append(f"[meta].presentation must be one of {VALID_PRESENTATION_MODES}, got {pres_mode!r}")

    if output_mode == "prognose":
        if not meta.get("horizon"):
            errors.append("[meta].horizon is required when output = 'prognose' (e.g. 'December 2027')")
        if not meta.get("horizon_short"):
            errors.append("[meta].horizon_short is required when output = 'prognose' (e.g. '2027')")

    # 2. Required top-level sections
    for sec in ("objective", "axes", "brief", "worlds", "cards", "prompt3", "questions", "reveal"):
        if sec not in sc:
            errors.append(f"Missing [{sec}] section")

    if errors:
        return (errors, warnings)

    # 3. Objective
    for req in ("opening_beat1", "opening_beat2", "participant_opener", "notes_what_for", "prompt2_cue"):
        if not sc["objective"].get(req):
            errors.append(f"[objective].{req} is required")

    # 4. Axes
    axes = sc["axes"]
    for req in (
        "axis1_pole1", "axis1_pole1_gloss", "axis1_pole2", "axis1_pole2_gloss", "axis1_compare_effect",
        "axis2_pole1", "axis2_pole1_gloss", "axis2_pole2", "axis2_pole2_gloss", "axis2_compare_effect",
        "worlds_heading", "worlds_intro", "worlds_outro",
    ):
        if not axes.get(req):
            errors.append(f"[axes].{req} is required")

    # 5. Brief
    brief = sc["brief"]
    if not brief.get("context"):
        errors.append("[brief].context is required")
    who = brief.get("who", [])
    if not isinstance(who, list) or len(who) < 2:
        errors.append("[brief].who must list at least 2 actor groups")
    else:
        for i, actor in enumerate(who, 1):
            if not actor.get("name") or not actor.get("description"):
                errors.append(f"[brief].who[{i}] must have 'name' and 'description'")

    # 6. Worlds 1..4
    worlds = sc["worlds"]
    for n in range(1, 5):
        wk = str(n)
        if wk not in worlds:
            errors.append(f"Missing [worlds.{n}]")
            continue
        w = worlds[wk]
        for req in ("axis1", "axis2", "place", "now", "question", "listen_for"):
            if not w.get(req):
                errors.append(f"[worlds.{n}].{req} is required")
        if sc.get("per_world_card", {}).get("enabled") and not w.get("card6_matrix_summary"):
            errors.append(f"[worlds.{n}].card6_matrix_summary is required when [per_world_card].enabled = true")

    # 7. Cards: exactly 10 cards per world (1..10), 4-slot formula, label length
    shared_cards = sc["cards"].get("shared", [])
    per_world = sc["cards"].get("per_world", {})
    all_card_objs: list[tuple[str, dict[str, Any]]] = []
    for c in shared_cards:
        all_card_objs.append((f"shared card {c.get('number')}", c))
    for n in range(1, 5):
        wcards = get_world_cards(sc, n)
        expected = set(range(1, 11))
        got = set(wcards.keys())
        if got != expected:
            missing = sorted(expected - got)
            extra = sorted(got - expected)
            errors.append(f"World {n} must have exactly cards 1..10 (missing={missing}, extra={extra})")
        for c in per_world.get(str(n), []):
            all_card_objs.append((f"world {n} card {c.get('number')}", c))

    for loc, c in all_card_objs:
        lbl = c.get("label", "")
        txt = c.get("text", "")
        if not lbl:
            errors.append(f"{loc}: missing 'label'")
        else:
            words = lbl.strip().split()
            if len(words) > 3:
                errors.append(f"{loc}: label {lbl!r} has {len(words)} words (max 3; target 1–2 words)")
            elif len(words) == 3:
                warnings.append(f"{loc}: label {lbl!r} has 3 words (target is 1–2 words)")
            if len(lbl) > 22:
                warnings.append(f"{loc}: label {lbl!r} is {len(lbl)} chars (may wrap on 42×30mm card)")
        if not txt:
            errors.append(f"{loc}: missing 'text'")
        else:
            wc = len(txt.split())
            if wc > 32:
                warnings.append(f"{loc}: text is {wc} words (target <= 25 words for clean 42×30mm card fit)")
        # 4-slot card formula check (ADR-006): when, who, what, context_slot
        for slot in ("when", "who", "what", "context_slot"):
            if not c.get(slot):
                errors.append(f"{loc}: missing 4-slot formula field '{slot}' (ADR-006)")

    # 8. Prompt 3
    p3 = sc["prompt3"]
    for req in ("heading", "gloss", "options"):
        if not p3.get(req):
            errors.append(f"[prompt3].{req} is required")
    opts = p3.get("options", [])
    if len(opts) != 3:
        errors.append(f"[prompt3].options must contain exactly 3 substantive options (got {len(opts)}); 'Started before, but the decision didn’t change' and 'We don’t agree' are appended automatically")

    # 9. Questions
    qs = sc["questions"]
    for req in (
        "q1", "room_check_prompt", "room_check_label",
        "closing_questions_title", "closing_questions",
        "close_check_label", "close_check_text", "back_to_reality_line",
    ):
        if not qs.get(req):
            errors.append(f"[questions].{req} is required")

    # 10. Reveal / Back-to-today page (Page 5)
    rev = sc["reveal"]
    for req in ("band_title", "slot_label", "read_aloud_cue", "lines", "qa_heading", "qa_bullets"):
        if not rev.get(req):
            errors.append(f"[reveal].{req} is required")
    if pres_mode == "parable_reveal" and not rev.get("secrecy_cue"):
        errors.append("[reveal].secrecy_cue is required when presentation = 'parable_reveal'")

    # 11. Forbidden-term checks on table materials vs everywhere
    val = sc.get("validation", {})
    forbid_table = list(val.get("forbidden_in_table_materials", [])) + list(CORE_FORBIDDEN_JARGON)
    forbid_all = list(val.get("forbidden_everywhere", []))

    # Collect all table-material strings (participant brief, cast, worlds, cards, prompt3, q1, listen_for)
    table_blobs: list[tuple[str, str]] = [
        ("[objective].participant_opener", sc["objective"]["participant_opener"]),
        ("[brief].context", brief["context"]),
        ("[prompt3].heading", p3["heading"]),
        ("[prompt3].gloss", p3["gloss"]),
        ("[questions].q1", qs["q1"]),
    ]
    for a in who:
        table_blobs.append((f"[brief].who ({a['name']})", a["name"] + " " + a["description"]))
    for n in range(1, 5):
        w = worlds[str(n)]
        for k in ("axis1", "axis2", "place", "now", "question", "listen_for", "card6_matrix_summary"):
            if w.get(k):
                table_blobs.append((f"[worlds.{n}].{k}", w[k]))
    for loc, c in all_card_objs:
        table_blobs.append((loc, f"{c.get('label', '')} {c.get('text', '')}"))

    for label, blob in table_blobs:
        _check_terms(blob, forbid_table, label, errors)
        _check_terms(blob, forbid_all, label, errors)

    # Also check facilitator/reveal strings against forbidden_everywhere
    fac_blobs: list[tuple[str, str]] = [
        ("[meta].title", meta["title"]),
        ("[objective].opening_beat1", sc["objective"]["opening_beat1"]),
        ("[objective].opening_beat2", sc["objective"]["opening_beat2"]),
        ("[objective].notes_what_for", sc["objective"]["notes_what_for"]),
        ("[objective].prompt2_cue", sc["objective"]["prompt2_cue"]),
        ("[axes].worlds_intro", axes["worlds_intro"]),
        ("[axes].worlds_outro", axes["worlds_outro"]),
        ("[questions].room_check_prompt", qs["room_check_prompt"]),
        ("[questions].room_check_label", qs["room_check_label"]),
        ("[questions].closing_questions", qs["closing_questions"]),
        ("[questions].close_check_label", qs["close_check_label"]),
        ("[questions].close_check_text", qs["close_check_text"]),
        ("[questions].back_to_reality_line", qs["back_to_reality_line"]),
    ]
    for i, line in enumerate(rev.get("lines", []), 1):
        fac_blobs.append((f"[reveal].lines[{i}]", line))
    for i, b in enumerate(rev.get("qa_bullets", []), 1):
        fac_blobs.append((f"[reveal].qa_bullets[{i}]", b))
    for label, blob in fac_blobs:
        _check_terms(blob, forbid_all, label, errors)

    # 12. Design checks (ADR-017): card fit inside smallest mat slot, WCAG AA contrast, matrix sizes
    cw, ch = get_card_size_mm(sc)
    slot_w, slot_h = SMALLEST_SLOT_MM
    if cw <= 0 or ch <= 0:
        errors.append(f"[design] card size must be positive (got {cw}×{ch} mm)")
    elif cw > slot_w or ch > slot_h:
        errors.append(
            f"[design] card size {cw:.1f}×{ch:.1f} mm exceeds smallest locked mat slot "
            f"({slot_w:.1f}×{slot_h:.1f} mm diagonal arm)"
        )
    if 4 * cw + 3 * 4.0 > 200.0:
        errors.append(f"[design] 4×4 card grid ({4*cw+12:.1f} mm) exceeds printable A4 width")

    msizes = get_matrix_sizes(sc)
    if not msizes:
        errors.append("[design].matrix_sizes must include at least one of 'A1' or 'A3'")
    for ms in msizes:
        if ms not in ("A1", "A3"):
            errors.append(f"[design].matrix_sizes contains unsupported size {ms!r} (valid: 'A1', 'A3')")

    hex_re = re.compile(r"^#[0-9A-Fa-f]{6}$")
    wstyles = get_world_styles(sc)
    seen_shapes: set[str] = set()
    for n in range(1, 5):
        st = wstyles[n]
        col = st["colour"]
        tint = st["tint"]
        if not hex_re.match(col):
            errors.append(f"[design].world_colours.{n}: invalid hex colour {col!r}")
            continue
        cr_white = contrast_ratio(col, "#FFFFFF")
        if cr_white < 4.5:
            errors.append(
                f"[design].world_colours.{n} ({col}): white-on-colour contrast {cr_white:.2f}:1 fails WCAG AA (>= 4.5:1)"
            )
        if hex_re.match(tint):
            cr_tint = contrast_ratio(col, tint)
            if cr_tint < 4.5:
                errors.append(
                    f"[design].world_colours.{n} ({col} on {tint}): contrast {cr_tint:.2f}:1 fails WCAG AA (>= 4.5:1)"
                )
        if st["shape"] in seen_shapes:
            warnings.append(f"[design] World {n} reuses monochrome shape {st['shape']!r}")
        seen_shapes.add(st["shape"])

    return (errors, warnings)
