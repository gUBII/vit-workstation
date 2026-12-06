#!/usr/bin/env python3
"""Consistency checks for the Fin464 final report.

Usage: python3 current/ch3/fin464/verify_final.py
Exit code 0 when every check passes, 1 otherwise.

Checks:
  1. Every image link in Fin464_final.md resolves to a file in figures/.
  2. The .md image sequence is byte-identical, in order, to the charts in Fin464_final.docx.
  3. Table 6.1 arithmetic: Tier 1 + Tier 2 = total capital, and each ratio = capital / RWA.
  4. Appendix A and Appendix B agree with Table 6.1.
  5. Docx layout: every image and table fits inside the page text width.
  6. House style in body text: no em or en dashes, no contractions.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

import docx
from docx.oxml.ns import qn

HERE = Path(__file__).resolve().parent
MD = HERE / "Fin464_final.md"
DOCX = HERE / "Fin464_final.docx"
TWIP_TO_EMU = 635
CONTRACTION = re.compile(r"\b\w+n't\b|\b\w+'(?:re|ve|ll|d|m)\b", re.IGNORECASE)

failures: list[str] = []


def check(ok: bool, msg: str) -> None:
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok:
        failures.append(msg)


def sha(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def num(cell: str) -> float:
    return float(cell.replace(",", "").replace("%", "").strip())


def md_table(lines: list[str], start: int) -> dict[str, list[str]]:
    """Parse the pipe table that begins at or after line index `start`."""
    i = start
    while not lines[i].startswith("|"):
        i += 1
    rows: dict[str, list[str]] = {}
    for line in lines[i + 2 :]:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows[cells[0].lower()] = cells[1:]
    return rows


def main() -> int:
    text = MD.read_text(encoding="utf-8")
    lines = text.splitlines()
    document = docx.Document(str(DOCX))

    # 1 and 2: image links and order
    links = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
    check(len(links) == 6, f"md has 6 image links (found {len(links)})")
    missing = [p for p in links if not (HERE / p).is_file()]
    check(not missing, f"all md image links resolve {missing or ''}")
    docx_blobs = [
        sha(document.part.related_parts[b.get(qn("r:embed"))].blob)
        for b in document.element.body.iter(qn("a:blip"))
    ]
    md_blobs = [sha((HERE / p).read_bytes()) for p in links if (HERE / p).is_file()]
    check(md_blobs == docx_blobs, "md chart sequence matches docx chart sequence byte for byte")
    fig_after = {
        "fig1": "Overall, the upward trend in CAR",
        "fig2": "Note: EBL reported no Additional Tier 1",
    }
    for key, anchor in fig_after.items():
        idx = next(i for i, l in enumerate(lines) if l.startswith(anchor))
        nxt = next(l for l in lines[idx + 1 :] if l.strip())
        check(key in nxt, f"{key} link directly follows '{anchor[:30]}...'")

    # 3: Table 6.1 arithmetic
    t61 = md_table(lines, next(i for i, l in enumerate(lines) if "Table 6.1:" in l))
    rwa = [num(c) for c in t61["risk-weighted assets"]]
    t1 = [num(c) for c in t61["tier 1 capital"]]
    t2 = [num(c) for c in t61["tier 2 capital"]]
    tot = [num(c) for c in t61["total regulatory capital"]]
    for name, cap in (("tier 1 ratio", t1), ("tier 2 ratio", t2), ("total car (crar)", tot)):
        reported = [num(c) for c in t61[name]]
        computed = [c / r * 100 for c, r in zip(cap, rwa)]
        bad = [(round(c, 3), r) for c, r in zip(computed, reported) if abs(c - r) > 0.011]
        check(not bad, f"Table 6.1 {name} equals capital / RWA within rounding {bad or ''}")
    # The source reports in whole BDT million, so a 1 million rounding gap is tolerated but shown.
    gaps = [int(c - a - b) for a, b, c in zip(t1, t2, tot)]
    check(all(abs(g) <= 1 for g in gaps), f"Table 6.1 Tier 1 + Tier 2 = total capital within 1 million {gaps}")
    if any(gaps):
        print(f"WARN rounding gap in total capital by year (2021 to 2025): {gaps}")

    # 4: Appendix A and B agree with Table 6.1
    apx = md_table(lines, next(i for i, l in enumerate(lines) if l.startswith("### Appendix A")))
    check([num(c) for c in apx["tier 1 capital"]] == t1, "Appendix A Tier 1 matches Table 6.1")
    check([num(c) for c in apx["tier 2 capital"]] == t2, "Appendix A Tier 2 matches Table 6.1")
    check([num(c) for c in apx["risk-weighted assets"]] == rwa, "Appendix A RWA matches Table 6.1")
    check(
        [num(c) for c in apx["capital adequacy ratio (car)"]] == [num(c) for c in t61["total car (crar)"]],
        "Appendix A CAR matches Table 6.1",
    )
    apb = md_table(lines, next(i for i, l in enumerate(lines) if l.startswith("### Appendix B")))
    check(
        [num(apb[k][0]) for k in ("tier 1 capital", "tier 2 capital", "risk-weighted assets")]
        == [t1[-1], t2[-1], rwa[-1]],
        "Appendix B 2025 figures match Table 6.1",
    )

    # 5: docx layout
    sec = document.sections[0]
    width = sec.page_width - sec.left_margin - sec.right_margin
    for ext in document.element.body.iter(qn("wp:extent")):
        check(int(ext.get("cx")) <= width, f"docx image width {int(ext.get('cx'))} EMU fits text width {width}")
    for tbl in document.element.body.iter(qn("w:tbl")):
        grid = sum(int(g.get(qn("w:w"))) for g in tbl.iter(qn("w:gridCol"))) * TWIP_TO_EMU
        # allow 1 twip per column of rounding
        cols = len(list(tbl.iter(qn("w:gridCol"))))
        check(grid <= width + cols * TWIP_TO_EMU, f"docx table ({cols} cols) fits text width")

    # 6: house style in body text (skip headings, tables, image links, references)
    body: list[str] = []
    for line in lines:
        if line.startswith("# References"):
            break
        if line.startswith(("#", "|", "![")):
            continue
        body.append(line)
    body_text = "\n".join(body)
    check("—" not in body_text and "–" not in body_text, "no em or en dashes in body text")
    found = CONTRACTION.findall(body_text.replace("’", "'"))
    check(not found, f"no contractions in body text {found or ''}")

    print(f"\n{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
