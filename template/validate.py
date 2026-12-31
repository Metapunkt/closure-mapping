#!/usr/bin/env python3
"""Validate a Closure Mapping scenario TOML file (and optionally its generated PDFs)."""

from __future__ import annotations
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from core.schema import load_scenario, validate_scenario, CORE_FORBIDDEN_JARGON
from core.design import get_matrix_sizes

# Expected page counts and paper sizes (width_pt, height_pt, tolerance_pt)
# A4 portrait: 595.28 x 841.89 pt
# A3 landscape: 1190.55 x 841.89 pt
# A1 landscape: 2383.94 x 1683.78 pt
A4P = (595.3, 841.9)
A3L = (1190.6, 841.9)
A1L = (2383.9, 1683.8)


def expected_outputs(sc: dict) -> dict[str, tuple[int, tuple[float, float]]]:
    sizes = get_matrix_sizes(sc)
    out = {
        "0_Print_and_Assembly_Sheet.pdf": (1, A4P),
        "1_Main_Facilitator_Run_Sheet_and_Notes.pdf": (5, A4P),
        "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf": (10, A4P),
        "3b_Shared_Matrix_and_Mats_A3.pdf": (5 if "A3" in sizes else 4, A3L),
        "4_Card_Decks_All_Worlds.pdf": (8, A4P),
    }
    if "A1" in sizes:
        out["3a_Shared_Matrix_A1.pdf"] = (1, A1L)
    return out


TABLE_PDFS = (
    "0_Print_and_Assembly_Sheet.pdf",
    "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf",
    "3a_Shared_Matrix_A1.pdf",
    "3b_Shared_Matrix_and_Mats_A3.pdf",
    "4_Card_Decks_All_Worlds.pdf",
)


def pdf_info(path: str) -> tuple[int, tuple[float, float]]:
    out = subprocess.check_output(["pdfinfo", path], text=True)
    mp = re.search(r"^Pages:\s+(\d+)", out, re.MULTILINE)
    ms = re.search(r"^Page size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts", out, re.MULTILINE)
    if not mp or not ms:
        raise RuntimeError(f"Could not read pdfinfo from {path}")
    return int(mp.group(1)), (float(ms.group(1)), float(ms.group(2)))


def pdf_pages_text(path: str) -> list[str]:
    txt = subprocess.check_output(["pdftotext", "-layout", path, "-"], text=True)
    pages = txt.split("\x0c")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return pages


def validate_generated_outputs(sc: dict, out_dir: str) -> list[str]:
    """Post-build checks: page counts, paper sizes, duplex pairing, and forbidden terms."""
    errors: list[str] = []
    val = sc.get("validation", {})
    forbid_table = list(val.get("forbidden_in_table_materials", [])) + list(CORE_FORBIDDEN_JARGON)
    forbid_all = list(val.get("forbidden_everywhere", []))

    exp = expected_outputs(sc)
    for fname, (exp_pages, (ew, eh)) in exp.items():
        fpath = os.path.join(out_dir, fname)
        if not os.path.exists(fpath):
            errors.append(f"Missing generated file: {fname}")
            continue
        got_pages, (gw, gh) = pdf_info(fpath)
        if got_pages != exp_pages:
            errors.append(f"{fname}: expected {exp_pages} pages, got {got_pages} (overflow or layout shift)")
        if abs(gw - ew) > 4.0 or abs(gh - eh) > 4.0:
            errors.append(f"{fname}: expected page size ~{ew:.1f}×{eh:.1f} pt, got {gw:.1f}×{gh:.1f} pt")

        pages = pdf_pages_text(fpath)
        full_txt = "\n".join(pages).lower()

        # Forbidden-term checks
        terms = list(forbid_all)
        if fname in TABLE_PDFS:
            terms += forbid_table
        for term in terms:
            t = term.strip()
            if not t:
                continue
            if re.search(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", full_txt):
                errors.append(f"Forbidden term {t!r} leaked into generated {fname}")

        # Main Facilitator non-reveal pages (pp. 1-4) must also stay clean of parable giveaways
        if fname == "1_Main_Facilitator_Run_Sheet_and_Notes.pdf" and len(pages) >= 4:
            non_reveal = "\n".join(pages[:4]).lower()
            for term in forbid_table:
                t = term.strip()
                if t and re.search(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", non_reveal):
                    errors.append(f"Forbidden table term {t!r} leaked onto Main Facilitator pp. 1–4")

        # Duplex pairing checks (ADR-017)
        if fname == "1_Main_Facilitator_Run_Sheet_and_Notes.pdf" and len(pages) >= 2:
            if "main facilitator run sheet" not in pages[0].lower():
                errors.append("Duplex check failed: Main Facilitator p.1 is not the Run Sheet")
            if "kept-sentences recording form" not in pages[1].lower():
                errors.append("Duplex check failed: Main Facilitator p.2 is not the Kept-Sentences Recording Form")
        elif fname == "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf" and len(pages) >= 2:
            if "table facilitator run sheet" not in pages[0].lower():
                errors.append("Duplex check failed: Table Pack p.1 is not the Table Facilitator Run Sheet")
            if "read-back card" not in pages[1].lower():
                errors.append("Duplex check failed: Table Pack p.2 is not the Read-Back Card")
        elif fname == "4_Card_Decks_All_Worlds.pdf":
            if got_pages != 8 or got_pages % 2 != 0:
                errors.append(f"Duplex check failed: Card Decks must have 8 pages (4 front/back pairs), got {got_pages}")
            elif len(pages) == 8:
                for w in range(1, 5):
                    front_txt = pages[(w - 1) * 2].lower()
                    back_txt = pages[(w - 1) * 2 + 1].lower()
                    if f"deck {w}" not in front_txt or f"card 1" not in front_txt:
                        errors.append(f"Duplex check failed: Card Decks p.{(w-1)*2+1} missing Deck {w} fronts")
                    if f"deck {w}" not in back_txt or "backs" not in back_txt:
                        errors.append(f"Duplex check failed: Card Decks p.{(w-1)*2+2} missing Deck {w} backs")

    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a Closure Mapping scenario TOML file.")
    ap.add_argument("scenario", help="Path to scenario .toml file")
    ap.add_argument("--generated-dir", help="Optional directory of generated PDFs to also validate")
    args = ap.parse_args()

    sc = load_scenario(args.scenario)
    errors, warnings = validate_scenario(sc)

    if args.generated_dir:
        errors.extend(validate_generated_outputs(sc, args.generated_dir))

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR:   {e}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK: 0 errors, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
