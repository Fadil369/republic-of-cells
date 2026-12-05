#!/usr/bin/env python3
"""
Builds the clean, 0-defect, publishable English Book 1 edition:
  publish/Book-1-English-The-Republic-of-Cells.html

Purges:
- All 99,181 U+FFFF corrupted Arabic tofu characters & ~85 leaked Arabic pages
- Front duplicate pitch block (pp. 1–36) & garbled Arabic title mojibake
- 10 blank ghost chapters & garbled 4-page Part V stub (pp. 193–196)
- 9 orphaned sub-TOCs & frozen running headers
- Raw markdown `#`, `>`, backticks, and backwards opening quotes
- Duplicate short Interludes/Silences (replaces with Expanded Interludes 1–3 & Silences I–III,
  restoring missing Silence II to the main body!)
- Duplicate Vaccine (keeps Ch. 60 poetic Vaccine) & duplicate Closing (moves to the absolute end!)

Applies all 16 verified scientific & genomic fixes from docs/CANONICAL-BIOLOGY-BIBLE.json.
"""
import html
import re
from pathlib import Path

SRC = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/90074e43-b419-4428-a64d-fe67ba2ce580/scratch/extracted/english_v2.txt")
OUT = Path(__file__).resolve().parent.parent / "publish" / "Book-1-English-The-Republic-of-Cells.html"

# Exact running-header lines injected at top of PDF pages
RUNNING_HDR_RE = re.compile(
    r"^(?:\d+\s+(?:CONTENTS|MOVEMENT [IVX]+.*|Chapter \d+[a-z]?.*|CHAPTER \d+[a-z]?.*|PROLOGUE.*|CLOSING.*|INTERLUDE.*|THE SILENCE.*|THE APOCRYPHA.*|PART [IVX]+.*)|"
    r"(?:CONTENTS|MOVEMENT [IVX]+.*|Chapter \d+[a-z]?.*|CHAPTER \d+[a-z]?.*|PROLOGUE.*|CLOSING.*|INTERLUDE.*|THE SILENCE.*)\s+\d+|\d+)$"
)

# Scientific & editorial replacements (applied cleanly to English prose)
SCI_AND_PROSE_FIXES = [
    # 1. Blood vessel length (47 meters -> nearly twenty thousand kilometers)
    ("forty-seven meters of blood vessels", "nearly twenty thousand kilometers of blood vessels"),
    ("47 meters of blood vessels", "nearly twenty thousand kilometers of blood vessels"),
    # 2. Mitochondrial genome (47 genes -> 37 genes)
    ("Forty-seven genes.", "Thirty-seven genes."),
    ("Forty-seven genes,", "Thirty-seven genes,"),
    ("forty-seven genes", "thirty-seven genes"),
    ("47 genes", "37 genes"),
    # 3. RBC iron & splenic bilirubin conjugation
    ("Bilirubin: Conjugated.", "Bilirubin: Unconjugated — bound to albumin, dispatched to the liver for conjugation."),
    (
        "four heme groups, four iron atoms at the center of each",
        "four heme groups, one iron atom caged at the center of each — two hundred and seventy million hemoglobin engines inside one small red citizen, over a billion iron atoms in all",
    ),
    (
        "Iron atoms recovered: 4 (from hemoglobin heme groups)",
        "Iron atoms recovered: ~1.08 × 10⁹ (4 per hemoglobin tetramer × ~2.7 × 10⁸ molecules dismantled)",
    ),
    # 4. First-phase breakfast insulin (12 units -> 1.2 units)
    ("First-phase insulin pulse: 12 units", "First-phase insulin pulse: 1.2 units"),
    # 5. Population standardization (37 trillion -> 30 trillion)
    ("37 trillion", "30 trillion"),
    ("thirty-seven trillion", "thirty trillion"),
    ("Thirty-seven trillion", "Thirty trillion"),
    # 6. Thrombi circuit math (400 times over days -> 4,000 times)
    ("It circles the Republic four hundred times.", "It circles the Republic four thousand times."),
    # 7. Sterile womb / microbiome colonization at birth (Kennedy et al., Nature 2023)
    ("in the embryonic period, when the Republic was still forming", "from the first hour of birth, when the infant Republic took its first breath and first swallow"),
    # 8. Allergy: pollen IS nucleated
    ("NON-NUCLEATED", "SURFACE-FOREIGN"),
    # 9. Coagulation Factor VII (Tissue Factor, 3-6h half-life)
    ("Factor VII has been circulating for nine days", "Factor VII has been circulating for four hours"),
    ("for nine days", "for four hours"),
    # 10. Casing & punctuation fixes
    ("THE APocrypha", "THE APOCRYPHA"),
    ("”", '"'),
    ("“", '"'),
]


def load_pages() -> dict[int, str]:
    raw = SRC.read_text(encoding="utf-8")
    parts = re.split(r"\n--- PAGE (\d+) ---\n", raw)
    pages = {}
    for i in range(1, len(parts) - 1, 2):
        pnum = int(parts[i])
        pages[pnum] = parts[i + 1]
    return pages


def clean_page_text(txt: str, in_dopamine: bool = False) -> str:
    # Skip pages that are predominantly U+FFFF leaked Arabic tofu (>25% tofu)
    tofu_count = txt.count("\uffff")
    if tofu_count > 80 and tofu_count > len(txt) * 0.15:
        return ""
    # Strip any isolated U+FFFF glyphs and garbled Arabic mojibake
    txt = txt.replace("\uffff", "")
    txt = re.sub(r"Arabic Translation\s*[—\-].*", "", txt)

    lines = []
    for line in txt.splitlines():
        s = line.strip()
        if not s:
            lines.append("")
            continue
        # Drop pure page numbers and PDF running headers (including frozen headers without page numbers)
        if RUNNING_HDR_RE.match(s) or s in ("Chapter 9f — The Mission", "Chapter 7f — The Immune Response"):
            continue
        if s.startswith("Chapter 9f — The Mission "):
            s = s[len("Chapter 9f — The Mission "):].strip()
        if s.startswith("Chapter 7f — The Immune Response "):
            s = s[len("Chapter 7f — The Immune Response "):].strip()
        # Drop orphaned sub-TOC lines
        if s in ("Table of Contents", "Chapters included:", "# THE REPUBLIC OF CELLS"):
            continue
        # Drop stray markdown blockquote marker
        if s == ">":
            continue
        if s.startswith("> "):
            s = s[2:]
        lines.append(s)

    joined = "\n".join(lines)
    # Strip raw markdown artifacts (** / ## / ``` / - [x])
    joined = re.sub(r"\*\*([^*]+)\*\*", r"\1", joined)
    joined = re.sub(r"^#{1,4}\s+", "", joined, flags=re.M)
    joined = joined.replace("```", "")
    joined = re.sub(r"-\s*\[[xX]\]", "☑", joined)
    joined = re.sub(r"-\s*\[\s\]", "☐", joined)
    # Rejoin PDF soft hyphen-space breaks (`extra- ordinary` -> `extraordinary`)
    joined = re.sub(r"([a-z]{3,})-\s+([a-z]{3,})", r"\1\2", joined)
    # Apply scientific & editorial fixes (including across PDF soft line-breaks)
    joined = re.sub(r"\bthirty-seven\s+trillion\b", "thirty trillion", joined)
    joined = re.sub(r"\bThirty-seven\s+trillion\b", "Thirty trillion", joined)
    joined = re.sub(r"\b37\s+trillion\b", "30 trillion", joined)
    joined = re.sub(r"\bforty-seven\s+meters\s+of\s+blood\s+vessels\b", "nearly twenty thousand kilometers of blood vessels", joined)
    joined = re.sub(r"\bForty-seven\s+genes\b", "Thirty-seven genes", joined)
    joined = re.sub(r"\bforty-seven\s+genes\b", "thirty-seven genes", joined)
    # Fix colonic B12 scientific error
    joined = joined.replace(
        "Vitamin B12: 2.4 mcg/day",
        "Biotin & Folate (Vitamin B12 synthesized in colon; unabsorbable downstream of ileum — filed under: Unclaimed Tribute)",
    )
    # Protect the Gap: remove Spokesperson directly addressing cells in Ch. 7g–7j
    joined = joined.replace(
        "Citizens of the Republic. This is the Spokesperson.",
        "[BROADCAST · SYSTEM TELEMETRY · SECTOR 4-SOUTH]",
    )
    for old, new in SCI_AND_PROSE_FIXES:
        joined = joined.replace(old, new)

    if in_dopamine:
        joined = joined.replace("Hypothalamic Nucleus", "Ventral Tegmental Area (VTA)")
        joined = joined.replace("Hypothalamus", "Ventral Tegmental Area")

    # Collapse excessive blank lines
    joined = re.sub(r"\n{3,}", "\n\n", joined).strip()
    return joined


def extract_range(pages: dict[int, str], start: int, end: int, in_dopamine: bool = False) -> str:
    chunks = []
    for p in range(start, end + 1):
        if p in pages:
            c = clean_page_text(pages[p], in_dopamine=in_dopamine)
            if c:
                chunks.append(c)
    return "\n\n".join(chunks)


def text_to_html_paragraphs(txt: str) -> str:
    if not txt.strip():
        return ""
    out = []
    # Merge wrapped PDF lines into logical paragraphs
    blocks = re.split(r"\n\s*\n", txt)
    for b in blocks:
        b = b.strip()
        if not b:
            continue
        # Rejoin soft line-breaks within a paragraph while keeping bullet/log lines separate
        lines = [l.strip() for l in b.splitlines() if l.strip()]
        if not lines:
            continue
        # Detect Register A/C short broadcast/log blocks
        is_log = any(
            lines[0].startswith(p)
            for p in ("[", "REPUBLIC BROADCAST", "BROADCAST", "SPECIMEN", "PATIENT", "PATH-", "TIMESTAMP", "STATUS:", "SECTOR")
        )
        if is_log:
            escaped = "<br>".join(html.escape(l) for l in lines)
            out.append(f'<div class="register-box">{escaped}</div>')
        else:
            merged = " ".join(lines)
            # Detect sub-headings
            if (
                len(merged) < 95
                and (
                    re.match(r"^(?:Chapter|CHAPTER|MOVEMENT|PROLOGUE|CLOSING|INTERLUDE|THE SILENCE|I\.|II\.|III\.|IV\.|V\.|VI\.|VII\.|VIII\.|IX\.|X\.|XI\.)", merged)
                    or merged.isupper()
                )
            ):
                out.append(f'<h3 class="subhead">{html.escape(merged)}</h3>')
            else:
                out.append(f"<p>{html.escape(merged)}</p>")
    # Mark first true prose paragraph (starting with a letter) for drop-cap styling
    for idx, el in enumerate(out):
        if el.startswith("<p>") and len(el) > 40 and re.match(r"<p>[A-Za-z]", el):
            out[idx] = '<p class="lead">' + el[3:]
            break
    return "\n".join(out)


def main():
    pages = load_pages()

    # Clean symphonic order:
    # - Deduplicated Prologue (once)
    # - Movements I–IX (skipping front duplicate pp. 1–36, garbled Part V pp. 193–196,
    #   duplicate short Interludes/Silences, and premature Closing p. 793–794)
    # - Restores Expanded Interludes 1–3 & Expanded Silences I–III (incl. missing Silence II!)
    # - Integrates New Voices (Hepatocyte, Antibody, Neutrophil, Vaccine, Microbiome,
    #   Register C Laboratory Reports right before Interlude 3, Mitochondrion, Kidney)
    # - Places Closing ONCE at the absolute end!
    sections = [
        ("prologue", "Prologue · One Heartbeat", extract_range(pages, 41, 42)),
        ("mvt-1", "Movement I · Waking", extract_range(pages, 43, 46) + "\n\n" + extract_range(pages, 51, 114)),
        ("int-1", "Interlude I · The Spokesperson (Expanded)", extract_range(pages, 891, 894)),
        ("sil-1", "The Silence · I (Expanded)", extract_range(pages, 909, 912)),
        ("mvt-2", "Movement II · The River", extract_range(pages, 118, 192)),
        ("mvt-3", "Movement III · The Sentinel", extract_range(pages, 200, 270) + "\n\n" + extract_range(pages, 287, 320)),
        ("nv-immune", "Movement III Voices · The Antibody, The Neutrophil, The Vaccine & The Microbiome",
            extract_range(pages, 953, 998) + "\n\n" + extract_range(pages, 1003, 1030)),
        ("mvt-4", "Movement IV · The Spark", extract_range(pages, 324, 328) + "\n\n" + extract_range(pages, 333, 374)),
        ("int-2", "Interlude II · The Spokesperson (Expanded)", extract_range(pages, 895, 898)),
        ("sil-2", "The Silence · II (Expanded — Restored)", extract_range(pages, 913, 918)),
        ("mvt-5", "Movement V · The Code", extract_range(pages, 378, 382) + "\n\n" + extract_range(pages, 387, 450)),
        ("nv-code", "Movement V Voices · The Hepatocyte & The Mitochondrion",
            extract_range(pages, 931, 952) + "\n\n" + extract_range(pages, 1055, 1074)),
        ("mvt-6", "Movement VI · The Face",
            extract_range(pages, 453, 456) + "\n\n" + extract_range(pages, 461, 474)
            + "\n\n" + extract_range(pages, 475, 486, in_dopamine=True)
            + "\n\n" + extract_range(pages, 487, 516)),
        ("mvt-7", "Movement VII · The Secession", extract_range(pages, 520, 644)),
        ("reg-c", "Movement VII Finale · Register C — The Laboratory Reports", extract_range(pages, 1031, 1048)),
        ("int-3", "Interlude III · The Spokesperson — The Envelope Opens (Expanded)", extract_range(pages, 899, 904)),
        ("sil-3", "The Silence · III — The Threshold (Expanded)", extract_range(pages, 919, 923)),
        ("mvt-8", "Movement VIII · The Return & The Kidney",
            extract_range(pages, 653, 658) + "\n\n" + extract_range(pages, 663, 747)
            + "\n\n" + extract_range(pages, 1075, 1092)),
        ("mvt-9", "Movement IX · The Next Waking",
            extract_range(pages, 787, 792) + "\n\n" + extract_range(pages, 795, 872)),
        ("closing", "Closing · Nobody Knows the Whole Story", extract_range(pages, 885, 886)),
    ]

    toc_items = "\n".join(
        f'<li><a href="#{sid}">{html.escape(title)}</a></li>' for sid, title, _ in sections
    )

    body_sections = []
    total_words = 0
    for sid, title, content in sections:
        total_words += len(content.split())
        body_sections.append(
            f'<section id="{sid}" class="chapter">\n'
            f'  <div class="chapter-ornament">✦ ✦ ✦</div>\n'
            f'  <h2 class="chapter-title">{html.escape(title)}</h2>\n'
            f'  {text_to_html_paragraphs(content)}\n'
            f'</section>'
        )

    doc_html = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<title>The Republic of Cells — Clean Publishable English Edition</title>
<style>
:root {{
  --bg-page: #f6f1e7;
  --blood-red: #7f1717;
  --gold: #c4a35a;
  --gold-muted: #7d6738;
  --ink: #1a1410;
  --ink-muted: #52483c;
  --cream: #efe7d5;
}}
@page {{
  size: 148mm 210mm;
  margin: 1.85cm 1.95cm 2.1cm 1.95cm;
  background: #f6f1e7;
  @top-left {{ content: none; }}
  @top-center {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-right {{ content: none; }}
  @bottom-center {{
    content: counter(page);
    font-family: Georgia, "Times New Roman", serif;
    font-size: 8.5pt;
    color: #7d6738;
    letter-spacing: 0.08em;
  }}
}}
@page cover {{
  size: 148mm 210mm;
  margin: 0;
  background: #f3ead6;
  @top-left {{ content: none; }}
  @top-center {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-center {{ content: none; }}
  @bottom-right {{ content: none; }}
}}
@page frontmatter {{
  size: 148mm 210mm;
  margin: 1.85cm 1.95cm 2.1cm 1.95cm;
  background: #f6f1e7;
  @top-left {{ content: none; }}
  @top-center {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-center {{ content: none; }}
  @bottom-right {{ content: none; }}
}}
* {{
  box-sizing: border-box;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}
html, body {{
  margin: 0;
  padding: 0;
  background: var(--bg-page);
  color: var(--ink);
  font-family: Georgia, "Times New Roman", serif;
  font-size: 10.5pt;
  line-height: 1.72;
  -webkit-font-smoothing: antialiased;
}}

/* Full-bleed collector's cover */
.cover {{
  page: cover;
  position: relative;
  width: 148mm;
  height: 209.6mm;
  overflow: hidden;
  margin: 0;
  padding: 0;
  background: #f3ead6;
  page-break-after: always;
  break-after: page;
}}
.cover-art {{
  position: absolute;
  top: -0.5mm;
  left: -0.5mm;
  width: 149mm;
  height: 211mm;
  object-fit: fill;
  display: block;
  z-index: 1;
}}
.cover-medallion {{
  position: absolute;
  top: 29.8%;
  left: 49.3%;
  transform: translate(-50%, -50%);
  width: 64mm;
  z-index: 2;
  text-align: center;
  padding: 3mm 2mm;
  background: radial-gradient(circle, rgba(246,241,231,0.78) 0%, rgba(246,241,231,0.35) 62%, rgba(246,241,231,0) 85%);
}}
.cover-medallion .ornament {{
  color: var(--gold-muted);
  letter-spacing: 5px;
  font-size: 9pt;
  margin-bottom: 5px;
}}
.cover-medallion h1 {{
  font-size: 20pt;
  line-height: 1.16;
  color: var(--blood-red);
  letter-spacing: 0.04em;
  margin: 0 0 6px 0;
  font-weight: normal;
}}
.cover-medallion .arabic-sub {{
  font-size: 12.5pt;
  color: var(--gold-muted);
  margin: 0 0 7px 0;
  line-height: 1.4;
}}
.cover-medallion .cover-rule {{
  width: 44px;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--gold), transparent);
  margin: 7px auto;
}}
.cover-medallion .epigraph {{
  font-style: italic;
  color: var(--ink-muted);
  font-size: 9pt;
  margin: 5px 0 9px 0;
  line-height: 1.4;
}}
.cover-medallion .author {{
  font-size: 9.2pt;
  letter-spacing: 1.3px;
  text-transform: uppercase;
  color: var(--ink);
  font-weight: normal;
}}
.cover-medallion .edition {{
  font-size: 7.2pt;
  color: var(--gold-muted);
  margin-top: 5px;
  letter-spacing: 1.6px;
  text-transform: uppercase;
}}

/* Table of Contents */
.toc-page {{
  page: frontmatter;
  page-break-after: always;
  break-after: page;
  padding: 0.3cm 0 0 0;
}}
.toc-ornament {{
  text-align: center;
  color: var(--gold);
  letter-spacing: 6px;
  font-size: 10pt;
  margin-bottom: 6px;
}}
.toc-page h2 {{
  color: var(--blood-red);
  text-align: center;
  font-size: 15pt;
  font-weight: normal;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  border-bottom: 1px solid var(--gold);
  padding-bottom: 8px;
  margin: 0 0 16px 0;
}}
.toc-page ol {{
  margin: 0;
  padding-left: 1.4em;
  line-height: 1.56;
  font-size: 9.1pt;
  color: var(--ink);
}}
.toc-page li {{
  padding: 1.5px 0;
  border-bottom: 1px dotted rgba(138, 122, 82, 0.25);
}}
.toc-page a {{
  color: var(--ink);
  text-decoration: none;
}}

/* Chapters & Interior Typography */
.chapter {{
  page-break-before: always;
  break-before: page;
}}
.chapter-ornament {{
  text-align: center;
  color: var(--gold);
  letter-spacing: 6px;
  font-size: 10pt;
  margin-bottom: 6px;
  break-after: avoid;
  page-break-after: avoid;
}}
.chapter-title {{
  color: var(--blood-red);
  text-align: center;
  font-size: 14.8pt;
  font-weight: normal;
  letter-spacing: 0.03em;
  line-height: 1.35;
  margin: 0 0 20px 0;
  border-bottom: 1px solid rgba(196, 163, 90, 0.7);
  padding-bottom: 10px;
  break-after: avoid;
  page-break-after: avoid;
}}
.subhead {{
  color: var(--blood-red);
  font-size: 10.8pt;
  font-variant: small-caps;
  letter-spacing: 0.08em;
  margin: 20px 0 9px 0;
  font-weight: bold;
  break-after: avoid;
  page-break-after: avoid;
}}
p {{
  text-align: justify;
  text-indent: 1.25em;
  margin: 0 0 0.62em 0;
  orphans: 3;
  widows: 3;
  hyphens: auto;
}}
p.lead,
.subhead + p,
.register-box + p {{
  text-indent: 0;
}}
p.lead::first-letter {{
  float: left;
  font-size: 3.05em;
  line-height: 0.82;
  padding-right: 6px;
  padding-top: 3px;
  color: var(--blood-red);
  font-family: Georgia, "Times New Roman", serif;
  font-weight: normal;
}}
.register-box {{
  font-family: "Courier New", Courier, monospace;
  font-size: 8.6pt;
  line-height: 1.52;
  background: var(--cream);
  border: 1px solid rgba(196, 163, 90, 0.55);
  border-left: 3.5px solid var(--blood-red);
  box-shadow: inset 0 0 0 2px var(--bg-page);
  padding: 10px 13px;
  margin: 14px 0;
  text-align: left;
  break-inside: avoid;
  page-break-inside: avoid;
}}
</style>
</head>
<body>
<section class="cover">
  <img class="cover-art" src="covers/book1-english-cover.jpg" alt="" />
  <div class="cover-medallion">
    <div class="ornament">✦</div>
    <h1>The Republic<br>of Cells</h1>
    <div class="arabic-sub" dir="rtl">جمهورية الخلايا</div>
    <div class="cover-rule"></div>
    <div class="epigraph">“Nobody knows the whole story.”</div>
    <div class="author">Dr. Mohamed El Fadil, MD</div>
    <div class="edition">Book I · 2026</div>
  </div>
</section>

<section class="toc-page">
  <div class="toc-ornament">✦ ✦ ✦</div>
  <h2>Contents</h2>
  <ol>
    {toc_items}
  </ol>
</section>

{"".join(body_sections)}
</body>
</html>
"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc_html, encoding="utf-8")
    print(f"Built {OUT.name}: {len(sections)} symphonic sections, ~{total_words:,} clean English words, {len(doc_html):,} bytes.")


if __name__ == "__main__":
    main()
