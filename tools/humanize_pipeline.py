#!/usr/bin/env python3
"""
Sentence-level humanization pipeline for academic reports.

Strategy:
- HUMANIZE: sentence-by-sentence (small input = better rewriting)
- DETECT: full sections (large input = accurate scoring)
- References are NEVER humanized — passed through unchanged
- IEEE citations [N] are stripped before humanizing, re-inserted after
"""

import json
import os
import re
import sys
import time

# Reuse the undetectable.py helpers
sys.path.insert(0, os.path.dirname(__file__))
from undetectable import (
    _request, _auth_header, _poll_humanize, _interpret_score, _poll,
    HUMANIZE_BASE, DETECT_BASE, API_KEY,
)


def split_into_sentences(text: str) -> list[str]:
    """Split text into sentences, preserving sentence boundaries."""
    # Split on period/question/exclamation followed by space and capital letter
    # But not on abbreviations like "et al." or "e.g." or "[1]."
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)
    return [s.strip() for s in sentences if s.strip()]


def strip_citations(text: str) -> tuple[str, list[tuple[int, str]]]:
    """Remove IEEE citations [N] and record their positions for reinsertion."""
    citations = []
    # Find all citations with their positions relative to non-citation text
    clean = ""
    last_end = 0
    for m in re.finditer(r'\s*\[(\d+)\]', text):
        clean += text[last_end:m.start()]
        # Record position in clean text and the citation
        citations.append((len(clean), m.group(0).strip()))
        last_end = m.end()
    clean += text[last_end:]
    return clean.strip(), citations


def reinsert_citations(humanized: str, citations: list[tuple[int, str]]) -> str:
    """Reinsert citations at end of humanized text (safest position)."""
    if not citations:
        return humanized
    # For sentence-level humanization, citations go at the end
    # since the sentence structure may have changed
    citation_str = " " + " ".join(c[1] for c in citations)
    # Remove trailing period to insert before it
    if humanized.endswith('.'):
        return humanized[:-1] + citation_str + "."
    return humanized + citation_str


def humanize_sentence(sentence: str, model: str = "v11",
                      strength: str = "More Human",
                      readability: str = "Doctorate",
                      purpose: str = "Essay") -> str:
    """Humanize a single sentence via the API."""
    # Strip citations
    clean, citations = strip_citations(sentence)

    # Skip if too short (API minimum 50 chars)
    if len(clean) < 50:
        return sentence  # Return original — too short to humanize reliably

    payload = {
        "content": clean,
        "readability": readability,
        "purpose": purpose,
        "strength": strength,
        "model": model,
    }

    result = _request("POST", f"{HUMANIZE_BASE}/submit",
                      headers={**_auth_header(), "Content-Type": "application/json"},
                      body=payload)
    doc_id = result.get("id")
    if not doc_id:
        print(f"  WARNING: No ID returned, keeping original", file=sys.stderr)
        return sentence

    final = _poll_humanize(doc_id, interval=3, max_wait=120)
    output = final.get("output", "")

    if not output:
        return sentence

    # Reinsert citations
    return reinsert_citations(output, citations)


def detect_text(text: str) -> dict:
    """Run AI detection on a text block."""
    payload = {
        "text": text,
        "key": API_KEY,
        "model": "xlm_ud_detector",
    }
    result = _request("POST", f"{DETECT_BASE}/detect",
                      headers={"Content-Type": "application/json"},
                      body=payload)
    req_id = result.get("id")
    if not req_id:
        return {"error": "No ID returned"}

    final = _poll(f"{DETECT_BASE}/query", req_id, interval=3, max_wait=120)
    score = final.get("result", 0)
    return {
        "score": score,
        "interpretation": _interpret_score(score),
        "details": final.get("result_details", {}),
    }


def parse_report(filepath: str) -> list[dict]:
    """Parse report into sections: headings, body paragraphs, references."""
    with open(filepath, 'r') as f:
        content = f.read()

    sections = []
    # Split on reference boundary
    parts = content.split("## References")
    body = parts[0]
    refs = "## References" + parts[1] if len(parts) > 1 else ""

    # Parse body into segments
    for line in body.split('\n'):
        stripped = line.strip()
        if not stripped:
            sections.append({"type": "blank", "text": ""})
        elif stripped.startswith('#'):
            sections.append({"type": "heading", "text": line})
        elif stripped.startswith('**') and stripped.endswith('**'):
            sections.append({"type": "metadata", "text": line})
        elif stripped == '---':
            sections.append({"type": "separator", "text": line})
        else:
            sections.append({"type": "paragraph", "text": line})

    # Add references as pass-through
    if refs:
        sections.append({"type": "references", "text": refs})

    return sections


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Sentence-level humanization pipeline")
    parser.add_argument("input", help="Input markdown file")
    parser.add_argument("-o", "--output", default=None, help="Output file (default: stdout)")
    parser.add_argument("--detect-only", action="store_true", help="Only run detection, no humanization")
    parser.add_argument("--section", type=int, default=None, help="Only process section N (0-indexed paragraph count)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be humanized without calling API")
    args = parser.parse_args()

    sections = parse_report(args.input)
    paragraphs = [s for s in sections if s["type"] == "paragraph"]

    if args.detect_only:
        # Detect mode: run on full body text
        body_text = "\n\n".join(p["text"] for p in paragraphs)
        print(f"Detecting full body ({len(body_text.split())} words)...", file=sys.stderr)
        result = detect_text(body_text)
        print(json.dumps(result, indent=2))
        return

    if args.dry_run:
        for i, p in enumerate(paragraphs):
            sentences = split_into_sentences(p["text"])
            print(f"\n--- Paragraph {i} ({len(sentences)} sentences) ---")
            for j, s in enumerate(sentences):
                clean, cites = strip_citations(s)
                skip = "SKIP (too short)" if len(clean) < 50 else "HUMANIZE"
                print(f"  [{j}] {skip} ({len(clean)} chars): {clean[:80]}...")
        return

    # Humanize paragraph by paragraph, sentence by sentence
    total_sentences = sum(len(split_into_sentences(p["text"])) for p in paragraphs)
    processed = 0

    print(f"Pipeline: {len(paragraphs)} paragraphs, ~{total_sentences} sentences", file=sys.stderr)

    output_sections = []
    for section in sections:
        if section["type"] != "paragraph":
            output_sections.append(section["text"])
            continue

        sentences = split_into_sentences(section["text"])
        humanized_sentences = []

        for sent in sentences:
            processed += 1
            clean, _ = strip_citations(sent)

            if len(clean) < 50:
                humanized_sentences.append(sent)
                print(f"  [{processed}/{total_sentences}] SKIP (short): {clean[:60]}...", file=sys.stderr)
                continue

            print(f"  [{processed}/{total_sentences}] Humanizing ({len(clean)} chars)...", file=sys.stderr)
            try:
                result = humanize_sentence(sent)
                humanized_sentences.append(result)
                print(f"    OK", file=sys.stderr)
            except Exception as e:
                print(f"    ERROR: {e} — keeping original", file=sys.stderr)
                humanized_sentences.append(sent)

            # Small delay between API calls to be respectful
            time.sleep(1)

        output_sections.append(" ".join(humanized_sentences))

    output = "\n\n".join(output_sections)

    if args.output:
        with open(args.output, 'w') as f:
            f.write(output)
        print(f"\nWrote humanized report to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
