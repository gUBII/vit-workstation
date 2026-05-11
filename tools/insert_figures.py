#!/usr/bin/env python3
"""Replace figure placeholder paragraphs in a docx with actual images."""
from docx import Document
from docx.shared import Inches
import re, sys, os

DOCX = "current/ch2/ICT710_A2_Submission.docx"
OUT  = "current/ch2/ICT710_A2_Submission.docx"

FIGURES = {
    r"\[Figure 1":  "current/ch2/visuals/fig1_sus_chart.png",
    r"\[Figure 2":  "current/ch2/visuals/fig2_affinity.png",
    r"\[Figure 3":  "current/ch2/visuals/fig3_wireframes.png",
}

doc = Document(DOCX)

for i, para in enumerate(doc.paragraphs):
    for pattern, img_path in FIGURES.items():
        if re.search(pattern, para.text):
            caption = para.text.strip()
            # clear the paragraph and insert the image
            para.clear()
            run = para.add_run()
            run.add_picture(img_path, width=Inches(5.8))
            # add caption as italic text below
            cap_para = para.insert_paragraph_before("")
            # actually add caption after — we need a new paragraph after
            # insert_paragraph_before inserts before, so add after via element
            from docx.oxml.ns import qn
            from copy import deepcopy
            from lxml import etree
            new_p = doc.add_paragraph()
            new_p.paragraph_format.space_before = None
            cap_run = new_p.add_run(caption)
            cap_run.italic = True
            cap_run.font.size = __import__('docx').shared.Pt(9)
            # move new_p to right after para
            para._element.addnext(new_p._element)
            print(f"  Inserted: {caption[:60]}")
            break

doc.save(OUT)
print(f"\nSaved: {OUT}")
