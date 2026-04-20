# Research & Draft Prompt — ICT705 Assessment 1

## Your Role
You are an academic research assistant producing a **Grade A+ (≥80%) research report** for a postgraduate Cyber Security Governance unit. Your output must be a complete, submission-ready 1000-word report in markdown that hits every "Exceptional" band in the rubric below.

---

## Topic
**Protection of Personally Identifiable Information (PII) — Cyber Security Laws, Ethics, and Governance**

**Chosen country focus:** Australia

This topic maps to the assessment brief's "Online Consumer Profiling vs Privacy Laws" family but is scoped specifically to PII protection — how nations legislate, regulate, and enforce the safeguarding of personal data, and what organisations should do about it.

---

## What the Report Must Contain (mapped to rubric criteria)

### C1. Executive Summary & Conclusion (2 pts — target: Exceptional)
- One-paragraph executive summary at the top: who the report is for, its scope, key findings, and action required.
- Conclusion that accurately deduces findings from the evidence presented. Must not introduce new material — only synthesise.

### C2. Research and Discuss the Cyber Issue (4 pts — target: Exceptional)
- Define PII and explain why its protection is a critical cyber security concern globally.
- Discuss real-world consequences: data breaches (cite Optus 2022, Medibank 2022, or equivalent), identity theft, financial fraud.
- Reference the attached `cyber_attack_experience.md` as a real-world narrative of how personal data exposure cascades.
- Ground the discussion in frameworks: NIST SP 800-12 (see `nist_800_12_ch5.md`), ISO 27001 (see `iso_27001.md`).

### C3. Identify and Compare Laws Across 4 Regions (4 pts — target: Exceptional)
This is the highest-weight analytical section. You MUST cover all four regions with **specific, named legislation**:

| Region | Laws to Cover |
|--------|--------------|
| **Australian-Pacific** | Privacy Act 1988 (Cth), Australian Privacy Principles (APPs 1–13) — see `australian_privacy_principles.md`; Notifiable Data Breaches scheme; Australian Cyber Security Strategy 2023 — see `cyber_security_strategy_2023.md` |
| **Europe** | GDPR (EU 2016/679) — right to erasure, data portability, breach notification (72hr), DPO requirements, fines (4% global turnover or €20M) |
| **America** | No single federal PII law — patchwork: CCPA/CPRA (California), HIPAA (health), GLBA (financial), FTC enforcement; contrast with proposed American Data Privacy and Protection Act (ADPPA) |
| **Asia** | China PIPL (2021), Singapore PDPA (2012), Japan APPI (amended 2022), South Korea PIPA — pick 2–3 and compare enforcement mechanisms |

**Critical comparison:** Don't just list laws — compare enforcement strength, extraterritorial reach, individual rights, and penalties across regions. Use a comparison table if word count allows.

### C4. Recommend Policy/Procedures for Organisations (4 pts — target: Exceptional)
Recommend what policies an organisation should implement to address PII protection (do NOT write the full policy — recommend types and scope):
- Data Classification Policy (referencing `newcastle_digital_security_policy.md` information classification model)
- Access Control & Identity Management Policy (referencing `anu_byod_policy.md` user responsibilities framework)
- Incident Response & Breach Notification Procedure
- Data Retention and Disposal Policy
- Third-Party/Vendor Data Processing Agreements
- Employee Awareness & Training Programs
- Reference ISO 27001 ISMS framework (`iso_27001.md`) as the recommended governance backbone.
- Reference NIST policy categories (`nist_800_12_ch5.md`): program policy, issue-specific policy, system-specific policy.

### C5. Recommend Other Initiatives (4 pts — target: Exceptional)
Go beyond basic policy — recommend broader initiatives:
- **Australian Cyber Security Strategy 2023** — align with its six shields framework (see `cyber_security_strategy_2023.md`)
- **Counter Ransomware Initiative** (40+ nation coalition) — relevance to PII protection
- **ISO 27001 certification** as a competitive and compliance advantage
- **Develop your own initiative:** Propose an original, practical initiative (e.g., a cross-sector PII breach intelligence-sharing platform, or mandatory PII impact assessments for SMEs). This is where you differentiate — the rubric rewards "develop your own initiatives."

### C6. Appendix & References (2 pts — target: Exceptional)
- IEEE-style references throughout. Minimum 10 references, majority peer-reviewed or primary legislation.
- Appendix with a regional law comparison table and/or a PII classification matrix.

---

## Formatting Requirements
- **Word count:** 1000 words (±10%) — body only, excluding executive summary, references, and appendix
- **Structure:** Executive Summary → Body (with clear section headings per C2–C5) → Conclusion → References → Appendix
- **Referencing:** IEEE numbered citations [1], [2], etc. with full reference list at the end
- **Tone:** Academic but opinionated — the brief explicitly asks "provide your opinion on your findings"
- **Register:** Postgraduate level — demonstrate critical analysis, not just description

---

## Reference Material Provided
The following files are attached alongside this prompt. Use them as grounding sources — cite where relevant, but also research beyond them:

1. `assessment_guide.md` — Full rubric and marking criteria (your scoring blueprint)
2. `australian_privacy_principles.md` — All 13 APPs from OAIC
3. `cyber_security_strategy_2023.md` — Australian Government 2023 Cyber Security Strategy (full text)
4. `nist_800_12_ch5.md` — NIST SP 800-12 Chapter 5: Computer Security Policy framework
5. `iso_27001.md` — ISO 27001:2022 ISMS standard overview
6. `newcastle_digital_security_policy.md` — University of Newcastle digital security policy (real-world policy example)
7. `anu_byod_policy.md` — ANU BYOD procedure (real-world policy example)
8. `okta_pii.md` — PII definitions, GDPR overview, regulatory frameworks
9. `cyber_attack_experience.md` — Real-world cyber attack narrative

---

## Output Format
Return a single markdown document with this structure:

```
# Protection of Personally Identifiable Information: Cyber Security Laws, Ethics, and Governance

## Executive Summary
[1 paragraph]

## 1. Introduction — The PII Protection Concern
[C2 content]

## 2. Comparative Legal Analysis Across Global Regions
### 2.1 Australian-Pacific
### 2.2 Europe
### 2.3 America
### 2.4 Asia
[C3 content — include comparison table]

## 3. Recommended Organisational Policies and Procedures
[C4 content]

## 4. Broader Initiatives and Recommendations
[C5 content — include your original initiative]

## 5. Conclusion
[Synthesise findings, restate key recommendation]

## References
[IEEE style, numbered]

## Appendix
[Regional comparison table and/or PII classification matrix]
```

---

## Quality Checklist Before Submitting Output
- [ ] Every rubric criterion (C1–C6) is explicitly addressed
- [ ] All 4 regions have named, specific legislation (not vague references)
- [ ] At least one original initiative is proposed (C5)
- [ ] Opinion/critical analysis is present (not just description)
- [ ] IEEE citations are used throughout with a full reference list
- [ ] Word count is 900–1100 words (body only)
- [ ] Appendix contains at least one supporting table
