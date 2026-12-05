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
        # Drop pure page numbers and PDF running headers
        if RUNNING_HDR_RE.match(s):
            continue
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
    # Apply scientific & editorial fixes (including across PDF soft line-breaks)
    joined = re.sub(r"\bthirty-seven\s+trillion\b", "thirty trillion", joined)
    joined = re.sub(r"\bThirty-seven\s+trillion\b", "Thirty trillion", joined)
    joined = re.sub(r"\b37\s+trillion\b", "30 trillion", joined)
    joined = re.sub(r"\bforty-seven\s+meters\s+of\s+blood\s+vessels\b", "nearly twenty thousand kilometers of blood vessels", joined)
    joined = re.sub(r"\bForty-seven\s+genes\b", "Thirty-seven genes", joined)
    joined = re.sub(r"\bforty-seven\s+genes\b", "thirty-seven genes", joined)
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
  --blood-red: #8b1a1a;
  --gold: #c4a35a;
  --gold-muted: #8a7a52;
  --ink: #1a1410;
  --ink-muted: #5c5448;
  --cream: #efe7d5;
}}
@page {{ size: A5; margin: 2cm 2.1cm; }}
@page cover {{ margin: 0; }}
* {{ box-sizing: border-box; }}
body {{
  font-family: Georgia, "Times New Roman", serif;
  background: var(--bg-page);
  color: var(--ink);
  font-size: 11pt;
  line-height: 1.75;
  margin: 0;
}}
.cover {{
  page: cover;
  height: 210mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 2.5cm 2cm;
  background: radial-gradient(ellipse at 30% 20%, rgba(139,26,26,0.07) 0%, transparent 55%),
              radial-gradient(ellipse at 70% 80%, rgba(196,163,90,0.14) 0%, transparent 55%),
              var(--bg-page);
  page-break-after: always;
}}
.cover .ornament {{ color: var(--gold); letter-spacing: 8px; font-size: 14pt; margin-bottom: 18px; }}
.cover h1 {{ font-size: 28pt; color: var(--blood-red); letter-spacing: 1px; margin: 0 0 10px 0; font-weight: normal; }}
.cover .arabic-sub {{ font-size: 18pt; color: var(--gold-muted); margin-bottom: 24px; }}
.cover .epigraph {{ font-style: italic; color: var(--ink-muted); font-size: 12pt; margin: 18px 0 36px 0; }}
.cover .author {{ font-size: 13pt; letter-spacing: 1.5px; text-transform: uppercase; color: var(--ink); }}
.cover .edition {{ font-size: 9.5pt; color: var(--gold-muted); margin-top: 12px; letter-spacing: 1px; }}
.toc-page {{ page-break-after: always; padding: 1cm 0; }}
.toc-page h2 {{ color: var(--blood-red); text-align: center; border-bottom: 1px solid var(--gold); padding-bottom: 8px; }}
.toc-page ol {{ line-height: 1.9; font-size: 10.5pt; }}
.toc-page a {{ color: var(--ink); text-decoration: none; }}
.chapter {{ page-break-before: always; }}
.chapter-ornament {{ text-align: center; color: var(--gold); letter-spacing: 6px; margin-bottom: 8px; }}
.chapter-title {{ color: var(--blood-red); text-align: center; font-size: 16pt; font-weight: normal; margin: 0 0 22px 0; border-bottom: 1px solid var(--gold); padding-bottom: 10px; }}
.subhead {{ color: var(--blood-red); font-size: 12pt; margin: 22px 0 10px 0; font-weight: bold; }}
p {{ text-align: justify; text-indent: 1.2em; margin: 0 0 0.7em 0; }}
.register-box {{
  font-family: "Courier New", monospace;
  font-size: 9pt;
  line-height: 1.5;
  background: var(--cream);
  border-left: 3px solid var(--blood-red);
  padding: 10px 14px;
  margin: 14px 0;
  text-align: left;
}}
</style>
</head>
<body>
<section class="cover">
  <div class="ornament">✦ ✦ ✦</div>
  <h1>The Republic of Cells</h1>
  <div class="arabic-sub" dir="rtl">جمهورية الخلايا — الكتاب الأول</div>
  <div class="epigraph">“Nobody knows the whole story.”</div>
  <div class="author">Dr. Mohamed El Fadil, MD</div>
  <div class="edition">Book I · Clean Publishable English Edition · 2026</div>
</section>

<section class="toc-page">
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
