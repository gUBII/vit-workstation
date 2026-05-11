#!/usr/bin/env python3
"""Replace figure placeholders with base64-embedded images in markdown."""
import base64, re

DRAFT = "/Users/moofasa/A2breaker/current/ch2/draft_v1.final.md"
OUT   = "/Users/moofasa/A2breaker/current/ch2/draft_v1.final.embedded.md"

FIGS = {
    r"\[Figure 1[^\]]*\]": "/Users/moofasa/A2breaker/current/ch2/visuals/fig1_sus_chart.png",
    r"\[Figure 2[^\]]*\]": "/Users/moofasa/A2breaker/current/ch2/visuals/fig2_affinity.png",
    r"\[Figure 3[^\]]*\]": "/Users/moofasa/A2breaker/current/ch2/visuals/fig3_wireframes.png",
}

with open(DRAFT) as f:
    text = f.read()

for pattern, img_path in FIGS.items():
    match = re.search(pattern, text)
    if not match:
        print(f"  NOT FOUND: {pattern}")
        continue
    caption = match.group(0).strip("[]")
    with open(img_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    img_md = f"![{caption}](data:image/png;base64,{b64})\n\n*{caption}*"
    text = re.sub(pattern, img_md, text)
    print(f"  Embedded: {caption[:60]}")

with open(OUT, "w") as f:
    f.write(text)
print(f"\nSaved: {OUT}")
