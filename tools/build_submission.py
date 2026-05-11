#!/usr/bin/env python3
"""Build final submission: cover page from template + styled content + figures."""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from copy import deepcopy
import re

TEMPLATE = "/Users/moofasa/Downloads/ICT710_A2.docx"
DRAFT    = "/Users/moofasa/A2breaker/current/ch2/draft_v1.final.md"
OUT      = "/Users/moofasa/A2breaker/current/ch2/ICT710_A2_Submission.docx"

FIGS = {
    r"\[Figure 1": "/Users/moofasa/A2breaker/current/ch2/visuals/fig1_sus_chart.png",
    r"\[Figure 2": "/Users/moofasa/A2breaker/current/ch2/visuals/fig2_affinity.png",
    r"\[Figure 3": "/Users/moofasa/A2breaker/current/ch2/visuals/fig3_wireframes.png",
}

# ── Load template & keep cover page only (up to blank line before body) ──────
tpl = Document(TEMPLATE)

# Find where content body starts (first paragraph that duplicates the title)
cut_at = None
for i, p in enumerate(tpl.paragraphs):
    if i > 5 and p.style.name in ("normal", "Normal") and len(p.text) > 30:
        cut_at = i
        break

# Remove everything from cut_at onwards
if cut_at:
    for p in tpl.paragraphs[cut_at:]:
        el = p._element
        el.getparent().remove(el)

# Add page break before body
tpl.add_page_break()

# ── Parse the markdown draft ──────────────────────────────────────────────────
with open(DRAFT) as f:
    lines = f.readlines()

# Skip the title block (first 6 lines — title, blank, unit, type, institute, hr)
body_lines = lines[7:]  # skip to first ##

def add_heading(doc, text, level):
    p = doc.add_heading(text, level=level)
    return p

def add_body(doc, text):
    p = doc.add_paragraph(text)
    p.style = doc.styles["Normal"]
    return p

def add_figure(doc, img_path, caption_text):
    # Image paragraph — centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(img_path, width=Inches(5.5))
    # Caption
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap_run = cap.add_run(caption_text)
    cap_run.italic = True
    cap_run.font.size = Pt(9)
    cap_run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

def add_table_row(table, cells):
    row = table.add_row()
    for i, text in enumerate(cells):
        row.cells[i].text = text

# ── Walk lines and build document ─────────────────────────────────────────────
i = 0
current_para_lines = []

def flush_para(doc, lines_buf):
    text = " ".join(l.strip() for l in lines_buf if l.strip())
    if text:
        # Check for figure placeholder
        for pattern, img_path in FIGS.items():
            if re.search(pattern, text):
                # Extract caption (strip the brackets)
                cap = text.strip().lstrip("[").rstrip("]")
                add_figure(doc, img_path, cap)
                return
        add_body(doc, text)

lines_buf = []
in_table = False
table_rows = []
table_obj = None

for raw in body_lines:
    line = raw.rstrip("\n")

    # Headings
    if line.startswith("## "):
        flush_para(tpl, lines_buf); lines_buf = []
        add_heading(tpl, line[3:], level=1)
        continue
    if line.startswith("### "):
        flush_para(tpl, lines_buf); lines_buf = []
        add_heading(tpl, line[4:], level=2)
        continue

    # Table detection
    if line.startswith("|"):
        if not in_table:
            in_table = True
            table_rows = []
        # Skip separator rows
        if re.match(r"^\|[-| ]+\|$", line.replace(" ", "")):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        table_rows.append(cells)
        continue
    else:
        if in_table and table_rows:
            # Render table
            flush_para(tpl, lines_buf); lines_buf = []
            ncols = len(table_rows[0])
            tbl = tpl.add_table(rows=0, cols=ncols)
            try:
                tbl.style = "Table Grid"
            except Exception:
                pass
            for ri, row_cells in enumerate(table_rows):
                row = tbl.add_row()
                for ci, cell_text in enumerate(row_cells):
                    row.cells[ci].text = cell_text
                    if ri == 0:
                        for run in row.cells[ci].paragraphs[0].runs:
                            run.bold = True
            tpl.add_paragraph()  # spacer
            in_table = False
            table_rows = []

    # Figure placeholder — single line
    for pattern, img_path in FIGS.items():
        if re.search(pattern, line):
            flush_para(tpl, lines_buf); lines_buf = []
            cap = line.strip().lstrip("[").rstrip("]")
            add_figure(tpl, img_path, cap)
            line = ""
            break

    # Blank line = end of paragraph
    if not line.strip():
        flush_para(tpl, lines_buf); lines_buf = []
    elif line.startswith("---"):
        continue  # skip hr
    elif line.startswith("[1]") or line.startswith("[2]") or re.match(r"^\[\d+\]", line):
        # Reference line
        flush_para(tpl, lines_buf); lines_buf = []
        ref_para = tpl.add_paragraph(line.lstrip("*").rstrip("*"))
        ref_para.style = tpl.styles["Normal"]
        ref_para.paragraph_format.space_before = Pt(2)
    elif line.startswith("**Table"):
        flush_para(tpl, lines_buf); lines_buf = []
        tp = tpl.add_paragraph(line.strip("*"))
        tp.runs[0].bold = True if tp.runs else None
    else:
        lines_buf.append(line)

flush_para(tpl, lines_buf)

tpl.save(OUT)
print(f"Saved: {OUT}")
print(f"Pages: check in Word")
