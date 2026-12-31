# Closure Mapping

> **Private repository · work in progress.** Please do not share or redistribute.

**Closure Mapping** is a printable 60-minute foresight and deliberation workshop. Four tables act as four worlds: each table works through the same situation under a different combination of two factors. Each table maps ten short fact cards onto a crossing-X **closure mat**, with four quadrants (A–D), bridges between them and diagonal corridors to a centre diamond. The vertical axis runs from **DISTAL** (Outward, at a distance) to **DEEP** (Nested, active layers); the horizontal axis runs from **PAST** (Before now) to **FUTURE** (Ahead). Cards that sit between boxes go on a bridge, and cards that pull three or more ways go in the centre. There is no vote.

After mapping, each table copies one line and one key card onto a row of a **shared matrix**. The whole room then compares the four rows and agrees up to three sentences: recommendations, or a prognosis for a named horizon.

![Closure mat, World 1, blank template](docs/img/closure-mat-world1.png)

| Card deck, World 1 (blank template) | Shared matrix, A1 (blank template) |
|---|---|
| ![Card deck page](docs/img/card-deck-page.png) | ![Shared matrix A1](docs/img/shared-matrix-A1.png) |

## Demo video

A 5:37 narrated walkthrough of the Closure Mapping template: the concept, the blank template, how a session designer fills in a scenario, the Geopolitics 2027 case study, and the fixed-core template system: [**Watch `media/closure-mapping-template-demo.mp4`**](media/closure-mapping-template-demo.mp4) ([subtitles](media/closure-mapping-template-demo.srt) · [script and notes](media/README.md)).

[![Closure Mapping template demo video](media/closure-mapping-template-demo-thumb.png)](media/closure-mapping-template-demo.mp4)

## Downloads

Two ready-to-print sets, each with six PDFs and a short README with print settings:

| Set | Folder | What it is |
|---|---|---|
| Blank template | [`downloads/template/`](downloads/template/) | The central template with neutral placeholder slots |
| Geopolitics 2027 | [`downloads/geopolitics-2027/`](downloads/geopolitics-2027/) | *The World in 2027*: a foresight case study ending in a prognosis |

## Layout

```
template/         Fixed core (v6.0 design, v6.1 Prompt 3 wording), scenarios, build and check scripts, designer guide
  core/           v6.0 design and builders, with the v6.1 Prompt 3 rename (fonts under the SIL Open Font License)
  scenarios/      blank_template.toml, geopolitics_2027.toml
downloads/        The two printable sets
documentation/    ADR, PRD, and notes for session designers and facilitators
docs/img/         Preview images
media/            Narrated demo video, subtitles, thumbnail and script
```

## Build

Needs Python 3.11+, `python-docx`, Pillow, headless Google Chrome, LibreOffice (`soffice`) and poppler-utils (`pdftotext`, `pdftoppm`).

```bash
cd template
python3 validate.py scenarios/blank_template.toml
python3 build.py scenarios/blank_template.toml --out-dir ../downloads/template --qc
python3 validate.py scenarios/geopolitics_2027.toml
python3 build.py scenarios/geopolitics_2027.toml --out-dir ../downloads/geopolitics-2027 --qc

python3 check_regression.py   # rebuilds both sets and compares them with downloads/
```

To write a new scenario, see [`template/DESIGNER_GUIDE.md`](template/DESIGNER_GUIDE.md).
