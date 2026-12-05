#!/usr/bin/env python3
"""
Surgical, tag-safe P0/P1/scientific & literary enhancement script for
`جمهورية الخلايا — الطبعة الكاملة.html`.

Guarantees:
- Never touches `<head>`, CSS, embedded fonts, or HTML tag/attribute names.
- Operates strictly on text nodes inside `<body>` via BeautifulSoup.
- Idempotent: running twice produces identical output.
"""
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

TARGET = Path(__file__).resolve().parent.parent / "جمهورية الخلايا — الطبعة الكاملة.html"

# Exact running-header strings fused into body text during PDF-to-HTML export
RUNNING_HEADER_PATTERNS = [
    r"[٠-٩]{2,4}الفصل\s*الثاني\s*[د-ز]\s*—\s*[^\n<]{3,35}?(?=\s|$)",
    r"[٠-٩]{2,4}الفصل\s*الثامن\s*[د-ز]\s*—\s*[^\n<]{3,35}?(?=\s|$)",
    r"[٠-٩]{2,4}الفصل\s*التاسع\s*[ب-و]\s*—\s*[^\n<]{3,35}?(?=\s|$)",
    r"[٠-٩]{2,4}الفصل\s*الأول\s*:\s*اللقاح\s*—\s*كتب\s*مقدسة\s*كتبها\s*غرباء",
    r"[٠-٩]{2,4}الفصل\s*الثاني\s*:\s*الميكروبيوم\s*—\s*الأمم\s*الأجنبية",
    r"[٠-٩]{2,4}الفصل\s*الثالث\s*:\s*السجل\s*ج\s*—\s*التقارير\s*المخبرية",
    r"[٠-٩]{2,4}الفصل\s*:\s*الجسد\s*الثاني\s*—\s*الجمهورية\s*الأخرى",
    r"[٠-٩]{2,4}الفصل\s*:\s*الميتوكوندريون\s*—\s*المعاهدة\s*القديمة",
    r"[٠-٩]{2,4}الفصل\s*:\s*الكلى\s*—\s*هناك\s*توازن",
    r"[٠-٩]{2,4}الفصل\s*:\s*خلية\s*الـ?كبد\s*—\s*لا\s*شيء\s*نقي",
    r"[٠-٩]{2,4}الفصل\s*:\s*المضادّ?\s*الجسمي\s*—\s*هناك\s*شكل",
    r"[٠-٩]{2,4}الفصل\s*:\s*الخلية\s*المحايدة\s*—\s*تصرّ?ف\s*الآن،\s*لا\s*تفهم\s*أبداً?",
    r"[٠-٩]{2,4}الفصل\s*٣[فغحذ]\s*—\s*[^\n<]{4,28}",
    r"[٠-٩]{2,4}الفصل\s*٤[بجدهوز]\s*—\s*[^\n<]{4,28}",
    r"[٠-٩]{2,4}الفصل\s*٥[بجدهوز]\s*—\s*[^\n<]{4,28}",
    r"[٠-٩]{2,4}الفصل\s*٦[بجدهوز]\s*—\s*[^\n<]{4,28}",
    r"[٠-٩]{2,4}الفصل\s*6[d-g]\s*—\s*[^\n<]{4,28}",
    r"[٠-٩]{2,4}الفصل\s*٧[جحيك]\s*—\s*[^\n<]{4,28}",
]

# Known exact running headers (built dynamically by scanning exact chapter title patterns)
EXACT_RUNNING_TITLES = [
    "الفصل الثاني د — الجرح الآخر",
    "الفصل الثاني هـ — التجلط الذي لا ينبغي",
    "الفصل الثاني و — الانصمام",
    "الفصل الثاني ز — العمر",
    "الفصل٣ف—حربالحُمّي",
    "الفصل ٣ف — حرب الحُمّي",
    "الفصل ٣غ — اللقاح",
    "الفصل٣غ—اللقاح",
    "الفصل٣ح—الزرع",
    "الفصل ٣ح — الزرع",
    "الفصل ٣ذ — ذاكرة الحرب",
    "الفصل٣ذ—ذاكرةالحرب",
    "الفصل ٤ب — التصويت الجنيني",
    "الفصل ٤ج — البرلمان الثاني",
    "الفصل ٤د — المنعكس الأول",
    "الفصل ٤هـ — العادة الأول",
    "الفصل ٤و — الأرق الأول",
    "الفصل ٤ز — الفِكر الأول",
    "الفصل٥ب—الكوّة",
    "الفصل٥ج—الطريقالطويل",
    "الفصل٥د—الوريث",
    "الفصل٥هـ—الخزّانالمُعمَّر",
    "الفصل٥و—الجذعيةالسرطانية",
    "الفصل٥ز—الإصلاح",
    "الفصل٦ب—المؤرِّخ",
    "الفصل٦ج—الهرمون",
    "الفصل6d—النسيان",
    "الفصل 6d — النسيان",
    "الفصل6e—الدوبامين",
    "الفصل 6e — الدوبامين",
    "الفصل6f—السيروتونين",
    "الفصل 6f — السيروتونين",
    "الفصل6g—غيابالحبيب",
    "الفصل 6g — غياب الحبيب",
    "الفصل ٧ج — المعاهدة",
    "الفصل ٧ح — العلاج الـكيميائي",
    "الفصل ٧ح — العلاج الكيميائي",
    "الفصل ٧ي — فترة الانتقال",
    "الفصل ٧ك — الانتقال",
    "الفصل الثامن د — إعادة التدوير",
    "الفصل الثامن هـ — البيليروبين",
    "الفصل الثامن و — الغلوبين",
    "الفصل الثامن ز — إري الجديدة",
    "الفصل التاسع ب — الخلية الأولى",
    "الفصل التاسع ج — الأوبروروس",
    "الفصل التاسع ج — الأوروبوروس",
    "الفصل التاسع د — الحارس الجديد",
    "الفصل التاسع هـ — الكلمات الأولى للناطق الرسمي",
    "الفصل التاسع هـ — أول كلمات المتحدث",
    "الفصل التاسع و — المهمة",
    "الفصل: خلية الـكبد — لا شيء نقي",
    "الفصل: خلية الكبد — لا شيء نقي",
    "الفصل: المضادّ الجسمي — هناك شكل",
    "الفصل: الخلية المحايدة — تصرّف الآن، لا تفهم أبداً",
    "الفصل الأول: اللقاح — كتب مقدسة كتبها غرباء",
    "الفصل الثاني: الميكروبيوم — الأمم الأجنبية",
    "الفصل الثالث: السجل ج — التقارير المخبرية",
    "الفصل: الميتوكوندريون — المعاهدة القديمة",
    "الفصل: الكلى — هناك توازن",
    "الفصل: الجسد الثاني — الجمهورية الأخرى",
]

# Precompile exact reversed-page-number + title regex (longest first)
_sorted_titles = sorted(EXACT_RUNNING_TITLES, key=len, reverse=True)
EXACT_HDR_RE = re.compile(
    r"[٠-٩]{1,4}\s*(?:" + "|".join(re.escape(t) for t in _sorted_titles) + r")\s*"
)

# Exact ff-ligature corruptions
FF_FIXES = [
    ("أُبتلffــِffــع", "أُبتُلِع"),
    ("تُبلffــِّffــغ", "تُبلِّغ"),
    ("تُبِffــع", "تُبِع"),
    ("تُجمِffــع", "تُجمِع"),
    ("جزيffٔـًا", "جزيئًا"),
    ("جزيffٔـَه", "جزيئَه"),
    ("دُفِffــع", "دُفِع"),
    ("رُفِffــع", "رُفِع"),
    ("رُفِّffــع", "رُفِّع"),
    ("رُقِّffــع", "رُقِّع"),
    ("شيffٔــ", "شيء"),
    ("صُنِffــع", "صُنِع"),
    ("وُضِffــع", "وُضِع"),
    ("يُطِffــع", "يُطِع"),
    ("واقتنِ—ــع", "واقتنِع"),
]

# Exact semantic, orthographic, meta-header, and scientific fixes
EXACT_REPLACEMENTS = [
    # --- Catastrophic semantic disasters ---
    ("كلبتان لا تعرفان أنّهما كلبتان", "كُليتان لا تدريان أنّهما كُليتان"),
    ("كلبتان", "كُليتان"),
    ("أسلاكي", "أسلافي"),
    ("تصبحوا على خير، مواطنون.", "طابَ ليلُكم أيّها المواطنون."),
    ("تصبحوا على خير، مواطنون", "طابَ ليلُكم أيّها المواطنون"),
    ("الأفعى بعضَّت ذيلها", "عضَّتِ الأفعى ذيلَها"),
    ("بعضَّت ذيلها", "عضَّت ذيلَها"),
    ("أينما. حينما.", "في مكانٍ ما. وفي زمانٍ ما."),
    # --- Verified Scientific Fixes (Canonical Biology Bible) ---
    (
        "وسبعة وأربعين متراً من الأوعية الدموية، ومئة وستة عظام",
        "وعشرات الآلاف من الكيلومترات من الأوعية الدموية، ومئتين وستة عظام",
    ),
    (
        "سبعة وأربعين متراً من الأوعية الدموية",
        "عشرات الآلاف من الكيلومترات من الأوعية الدموية",
    ),
    ("سبعة وأربعون جيناً، دائرياً", "سبعة وثلاثون جيناً، دائرياً"),
    ("سبعة وأربعون جينًا", "سبعة وثلاثون جينًا"),
    ("47 جين", "37 جين"),
    ("نبضة أنسولين أولى: 12 وحدة مُطلقة في الوريد البابي", "نبضة أنسولين أولى: 1.2 وحدة مُطلقة في الوريد البابي"),
    ("37 تريليون", "30 تريليون"),
    ("٣٧ تريليون", "٣٠ تريليون"),
    ("سبعة وثلاثين تريليون", "ثلاثين تريليون"),
    ("سبعة وثلاثون تريليون", "ثلاثون تريليون"),
    (
        "أربع سلاسل، أربع مجموعات هيم، أربع ذرات حديد في مركز كل واحدة",
        "أربع سلاسل، وأربع مجموعات هيم، في مركز كلٍّ منها ذرة حديد واحدة — مئتان وسبعون مليون جزيء هيموغلوبين داخل مواطنٍ أحمرَ واحد، أي ما يربو على مليار ذرة حديد",
    ),
    # --- Meta-translation & title cleanup ---
    ("الترجمة العربية — جمهورية الخلايا: الفصول الجديدة ", ""),
    ("الترجمة العربية — ", ""),
    ("جمهورية الخلايا — فصول جديدة ", ""),
    ("الفصل: خلية الكبد — لا شيء نقي الأول.", "الفصل: خلية الكبد — لا شيء نقي"),
    ("الفصل: خلية الـكبد — لا شيء نقي الأول.", "الفصل: خلية الكبد — لا شيء نقي"),
    ("المضادّ الجسمي — هناك شكل الأول.", "الأجسام المضادة — هناك شكل"),
    ("الخلية المحايدة — تصرّف الآن، لا تفهم أبداً الأول.", "الخلية العَدِلة — تصرّف الآن، لا تفهم أبداً"),
    ("الفصل٣ف—حربالحُمّي", "الفصل ٣و — حرب الحُمّى"),
    ("الفصل ٣ف — حرب الحُمّي", "الفصل ٣و — حرب الحُمّى"),
    ("الفصل 6d — النسيان", "الفصل ٦د — النسيان"),
    ("الفصل 6e — الدوبامين", "الفصل ٦هـ — الدوبامين"),
    ("الفصل 6f — السيروتونين", "الفصل ٦و — السيروتونين"),
    ("الفصل 6g — غياب الحبيب", "الفصل ٦ز — غياب الحبيب"),
    ("الفصل 5e", "الفصل ٥هـ"),
    ("العادة الأول", "العادة الأولى"),
    ("الناطقالرسميالرسمي", "الناطق الرسمي"),
    ("والمتحدث ،رسمي", "والناطق الرسمي"),
    ("المتحدث .رسمي", "الناطق الرسمي"),
    ("المتحدث :رسمي", "الناطق الرسمي"),
    ("ث :رسمي", "الناطق الرسمي"),
    # --- Systemic orthographic & loanword fixes ---
    ("الجمهورة", "الجمهورية"),
    ("الحُمّي", "الحُمّى"),
    ("حُمّي", "حُمّى"),
    ("توبوب", "الإيبيتوب"),
    ("الأوبروروس", "الأوروبوروس"),
    ("دورة كريبسل", "دورة كريبس"),
    ("شظايا الجلوك ", "شظايا الغلوكوز "),
    ("عتريقيّة", "عتيقة"),
    ("والفهام", "والفهم"),
    ("الخط الـكيمياسي", "الخط الكيميائي"),
    ("الخط الكيمياسي", "الخط الكيميائي"),
    ("بما في ذل]?[", "بما في ذلك"),
    ("عازف بيانو أعمي", "عازف بيانو أعمى"),
    ("غير المسمّي", "غير المسمّى"),
    ("كنّا نحن وها غرباء", "كنّا نحن وهي غرباء"),
    ("مجرد عزمة لأزمة حقيقية", "مجرد عَرَضٍ لأزمة حقيقية"),
    ("شظيا", "شظايا"),
    ("السطحخاطئ", "السطح الخاطئ"),
    ("تخخثر", "تخثّر"),
    # --- Leaked English words in Arabic prose ---
    ("هذا الجزء-fit هذا المستقبل. أو: هذا الجزء لم ي-fit هذا المستقبل", "طابق الجزيءُ هذا المستقبل، أو لم يُطابقه"),
    ("بالoutside", "بالخارج"),
    ("الoutside", "الخارج"),
    (" whose ", " الذي "),
    ("مDiscover", "مُكتشَف"),
    ("تبرعمت من ،megakaryocyte", "تبرعمت من خلية النوّاء (الميغاكاريوسايت)،"),
    ("،megakaryocyte", "خلية النوّاء (الميغاكاريوسايت)،"),
    ("megakaryocyte", "خلية النوّاء (الميغاكاريوسايت)"),
    ("ليس هو same الشفاء", "ليس رديفًا للشفاء"),
    ("ليست same as الإقرار", "ليست هي الإقرار"),
    ("ليس same as", "ليس رديفًا لـ"),
    ("same as", "رديفًا لـ"),
    ("depending on السياق، depending on الموقع", "بحسب السياق وبحسب الموقع"),
    ("depending on", "بحسب"),
    ("ي consult الكتاب", "يستشير السِّفر"),
    ("بكمية moderate من السيتوبلازم", "بكمية متوسطة من السيتوبلازم"),
    ("قوي-moderate", "قوي إلى متوسط"),
    ("moderate", "متوسط"),
    ("طفرة missense محتملة", "طفرة مغلوطة محتملة"),
    ("missense", "مغلوطة"),
    ("والم_markers السطحية", "والواسمات السطحية"),
    ("التوجيه محفوظ per علامات الحخبر", "التوجيه محفوظ وفق علامات الحبر"),
    ("التوجيه محفوظ per علامات الحبر", "التوجيه محفوظ وفق علامات الحبر"),
    ("من Factor ،XIII", "بواسطة العامل الثالث عشر (Factor XIII)،"),
    ("من Factor XIII", "بواسطة العامل الثالث عشر (Factor XIII)"),
    ("Factor ", "العامل "),
    # --- Stratum II Literary Enhancements (selected IPAF-grade upgrades) ---
    (
        "أربع كلمات. لم يقلها أي حارس. لم يسمعها أي مستمع. لم يتذوّقها أي ذائقة.",
        "ثلاث كلمات لم ينطق بها حارس، ولم يلتقطها مستمع، ولم تذُقها ذائقة.",
    ),
    (
        "هذه مأساة الأرق: إنه مرض السرد.",
        "تلك هي فجيعة الأرق: إنّه داء السرد.",
    ),
    (
        "القلب توقّف. الرئتان توقّفتا. الدماغ توقّف. المتحدث توقّف. الجمهورية توقّفت.",
        "توقّفَ القلب، وهدأتِ الرئتان، وخمدَ الدماغ، وسكتَ الناطقُ الرسميّ، وانطفأتِ الجمهورية.",
    ),
    # --- Page 21 & Systemic Gas-Exchange ("البورصة" -> "التبادل الغازي") & O₂ fixes ---
    ("سجلّ البورصة:", "سجلّ التبادل الغازي:"),
    ("أبلغوا البورصة.", "أبلغوا ساحة التبادل الغازي."),
    ("البورصة واسعة.", "ساحة التبادل الغازي واسعة."),
    ("بعيدًا عن البورصة", "بعيدًا عن ساحة التبادل الغازي"),
    ("سيعبر البورصة", "سيعبر ساحة التبادل الغازي"),
    ("البورصة.", "ساحة التبادل الغازي."),
    ("الحمولة: O )جزيئي، ثنائي الذرة(.", "الحمولة: O₂ (جزيئي، ثنائي الذرة)."),
    ("الحمولة: O (جزيئي، ثنائي الذرة).", "الحمولة: O₂ (جزيئي، ثنائي الذرة)."),
    ("1.02 مليار جزيء O لكل خلية", "1.08 مليار جزيء O₂ لكل خلية"),
    ("الحمي تعمل", "الحُمّى تعمل"),
    # --- Reversed Eastern Arabic Decimals & Percentages (BiDi PDF export flips) ---
    ("٢٫٩٩٪", "٩٩٫٢٪"),
    ("٧٫٨٩٪", "٩٨٫٧٪"),
    ("٣٫٠ ثانية", "٠٫٣ ثانية"),
    ("٠٤.٢ درجة مئوية", "٤٠٫٢ درجة مئوية"),
    ("٢١.٤٪", "١٢٫٤٪"),
    ("٩٣.٥، ٩٣، ٨٣.٥، ٨٣، ٧٣.٨، ٧٣.٥، ٧٣.", "٣٩٫٥، ٣٩، ٣٨٫٥، ٣٨، ٣٧٫٨، ٣٧٫٥، ٣٧."),
    ("٠.١٠-٠.١٪", "٠٫٠١–٠٫١٪"),
    ("٠٦-٠٨٪", "٦٠–٨٠٪"),
    ("٠٤-٠٦٪", "٤٠–٦٠٪"),
    ("٠٣-٠٤٪", "٣٠–٤٠٪"),
    ("٥٦-٨٧٪", "٦٥–٧٨٪"),
    ("كثافة الكولاجين: ٠٦٪", "كثافة الكولاجين: ٦٠٪"),
    ("تحلل البروتينات عند ٨٧٪", "تحلل البروتينات عند ٧٨٪"),
    ("انحراف الإيبيتوب ٥١٪", "انحراف الإيبيتوب ١٥٪"),
    ("المغذيات حوالي ٠٧٪", "المغذيات حوالي ٧٠٪"),
    ("المعدّل الأيضيّ: -٥١٪", "المعدّل الأيضيّ: -١٥٪"),
    ("عند الاستيقاظ: ٥٦٪", "عند الاستيقاظ: ٦٥٪"),
    # --- Strict Canonical Glossary Unification (docs/BILINGUAL-GLOSSARY.md) ---
    ("الكتاب المقدّس", "السِّفر"),
    ("الكتاب المقدس", "السِّفر"),
    ("الخلية المحايدة", "الخلية العَدِلة"),
    ("الخلايا المحايدة", "الخلايا العَدِلة"),
    ("المضادّ الجسمي", "الجسم المضاد"),
    ("المضاد الجسمي", "الجسم المضاد"),
    ("جلوكوز", "غلوكوز"),
    ("هيموجلوبين", "هيموغلوبين"),
    # --- BiDi-reversed leading-zero Eastern Arabic integers (e.g. ٠٢١ -> ١٢٠ days!) ---
    ("٠٢١", "١٢٠"),
    ("٠٠٢", "٢٠٠"),
    ("٠٠٤", "٤٠٠"),
    ("٠٠٨", "٨٠٠"),
    ("٠٥٨", "٨٥٠"),
    ("٠٣٢", "٢٣٠"),
    ("٠٣٣", "٣٣٠"),
]


def flip_reversed_pair(s: str, open_ch: str, close_ch: str) -> str:
    """Stack-safe flipper for BiDi-reversed delimiters like )text( or »text«."""
    if open_ch not in s or close_ch not in s:
        return s
    out = []
    i = 0
    n = len(s)
    depth = 0
    while i < n:
        ch = s[i]
        if ch == open_ch:
            depth += 1
            out.append(ch)
            i += 1
        elif ch == close_ch:
            if depth > 0:
                depth -= 1
                out.append(ch)
                i += 1
            else:
                nxt_open = s.find(open_ch, i + 1)
                nxt_close = s.find(close_ch, i + 1)
                if nxt_open != -1 and (nxt_close == -1 or nxt_open < nxt_close):
                    inner = s[i + 1 : nxt_open]
                    out.append(open_ch + inner + close_ch)
                    i = nxt_open + 1
                else:
                    out.append(ch)
                    i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def clean_text_node(text: str, in_dopamine_ch: bool = False) -> str:
    s = text

    # 1. Strip exact fused reversed running headers
    s = EXACT_HDR_RE.sub("", s)
    # Also catch any leftover `[٠-٩]{2,4}الفصل` glued fragments
    for pat in RUNNING_HEADER_PATTERNS:
        s = re.sub(pat, "", s)

    # 2. Fix broken ff ligatures
    for old, new in FF_FIXES:
        s = s.replace(old, new)

    # 3. Strip spurious tatweel before kaf (`ـك` -> `ك`) and stray mid-word tatweels
    # Preserve `هـ` (Hijri / chapter letter `هـ`)
    s = s.replace("ـك", "ك")
    s = re.sub(r"([\u0621-\u064A])ـ+([\u0621-\u064A])", r"\1\2", s)

    # 4. Fix spurious `خ` insertions (جخ -> ج, حخ -> ح, خخ -> خ)
    s = s.replace("جخ", "ج").replace("حخ", "ح").replace("خخ", "خ")

    # 5. Apply exact semantic, scientific, meta-header, and English-leak fixes
    for old, new in EXACT_REPLACEMENTS:
        s = s.replace(old, new)

    # 6. Fix `المتحد` missing `ث` (only when standalone word `المتحد` + space/punct/diacritic, NOT `المتحدة` / `المتحدّي` / `المتحدث`)
    s = re.sub(r"\bالمتحد([\u064B-\u0652]?)(?=[\s،.؟!:\-—«»()\[\]]|$)", r"الناطق\1", s)
    s = re.sub(r"\bوالمتحد([\u064B-\u0652]?)(?=[\s،.؟!:\-—«»()\[\]]|$)", r"والناطق\1", s)
    s = re.sub(r"\bللمتحد([\u064B-\u0652]?)(?=[\s،.؟!:\-—«»()\[\]]|$)", r"للناطق\1", s)

    # 6b. Fix BiDi-reversed parentheses `)text(` -> `(text)` and guillemets `»text«` -> `«text»` (2 passes for nested)
    for _ in range(2):
        s = flip_reversed_pair(s, "(", ")")
        s = flip_reversed_pair(s, "«", "»")

    # 6c. Fix BiDi-flipped Western percentages `%15` -> `15%`, standalone `الحمي`, and reversed punctuation spacing
    s = re.sub(r"%(\d+(?:\.\d+)?)", r"\1%", s)
    s = re.sub(r"\bالحمي\b", "الحُمّى", s)
    s = re.sub(r"\s+([:،.])([\u0621-\u064A])", r"\1 \2", s)

    # 7. Fix genuinely reversed brackets `]text[` -> `[text]` (stack-safe: never touches `[a] [b]`)
    if "]" in s and "[" in s:
        s = re.sub(r"`\s*([\[\]])", r"\1", s)
        s = re.sub(r"([\[\]])\s*`", r"\1", s)
        for _ in range(2):
            out = []
            i = 0
            n = len(s)
            depth = 0
            while i < n:
                ch = s[i]
                if ch == "[":
                    depth += 1
                    out.append(ch)
                    i += 1
                elif ch == "]":
                    if depth > 0:
                        depth -= 1
                        out.append(ch)
                        i += 1
                    else:
                        nxt_open = s.find("[", i + 1)
                        nxt_close = s.find("]", i + 1)
                        if nxt_open != -1 and (nxt_close == -1 or nxt_open < nxt_close):
                            inner = s[i + 1 : nxt_open].strip()
                            out.append("[" + inner + "]")
                            i = nxt_open + 1
                        else:
                            out.append(ch)
                            i += 1
                else:
                    out.append(ch)
                    i += 1
            s = "".join(out)
            # Handle special BiDi artifact left after inner flip: `]text ]code [subtitle]`
            s = re.sub(r"\]([^\n\[\]]+?)\]([A-Za-z0-9\-]+)\s*\[([^\n\[\]]+?)\]", r"[\1\2] [\3]", s)
            s = re.sub(r"\]([^\n\[\]]+?)\]([A-Za-z0-9\-]+)\s*\[", r"[\1\2] [", s)
            s = re.sub(r"\]([^\n\[\]]+?)\]([^\n\[\]]+?)\[", r"[\1\2]", s)

    # 8. Fix reversed thousands separators like `200,4` -> `4,200` (3 digits before comma, 1-2 digits after; 100% idempotent!)
    s = re.sub(r"(?<!\d)(\d{3}),(\d{1,2})(?!\d)", r"\2,\1", s)

    # 9. Inside Chapter 6e (Dopamine), fix mesolimbic dopamine anatomy: Hypothalamus -> VTA
    if in_dopamine_ch:
        s = s.replace("نواة تحت المهاد", "المنطقة السقيفية البطنية (VTA)")
        s = s.replace("تحت المهاد", "المنطقة السقيفية البطنية (VTA)")

    # 10. Clean double spaces created by header stripping
    s = re.sub(r" {2,}", " ", s)

    return s


def main():
    raw = TARGET.read_text(encoding="utf-8")
    body_start = raw.find("<body")
    body_end = raw.rfind("</body>")
    if body_start == -1 or body_end == -1:
        print("ERROR: <body>...</body> bounds not found", file=sys.stderr)
        sys.exit(1)

    head_part = raw[:body_start]
    body_part = raw[body_start:body_end]
    tail_part = raw[body_end:]

    soup = BeautifulSoup(body_part, "html.parser")

    in_dopamine = False
    nodes_modified = 0
    for node in list(soup.descendants):
        if isinstance(node, NavigableString):
            parent_name = node.parent.name if node.parent else ""
            if parent_name in ("script", "style"):
                continue
            txt = str(node)
            # Track entry/exit of Chapter 6e (Dopamine) for VTA anatomy fix
            if "الدوبامين" in txt and ("6e" in txt or "٦هـ" in txt) and len(txt) < 120:
                in_dopamine = True
            elif ("السيروتونين" in txt and ("6f" in txt or "٦و" in txt) and len(txt) < 120):
                in_dopamine = False

            cleaned = clean_text_node(txt, in_dopamine_ch=in_dopamine)
            if cleaned != txt:
                node.replace_with(NavigableString(cleaned))
                nodes_modified += 1

    # BeautifulSoup wraps body_part in <body>...</body>; strip its synthetic closing </body> since tail_part has it
    rendered_body = str(soup)
    if rendered_body.endswith("</body>"):
        rendered_body = rendered_body[: -len("</body>")]

    new_html = head_part + rendered_body + tail_part
    TARGET.write_text(new_html, encoding="utf-8")
    print(f"Cleaned {TARGET.name}: modified {nodes_modified} text nodes (head={body_start:,} chars, tail={len(tail_part)} chars preserved verbatim).")


if __name__ == "__main__":
    main()
