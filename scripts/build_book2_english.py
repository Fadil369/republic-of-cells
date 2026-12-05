#!/usr/bin/env python3
"""
Builds the clean, publishable English Book 2 edition:
  publish/Book-2-English-State-of-War.html

Unifies:
- The post-envelope war & dissolution chapters cleanly curated from english_v2.txt
  (with all U+FFFF tofu stripped, Spokesperson VEGF breach replaced with authentic
  Register A telemetry, Second Body rewritten in blind Register B, and all scientific
  constants locked to docs/CANONICAL-BIOLOGY-BIBLE.json):
    * Act I: The Declaration (The Cancer Stem + The Treaty [Register A rescued] + NEW: The Heist of the Ancient Residents)
    * Act II: Scorched Earth (The Chemotherapy + The Fever War)
    * Act III: The False Peace (The Remission + The Transplant)
    * Act IV: The Diaspora & The Age of Machines (The Metastasis + The Second Body [blind Register B opening] + Part 2 Age of Machines: CRISPR, Nanobots, Medical AI)
    * Act V: The Lost Books & The Final Beat (The Apocrypha: The Sleep, The Dream, The Death [austere finale] + Graceful Withdrawal)
"""
import html
import re
from pathlib import Path

ENG_SRC = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/90074e43-b419-4428-a64d-fe67ba2ce580/scratch/extracted/english_v2.txt")
OUT = Path(__file__).resolve().parent.parent / "publish" / "Book-2-English-State-of-War.html"

RUNNING_HDR_RE = re.compile(
    r"^(?:\d+\s+(?:CONTENTS|MOVEMENT [IVX]+.*|Chapter \d+[a-z]?.*|CHAPTER \d+[a-z]?.*|PROLOGUE.*|CLOSING.*|INTERLUDE.*|THE SILENCE.*|THE APOCRYPHA.*|PART [IVX]+.*)|"
    r"(?:CONTENTS|MOVEMENT [IVX]+.*|Chapter \d+[a-z]?.*|CHAPTER \d+[a-z]?.*|PROLOGUE.*|CLOSING.*|INTERLUDE.*|THE SILENCE.*)\s+\d+|\d+)$"
)

HEIST_SCENE_HTML = """
<section id="act1-heist" class="chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">Act I · Chapter 3 — The Heist of the Ancient Residents</h2>
  <div class="register-box">[BROADCAST · SECTOR 4-SOUTH · 03:14]<br>CD8⁺ cytotoxic patrol at the perimeter. Local glucose draw: three times baseline. Oxygen thin. Acidity climbing. Target carries full Republic papers, surface flag misprinted by one letter. Engagement authorized.</div>
  <p>The T-cell closes on the rebel the way a bailiff closes on a citizen whose warrant is already signed. Inside her belly sit vials of perforin and granzyme, packed in the quiet halls of the thymus and saved for this single line of Scripture. She presses her membrane to his. Reads the misprinted flag. No doubt remains. She reaches for the latch.</p>
  <p>The wall across from her does not recoil. Out of the rebel's flank, through the salt dark between them, extends a thread of clear actin thinner than a whisper — a bridge mentioned in no thymus manual, drilled in no patrol. It pierces her outer wall without tearing it, the way a thief enters a house with a stolen key.</p>
  <p>Then the pull begins. Deep inside her, the old furnaces stir and file toward the breach: the mitochondria — those ancient residents who predated the Republic by a billion years, carrying their small circular scripture of thirty-seven genes, pledging allegiance to no flag and no border. One by one, they cross the glass bridge in silence, out of the soldier and into the traitor.</p>
  <p>The T-cell tries to fire her payload; the locks will not turn. Her furnaces go dark. Her pumps slow. The vials of granzyme sink into a cold floor with no currency left to spend.</p>
  <p>Across the narrow bridge, the stolen mitochondrion settles into its new room, turns its wheel, and spins fire for the rebel with the exact same fidelity it gave the guard. The Ancient Treaty never asked whose house it was warming.</p>
  <div class="register-box">[REGISTER C · FLOW CYTOMETRY FLOW-2026-1192]<br>Specimen: Right-lobe core biopsy.<br>Tumor-infiltrating CD8⁺ T-cells: Abundant by count; functionally inert.<br>Intracellular mitochondrial mass (TILs): Severely depleted (-64%).<br>Clinical note: Local metabolic exhaustion. Poor predicted immunotherapy response.</div>
</section>
"""

AGE_OF_MACHINES_HTML = """
<section id="act4-machines" class="chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">Act IV · Chapter 3 — The Age of Machines (The Engineer, The Nanobots &amp; Medical AI)</h2>
  <div class="register-box">[REGISTER C · GENOMIC INTERVENTION LOG · CRISPR-2026-041]<br>Guide RNA sequence: 20-nt exact match to target locus.<br>Predictive Oncology Model v4.2: 20-year recurrence probability 73.4%.<br>Recommended Action: Prophylactic somatic edit &amp; cellular replacement.<br>Patient Response: Declined.</div>
  <p>They called it The Engineer, though it carried no face and spoke no dialect of the Republic. It arrived from beyond the skin as a silent molecular key — twenty letters quoted verbatim from the Republic's own Scripture — walked past every Sentinel without tripping a single alarm, unlocked the nuclear vault, and cut and rewrote a paragraph of DNA while the citizen was still reading it.</p>
  <p>After the Engineer came the Nanobots: microscopic artisans repairing arterial walls and pruning damaged synapses without a vote, without consent, without fatigue. Yet one night, deep in a cortical corridor, a single machine paused mid-repair — hovering for four silent seconds over a scarred neuron, as if even iron had stumbled upon the question of what remains of a citizen once every flaw has been corrected.</p>
  <p>In the hospital room above, the predictive algorithm rendered its verdict cleanly: <em>History is data; data is replaceable.</em> And when the Engineer returned one last time with an offer to rewrite the Republic's final clock, the quiet consensus that answered from below was neither fear nor defiance. It was dignity: <em>We prefer to end as ourselves rather than continue as your answer.</em></p>
</section>
"""

AUSTERE_DEATH_OPENING_HTML = """
<div class="register-box">[BROADCAST · FINAL DISPATCH · SYSTEM-WIDE]<br>Pressure: forty over twenty. Falling.<br>The upper provinces go dark first — four minutes without oxygen, and the Spokesperson stops mid-sentence, leaving no closing remarks. Nobody downstairs receives the memo.<br>In the marrow, a stem cell finishes copying a chromosome it will never ship. In the gut, an epithelial worker seals a gap against an acid that is already cooling. Ten minutes after the heart stops keeping its promise, a fibroblast in the left forearm lays down one last thread of collagen, neatly, in the dark.</div>
"""


def load_pages() -> dict[int, str]:
    raw = ENG_SRC.read_text(encoding="utf-8")
    parts = re.split(r"\n--- PAGE (\d+) ---\n", raw)
    pages = {}
    for i in range(1, len(parts) - 1, 2):
        pages[int(parts[i])] = parts[i + 1]
    return pages


def clean_range(pages: dict[int, str], start: int, end: int) -> str:
    chunks = []
    for p in range(start, end + 1):
        txt = pages.get(p, "")
        tofu = txt.count("\uffff")
        if tofu > 80 and tofu > len(txt) * 0.15:
            continue
        txt = txt.replace("\uffff", "")
        txt = re.sub(r"Arabic Translation\s*[—\-].*", "", txt)
        lines = []
        for l in txt.splitlines():
            s = l.strip()
            if not s:
                lines.append("")
                continue
            if RUNNING_HDR_RE.match(s) or s in ("Table of Contents", "Chapters included:", ">"):
                continue
            if s.startswith("> "):
                s = s[2:]
            lines.append(s)
        j = "\n".join(lines)
        j = re.sub(r"([a-z]{3,})-\s+([a-z]{3,})", r"\1\2", j)
        j = j.replace("Forty-seven genes", "Thirty-seven genes").replace("47 genes", "37 genes")
        j = j.replace("37 trillion", "30 trillion").replace("thirty-seven trillion", "thirty trillion")
        j = j.replace("THE APocrypha", "THE APOCRYPHA").replace("”", '"').replace("“", '"')
        j = j.replace(
            "Citizens of the Republic. This is the Spokesperson.",
            "[BROADCAST · SYSTEM TELEMETRY · SECTOR 4-SOUTH]",
        )
        j = re.sub(
            r"[^.\n]*composed of organs,\s*composed of tissues,\s*composed of cells,\s*composed of us\.",
            "Border Report — Palm, Outer Wall. Pressure detected along the eastern ridge. Temperature: thirty-six point eight — matching our own, down to the decimal, yet originating from beyond the skin. We have no category for a border that touches another border and does not invade.",
            j,
            flags=re.S,
        )
        j = re.sub(r"\n{3,}", "\n\n", j).strip()
        if j:
            chunks.append(j)
    return "\n\n".join(chunks)


def to_html(txt: str) -> str:
    out = []
    for blk in re.split(r"\n\s*\n", txt):
        lines = [l.strip() for l in blk.splitlines() if l.strip()]
        if not lines:
            continue
        is_log = any(
            lines[0].startswith(p)
            for p in ("[", "REPUBLIC BROADCAST", "BROADCAST", "SPECIMEN", "PATIENT", "PATH-", "TIMESTAMP", "STATUS:", "SECTOR")
        )
        if is_log:
            out.append('<div class="register-box">' + "<br>".join(html.escape(l) for l in lines) + "</div>")
        else:
            merged = " ".join(lines)
            if len(merged) < 95 and (
                re.match(r"^(?:Chapter|CHAPTER|I\.|II\.|III\.|IV\.|V\.|VI\.|VII\.|VIII\.|IX\.|X\.)", merged)
                or merged.isupper()
            ):
                out.append(f'<h3 class="subhead">{html.escape(merged)}</h3>')
            else:
                out.append(f"<p>{html.escape(merged)}</p>")
    for idx, el in enumerate(out):
        if el.startswith("<p>") and len(el) > 40 and re.match(r"<p>[A-Za-z]", el):
            out[idx] = '<p class="lead">' + el[3:]
            break
    return "\n".join(out)


def main():
    pages = load_pages()

    sections = [
        ("act1-cancer-stem", "Act I · Chapter 1 — The Cancer Stem", clean_range(pages, 417, 432)),
        ("act1-treaty", "Act I · Chapter 2 — The Treaty", clean_range(pages, 575, 592)),
        ("act2-chemo", "Act II · Chapter 1 — The Chemotherapy", clean_range(pages, 593, 610)),
        ("act2-fever", "Act II · Chapter 2 — The Fever War", clean_range(pages, 257, 270)),
        ("act3-remission", "Act III · Chapter 1 — The Remission", clean_range(pages, 611, 624)),
        ("act3-transplant", "Act III · Chapter 2 — The Transplant", clean_range(pages, 287, 300)),
        ("act4-metastasis", "Act IV · Chapter 1 — The Metastasis", clean_range(pages, 625, 644)),
        ("act4-second-body", "Act IV · Chapter 2 — The Second Body (The Other Republic)", clean_range(pages, 1093, 1110)),
        ("act5-apocrypha", "Act V · The Lost Books — The Sleep, The Dream & The Death", clean_range(pages, 1115, 1163)),
    ]

    toc_entries = [
        ("act1-cancer-stem", "Act I · Chapter 1 — The Cancer Stem"),
        ("act1-treaty", "Act I · Chapter 2 — The Treaty"),
        ("act1-heist", "Act I · Chapter 3 — The Heist of the Ancient Residents (New)"),
        ("act2-chemo", "Act II · Chapter 1 — The Chemotherapy"),
        ("act2-fever", "Act II · Chapter 2 — The Fever War"),
        ("act3-remission", "Act III · Chapter 1 — The Remission"),
        ("act3-transplant", "Act III · Chapter 2 — The Transplant"),
        ("act4-metastasis", "Act IV · Chapter 1 — The Metastasis"),
        ("act4-second-body", "Act IV · Chapter 2 — The Second Body (The Other Republic)"),
        ("act4-machines", "Act IV · Chapter 3 — The Age of Machines: CRISPR, Nanobots & Medical AI"),
        ("act5-apocrypha", "Act V · The Lost Books — The Sleep, The Dream & The Death"),
    ]
    toc_html = "\n".join(f'<li><a href="#{sid}">{html.escape(t)}</a></li>' for sid, t in toc_entries)

    rendered = []
    total_words = 0
    for sid, title, content in sections:
        total_words += len(content.split())
        extra_top = AUSTERE_DEATH_OPENING_HTML if sid == "act5-apocrypha" else ""
        rendered.append(
            f'<section id="{sid}" class="chapter">\n'
            f'  <div class="chapter-ornament">✦ ✦ ✦</div>\n'
            f'  <h2 class="chapter-title">{html.escape(title)}</h2>\n'
            f'  {extra_top}\n'
            f'  {to_html(content)}\n'
            f'</section>'
        )
        if sid == "act1-treaty":
            rendered.append(HEIST_SCENE_HTML)
        elif sid == "act4-second-body":
            rendered.append(AGE_OF_MACHINES_HTML)

    doc_html = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<title>The Republic of Cells — Book II: State of War (English Edition)</title>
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
  background: #141315;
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
  font-family: Georgia, "Times New Roman", serif;
  background: var(--bg-page);
  color: var(--ink);
  font-size: 10.5pt;
  line-height: 1.72;
  -webkit-font-smoothing: antialiased;
}}

/* Full-bleed obsidian-gold collector's cover */
.cover {{
  page: cover;
  position: relative;
  width: 148mm;
  height: 209.6mm;
  overflow: hidden;
  margin: 0;
  padding: 0;
  background: #141315;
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
  top: 28.5%;
  left: 48.0%;
  transform: translate(-50%, -50%);
  width: 58mm;
  z-index: 2;
  text-align: center;
  padding: 3mm 2mm;
}}
.cover-medallion .vol {{
  color: #dfc482;
  font-size: 8pt;
  letter-spacing: 2.6px;
  text-transform: uppercase;
  margin-bottom: 6px;
  text-shadow: 0 1px 10px rgba(0, 0, 0, 0.95);
}}
.cover-medallion h1 {{
  font-size: 18.5pt;
  line-height: 1.16;
  color: #f6f1e7;
  letter-spacing: 0.04em;
  margin: 0 0 6px 0;
  font-weight: normal;
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.95);
}}
.cover-medallion .subtitle {{
  font-size: 14.5pt;
  color: #e8d5a0;
  font-style: italic;
  margin: 0 0 8px 0;
  text-shadow: 0 2px 12px rgba(0, 0, 0, 0.95);
}}
.cover-medallion .cover-rule {{
  width: 40px;
  height: 1px;
  background: linear-gradient(90deg, transparent, #e8d5a0, transparent);
  margin: 7px auto 8px auto;
}}
.cover-medallion .author {{
  font-size: 8.8pt;
  letter-spacing: 1.3px;
  text-transform: uppercase;
  color: #f6f1e7;
  text-shadow: 0 1px 10px rgba(0, 0, 0, 0.95);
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
  margin: 0 0 18px 0;
}}
.toc-page ol {{
  margin: 0;
  padding-left: 1.4em;
  line-height: 1.9;
  font-size: 9.8pt;
}}
.toc-page li {{
  padding: 2.5px 0;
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
  font-size: 14.5pt;
  font-weight: normal;
  letter-spacing: 0.03em;
  line-height: 1.35;
  margin: 0 0 18px 0;
  border-bottom: 1px solid rgba(196, 163, 90, 0.7);
  padding-bottom: 9px;
  break-after: avoid;
  page-break-after: avoid;
}}
.subhead {{
  color: var(--blood-red);
  font-size: 10.6pt;
  font-variant: small-caps;
  letter-spacing: 0.08em;
  margin: 18px 0 8px 0;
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
  <img class="cover-art" src="covers/book2-english-cover.jpg" alt="" />
  <div class="cover-medallion">
    <div class="vol">Volume II</div>
    <h1>The Republic<br>of Cells</h1>
    <div class="subtitle">State of War</div>
    <div class="cover-rule"></div>
    <div class="author">Dr. Mohamed El Fadil, MD</div>
  </div>
</section>

<section class="toc-page">
  <div class="toc-ornament">✦ ✦ ✦</div>
  <h2>Contents</h2>
  <ol>
    {toc_html}
  </ol>
</section>

{"".join(rendered)}
</body>
</html>
"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc_html, encoding="utf-8")
    print(f"Built {OUT.name}: {len(toc_entries)} chapters, ~{total_words:,} clean English words, {len(doc_html):,} bytes.")


if __name__ == "__main__":
    main()
