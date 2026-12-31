#!/usr/bin/env python3
"""Build all 6 printable workshop PDFs for a Closure Mapping scenario (.toml).

Usage:
  python3 build.py scenarios/blank_template.toml --qc
  python3 build.py scenarios/geopolitics_2027.toml --qc
"""

from __future__ import annotations
import argparse
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from core.schema import load_scenario, validate_scenario
from core.build_print_sheet import build_print_sheet
from core.build_main_facilitator import build_main_facilitator
from core.build_table_pack import build_table_pack
from core.build_mats_and_matrix import build_mats_and_matrix
from core.build_decks import build_decks
from validate import validate_generated_outputs


def render_qc(out_dir: str, qc_dir: str) -> None:
    if os.path.exists(qc_dir):
        shutil.rmtree(qc_dir)
    os.makedirs(qc_dir, exist_ok=True)
    pdfs = [
        ("pr", "0_Print_and_Assembly_Sheet.pdf", "150"),
        ("mf", "1_Main_Facilitator_Run_Sheet_and_Notes.pdf", "150"),
        ("tp", "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf", "150"),
        ("mxa1", "3a_Shared_Matrix_A1.pdf", "100"),
        ("mxa3", "3b_Shared_Matrix_and_Mats_A3.pdf", "120"),
        ("cd", "4_Card_Decks_All_Worlds.pdf", "150"),
    ]
    for prefix, fname, dpi in pdfs:
        fpath = os.path.join(out_dir, fname)
        if not os.path.exists(fpath):
            continue
        subprocess.run(
            ["pdftoppm", "-png", "-r", dpi, fpath, os.path.join(qc_dir, prefix)],
            check=True,
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate and build a Closure Mapping workshop pack.")
    ap.add_argument("scenario", help="Path to scenario .toml file")
    ap.add_argument("--out-dir", help="Output directory (default: generated/<meta.id>)")
    ap.add_argument("--version", help="Override meta.version (e.g. 'Version 6.0')")
    ap.add_argument("--short-version", help="Override meta.short_version (e.g. 'v6.0')")
    ap.add_argument("--qc", action="store_true", help="Render QC PNGs into qc/<meta.id>/")
    ap.add_argument("--check-only", action="store_true", help="Validate scenario without building")
    args = ap.parse_args()

    sc = load_scenario(args.scenario)
    if args.version:
        sc["meta"]["version"] = args.version
    if args.short_version:
        sc["meta"]["short_version"] = args.short_version

    errors, warnings = validate_scenario(sc)
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR:   {e}")
    if errors:
        print(f"Validation FAILED with {len(errors)} error(s). Build aborted.")
        return 1
    print(f"Pre-build validation OK ({len(warnings)} warning(s)).")
    if args.check_only:
        return 0

    sc_id = sc["meta"]["id"]
    out_dir = args.out_dir or os.path.join(HERE, "generated", sc_id)
    tmp_dir = os.path.join(HERE, "scratch", sc_id)
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(tmp_dir, exist_ok=True)

    # Remove stale legacy v5.9 files if regenerating into an existing generated/ dir
    for stale in (
        "1_Main_Facilitator_Run_Sheet_and_Notes.docx",
        "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.docx",
        "3_Shared_Matrix_and_Mats_A3.pdf",
    ):
        sp = os.path.join(out_dir, stale)
        if os.path.exists(sp):
            os.remove(sp)

    print(f"Building scenario '{sc_id}' ({sc['meta']['output']} + {sc['meta']['presentation']}, {sc['meta']['version']}) -> {out_dir}")
    pr_pdf = build_print_sheet(sc, out_dir, tmp_dir)
    print("  0.", os.path.basename(pr_pdf))
    mf_pdf = build_main_facilitator(sc, out_dir, tmp_dir)
    print("  1.", os.path.basename(mf_pdf))
    tp_pdf = build_table_pack(sc, out_dir, tmp_dir)
    print("  2.", os.path.basename(tp_pdf))
    a1_pdf, a3_pdf = build_mats_and_matrix(sc, out_dir, tmp_dir)
    if os.path.exists(a1_pdf):
        print("  3a.", os.path.basename(a1_pdf))
    print("  3b.", os.path.basename(a3_pdf))
    cd_pdf = build_decks(sc, out_dir, tmp_dir)
    print("  4.", os.path.basename(cd_pdf))

    shutil.rmtree(tmp_dir, ignore_errors=True)

    post_errors = validate_generated_outputs(sc, out_dir)
    for e in post_errors:
        print(f"POST-BUILD ERROR: {e}")
    if post_errors:
        print(f"Post-build validation FAILED with {len(post_errors)} error(s).")
        return 1
    print("Post-build validation OK (page counts, paper sizes, duplex pairs, and forbidden-term checks passed).")

    if args.qc:
        qc_dir = os.path.join(HERE, "qc", sc_id)
        render_qc(out_dir, qc_dir)
        print(f"Rendered QC PNGs -> {qc_dir}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
