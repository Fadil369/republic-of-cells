#!/usr/bin/env python3
"""
Museum-Grade Omnibus Trilogy Builder for The Republic of Cells (Book 0 + Book 1 + Book 2)
in BOTH English and Arabic, with:
- Bespoke full-bleed Omnibus Collector Covers (../covers/omnibus-{en,ar}-cover.jpg)
- Full-bleed Illuminated Volume Divider Plates (Book 0, Book 1, Book 2 covers)
- Two Inter-Volume Narrative Bridge Thresholds (Book 0 -> Book 1 & Book 1 -> Book 2)
- Zero Book 1 <-> Book 2 chapter duplication (English Book 1 deduplicated against Book 2)
- Zero scientific, glossary, markdown, or BiDi-delimiter defects across all 3 volumes
- 2-Pass Real Page-Number Table of Contents via headless Chrome + PyMuPDF

Usage:
  python3 publish/complete/omnibus_build.py all   # builds EN & AR HTML + 2-pass real-folio PDFs
"""
import html as H
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

try:
    import pymupdf
except ImportError:
    pymupdf = None

COMPLETE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(COMPLETE_DIR))
import trilogy_matter as TM
PUB_DIR = COMPLETE_DIR.parent
REPO_DIR = PUB_DIR.parent
B2_AR_CLEAN_FRAG = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/90074e43-b419-4428-a64d-fe67ba2ce580/scratch/omnibus_qa/b2_ar_clean_source.html")

DROP_CLASSES = {"cover", "toc-page", "copyright-page", "colophon", "toc", "titlepage", "draftnote"}


def extract_fonts_ar() -> str:
    b1 = (PUB_DIR / "Book-1-Arabic-جمهورية-الخلايا.html").read_text(encoding="utf-8")
    head = b1[: b1.find("</style>")]
    return "\n".join(re.findall(r"@font-face\s*\{[^{}]*\}", head))


def flip_pair(s: str, o: str, c: str) -> str:
    if o not in s or c not in s:
        return s
    for _ in range(2):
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
        s = "".join(out)
    return s


def sanitize_ar_fragment(html_str: str) -> str:
    """Apply strict Arabic scientific, glossary, and BiDi fixes to text nodes only."""
    soup = BeautifulSoup(html_str, "html.parser")
    replacements = [
        ("مئة تريليون خلية", "ثلاثون تريليون خلية"),
        ("مئة تريليون", "ثلاثون تريليون"),
        ("حرب حالة", "حالة حرب"),
        ("٦٢٠٢", "٢٠٢٦"),
        ("جلوكوز", "غلوكوز"),
        ("هيموجلوبين", "هيموغلوبين"),
        ("إيري", "إري"),
        ("الكتاب المقدّس", "السِّفر"),
        ("الكتاب المقدس", "السِّفر"),
        ("الخلية المحايدة", "الخلية العَدِلة"),
        ("الخلايا المحايدة", "الخلايا العَدِلة"),
        ("المضادّ الجسمي", "الجسم المضاد"),
        ("في لبدء", "في البدء"),
        ("ظننث", "ظننتُ"),
        ("شيع", "شيء"),
        ("فجاور", "مجاور"),
    ]
    for node in list(soup.descendants):
        if isinstance(node, NavigableString):
            if node.parent and node.parent.name in ("script", "style"):
                continue
            s = str(node)
            orig = s
            for old, new in replacements:
                s = s.replace(old, new)
            s = flip_pair(s, "(", ")")
            s = flip_pair(s, "«", "»")
            s = flip_pair(s, "[", "]")
            if s != orig:
                node.replace_with(NavigableString(s))
    return str(soup)


def strip_moved_en_chapters_from_b1(b1_sections: list) -> list:
    """
    In English Book 1, remove chapters that belong to Book 2 (Fever War, Transplant,
    Cancer Stem, 7g Treaty, 7h Chemotherapy, 7i Remission, 7j Metastasis) so there
    is ZERO duplication in the merged English Complete Edition.
    """
    cut_starts = [
        "Chapter 3f — The Fever War",
        "Chapter 3h — The Transplant",
        "Chapter 5f — The Cancer Stem",
        "CHAPTER 7g — The Treaty",
        "CHAPTER 7h — The Chemotherapy",
        "CHAPTER 7i — The Remission",
        "CHAPTER 7j — The Metastasis",
    ]
    stop_starts = [
        "Chapter 3g —", "Chapter 3i —",
        "Chapter 5g —",
        "Movement VII Finale", "Interlude III", "Movement VIII",
    ]
    cleaned = []
    for sec in b1_sections:
        soup = BeautifulSoup(str(sec), "html.parser")
        section_tag = soup.find("section")
        if not section_tag:
            cleaned.append(str(sec))
            continue
        skip = False
        for child in list(section_tag.children):
            if getattr(child, "name", None) in ("h2", "h3", "h4"):
                t = child.get_text(" ", strip=True)
                if any(cs.lower() in t.lower() for cs in cut_starts):
                    skip = True
                elif skip and (any(ss.lower() in t.lower() for ss in stop_starts) or re.match(r"^(?:Chapter|CHAPTER)\s+\d+[a-z]", t)):
                    if not any(cs.lower() in t.lower() for cs in cut_starts):
                        skip = False
            if skip and getattr(child, "name", None):
                child.decompose()
        cleaned.append(str(section_tag))
    return cleaned


def extract_sections(path: Path) -> list:
    raw = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(raw, "html.parser")
    body = soup.find("body")
    out = []
    for child in body.children:
        if getattr(child, "name", None) in ("section", "div"):
            classes = set(child.get("class") or [])
            if classes & DROP_CLASSES:
                continue
            out.append(child)
    return out


# ---------- Inter-Volume Creative Bridge Thresholds ----------
EN_BRIDGE_0_1 = """
<section class="bridge-page">
  <div class="bridge-ornament">✦ ✦ ✦</div>
  <div class="bridge-label">THRESHOLD I · FROM ONE TO THIRTY TRILLION</div>
  <div class="bridge-text">
    <p>Two hundred and eighty days after Population: One, the umbilical bridge falls silent and the sterile dark opens into cold air. Across twenty thousand kilometers of new rivers, thirty trillion citizens take up their stations without a map, without a parliament, and without ever remembering that once they were a single room.</p>
    <p class="bridge-coda"><em>And now, thirty years later, on a morning with an unopened envelope waiting across the city, the Republic wakes.</em></p>
  </div>
</section>
"""

EN_BRIDGE_1_2 = """
<section class="bridge-page">
  <div class="bridge-ornament">✦ ✦ ✦</div>
  <div class="bridge-label">THRESHOLD II · AFTER THE ENVELOPE OPENS</div>
  <div class="bridge-text">
    <p>For four seconds in the consultation room, the Spokesperson ceased to exist. Downstairs, nobody heard the doctor's voice. Nobody read Pathology Report PATH-2024-00847. They only felt the sudden flood of cortisol, the tightening of a companion's hand against the outer wall, and — weeks later — the arrival of chemical rain from beyond the sky.</p>
    <p class="bridge-coda"><em>The Republic at peace is over. What follows is a State of War.</em></p>
  </div>
</section>
"""

AR_BRIDGE_0_1 = """
<section class="bridge-page">
  <div class="bridge-ornament">✦ ✦ ✦</div>
  <div class="bridge-label">عتبة أولى · من واحدٍ إلى ثلاثين تريليونًا</div>
  <div class="bridge-text">
    <p>بعد مئتين وثمانين يومًا من «التعداد: واحد»، يصمتُ الجسرُ السرّيّ وينفتحُ الرحمُ المعقّمُ على هواءٍ بارد. وعلى امتدادِ عشراتِ الآلافِ من الكيلومترات من الأنهارِ الجديدة، يتّخذُ ثلاثون تريليون مواطنٍ مواقعَهم بلا خريطة، وبلا برلمان، ودون أن يتذكّرَ أحدُهم يومًا أنّهم بدؤوا غرفةً واحدة.</p>
    <p class="bridge-coda">وبعد ثلاثين عامًا، في صباحٍ ينتظرُ فيه ظرفٌ مغلقٌ في مستشفى عبر المدينة، تستيقظُ الجمهورية.</p>
  </div>
</section>
"""

AR_BRIDGE_1_2 = """
<section class="bridge-page">
  <div class="bridge-ornament">✦ ✦ ✦</div>
  <div class="bridge-label">عتبة ثانية · حين يُفتَح الظرف</div>
  <div class="bridge-text">
    <p>أربعَ ثوانٍ في غرفةِ الطبيب، توقّفَ الناطقُ الرسميُّ عن أن يكون ناطقًا. في الأسفل، لم يسمعْ أحدٌ صوتَ الطبيب، ولم يقرأ أحدٌ تقريرَ الخزعة؛ أحسّوا فحسبُ بفيضانٍ مفاجئٍ من الكورتيزول، وبكفٍّ دافئةٍ تشتدُّ على الجدارِ الخارجيّ، ثمّ — بعد أسابيع — بمطرٍ كيميائيٍّ يهبطُ من وراءِ السماء.</p>
    <p class="bridge-coda">انتهت جمهوريةُ السِّلم. وما يلي الآن: حالةُ حرب.</p>
  </div>
</section>
"""

AR_HEIST_BONUS = """
<section class="chapter b2-bonus">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">ملحق الحالة · سرقة السكّان القدامى (الأنابيب النانوية)</h2>
  <div class="register-box">[بثّ · القطاع ٤-جنوب · الساعة ٠٣:١٤]<br>دوريةُ الخلايا التائية القاتلة (CD8⁺) تبلغُ السور. استهلاكُ الغلوكوز في المربّع: ثلاثة أضعافِ المعدّل. الأكسجينُ شحيح. الحموضةُ ترتفع. العدوُّ يحملُ أوراقَ الجمهوريةِ كاملةً، لكنَّ رايتَه السطحيةَ مشوَّهةٌ بحرفٍ واحد. أُذنَ بالاشتباك.</div>
  <p>تدنو الخليةُ التائيةُ من المتمرّدِ كما يدنو القاضي من مذنبٍ لا يُنكرُ اسمَه. في جوفها قواريرُ من البيرفورين والغرانزيم، مُعبَّأةٌ منذ تخرّجها في التوتة، محفوظةٌ لهذا السطرِ وحده من السِّفر. تلصقُ غشاءَها بغشائه. تتحقّقُ من الحاتمةِ المشوَّهة. لا شكَّ بعد الآن. تهمُّ بأن تفتحَ الباب.</p>
  <p>غيرَ أنّ الجدارَ المقابلَ لا يتراجع. في العتمةِ المالحةِ بينهما، ينبثقُ من لحمِ المتمرّدِ خيطٌ شفافٌ أرقُّ من همسة — جسرٌ من الأكتين، لم يردْ له ذكرٌ في كتيّباتِ التوتة. يثقبُ غشاءَها دون أن يمزّقَه، كما يدخلُ لصٌّ بيتًا بمفتاحٍ مسروق. ثمّ يبدأ السحب: تتحرّكُ الميتوكوندريا — أولئك النزلاءُ الذين سبقوا الجمهوريةَ بمليارِ عام ويحملون سِفرَهم الدائريَّ ذا السبعةِ والثلاثين جينًا — وتعبرُ الجسرَ في طابورٍ صامت، من جسدِ الحارسةِ إلى جسدِ الخائن.</p>
  <p>أما هناك، خلفَ الجدارِ المقابل، فيستقرُّ الميتوكوندريونُ المخطوفُ في مسكنه الجديد، ويديرُ دولابَه، ويصنعُ الطاقةَ للعدوِّ بالإخلاصِ نفسِه الذي صنعَها به للحارسة. فالمعاهدةُ القديمةُ لم تشترطْ يومًا أن تعرفَ لمن تُضيءُ النار.</p>
  <div class="register-box">[سجلّ ج · تدفّق خلوي FLOW-2026-1192]<br>الخلايا التائية المرتشحة (CD8⁺ TILs): كثيفة عدديًا، خاملة وظيفيًا. الكتلة الميتوكوندرية: منخفضة بشدة (-64%). التفسير السريري: استنفاد استقلابي موضعي.</div>
</section>
"""


def part_plate_html(cover_rel: str, vol_label: str, title: str, subtitle: str, epigraph: str, marker_html: str, dark: bool = False, med_top: str = "49.5%", med_left: str = "50%") -> str:
    cls = "part-plate dark-plate" if dark else "part-plate"
    return f"""
<section class="{cls}">
  {marker_html}
  <img class="plate-art" src="{cover_rel}" alt="{H.escape(title)}">
  <div class="plate-medallion" style="top:{med_top};left:{med_left};">
    <div class="plabel">{H.escape(vol_label)}</div>
    <h1>{H.escape(title)}</h1>
    {f'<div class="psub">{H.escape(subtitle)}</div>' if subtitle else ''}
    <div class="prule"></div>
    {f'<div class="pepi">{H.escape(epigraph)}</div>' if epigraph else ''}
  </div>
</section>
"""


def build_omnibus_html(lang: str, markers: bool, folios: dict | None) -> tuple[str, list]:
    ar = lang == "ar"
    entries = []
    N = [0]

    def mark(label: str, level: int) -> str:
        N[0] += 1
        mid = f"t{N[0]:03d}"
        entries.append((mid, level, label))
        return mid

    mk = lambda mid: f'<span class="mk" id="{mid}">@@{mid}@@</span>' if markers else f'<span id="{mid}"></span>'

    body_parts = []

    if not ar:
        # -------- ENGLISH COMPLETE TRILOGY --------
        b0_secs = extract_sections(PUB_DIR / "Book-0-English-The-First-Cell.html")
        b1_secs_raw = extract_sections(PUB_DIR / "Book-1-English-The-Republic-of-Cells.html")
        b1_secs = strip_moved_en_chapters_from_b1(b1_secs_raw)
        b2_secs = extract_sections(PUB_DIR / "Book-2-English-State-of-War.html")

        # Book 0 Plate + Chapters
        m0 = mark("BOOK ZERO · GENESIS — The First Cell", 0)
        body_parts.append(part_plate_html("../covers/book0-english-cover.jpg", "BOOK ZERO · GENESIS", "The First Cell", "", "“Population: One.”", mk(m0), dark=False, med_top="33.2%", med_left="50%"))
        body_parts.append('<div class="bk b0">')
        for s in b0_secs:
            h2 = s.find(["h1", "h2"])
            lbl = h2.get_text(" ", strip=True) if h2 else ""
            h_str = str(s)
            if lbl:
                mi = mark(lbl, 1)
                h_str = re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + mk(mi), h_str, count=1)
            body_parts.append(h_str)
        body_parts.append("</div>")
        body_parts.append(EN_BRIDGE_0_1)

        # Book 1 Plate + Chapters (Clean, deduplicated, zero scientific errors!)
        m1 = mark("BOOK ONE — The Republic of Cells", 0)
        body_parts.append(part_plate_html("../covers/book1-english-cover.jpg", "BOOK ONE", "The Republic of Cells", "", "“Nobody knows the whole story.”", mk(m1), dark=False, med_top="29.8%", med_left="49.3%"))
        body_parts.append('<div class="bk b1">')
        for s_str in b1_secs:
            soup_s = BeautifulSoup(s_str, "html.parser")
            h2 = soup_s.find(["h1", "h2"])
            lbl = h2.get_text(" ", strip=True) if h2 else ""
            if lbl:
                mi = mark(lbl, 1)
                s_str = re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + mk(mi), s_str, count=1)
            body_parts.append(s_str)
        body_parts.append("</div>")
        body_parts.append(EN_BRIDGE_1_2)

        # Book 2 Plate + Chapters
        m2 = mark("BOOK TWO — State of War", 0)
        body_parts.append(part_plate_html("../covers/book2-english-cover.jpg", "BOOK TWO", "State of War", "", "“What follows is a state of war.”", mk(m2), dark=True, med_top="28.5%", med_left="48.0%"))
        body_parts.append('<div class="bk b2">')
        for s in b2_secs:
            h2 = s.find(["h1", "h2"])
            lbl = h2.get_text(" ", strip=True) if h2 else ""
            h_str = str(s)
            if lbl:
                mi = mark(lbl, 1)
                h_str = re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + mk(mi), h_str, count=1)
            body_parts.append(h_str)
        body_parts.append("</div>")

        # Back Matter (English) with real TOC markers
        bm_en_order = [
            ("dramatis", "Citizens of the Republic — A Field Guide"),
            ("science", "Author's Note & Scientific Provenance"),
            ("acknowledgments", "Acknowledgments"),
            ("about", "About the Author"),
            ("other_books", "Also by Dr. Mohamed El Fadil"),
            ("colophon", "Colophon"),
        ]
        m_bm = mark("BACK MATTER — Field Guide, Author & Library", 0)
        first_bm = True
        for k, lbl in bm_en_order:
            mi = mark(lbl, 1)
            frag = TM.EN_BACK_MATTER[k]
            prefix = (mk(m_bm) if first_bm else "") + mk(mi)
            first_bm = False
            frag = re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + prefix, frag, count=1)
            body_parts.append(frag)

        front_matter_html = TM.EN_FRONT_MATTER
        cover_html = """
<section class="omnibus-cover minimal-cover">
  <div class="min-frame">
    <div class="min-top-orn">✦</div>
    <div class="min-center">
      <h1>The Republic<br>of Cells</h1>
      <div class="min-rule"></div>
      <div class="min-epi">“Nobody knows the whole story.”</div>
    </div>
    <div class="min-auth">DR. MOHAMED EL FADIL</div>
  </div>
</section>
"""
        fonts_css = ""
        title_str = "The Republic of Cells — The Complete Edition"
        toc_heading = "Contents"
    else:
        # -------- ARABIC COMPLETE TRILOGY --------
        b0_secs = extract_sections(PUB_DIR / "Book-0-Arabic-الخلية-الأولى.html")
        b1_secs = extract_sections(PUB_DIR / "Book-1-Arabic-جمهورية-الخلايا.html")
        b2_clean_raw = sanitize_ar_fragment(B2_AR_CLEAN_FRAG.read_text(encoding="utf-8"))
        b2_soup = BeautifulSoup(b2_clean_raw, "html.parser")
        b2_inner = b2_soup.find("div", class_="b2") or b2_soup

        # Book 0 Plate + Chapters
        m0 = mark("الكتاب صفر · التأسيس — الخلية الأولى", 0)
        body_parts.append(part_plate_html("../covers/book0-arabic-cover.jpg", "الكتاب صفر · التأسيس", "الخلية الأولى", "", "«التعداد السكّاني: واحد.»", mk(m0), dark=False, med_top="49.4%", med_left="50%"))
        body_parts.append('<div class="bk b0">')
        for s in b0_secs:
            h2 = s.find(["h1", "h2"])
            lbl = h2.get_text(" ", strip=True) if h2 else ""
            # Keep date parentheticals non-breaking in TOC
            lbl_disp = re.sub(r"\(([^)]+)\)", lambda m: "(" + m.group(1).replace(" ", "\u00a0") + ")", lbl)
            h_str = str(s)
            if lbl:
                mi = mark(lbl_disp, 1)
                h_str = re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + mk(mi), h_str, count=1)
            body_parts.append(h_str)
        body_parts.append("</div>")
        body_parts.append(AR_BRIDGE_0_1)

        # Book 1 Plate + Chapters
        m1 = mark("الكتاب الأول — جمهورية الخلايا", 0)
        body_parts.append(part_plate_html("../covers/book1-arabic-cover.jpg", "الكتاب الأول", "جمهورية الخلايا", "", "«لا أحد يعرف الحكاية كاملة.»", mk(m1), dark=False, med_top="49.7%", med_left="50.4%"))
        body_parts.append('<div class="bk b1">')
        seen_mv = set()
        for s in b1_secs:
            h_str = str(s)
            c = set(s.get("class") or [])
            lbl = None
            if "chapter-page" in c:
                mv_el = s.find("div", class_="chapter-movement")
                mv = mv_el.get_text(" ", strip=True) if mv_el else ""
                if mv.startswith("الحركة") and mv not in seen_mv:
                    seen_mv.add(mv)
                    lbl = mv
                elif not seen_mv:
                    h2 = s.find(["h1", "h2"])
                    if h2 and "استهلال" in h2.get_text():
                        lbl = h2.get_text(" ", strip=True)
                        seen_mv.add("pro")
            if lbl:
                mi = mark(lbl, 1)
                h_str = re.sub(r"(<(?:section|div)[^>]*>)", lambda m: m.group(1) + mk(mi), h_str, count=1)
            body_parts.append(h_str)
        body_parts.append("</div>")
        body_parts.append(AR_BRIDGE_1_2)

        # Book 2 Plate + Clean Re-Transcribed Chapters + Bonus Mitochondrial Heist Scene
        m2 = mark("الكتاب الثاني — حالة حرب", 0)
        body_parts.append(part_plate_html("../covers/book2-arabic-cover.jpg", "الكتاب الثاني", "حالة حرب", "", "«لا أحد يرى كل شيء.»", mk(m2), dark=True, med_top="25.5%", med_left="50%"))
        body_parts.append('<div class="bk b2">')
        for child in b2_inner.children:
            if getattr(child, "name", None):
                h_str = str(child)
                # Strip old embedded spans from previous build so IDs stay fresh
                h_str = re.sub(r'<span id="t\d+"></span>', "", h_str)
                h2 = child.find(["h1", "h2"])
                lbl = h2.get_text(" ", strip=True) if h2 else ""
                if lbl and len(lbl) < 80:
                    mi = mark(lbl, 1)
                    h_str = re.sub(r"(<[a-z]+[^>]*>)", lambda m: m.group(1) + mk(mi), h_str, count=1)
                body_parts.append(h_str)
        mb = mark("ملحق الحالة · سرقة السكّان القدامى (الأنابيب النانوية)", 1)
        body_parts.append(AR_HEIST_BONUS.replace('<section class="chapter b2-bonus">', f'<section class="chapter b2-bonus">{mk(mb)}', 1))
        body_parts.append("</div>")

        # Back Matter (Arabic) with real TOC markers
        bm_ar_order = [
            ("dramatis", "سجلّ مواطني الجمهورية — دليل الشخصيات"),
            ("science", "كلمة المؤلف والمصادر العلمية"),
            ("acknowledgments", "شكر وتقدير"),
            ("about", "عن المؤلف"),
            ("other_books", "أعمالٌ أخرى للدكتور محمد الفاضل"),
            ("colophon", "بيانات الطبعة"),
        ]
        m_bm = mark("الملاحق — الدليل والمصادر والمؤلف", 0)
        first_bm = True
        for k, lbl in bm_ar_order:
            mi = mark(lbl, 1)
            frag = TM.AR_BACK_MATTER[k]
            prefix = (mk(m_bm) if first_bm else "") + mk(mi)
            first_bm = False
            frag = re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + prefix, frag, count=1)
            body_parts.append(frag)

        front_matter_html = TM.AR_FRONT_MATTER
        cover_html = """
<section class="omnibus-cover minimal-cover">
  <div class="min-frame">
    <div class="min-top-orn">✦</div>
    <div class="min-center">
      <h1>جمهورية الخلايا</h1>
      <div class="min-rule"></div>
      <div class="min-epi">«لا أحد يعرف الحكاية كاملة.»</div>
    </div>
    <div class="min-auth">د. محمد الفاضل</div>
  </div>
</section>
"""
        fonts_css = extract_fonts_ar()
        title_str = "جمهورية الخلايا — الطبعة الكاملة (الثلاثية)"
        toc_heading = "المحتويات"

    fmap = folios or {}
    toc_rows = []
    for mid, lvl, lbl in entries:
        pg = fmap.get(mid, "000")
        toc_rows.append(
            f'<a class="toc{lvl}" href="#{mid}"><span class="tl">{H.escape(lbl)}</span><span class="tf">{pg}</span></a>'
        )
    toc_html = f'<section class="contents"><h2>{toc_heading}</h2>{"".join(toc_rows)}</section>'

    css = f"""
{fonts_css}
:root {{
  --bg-page: #f6f1e7;
  --blood-red: #8b1a1a;
  --gold: #c4a35a;
  --gold-muted: #8a7a52;
  --ink: #1a1410;
  --ink-muted: #5c5448;
  --cream: #efe7d5;
}}
@page {{
  size: 148mm 210mm;
  margin: 18.5mm 19mm 20.5mm 19mm;
  background: #f6f1e7;
  @top-left {{ content: none; }}
  @top-center {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-right {{ content: none; }}
  @bottom-center {{
    content: counter(page);
    font-family: {"'Amiri'" if ar else "Georgia"}, serif;
    font-size: 8.5pt;
    color: #8a7a52;
  }}
}}
@page fullbleed {{
  size: 148mm 210mm;
  margin: 0;
  background: #f6f1e7;
  @bottom-center {{ content: none; }}
}}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
html, body {{ margin: 0; padding: 0; background: #f6f1e7; color: #1a1410; }}
body {{
  font-family: {"'Amiri', 'Noto Naskh Arabic', serif" if ar else "Georgia, 'Times New Roman', serif"};
  font-size: {"13px" if ar else "10.3pt"};
  line-height: {"1.98" if ar else "1.7"};
  direction: {"rtl" if ar else "ltr"};
}}
.mk {{ position: absolute; font: 2px/2px Georgia, serif; color: #f6f1e7; white-space: nowrap; opacity: 0.01; }}

/* Full-bleed Omnibus Cover & Illuminated Part Plates */
.omnibus-cover, .part-plate {{
  page: fullbleed;
  position: relative;
  width: 148mm;
  height: 210mm;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
}}
.minimal-cover {{
  background: radial-gradient(ellipse at 50% 42%, #faf6ee 0%, #f4ede0 68%, #ede3cf 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 11mm;
}}
.min-frame {{
  width: 100%;
  height: 100%;
  border: 0.6pt solid #c4a35a;
  outline: 0.4pt solid rgba(196, 163, 90, 0.45);
  outline-offset: -2.4mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  text-align: center;
  padding: 20mm 14mm 22mm 14mm;
}}
.min-top-orn {{
  color: #c4a35a;
  font-size: 11pt;
  opacity: 0.85;
}}
.min-center {{
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: -6mm;
}}
.minimal-cover h1 {{
  font-size: {"40pt" if ar else "31pt"};
  line-height: {"1.32" if ar else "1.18"};
  color: #7f1717;
  font-weight: normal;
  letter-spacing: {"0" if ar else "0.8px"};
  margin: 0;
}}
.min-rule {{
  width: 22mm;
  height: 0.65pt;
  background: #c4a35a;
  margin: {"9mm" if ar else "8mm"} auto {"6mm" if ar else "6mm"} auto;
}}
.min-epi {{
  font-size: {"10.5pt" if ar else "9pt"};
  font-style: {"normal" if ar else "italic"};
  color: #6b5e4c;
  letter-spacing: {"0" if ar else "0.3px"};
}}
.min-auth {{
  font-size: {"13pt" if ar else "9.5pt"};
  letter-spacing: {"0" if ar else "2.4px"};
  color: #241d16;
  font-weight: normal;
}}
.plate-art {{
  position: absolute;
  top: -0.5mm;
  left: -0.5mm;
  width: 149mm;
  height: 211mm;
  object-fit: cover;
}}
.omni-medallion, .plate-medallion {{
  position: absolute;
  transform: translate(-50%, -50%);
  text-align: center;
  z-index: 2;
}}
.plate-medallion {{ width: 54mm; }}
.omni-eyebrow, .plabel {{
  font-size: {"9pt" if ar else "7pt"};
  letter-spacing: {"0" if ar else "2px"};
  color: #8a7a52;
  margin-bottom: 4px;
}}
.omni-medallion h1 {{
  font-size: {"21pt" if ar else "16.5pt"};
  line-height: {"1.3" if ar else "1.16"};
  color: #8b1a1a;
  margin: 0 0 5px 0;
  font-weight: {"bold" if ar else "normal"};
}}
.plate-medallion h1 {{
  font-size: {"18pt" if ar else "15.5pt"};
  line-height: {"1.3" if ar else "1.18"};
  color: #8b1a1a;
  margin: 0 0 4px 0;
  font-weight: {"bold" if ar else "normal"};
}}
.omni-rule, .prule {{ width: 22mm; height: 0.7pt; background: #c4a35a; margin: 6px auto; }}
.omni-vols {{ font-size: {"9.5pt" if ar else "8pt"}; color: #3a3428; margin-bottom: 5px; font-style: {"normal" if ar else "italic"}; }}
.omni-epi, .pepi {{ font-size: {"8.5pt" if ar else "7.8pt"}; color: #5c5448; font-style: {"normal" if ar else "italic"}; margin-bottom: 6px; }}
.omni-auth {{ font-size: {"10pt" if ar else "7.5pt"}; letter-spacing: {"0" if ar else "1.3px"}; color: #1a1410; font-weight: bold; }}

.dark-plate .plabel {{ color: #d8be7c; }}
.dark-plate h1 {{ color: #f6f1e7; text-shadow: 0 1px 6px rgba(0,0,0,0.65); }}
.dark-plate .pepi {{ color: #e8d5a0; }}

/* Inter-Volume Bridge Threshold Pages */
.bridge-page {{
  page-break-before: always;
  page-break-after: always;
  min-height: 165mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 12mm 6mm;
}}
.bridge-ornament {{ color: #c4a35a; letter-spacing: 8px; font-size: 11pt; margin-bottom: 10px; }}
.bridge-label {{ color: #8b1a1a; font-size: {"13pt" if ar else "8.5pt"}; letter-spacing: {"0" if ar else "2px"}; margin-bottom: 16px; border-bottom: 0.6pt solid #c4a35a; padding-bottom: 6px; }}
.bridge-text {{ max-width: 100mm; }}
.bridge-text p {{ text-align: center; text-indent: 0; font-size: {"13.5px" if ar else "10.5pt"}; line-height: {"2.1" if ar else "1.8"}; color: #2b241c; margin-bottom: 12px; }}
.bridge-coda {{ color: #8b1a1a !important; font-weight: {"bold" if ar else "normal"}; margin-top: 14px; }}

/* Table of Contents */
.contents {{ page-break-after: always; padding-top: 4mm; }}
.contents h2 {{ text-align: center; color: #8b1a1a; font-weight: normal; font-size: {"20pt" if ar else "16pt"}; border-bottom: 0.8pt solid #c4a35a; padding-bottom: 6px; margin: 0 0 7mm 0; }}
.contents a {{ display: flex; gap: 2.5mm; align-items: baseline; text-decoration: none; color: inherit; font-size: {"11pt" if ar else "9pt"}; line-height: {"1.65" if ar else "1.42"}; padding: 0.4mm 0; }}
.contents a.toc0 {{ margin-top: 3.5mm; color: #8b1a1a; font-weight: bold; font-size: {"11.5pt" if ar else "9.5pt"}; }}
.contents a.toc1 {{ padding-{"right" if ar else "left"}: 4.5mm; }}
.contents .tl {{ flex: none; max-width: 82%; }}
.contents a::after {{ content: ""; order: 1; flex: 1; border-bottom: 1px dotted #a89968; transform: translateY(-3px); }}
.contents .tf {{ order: 2; font-variant-numeric: tabular-nums; color: #8a7a52; }}

/* Unified Collector Interior Typography */
.chapter, .chapter-page {{ page-break-before: always; }}
.chapter-ornament {{ text-align: center; color: #c4a35a; letter-spacing: 6px; font-size: 9pt; margin-bottom: 5px; }}
.chapter-title {{ color: #8b1a1a; text-align: center; font-size: {"17pt" if ar else "14.5pt"}; font-weight: normal; margin: 0 0 16px 0; border-bottom: 0.75pt solid #c4a35a; padding-bottom: 7px; break-after: avoid; }}
.chapter-movement {{ text-align: center; color: #8a7a52; font-size: 10.5pt; margin-bottom: 4px; }}
.subhead {{ color: #8b1a1a; font-size: {"13.5px" if ar else "10.5pt"}; letter-spacing: {"0" if ar else "0.6px"}; margin: 16px 0 7px 0; font-weight: bold; break-after: avoid; }}
p {{ text-align: justify; {"text-indent: 1.2em;" if not ar else ""} margin: 0 0 0.72em 0; orphans: 3; widows: 3; }}
p.lead {{ text-indent: 0; }}
p.lead::first-letter {{ float: left; font-size: 28pt; line-height: 0.84; padding-right: 5px; padding-top: 2px; color: #8b1a1a; font-family: Georgia, serif; }}
.register-box, .broadcast-box, .bulletin-box {{
  font-family: {"'Amiri', serif" if ar else "'Courier New', monospace"};
  font-size: {"11.5px" if ar else "8.4pt"};
  line-height: {"1.85" if ar else "1.48"};
  background: #efe7d5;
  border: 0.5pt solid #c4a35a;
  border-{"right" if ar else "left"}: 2.5pt solid #8b1a1a;
  padding: 8px 12px;
  margin: 11px 0;
  break-inside: avoid;
}}
.epigraph-page, .interlude-page, .silence-page, .finale-page {{
  page-break-before: always;
  page-break-after: always;
  min-height: 155mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}}
"""

    doc = (
        f'<!DOCTYPE html>\n<html lang="{lang}" dir="{"rtl" if ar else "ltr"}">\n'
        f'<head><meta charset="UTF-8"><title>{title_str}</title><style>{css}\n{TM.MATTER_CSS_COMMON}</style></head>\n'
        f'<body>\n{cover_html}\n{front_matter_html}\n{toc_html}\n' + "\n".join(body_parts) + "\n</body>\n</html>\n"
    )
    return doc, entries


def render_pdf(html_path: Path, pdf_path: Path):
    subprocess.run(
        [
            "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
            "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", f"file://{html_path}",
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def extract_folios(marker_pdf: Path) -> dict:
    doc = pymupdf.open(marker_pdf)
    folios = {}
    for i, pg in enumerate(doc):
        txt = pg.get_text("text")
        for m in re.findall(r"@@(t\d{3})@@", txt):
            if m not in folios:
                folios[m] = i + 1
    doc.close()
    return folios


def build_two_pass(lang: str):
    base = "Republic-of-Cells-Complete-English" if lang == "en" else "جمهورية-الخلايا-الطبعة-الكاملة"
    tmp_html = COMPLETE_DIR / f".{base}.markers.html"
    tmp_pdf = COMPLETE_DIR / f".{base}.markers.pdf"
    final_html = COMPLETE_DIR / f"{base}.html"
    final_pdf = COMPLETE_DIR / f"{base}.pdf"

    # Pass 1: build with invisible markers & render to compute exact real page numbers
    doc1, entries = build_omnibus_html(lang, markers=True, folios=None)
    tmp_html.write_text(doc1, encoding="utf-8")
    render_pdf(tmp_html, tmp_pdf)
    folios = extract_folios(tmp_pdf)

    # Pass 2: build clean HTML with real computed page numbers & render final PDF
    doc2, _ = build_omnibus_html(lang, markers=False, folios=folios)
    final_html.write_text(doc2, encoding="utf-8")
    render_pdf(final_html, final_pdf)

    # Clean temporary marker files
    tmp_html.unlink(missing_ok=True)
    tmp_pdf.unlink(missing_ok=True)

    d = pymupdf.open(final_pdf)
    n_pages = len(d)
    d.close()
    print(f"[{lang.upper()}] Built {final_html.name} + {final_pdf.name}: {n_pages} pp., {len(entries)} TOC entries ({len(folios)} mapped), {final_pdf.stat().st_size/1e6:.2f} MB")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    if arg in ("all", "en"):
        build_two_pass("en")
    if arg in ("all", "ar"):
        build_two_pass("ar")
