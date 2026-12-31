import re
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SANS = "IBM Plex Sans"
SERIF = "Source Serif Pro"
INK = "1F2328"
ACCENT = "2F4B5C"
MUTED = "5A6670"
LIGHT = "EEF1F3"
BAND = "E4E2D8"
DECK_COL = {1: "3B5B7A", 2: "2E7066", 3: "8C6420", 4: "6B4A7A"}

def new_doc(landscape=False, paper="A4", margins=(15, 15, 15, 15)):
    doc = Document()
    sec = doc.sections[0]
    w, h = {"A4": (210, 297), "A3": (297, 420)}[paper]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        w, h = h, w
    sec.page_width, sec.page_height = Mm(w), Mm(h)
    t, r, b, l = margins
    sec.top_margin, sec.right_margin, sec.bottom_margin, sec.left_margin = Mm(t), Mm(r), Mm(b), Mm(l)
    sec.header_distance = Mm(5); sec.footer_distance = Mm(4.5)
    st = doc.styles["Normal"]
    st.font.name = SERIF; st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), SERIF)
    st.element.rPr.rFonts.set(qn("w:hAnsi"), SERIF)
    st.element.rPr.rFonts.set(qn("w:ascii"), SERIF)
    pf = st.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(4); pf.line_spacing = 1.12
    # language en-GB
    rpr = st.element.get_or_add_rPr()
    lang = OxmlElement("w:lang"); lang.set(qn("w:val"), "en-GB"); rpr.append(lang)
    for i in range(1, 4):
        hs = doc.styles[f"Heading {i}"]
        hs.font.name = SANS; hs.font.bold = True
        hs.font.color.rgb = RGBColor.from_string(ACCENT if i > 1 else INK)
        hs.font.size = Pt({1: 16, 2: 12.5, 3: 10.5}[i])
        r = hs.element.get_or_add_rPr()
        rf = r.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts"); r.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(a), SANS)
        for a in list(rf.attrib):
            if "Theme" in a: del rf.attrib[a]
        hs.paragraph_format.space_before = Pt({1: 14, 2: 12, 3: 8}[i])
        hs.paragraph_format.space_after = Pt({1: 6, 2: 4, 3: 3}[i])
        hs.paragraph_format.keep_with_next = True
        hs.font.italic = False
    return doc

TOKEN = re.compile(r"(\*\*.+?\*\*|~~.+?~~)")
def runs(p, text, size=None, font=None, color=None, bold=False, italic=False):
    """Add text to paragraph p. **bold**, __italic__ supported."""
    for part in TOKEN.split(text):
        if not part:
            continue
        b, i = bold, italic
        if part.startswith("**") and part.endswith("**"):
            part = part[2:-2]; b = True
        elif part.startswith("~~") and part.endswith("~~"):
            part = part[2:-2]; i = True
        r = p.add_run(part)
        r.bold = b; r.italic = i
        if size: r.font.size = Pt(size)
        if font:
            r.font.name = font
            r._element.rPr.rFonts.set(qn("w:eastAsia"), font)
            r._element.rPr.rFonts.set(qn("w:hAnsi"), font)
        if color: r.font.color.rgb = RGBColor.from_string(color)
    return p

def para(container, text="", size=None, font=None, color=None, bold=False, italic=False,
         align=None, before=None, after=None, line=None, keep=False, style=None, indent=None):
    p = container.add_paragraph(style=style) if style else container.add_paragraph()
    if text:
        runs(p, text, size, font, color, bold, italic)
    pf = p.paragraph_format
    if align: pf.alignment = {"c": WD_ALIGN_PARAGRAPH.CENTER, "r": WD_ALIGN_PARAGRAPH.RIGHT, "l": WD_ALIGN_PARAGRAPH.LEFT, "j": WD_ALIGN_PARAGRAPH.JUSTIFY}[align]
    if before is not None: pf.space_before = Pt(before)
    if after is not None: pf.space_after = Pt(after)
    if line is not None: pf.line_spacing = line
    if keep: pf.keep_with_next = True
    if indent is not None: pf.left_indent = Mm(indent)
    return p

def first_para(cell, text="", **kw):
    p = cell.paragraphs[0]
    if text:
        runs(p, text, kw.get("size"), kw.get("font"), kw.get("color"), kw.get("bold", False), kw.get("italic", False))
    pf = p.paragraph_format
    if kw.get("align"): pf.alignment = {"c": WD_ALIGN_PARAGRAPH.CENTER, "r": WD_ALIGN_PARAGRAPH.RIGHT, "l": WD_ALIGN_PARAGRAPH.LEFT}[kw["align"]]
    pf.space_before = Pt(kw.get("before", 0)); pf.space_after = Pt(kw.get("after", 2))
    if kw.get("line"): pf.line_spacing = kw["line"]
    return p

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    for e in tcPr.findall(qn("w:shd")): tcPr.remove(e)
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcol)
    tcPr.append(shd)

def borders(cell, **edges):
    """edges: top/bottom/left/right = (val, size_eighths, colour) or None"""
    tcPr = cell._tc.get_or_add_tcPr()
    tb = tcPr.find(qn("w:tcBorders"))
    if tb is None:
        tb = OxmlElement("w:tcBorders"); tcPr.append(tb)
    for edge in ("top", "left", "bottom", "right"):
        if edge in edges:
            v = edges[edge]
            e = tb.find(qn(f"w:{edge}"))
            if e is None:
                e = OxmlElement(f"w:{edge}"); tb.append(e)
            if v is None:
                e.set(qn("w:val"), "nil")
            else:
                val, sz, col = v
                e.set(qn("w:val"), val); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), "0"); e.set(qn("w:color"), col)

def all_borders(cell, val="single", sz=4, col="999999"):
    borders(cell, top=(val, sz, col), bottom=(val, sz, col), left=(val, sz, col), right=(val, sz, col))

def no_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "nil"); b.append(e)
    for e in tblPr.findall(qn("w:tblBorders")): tblPr.remove(e)
    tblPr.append(b)

def grid_borders(table, val="single", sz=4, col="B8BEC4"):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), val); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), "0"); e.set(qn("w:color"), col); b.append(e)
    for e in tblPr.findall(qn("w:tblBorders")): tblPr.remove(e)
    tblPr.append(b)

def fixed_table(container, rows, cols, widths_mm, cell_margin_mm=(1.5, 2, 1.5, 2)):
    t = container.add_table(rows=rows, cols=cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(int(sum(widths_mm) * 56.7))); tw.set(qn("w:type"), "dxa")
    for e in tblPr.findall(qn("w:tblW")): tblPr.remove(e)
    tblPr.append(tw)
    # cell margins
    mar = OxmlElement("w:tblCellMar")
    for edge, v in zip(("top", "left", "bottom", "right"), (cell_margin_mm[0], cell_margin_mm[1], cell_margin_mm[2], cell_margin_mm[3])):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:w"), str(int(v * 56.7))); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblPr.append(mar)
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths_mm):
        gc.set(qn("w:w"), str(int(w * 56.7)))
    for row in t.rows:
        for c, w in zip(row.cells, widths_mm):
            c.width = Mm(w)
    no_borders(t)
    return t

def row_height(row, mm, rule="exact"):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:trHeight"); h.set(qn("w:val"), str(int(mm * 56.7))); h.set(qn("w:hRule"), rule)
    trPr.append(h)

def cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit"); trPr.append(e)

def header_row(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader"); trPr.append(e)

def valign(cell, v="top"):
    cell.vertical_alignment = {"top": WD_CELL_VERTICAL_ALIGNMENT.TOP, "c": WD_CELL_VERTICAL_ALIGNMENT.CENTER, "b": WD_CELL_VERTICAL_ALIGNMENT.BOTTOM}[v]

def text_dir(cell, d="btLr"):
    tcPr = cell._tc.get_or_add_tcPr()
    e = OxmlElement("w:textDirection"); e.set(qn("w:val"), d); tcPr.append(e)

def add_field(p, instr, size=None, font=None, color=None):
    r = p.add_run()
    if size: r.font.size = Pt(size)
    if font: r.font.name = font
    if color: r.font.color.rgb = RGBColor.from_string(color)
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); r._r.append(f1)
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "; r._r.append(it)
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate"); r._r.append(f2)
    r2 = p.add_run("1")
    if size: r2.font.size = Pt(size)
    if font: r2.font.name = font
    if color: r2.font.color.rgb = RGBColor.from_string(color)
    r3 = p.add_run()
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end"); r3._r.append(f3)

def footer(doc, left, page_numbers=True):
    for sec in doc.sections:
        p = sec.footer.paragraphs[0]
        p.text = ""
        runs(p, left, size=7.5, font=SANS, color=MUTED)
        if page_numbers:
            runs(p, "   ·   page ", size=7.5, font=SANS, color=MUTED)
            add_field(p, "PAGE", size=7.5, font=SANS, color=MUTED)

def page_break(doc):
    p = doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
    p.paragraph_format.space_after = Pt(0)
    return p

def rule(doc, col=ACCENT, sz=8, before=2, after=4):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr"); e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), "1"); e.set(qn("w:color"), col)
    b.append(e); pPr.append(b)
    p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after)
    r = p.add_run(""); r.font.size = Pt(2)
    return p

def simple_table(doc, header, rows, widths, size=8.5, head_fill=ACCENT, zebra=True, bold_first_col=False):
    t = fixed_table(doc, len(rows) + 1, len(header), widths, (1.2, 1.8, 1.2, 1.8))
    grid_borders(t, sz=4, col="C9CED3")
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]; shade(c, head_fill)
        first_para(c, h, size=size, font=SANS, bold=True, color="FFFFFF", after=0)
    header_row(t.rows[0])
    for i, r in enumerate(rows, start=1):
        cant_split(t.rows[i])
        for j, val in enumerate(r):
            c = t.rows[i].cells[j]
            if zebra and i % 2 == 0: shade(c, "F5F6F7")
            lines = val if isinstance(val, list) else [val]
            first_para(c, lines[0], size=size, font=SANS, bold=(bold_first_col and j == 0), after=1, line=1.05)
            for ln in lines[1:]:
                para(c, ln, size=size, font=SANS, after=1, line=1.05)
    return t

def set_core(doc, title):
    fix_order(doc)
    cp = doc.core_properties
    cp.title = title; cp.author = ""; cp.language = "en-GB"; cp.comments = ""; cp.subject = "Closure Mapping"

def spacer(container, mm=1.0):
    from docx.shared import Pt as _Pt
    from docx.enum.text import WD_LINE_SPACING
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = _Pt(0); pf.space_after = _Pt(0)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.line_spacing = Mm(mm)
    r = p.add_run(""); r.font.size = _Pt(1)
    return p

_ORDERS = {
 "tblPr": ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"],
 "tcPr": ["cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd", "noWrap", "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark"],
 "pPr": ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr", "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"],
 "tcBorders": ["top", "start", "left", "bottom", "end", "right", "insideH", "insideV", "tl2br", "tr2bl"],
 "tblBorders": ["top", "start", "left", "bottom", "end", "right", "insideH", "insideV"],
 "tblCellMar": ["top", "start", "left", "bottom", "end", "right"],
}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def fix_order(doc):
    parts = [doc.element]
    for s in doc.sections:
        parts.append(s.footer._element); parts.append(s.header._element)
    for root in parts:
        for tag, order in _ORDERS.items():
            for el in root.iter(W + tag):
                kids = list(el)
                def key(k):
                    name = k.tag.replace(W, "")
                    return order.index(name) if name in order else len(order)
                kids_sorted = sorted(kids, key=key)
                # dedupe identical tag (keep last) for single-occurrence elements
                seen = {}
                for k in kids_sorted:
                    seen.setdefault(k.tag, []).append(k)
                for k in kids: el.remove(k)
                for k in kids_sorted:
                    if len(seen[k.tag]) > 1 and k is not seen[k.tag][-1]:
                        continue
                    el.append(k)
