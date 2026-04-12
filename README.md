# VIT Academic Workstation

Personal study workstation for VIT Master of IT and Systems (MITS) assessments.

## Active Unit

**ICT707 Knowledge Management — Semester 1, 2026**

## Structure

```
/
├── assessment1.md          # Assessment 1 brief, case study & rubric
├── full_mark_checklist.md  # Per-criterion full-marks guide
├── lectures.md             # Lectures 1–4 compiled notes
├── workbook.md             # Lesson 2–4 activities
├── unit_descriptor.md      # ULOs, CLOs, schedule, reading list
└── tools/
    ├── undetectable.py     # AI detection & humanization CLI
    └── .env.example        # Credential template
```

## Tools Setup

```bash
cp tools/.env.example tools/.env
# Add your Undetectable.ai credentials to tools/.env
source tools/.env
```

### Detect AI content
```bash
python3 tools/undetectable.py detect "your text here"
```

### Humanize
```bash
python3 tools/undetectable.py humanize "your text" \
  --model v11 --strength "More Human" \
  --readability Doctorate --purpose Essay
```
