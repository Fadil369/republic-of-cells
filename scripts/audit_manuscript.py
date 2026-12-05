#!/usr/bin/env python3
"""
Aggressive Bilingual QA & Scientific Consistency Linter for The Republic of Cells.
Exits with code 0 ONLY if all P0 mechanical, semantic, and scientific gates pass.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AR_HTML = ROOT / "جمهورية الخلايا — الطبعة الكاملة.html"


def audit_arabic_html() -> int:
    html = AR_HTML.read_text(encoding="utf-8")
    body_idx = html.find("<body")
    assert body_idx != -1, "Missing <body> tag"
    body = html[body_idx:]

    # Strip HTML tags for pure-prose checks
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
    ]

    failures = 0
    print(f"=== Aggressive QA Audit: {AR_HTML.name} ===")
    for label, pattern in gates:
        matches = re.findall(pattern, text)
        status = "PASS" if len(matches) == 0 else "FAIL"
        if matches:
            failures += 1
            sample = matches[:3]
            print(f"  [{status}] {label}: {len(matches)} hit(s) -> {sample}")
        else:
            print(f"  [{status}] {label}: 0")

    # Stack-accurate reversed bracket check per HTML text chunk
    reversed_bracket_hits = []
    for chunk in re.split(r"<[^>]+>", body):
        if "]" in chunk and "[" in chunk:
            depth = 0
            for idx, ch in enumerate(chunk):
                if ch == "[":
                    depth += 1
                elif ch == "]":
                    if depth > 0:
                        depth -= 1
                    else:
                        if "[" in chunk[idx + 1 :]:
                            reversed_bracket_hits.append(chunk[idx : idx + 35])
                            break
    if reversed_bracket_hits:
        failures += 1
        print(f"  [FAIL] Reversed brackets ]...[: {len(reversed_bracket_hits)} hit(s) -> {reversed_bracket_hits[:3]}")
    else:
        print("  [PASS] Reversed brackets ]...[: 0")

    # Verify HTML structural sanity
    assert html.strip().endswith("</html>"), "HTML does not end with </html>"
    assert html.count("</body>") == 1, f"Expected 1 </body>, found {html.count('</body>')}"
    assert body.count("<p ") > 1000, "Unexpectedly low paragraph count"
    print(f"\nHTML structural sanity: PASS (size={len(html):,} chars, <p> count={body.count('<p '):,})")

    if failures:
        print(f"\nAUDIT FAILED: {failures} gate(s) failed.")
        return 1
    print("\nALL 22 QA GATES PASSED (0 defects).")
    return 0


if __name__ == "__main__":
    sys.exit(audit_arabic_html())
