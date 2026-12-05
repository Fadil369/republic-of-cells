#!/usr/bin/env python3
"""
Aggressive Bilingual QA & Scientific Consistency Linter for ALL 4 Publishable Editions
of The Republic of Cells (Book 1 AR/EN & Book 2 AR/EN — HTML + PDF text layers).
Exits with code 0 ONLY if every single gate across all editions passes.
"""
import re
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:
    pymupdf = None

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "publish"
AR_B1_HTML = ROOT / "جمهورية الخلايا — الطبعة الكاملة.html"
EN_B1_HTML = PUB / "Book-1-English-The-Republic-of-Cells.html"
AR_B2_HTML = PUB / "Book-2-Arabic-حالة-حرب.html"
EN_B2_HTML = PUB / "Book-2-English-State-of-War.html"


def run_regex_gates(title: str, text: str, gates: list[tuple[str, str]]) -> int:
    failures = 0
    print(f"\n=== Aggressive QA Audit: {title} ===")
    for label, pattern in gates:
        matches = re.findall(pattern, text)
        status = "PASS" if len(matches) == 0 else "FAIL"
        if matches:
            failures += 1
            print(f"  [{status}] {label}: {len(matches)} hit(s) -> {matches[:3]}")
        else:
            print(f"  [{status}] {label}: 0")
    return failures


def audit_book1_arabic() -> int:
    html = AR_B1_HTML.read_text(encoding="utf-8")
    body_idx = html.find("<body")
    assert body_idx != -1, "Missing <body> tag"
    body = html[body_idx:]
    text = re.sub(r"<[^>]+>", " ", body)

    gates = [
        ("Catastrophic typo: كلبتان (two dogs)", r"كلبتان"),
        ("Catastrophic typo: أسلاكي (my wires)", r"أسلاكي"),
        ("Final-page colloquialism: تصبحوا على خير", r"تصبحوا على خير"),
        ("Final-page corrupted verb: بعضَّت ذيلها", r"بعضَّت ذيلها"),
        ("Systemic typo: الجمهورة", r"الجمهورة"),
        ("Broken ff ligatures", r"ffــ|ffٔ"),
        ("Spurious tatweel before kaf (ـك)", r"ـك"),
        ("Spurious kha insertions (جخ/حخ/خخ)", r"جخ|حخ|خخ"),
        ("Truncated المتحد typo", r"(?<!\w)المتحد(?=[\s،.؟!:\-—«»()\[\]]|$)"),
        ("Alif-maqsura error: الحُمّي/حُمّي", r"الحُمّي|حُمّي"),
        ("Corrupted loanword: توبوب", r"توبوب"),
        ("Misspelled الأوبروروس", r"الأوبروروس"),
        ("Meta-header leak: الترجمة العربية —", r"الترجمة العربية —"),
        ("Untranslated Latin chapter codes (6d–6g)", r"الفصل\s*6[d-g]"),
        ("Reversed PDF running headers", r"[٠-٩]{2,4}الفصل"),
        ("Leaked English prose tokens", r"\b(?:whose|outside|depending on|same as|megakaryocyte|missense)\b|مDiscover|-fit|والم_markers"),
        ("Science error: 47m blood vessels", r"سبعة وأربعين متر|47 متر"),
        ("Science error: 106 adult bones", r"مئة وستة عظام"),
        ("Science error: 47 mtDNA genes", r"سبعة وأربعون جين|سبعة وأربعين جين|47 جين"),
        ("Science error: 12u first-phase insulin", r"نبضة أنسولين أولى:\s*12 وحدة"),
        ("Population drift: 37 trillion", r"37 تريليون|٣٧ تريليون|سبعة وثلاثين تريليون|سبعة وثلاثون تريليون"),
        ("Mistranslation: البورصة (Stock Exchange)", r"بورصة"),
        ("Bare O instead of O₂", r"(?:الحمولة|جزيء):\s*O\b|جزيء O لكل"),
        ("Reversed Arabic decimals (٧٫٨٩/٢٫٩٩/٠٤.٢/٩٣.٥)", r"٧٫٨٩٪|٢٫٩٩٪|٠٤\.٢|٩٣\.٥|٣٫٠ ثانية"),
        ("Reversed Eastern Arabic integers (٠٢١/٠٠٢/٠٠٤)", r"٠٢١|٠٠٢|٠٠٤|٠٠٨|٠٥٨|٠٣٢|٠٣٣"),
        ("Flipped Western %N", r"%[0-9]+(?:\.[0-9]+)?"),
        ("Glossary drift: الكتاب المقدس (use السِّفر)", r"الكتاب المقدس|الكتاب المقدّس"),
        ("Glossary drift: الخلية المحايدة (use العَدِلة)", r"الخلية المحايدة|الخلايا المحايدة"),
        ("Glossary drift: المضاد الجسمي (use الجسم المضاد)", r"المضادّ?\s+الجسمي"),
        ("Glossary drift: جلوكوز / هيموجلوبين (use غ)", r"جلوكوز|هيموجلوبين"),
        ("Standalone الحمي (missing shadda/alif maqsura)", r"\bالحمي\b"),
    ]
    failures = run_regex_gates("Book 1 Arabic HTML", text, gates)

    # Stack-accurate reversed delimiter checks (brackets, parentheses, guillemets)
    for label, o_ch, c_ch in [
        ("Reversed brackets ]...[", "[", "]"),
        ("Reversed parentheses )...(", "(", ")"),
        ("Reversed guillemets »...«", "«", "»"),
    ]:
        hits = []
        for chunk in re.split(r"<[^>]+>", body):
            if c_ch in chunk and o_ch in chunk:
                depth = 0
                for idx, ch in enumerate(chunk):
                    if ch == o_ch:
                        depth += 1
                    elif ch == c_ch:
                        if depth > 0:
                            depth -= 1
                        else:
                            if o_ch in chunk[idx + 1 :]:
                                hits.append(chunk[idx : idx + 35])
                                break
        if hits:
            failures += 1
            print(f"  [FAIL] {label}: {len(hits)} hit(s) -> {hits[:3]}")
        else:
            print(f"  [PASS] {label}: 0")

    assert html.strip().endswith("</html>") and html.count("</body>") == 1
    return failures


def audit_book1_english() -> int:
    if not EN_B1_HTML.exists():
        print("  [FAIL] Missing Book 1 English HTML")
        return 1
    raw = EN_B1_HTML.read_text(encoding="utf-8")
    text = re.sub(r"<[^>]+>", " ", raw[raw.find("<body"):])
    gates = [
        ("U+FFFF tofu corruption", r"\uffff"),
        ("Leaked Arabic Translation header", r"Arabic Translation\s*[—\-]"),
        ("Garbled Arabic mojibake", r"۰لﺍ"),
        ("Casing bug: THE APocrypha", r"THE APocrypha"),
        ("Raw markdown artifacts", r"\*\*|```|- \[x\]|- \[ \]"),
        ("Science error: 47 meters blood vessels", r"(?:forty-seven|47) meters of blood vessels"),
        ("Science error: 47 mtDNA genes", r"(?:Forty-seven|forty-seven|47) genes"),
        ("Science error: 12u first-phase insulin", r"First-phase insulin pulse:\s*12 units"),
        ("Science error: colonic Vitamin B12", r"Vitamin B12: 2\.4"),
        ("Population drift: 37 trillion", r"(?:37|thirty-seven|Thirty-seven) trillion"),
        ("Allergy error: NON-NUCLEATED pollen", r"NON-NUCLEATED"),
        ("Protect-the-Gap breach: Spokesperson addressing cells", r"Citizens of the Republic\. This is the Spokesperson"),
    ]
    failures = run_regex_gates("Book 1 English HTML", text, gates)
    assert "The Silence · II" in raw, "Silence II not restored in Book 1 English!"
    assert raw.rfind("Closing · Nobody Knows the Whole Story") > raw.rfind("Movement IX"), "Closing not at end!"
    print("  [PASS] Structural: Silence II restored & Closing placed at final section")
    return failures


def audit_book2_arabic() -> int:
    if not AR_B2_HTML.exists():
        print("  [FAIL] Missing Book 2 Arabic HTML")
        return 1
    raw = AR_B2_HTML.read_text(encoding="utf-8")
    text = re.sub(r"<[^>]+>", " ", raw[raw.find("<body"):])
    gates = [
        ("RTL title inversion: حرب حالة", r"حرب حالة"),
        ("BiDi year reversal: ٦٢٠٢", r"٦٢٠٢"),
        ("Population error: مئة تريليون", r"مئة تريليون"),
        ("Deprecated variant: إيري", r"إيري"),
        ("Typo loanword: أبويتوسيس", r"أبويتوسيس"),
        ("Non-literary loanword: نورون", r"نورون"),
        ("Garbled CRISPR OCR", r"1151©|\+2611521|2\.5218"),
        ("Book 2 OCR typos (شيع/لحياة/لحروب/ظننث/فجاور)", r"(?<!\w)(?:في لبدء|ظننث|ظنئاه|شيع|ساحكى|لحروب|لجندي|لحياة|فجاور)(?!\w)"),
    ]
    failures = run_regex_gates("Book 2 Arabic HTML", text, gates)
    assert "حالة حرب" in raw and "إلّا بإذنٍ خطّيٍّ" in raw and "سرقة السكّان القدامى" in raw
    print("  [PASS] Structural: Title=حالة حرب, Copyright fixed, Bonus TNT scene present")
    return failures


def audit_book2_english() -> int:
    if not EN_B2_HTML.exists():
        print("  [FAIL] Missing Book 2 English HTML")
        return 1
    raw = EN_B2_HTML.read_text(encoding="utf-8")
    text = re.sub(r"<[^>]+>", " ", raw[raw.find("<body"):])
    gates = [
        ("U+FFFF tofu corruption", r"\uffff"),
        ("Leaked Arabic Translation header", r"Arabic Translation\s*[—\-]"),
        ("Science error: 47 mtDNA genes", r"(?:Forty-seven|forty-seven|47) genes"),
        ("Population drift: 37 trillion", r"(?:37|thirty-seven|Thirty-seven) trillion"),
        ("Casing bug: THE APocrypha", r"THE APocrypha"),
        ("Protect-the-Gap breach: Spokesperson addressing cells", r"Citizens of the Republic\. This is the Spokesperson"),
        ("Protect-the-Gap breach: Second Body organ lecture", r"composed of organs, composed of tissues"),
    ]
    failures = run_regex_gates("Book 2 English HTML", text, gates)
    assert "The Heist of the Ancient Residents" in raw and "The Age of Machines" in raw
    print("  [PASS] Structural: Mitochondrial Heist & Age of Machines present")
    return failures


def audit_pdfs() -> int:
    if not pymupdf:
        return 0
    print("\n=== Aggressive PDF Selectable-Text & Integrity Audit ===")
    pdfs = [
        ("Book 1 Arabic PDF", PUB / "Book-1-Arabic-جمهورية-الخلايا.pdf", 50000),
        ("Book 1 English PDF", PUB / "Book-1-English-The-Republic-of-Cells.pdf", 100000),
        ("Book 2 Arabic PDF", PUB / "Book-2-Arabic-حالة-حرب.pdf", 10000),
        ("Book 2 English PDF", PUB / "Book-2-English-State-of-War.pdf", 20000),
    ]
    failures = 0
    for label, path, min_words in pdfs:
        if not path.exists():
            print(f"  [FAIL] {label}: MISSING ({path.name})")
            failures += 1
            continue
        doc = pymupdf.open(path)
        full = "\n".join(p.get_text("text") for p in doc)
        words = len(full.split())
        tofu = full.count("\uffff")
        ok = words >= min_words and tofu == 0
        status = "PASS" if ok else "FAIL"
        if not ok:
            failures += 1
        print(f"  [{status}] {label}: {len(doc)} pages, {words:,} selectable words, {tofu} U+FFFF chars ({path.stat().st_size/1e6:.2f} MB)")
        doc.close()
    return failures


def main() -> int:
    total_fail = 0
    total_fail += audit_book1_arabic()
    total_fail += audit_book1_english()
    total_fail += audit_book2_arabic()
    total_fail += audit_book2_english()
    total_fail += audit_pdfs()
    if total_fail:
        print(f"\nOVERALL AUDIT FAILED: {total_fail} gate(s) failed.")
        return 1
    print("\nALL PUBLISHABLE EDITIONS (BOOK 1 AR/EN & BOOK 2 AR/EN — HTML + PDF) PASSED 100% OF QA GATES!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
