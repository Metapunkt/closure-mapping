#!/usr/bin/env python3
"""Check that the current core rebuilds the committed download sets exactly.

For each scenario in downloads (blank template and geopolitics 2027), the scenario
is rebuilt into a scratch folder and compared with the committed PDFs in
downloads/: text (pdftotext -layout) and pixels (PNG renders). Also runs the
pre-build validation for each scenario.
"""

from __future__ import annotations
import difflib
import os
import shutil
import subprocess
import sys
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRATCH = os.path.join(HERE, "scratch", "downloads_regression")

SETS = [
    ("blank_template", "scenarios/blank_template.toml", "template"),
    ("geopolitics_2027", "scenarios/geopolitics_2027.toml", "geopolitics-2027"),
]
PDFS = [
    "0_Print_and_Assembly_Sheet.pdf",
    "1_Main_Facilitator_Run_Sheet_and_Notes.pdf",
    "2_Table_Pack_Run_Sheet_Stories_and_Speaker_Sheets.pdf",
    "3a_Shared_Matrix_A1.pdf",
    "3b_Shared_Matrix_and_Mats_A3.pdf",
    "4_Card_Decks_All_Worlds.pdf",
]


def main() -> int:
    if os.path.exists(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH, exist_ok=True)
    all_ok = True

    for sid, scenario, folder in SETS:
        print(f"\n=== {sid} -> downloads/{folder}/ ===")
        v = subprocess.run([sys.executable, os.path.join(HERE, "validate.py"), scenario],
                           cwd=HERE, capture_output=True, text=True)
        print("  validate.py:", (v.stdout.strip().splitlines() or ["(no output)"])[-1])
        if v.returncode != 0:
            all_ok = False
            print(v.stdout, v.stderr)

        gen = os.path.join(SCRATCH, sid)
        b = subprocess.run([sys.executable, os.path.join(HERE, "build.py"), scenario, "--out-dir", gen],
                           cwd=HERE, capture_output=True, text=True)
        if b.returncode != 0:
            all_ok = False
            print("  build.py FAILED")
            print(b.stdout, b.stderr)
            continue

        ref_dir = os.path.join(ROOT, "downloads", folder)
        for fname in PDFS:
            ref = os.path.join(ref_dir, fname)
            new = os.path.join(gen, fname)
            if not (os.path.exists(ref) and os.path.exists(new)):
                print(f"  {fname}: MISSING ({'committed' if not os.path.exists(ref) else 'rebuilt'})")
                all_ok = False
                continue
            t1 = subprocess.check_output(["pdftotext", "-layout", ref, "-"], text=True).splitlines()
            t2 = subprocess.check_output(["pdftotext", "-layout", new, "-"], text=True).splitlines()
            diff = list(difflib.unified_diff(t1, t2, lineterm=""))
            png_ref = os.path.join(SCRATCH, "png_ref")
            png_new = os.path.join(SCRATCH, "png_new")
            for d in (png_ref, png_new):
                shutil.rmtree(d, ignore_errors=True)
                os.makedirs(d)
            subprocess.run(["pdftoppm", "-png", "-r", "100", ref, os.path.join(png_ref, "p")], check=True)
            subprocess.run(["pdftoppm", "-png", "-r", "100", new, os.path.join(png_new, "p")], check=True)
            a = sorted(os.listdir(png_ref))
            c = sorted(os.listdir(png_new))
            pix_diff = 0
            if len(a) != len(c):
                pix_diff = -1
            else:
                for x, y in zip(a, c):
                    im1 = Image.open(os.path.join(png_ref, x)).convert("RGB")
                    im2 = Image.open(os.path.join(png_new, y)).convert("RGB")
                    if im1.size != im2.size or ImageChops.difference(im1, im2).getbbox() is not None:
                        pix_diff += 1
            ok = not diff and pix_diff == 0
            all_ok = all_ok and ok
            print(f"  {fname}: {len(diff)} text diff lines, "
                  f"{'page-count mismatch' if pix_diff < 0 else str(pix_diff) + '/' + str(len(a)) + ' pages differ in pixels'}"
                  f" -> {'OK' if ok else 'DIFF'}")
            for line in diff[:10]:
                print("     ", line)

    shutil.rmtree(SCRATCH, ignore_errors=True)
    print("\nRESULT:", "all rebuilt outputs match the committed downloads" if all_ok else "differences found")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
