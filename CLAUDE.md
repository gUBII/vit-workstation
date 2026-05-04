# A2breaker — Dual Channel

Two concurrent assessments. Each channel is independent.

## Layout
```
current/
├── ch1/   ← OVERDUE — brief TBD
│   ├── assessment_guide.md
│   ├── research/
│   └── draft_v1.md
└── ch2/   ← DUE SOON — brief TBD
    ├── assessment_guide.md
    ├── research/
    └── draft_v1.md
tools/
├── undetectable.py      ← AI detect CLI
├── humanize_pipeline.py ← humanize pipeline
└── .env                 ← API creds
archived/ → ~/Documents/Academic_Archive/nrsg_ari_complete/
```

## Per-Channel Workflow
1. Drop brief PDF → `assessment_guide.md`
2. Drop research → `research/*.md`
3. Draft → `draft_v1.md` (rubric-structured, citations as [N])
4. Humanize → 3-chunk Phrasly Aggressive → surgical fixes
5. Detect → `python3 tools/undetectable.py detect <file>` (target < 50)
6. Export → `pandoc draft_v1.md -o output.docx`

## Humanize Rules
- Body text only — skip headers, name block, references
- Surgical fixes: swap single words, never rewrite sentences
- Trim by deleting sentences — never rewrite to shorten
- No contractions, no em dashes (→ `:` `.` `,`), AU English
- Verify every Author (Year) citation after Phrasly (fabricates quotes)

## Scope
- Skills: `article-writing`, `deep-research`, `python-patterns`
- Ignore: all web/frontend/backend/DB skills and rules
- MCPs off: `orchestrator`, `swarm`, `Neon`
