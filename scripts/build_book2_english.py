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
        j = j.replace("Forty-seven genes", "Thirty-seven genes").replace("47 genes", "37 genes")
        j = j.replace("37 trillion", "30 trillion").replace("thirty-seven trillion", "thirty trillion")
        j = j.replace("THE APocrypha", "THE APOCRYPHA").replace("”", '"').replace("“", '"')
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
  background: radial-gradient(ellipse at 30% 20%, rgba(139,26,26,0.08) 0%, transparent 55%),
              radial-gradient(ellipse at 70% 80%, rgba(196,163,90,0.14) 0%, transparent 55%),
              var(--bg-page);
  page-break-after: always;
}}
.cover .ornament {{ color: var(--gold); letter-spacing: 8px; font-size: 14pt; margin-bottom: 14px; }}
.cover .vol {{ color: var(--gold-muted); font-size: 11pt; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 10px; }}
.cover h1 {{ font-size: 28pt; color: var(--blood-red); margin: 0 0 8px 0; font-weight: normal; }}
.cover .subtitle {{ font-size: 18pt; color: var(--ink); font-style: italic; margin-bottom: 12px; }}
.cover .arabic-sub {{ font-size: 16pt; color: var(--gold-muted); margin-bottom: 24px; }}
.cover .epigraph {{ font-style: italic; color: var(--ink-muted); font-size: 11.5pt; margin: 14px 0 32px 0; }}
.cover .author {{ font-size: 13pt; letter-spacing: 1.5px; text-transform: uppercase; color: var(--ink); }}
.cover .edition {{ font-size: 9.5pt; color: var(--gold-muted); margin-top: 12px; letter-spacing: 1px; }}
.toc-page {{ page-break-after: always; padding: 1cm 0; }}
.toc-page h2 {{ color: var(--blood-red); text-align: center; border-bottom: 1px solid var(--gold); padding-bottom: 8px; }}
.toc-page ol {{ line-height: 1.95; font-size: 10.5pt; }}
.toc-page a {{ color: var(--ink); text-decoration: none; }}
.chapter {{ page-break-before: always; }}
.chapter-ornament {{ text-align: center; color: var(--gold); letter-spacing: 6px; margin-bottom: 8px; }}
.chapter-title {{ color: var(--blood-red); text-align: center; font-size: 15.5pt; font-weight: normal; margin: 0 0 20px 0; border-bottom: 1px solid var(--gold); padding-bottom: 8px; }}
.subhead {{ color: var(--blood-red); font-size: 11.5pt; margin: 20px 0 8px 0; font-weight: bold; }}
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
  <div class="vol">Volume II</div>
  <h1>The Republic of Cells</h1>
  <div class="subtitle">State of War</div>
  <div class="arabic-sub" dir="rtl">جمهورية الخلايا — الجزء الثاني: حالة حرب</div>
  <div class="epigraph">“Nobody knows the whole story.”</div>
  <div class="author">Dr. Mohamed El Fadil, MD</div>
  <div class="edition">Book II · Clean Publishable English Edition · 2026</div>
</section>

<section class="toc-page">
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
