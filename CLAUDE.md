# VIT Academic Workstation

Persistent workstation for VIT Master of IT and Systems (MITS) assessments.

## Active Assessment
**ICT705 Cyber Security Governance and Management — Assessment 1: Research Report**
- Due: Session 6 | Weight: 20% | 1000 words | Individual
- Task: Select a country, explain legislated cyber security regulation/laws/ethics, compare across regions, recommend policy/procedures
- Reference: IEEE

## Workspace Layout

```
/                              ← Active assessment files (always at root)
├── assessment_guide.md        ← Full A1 brief, rubric, marking criteria (stripped)
├── lecture_w1–w6.md           ← Weekly lecture notes (converted from PPTX)
├── tutorial_4–6.md            ← Tutorial activities (converted from DOCX)
├── tools/
│   ├── undetectable.py        ← AI detection/humanization CLI
│   ├── humanize_pipeline.py
│   └── .env                   ← API credentials
└── research/                  ← Ingested reference material
    ├── okta_pii.md
    ├── cyber_attack_experience.md
    ├── anu_byod_policy.md
    ├── nist_800_12_ch5.md
    ├── newcastle_digital_security_policy.md
    ├── iso_27001.md
    ├── australian_privacy_principles.md
    └── cyber_security_strategy_2023.md
```

## Workflow

1. **Research Prompt** — generate a targeted research prompt for the user to run externally (Perplexity, ChatGPT deep research, etc.)
2. **Ingest Findings** — user feeds back findings as `.md` or `.doc`; lecture/workbook files are secondary reference only
3. **Write** — draft in markdown using ingested research; structure to rubric checklist; all claims trace to peer-reviewed sources
4. **Humanize** — `python3 tools/undetectable.py humanize "<text>" --model v11 --strength "More Human" --readability Doctorate --purpose Essay`
5. **Detect** — `python3 tools/undetectable.py detect "<text>"` — final check as full document
6. **Export** — `pandoc <file>.md -o <file>.docx`

## Key Rules

- Never manually edit humanized output — only insert citation numbers
- Humanize sentence-by-sentence for best quality; detect on paragraph clusters or full doc
- Final detection: submit entire document as one block
- Credentials: loaded from `tools/.env` or `~/.zshrc`

## Skills to Use

- `/article-writing` — academic report drafting and structure
- `/search-first` — research before writing any new section
- `/python-review` — when modifying tools
- `/deep-research` — for sourcing academic references

## Archive Reference

| Assessment | Unit | Status | Location |
|-----------|------|--------|----------|
| Article Critique | ICT710 | Submitted Mar 2026 | `~/Desktop/VIT/YEAR 3/ICT710/A1/` |
| KM Strategy Report | ICT707 | Submitted Apr 2026 | `~/Desktop/VIT/YEAR 3/ICT707/A1/` |
