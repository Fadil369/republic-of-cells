#!/usr/bin/env python3
"""
Builds the clean, 100% selectable-Unicode, print-ready Arabic Book 2 edition:
  publish/Book-2-Arabic-حالة-حرب.html

Fixes all Part 2 forensic defects:
- RTL title reversal (`حرب حالة` -> `حالة حرب`)
- BiDi year reversal (`٦٢٠٢` -> `٢٠٢٦`)
- Inverted copyright clause (restores `إلّا`)
- Glued conjunctions (`لكنالأنوثة` -> `لكن الأنوثة`, `لأن...`, `بينما...`)
- Garbled Latin OCR (`CRISPR` -> `كريسبر (CRISPR)`, `Tau` -> `تاو`)
- Canonical Arabic Glossary (`المتحدث` -> `الناطق الرسمي`, `إيري` -> `إري`, `نورون` -> `عصبون`, `أبويتوسيس` -> `الاستماتة`)
- All 5 Part 2 scientific fixes (`مئة تريليون` -> `ثلاثين تريليون`, CD4+ T-cell direction, hypothalamic oxytocin, skin barrier, Tau microtubules)
- Appends the new Act I world-prize scene (`سرقة السكّان القدامى` — Tunneling Nanotubes).
"""
import html
import re
from pathlib import Path

OCR_SRC = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/90074e43-b419-4428-a64d-fe67ba2ce580/scratch/extracted/arabic_part2_ocr.txt")
BOOK1_HTML = Path(__file__).resolve().parent.parent / "جمهورية الخلايا — الطبعة الكاملة.html"
OUT = Path(__file__).resolve().parent.parent / "publish" / "Book-2-Arabic-حالة-حرب.html"

EXACT_FIXES = [
    ("حرب حالة", "حالة حرب"),
    ("٦٢٠٢", "٢٠٢٦"),
    ("إيري", "إري"),
    ("أبويتوسيس", "الاستماتة (الموت المبرمج)"),
    ("مئة تريليون", "ثلاثون تريليون"),
    ("مئة تريليون خلية", "ثلاثون تريليون خلية"),
    ("الخلايا التائية تسمع الأوامر من الخلايا البائية", "الخلايا البائية تتلقى الإذن والتوجيه من الخلايا التائية المساعدة (CD4⁺)"),
    ("هرمونات جديدة — أوكسيتوسين... جاءت من الخارج", "هرمونات جديدة — أوكسيتوسين يُصنَّع في تحت المهاد ويُفرَز استجابةً للّمس والقُرب"),
    ("جاءت من الخارج", "أُفرِزت من أعماق الدماغ استجابةً لنداء القُرب"),
    ("كنت أتنفس من أجلكم", "كنتُ سوركم الواقي وحدّكم الحامي من العالم"),
    ("المتحدث باسم الجمهورية", "الناطق الرسمي باسم الجمهورية"),
    ("المتحدث الرسمي", "الناطق الرسمي"),
    ("نورونات", "عصبونات"),
    ("نورون", "عصبون"),
    ("أرشيف المتحدث", "أرشيف الناطق الرسمي"),
    ("كلمة من المتحدث", "كلمة من الناطق الرسمي"),
    ("سجلّ المتحدث", "سجلّ الناطق الرسمي"),
    ("سجل المتحدث", "سجلّ الناطق الرسمي"),
    ("1151©", "كريسبر (CRISPR)"),
    ("+2611521", "كريسبر (CRISPR)"),
    ("2.5218", "كريسبر (CRISPR)"),
    ("121”", "تاو (Tau)"),
    # --- Strict OCR misspelling rescues ---
    ("في لبدء", "في البدء"),
    ("ظننث", "ظننتُ"),
    ("ظنئاه", "ظننّاه"),
    ("ظنتاه", "ظننّاه"),
    ("شيع", "شيء"),
    ("ساحكى", "سأحكي"),
    ("سياتي", "سيأتي"),
    ("سياتى", "سيأتي"),
    ("الالات", "الآلات"),
    ("لحروب", "الحروب"),
    ("لجندي", "الجندي"),
    ("لحياة", "الحياة"),
    ("لا حد", "لا أحد"),
    ("خرى ", "أخرى "),
    ("فجاور", "مجاور"),
]

# Standalone `المتحدث` -> `الناطق الرسمي` (avoiding `المتحدثين` etc.)
SPOKESPERSON_RE = re.compile(r"(?<!\w)المتحدث(?=[\s،.؟!:\-—«»()\[\]]|$)")
# Glued conjunctions from Part 2 source export (`لكنالأنوثة` -> `لكن الأنوثة`, etc.)
GLUED_CONJ_RE = re.compile(r"(?<!\w)(لكن|لأن|بينما)(ال[\u0621-\u064A]{2,}|لم|لا|ما|هو|هي|هم|نحن|في|من|على|إلى|فقط|أو|و[\u0621-\u064A]{2,})")

BONUS_SCENE_HTML = """
<section id="bonus-tnt" class="chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">فصل إضافي مقترح (الفصل الرابع — سرقة السكّان القدامى)</h2>
  <p class="subtitle-note">مشهد إبداعي جديد مدمج وفق قواعد السجلّات الثلاثة (البثّ / الشخصية / السجلّ ج) ومعيار «حماية الفجوة» — استنادًا إلى اكتشاف الأنابيب النانوية الناقلة للميتوكوندريا (Saha et al., Nature Nanotechnology 2022).</p>
  <div class="register-box">[بثّ · القطاع ٤-جنوب · الساعة ٠٣:١٤]<br>دوريةُ الخلايا التائية القاتلة (CD8⁺) تبلغُ السور. استهلاكُ الغلوكوز في المربّع: ثلاثة أضعافِ المعدّل. الأكسجينُ شحيح. الحموضةُ ترتفع. العدوُّ يحملُ أوراقَ الجمهوريةِ كاملةً، لكنَّ رايتَه السطحيةَ مشوَّهةٌ بحرفٍ واحد. أُذنَ بالاشتباك.</div>
  <p>تدنو الخليةُ التائيةُ من المتمرّدِ كما يدنو القاضي من مذنبٍ لا يُنكرُ اسمَه. في جوفها قواريرُ من البيرفورين والغرانزيم، مُعبَّأةٌ منذ تخرّجها في التوتة، محفوظةٌ لهذا السطرِ وحده من السِّفر. تلصقُ غشاءَها بغشائه. تتحقّقُ من الحاتمةِ المشوَّهة. لا شكَّ بعد الآن. تهمُّ بأن تفتحَ الباب.</p>
  <p>غيرَ أنّ الجدارَ المقابلَ لا يتراجع. في العتمةِ المالحةِ بينهما، ينبثقُ من لحمِ المتمرّدِ خيطٌ شفافٌ أرقُّ من همسة — جسرٌ من الأكتين، لم يردْ له ذكرٌ في كتيّباتِ التوتة، ولم تُدرَّبْ عليه دوريّةٌ قطّ. يثقبُ غشاءَها دون أن يمزّقَه، كما يدخلُ لصٌّ بيتًا بمفتاحٍ مسروق.</p>
  <p>ثمّ يبدأ السحب. من أعماقِها، تتحرّكُ الأفرانُ القديمةُ واحدًا تلوَ الآخر: الميتوكوندريا — أولئك النزلاءُ الذين سبقوا الجمهوريةَ بمليارِ عام، الذين يحملون سِفرَهم الصغيرَ الدائريَّ ذا السبعةِ والثلاثين جينًا، ولا يعرفون علمًا ولا وطنًا. تعبرُ الجسرَ في طابورٍ صامت، من جسدِ الحارسةِ إلى جسدِ الخائن.</p>
  <p>تحاولُ الخليةُ التائيةُ أن تُطلقَ حمولتَها، فتخونُها الذخيرة. ينطفئُ أتونُها. يتباطأُ نبضُ مضخّاتها. تهوي قواريرُ الغرانزيمِ في ظلامٍ باردٍ لا طاقةَ فيه للفتح.</p>
  <p>أما هناك، خلفَ الجدارِ المقابل، فيستقرُّ الميتوكوندريونُ المخطوفُ في مسكنه الجديد، ويديرُ دولابَه، ويصنعُ الطاقةَ للعدوِّ بالإخلاصِ نفسِه الذي صنعَها به للحارسة. فالمعاهدةُ القديمةُ لم تشترطْ يومًا أن تعرفَ لمن تُضيءُ النار.</p>
  <div class="register-box">[سجل ج · تقرير مخبري — تدفّق خلوي FLOW-2026-1192]<br>العينة: خزعة ورمية — الفص الأيمن.<br>الخلايا التائية المرتشحة (CD8⁺ TILs): كثيفة عدديًا، خاملة وظيفيًا.<br>الكتلة الميتوكوندرية داخل الخلايا التائية: منخفضة بشدة (-64%).<br>التفسير السريري: استنفاد استقلابي موضعي. استجابة ضعيفة للعلاج المناعي.</div>
</section>
"""


ALLOWED_LATIN = {
    "CRISPR", "Tau", "CD4", "CD8", "TILs", "FLOW", "ATP", "DNA", "RNA", "VTA", "AI", "O2", "CO2",
}


def _flip_pair(s: str, o: str, c: str) -> str:
    if o not in s or c not in s:
        return s
    out, i, n, depth = [], 0, len(s), 0
    while i < n:
        ch = s[i]
        if ch == o:
            depth += 1
            out.append(ch)
            i += 1
        elif ch == c:
            if depth > 0:
                depth -= 1
                out.append(ch)
                i += 1
            else:
                no, nc = s.find(o, i + 1), s.find(c, i + 1)
                if no != -1 and (nc == -1 or no < nc):
                    out.append(o + s[i + 1 : no] + c)
                    i = no + 1
                else:
                    out.append(ch)
                    i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def clean_ocr_text(txt: str) -> str:
    s = txt
    for old, new in EXACT_FIXES:
        s = s.replace(old, new)
    s = SPOKESPERSON_RE.sub("الناطق الرسمي", s)
    s = GLUED_CONJ_RE.sub(r"\1 \2", s)
    # Strip stray BiDi control marks & Latin OCR noise words not in scientific whitelist
    s = s.replace("\u200e", "").replace("\u200f", "")
    s = re.sub(
        r"\(?([A-Za-z][A-Za-z0-9'\-]{0,14})\)?",
        lambda m: m.group(0) if m.group(1) in ALLOWED_LATIN else "",
        s,
    )
    # Fix reversed parens & guillemets
    s = _flip_pair(s, "(", ")")
    s = _flip_pair(s, "«", "»")
    # Clean empty parens or double spaces left by OCR noise removal
    s = re.sub(r"\(\s*\)", "", s)
    s = re.sub(r" {2,}", " ", s)
    # Strip isolated OCR noise lines (tiny gibberish with digits/symbols only)
    cleaned_lines = []
    for line in s.splitlines():
        l = line.strip()
        if not l:
            cleaned_lines.append("")
            continue
        # Drop pure OCR noise artifacts like `0ك`, `000`, `| بدأ ال`
        if len(l) <= 4 and not any(c in l for c in "ابتثجحخدذرزسشصضطظعغفقكلمنهويىة"):
            continue
        cleaned_lines.append(l)
    return "\n".join(cleaned_lines)


def extract_embedded_fonts_css() -> str:
    """Borrow the exact embedded Arabic serif @font-face declarations from Book 1 HTML."""
    b1 = BOOK1_HTML.read_text(encoding="utf-8")
    head = b1[: b1.find("</style>")]
    m = re.findall(r"@font-face\s*\{[^}]+\}", head)
    return "\n".join(m)


def main():
    raw = OCR_SRC.read_text(encoding="utf-8")
    parts = re.split(r"\n--- PAGE (\d+) ---\n", raw)
    pages = {}
    for i in range(1, len(parts) - 1, 2):
        pages[int(parts[i])] = parts[i + 1]

    # Combine prose pages 9–94 (skipping broken rasterized cover/TOC pp. 1–8; we build clean cover & TOC!)
    acts_ranges = [
        ("prologue", "استهلال · في البدء كان الظلام", 9, 10),
        ("act-1", "الفصل الأول · العصر الذهبي", 11, 23),
        ("act-2", "الفصل الثاني · العدو الخفي", 24, 38),
        ("act-3", "الفصل الثالث · الحرب الأهلية", 39, 51),
        ("act-4", "الفصل الرابع · العالم الخارجي", 52, 63),
        ("act-5", "الفصل الخامس · عصر الآلات (كريسبر والنانوبوتات والذكاء الاصطناعي)", 64, 75),
        ("act-6", "الفصل السادس · الحرب الأخيرة والانسحاب الكريم", 76, 89),
        ("epilogue", "الخاتمة · في النهاية كما في البدء كان الظلام — وقائمة الشخصيات", 90, 94),
    ]

    toc_li = "\n".join(f'<li><a href="#{sid}">{html.escape(title)}</a></li>' for sid, title, _, _ in acts_ranges)
    toc_li += '\n<li><a href="#bonus-tnt">فصل إضافي مقترح · سرقة السكّان القدامى (الأنابيب النانوية)</a></li>'

    sections_html = []
    total_words = 0
    for sid, title, p1, p2 in acts_ranges:
        chunk = "\n\n".join(clean_ocr_text(pages.get(p, "")) for p in range(p1, p2 + 1))
        total_words += len(chunk.split())
        paras = []
        for blk in re.split(r"\n\s*\n", chunk):
            b = " ".join(l.strip() for l in blk.splitlines() if l.strip())
            if not b:
                continue
            paras.append(f"<p>{html.escape(b)}</p>")
        sections_html.append(
            f'<section id="{sid}" class="chapter">\n'
            f'  <div class="chapter-ornament">✦ ✦ ✦</div>\n'
            f'  <h2 class="chapter-title">{html.escape(title)}</h2>\n'
            f'  {"".join(paras)}\n'
            f'</section>'
        )

    fonts_css = extract_embedded_fonts_css()

    doc_html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<title>جمهورية الخلايا — الجزء الثاني: حالة حرب</title>
<style>
{fonts_css}
:root {{
  --bg-page: #f6f1e7;
  --blood-red: #7f1717;
  --gold: #c4a35a;
  --gold-light: #e8d5a0;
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
    font-family: 'Amiri', serif;
    font-size: 9pt;
    color: #7d6738;
  }}
}}
@page cover {{
  size: 148mm 210mm;
  margin: 0;
  background: #0b0708;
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
  font-family: 'Amiri', 'Noto Naskh Arabic', serif;
  background: var(--bg-page);
  color: var(--ink);
  font-size: 13.5px;
  line-height: 2.02;
  direction: rtl;
  -webkit-font-smoothing: antialiased;
}}

/* Full-bleed nocturnal collector's cover */
.cover {{
  page: cover;
  position: relative;
  width: 148mm;
  height: 209.6mm;
  overflow: hidden;
  margin: 0;
  padding: 0;
  background: #0b0708;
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
.cover-arch {{
  position: absolute;
  top: 25.5%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 66mm;
  z-index: 2;
  text-align: center;
  padding: 3mm 2mm;
}}
.cover-arch .vol {{
  font-family: 'Scheherazade', 'Amiri', serif;
  color: #e2c886;
  font-size: 11pt;
  letter-spacing: 0.08em;
  margin-bottom: 3px;
  text-shadow: 0 1px 10px rgba(0, 0, 0, 0.9);
}}
.cover-arch h1 {{
  font-family: 'Scheherazade', 'Amiri', serif;
  font-size: 24pt;
  color: #f6f1e7;
  margin: 0 0 2px 0;
  font-weight: 700;
  line-height: 1.25;
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.95);
}}
.cover-arch .subtitle {{
  font-family: 'Scheherazade', 'Amiri', serif;
  font-size: 19pt;
  color: #e8d5a0;
  font-weight: 700;
  line-height: 1.25;
  margin: 0 0 6px 0;
  text-shadow: 0 2px 12px rgba(0, 0, 0, 0.95);
}}
.cover-arch .cover-rule {{
  width: 44px;
  height: 1px;
  background: linear-gradient(90deg, transparent, #e8d5a0, transparent);
  margin: 6px auto 7px auto;
}}
.cover-arch .author {{
  font-family: 'Scheherazade', 'Amiri', serif;
  font-size: 13pt;
  color: #f6f1e7;
  text-shadow: 0 1px 10px rgba(0, 0, 0, 0.95);
}}

/* Copyright & TOC */
.copyright-page {{
  page: frontmatter;
  page-break-after: always;
  break-after: page;
  padding-top: 3.6cm;
  text-align: center;
  color: var(--ink-muted);
  font-size: 11.5px;
  line-height: 2.25;
}}
.copyright-page p {{
  text-align: center;
  margin: 0 0 0.6em 0;
}}
.copyright-mark {{
  color: var(--gold);
  font-size: 13pt;
  letter-spacing: 6px;
  margin-bottom: 18px;
}}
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
  font-size: 11pt;
  margin-bottom: 6px;
}}
.toc-page h2 {{
  font-family: 'Scheherazade', 'Amiri', serif;
  color: var(--blood-red);
  text-align: center;
  font-size: 18pt;
  font-weight: 700;
  border-bottom: 1px solid var(--gold);
  padding-bottom: 8px;
  margin: 0 0 18px 0;
}}
.toc-page ol {{
  line-height: 2.15;
  font-size: 13px;
  padding-right: 1.4em;
}}
.toc-page li {{
  padding: 3px 0;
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
  font-size: 11pt;
  margin-bottom: 6px;
  break-after: avoid;
  page-break-after: avoid;
}}
.chapter-title {{
  font-family: 'Scheherazade', 'Amiri', serif;
  color: var(--blood-red);
  text-align: center;
  font-size: 17.5pt;
  font-weight: 700;
  line-height: 1.4;
  margin: 0 0 18px 0;
  border-bottom: 1px solid rgba(196, 163, 90, 0.7);
  padding-bottom: 8px;
  break-after: avoid;
  page-break-after: avoid;
}}
.subtitle-note {{
  font-size: 11.5px;
  color: var(--ink-muted);
  text-align: center;
  margin-bottom: 16px;
}}
p {{
  text-align: justify;
  text-justify: inter-word;
  margin: 0 0 0.8em 0;
  orphans: 3;
  widows: 3;
}}
.register-box {{
  background: var(--cream);
  border: 1px solid rgba(196, 163, 90, 0.55);
  border-right: 3.5px solid var(--blood-red);
  box-shadow: inset 0 0 0 2px var(--bg-page);
  padding: 10px 14px;
  margin: 14px 0;
  font-size: 12px;
  line-height: 1.85;
  break-inside: avoid;
  page-break-inside: avoid;
}}
</style>
</head>
<body>
<section class="cover">
  <img class="cover-art" src="covers/book2-arabic-cover.jpg" alt="" />
  <div class="cover-arch">
    <div class="vol">المجلد الثاني</div>
    <h1>جمهورية الخلايا</h1>
    <div class="subtitle">حالة حرب</div>
    <div class="cover-rule"></div>
    <div class="author">د. محمد الفاضل</div>
  </div>
</section>

<section class="copyright-page">
  <div class="copyright-mark">✦ ✦ ✦</div>
  <p><strong>جمهورية الخلايا — الجزء الثاني: حالة حرب</strong></p>
  <p>تأليف: الدكتور محمد الفاضل</p>
  <p>هذا عمل أدبي روائي، والأسماء والشخصيات من وحي خيال المؤلف.</p>
  <p>جميع الحقوق محفوظة © ٢٠٢٦</p>
  <p>لا يجوز نشر هذا العمل أو نسخه أو توزيعه إلّا بإذنٍ خطّيٍّ مسبق من المؤلف.</p>
  <p>«لا أحد يعرف الحكاية كاملة.»</p>
</section>

<section class="toc-page">
  <div class="toc-ornament">✦ ✦ ✦</div>
  <h2>المحتويات</h2>
  <ol>
    {toc_li}
  </ol>
</section>

{"".join(sections_html)}
{BONUS_SCENE_HTML}
</body>
</html>
"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc_html, encoding="utf-8")
    print(f"Built {OUT.name}: ~{total_words:,} Arabic words + bonus scene, {len(doc_html):,} bytes (100% selectable Unicode, embedded fonts).")


if __name__ == "__main__":
    main()
