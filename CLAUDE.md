# VIT Academic Workstation

This is a persistent academic workstation for VIT Master of IT and Systems (MITS) assessments.

## Active Assessment
**ICT707 Knowledge Management — Assessment 1: KM Strategy Report**
- Due: Session 6 | Weight: 30% | 2000 words | Individual
- Case: TechInnovate Corporation (4 KM challenges)
- Reference: IEEE | Late penalty: 20%/day

## Workspace Layout

```
/                         ← Active assessment files (always at root)
├── assessment1.md        ← Case study, questions, full rubric
├── full_mark_checklist.md← Per-criterion full-marks guide
├── lectures.md           ← Lectures 1–4 compiled (from PPTX)
├── workbook.md           ← Lesson 2–4 activities compiled
├── unit_descriptor.md    ← ULOs, CLOs, schedule, reading list
├── tools/
│   ├── undetectable.py   ← AI detection/humanization CLI
│   └── .env              ← API credentials (UNDETECTABLE_API_KEY, UNDETECTABLE_USER_ID)
├── sources/              ← Original DOCX/PPTX source files
└── archive/
    └── ICT710-A1/        ← Completed: Article Critique (submitted Mar 2026)
```

## Workflow

1. **Research** — use `lectures.md`, `workbook.md`, `unit_descriptor.md` for KM theory and examples
2. **Write** — draft in markdown, structure to rubric in `full_mark_checklist.md`
3. **Humanize** — `python3 tools/undetectable.py humanize "<text>" --model v11 --strength "More Human" --readability Doctorate --purpose Essay`
4. **Detect** — `python3 tools/undetectable.py detect "<text>"` — final check as full document
5. **Export** — `pandoc <file>.md -o <file>.docx` for Turnitin submission

## Key Rules

- Never manually edit humanized output — only insert `[N]` IEEE citation numbers
- Humanize in groups of 3–4 paragraphs (not one-by-one — misleading scores)
- Final detection: submit entire document as one block
- Credentials: loaded from `tools/.env` or `~/.zshrc`

## Skills to Use

- `/article-writing` — academic report drafting and structure
- `/search-first` — research before writing any new section
- `/python-review` — when modifying `tools/undetectable.py`
- `/deep-research` — for sourcing academic references (journals, IEEE papers)

## Archive Reference

| Assessment | Unit | Status | Location |
|-----------|------|--------|----------|
| Article Critique | ICT710 | Submitted Mar 2026 | `archive/ICT710-A1/` |
| KM Strategy Report | ICT707 | In Progress | root (active) |
