#!/usr/bin/env python3
"""Build the merged (omnibus) Arabic and English editions.  usage: python3 -I omnibus_build.py {en|ar} {markers 0|1} {folios.json|-}
Nothing here rewrites prose. It assembles existing text: new title / part / contents pages only use titles and
epigraphs already printed on the books' own covers. English Book 2 paragraphs that repeat Book 1 are removed (logged)."""
import re, sys, json, html as H, collections, pathlib

ROOT = pathlib.Path("/Users/fadil369/republic-of-cells")
PUB = ROOT / "p0-fixes/publish"
REC = ROOT / "review/recovered"
OUT = REC / "omnibus"
OUT.mkdir(exist_ok=True)

SRC = {
 "en": [("b0", PUB/"Book-0-English-The-First-Cell.html"),
        ("b1", REC/"book1_en_rebuilt_from_original.html"),
        ("b2", PUB/"Book-2-English-State-of-War.html")],
 "ar": [("b0", PUB/"Book-0-Arabic-الخلية-الأولى.html"),
        ("b1", PUB/"Book-1-Arabic-جمهورية-الخلايا.html"),
        ("b2", REC/"book2_ar_rebuilt_from_scan.html")],
}
DROP_CLASSES = {"cover", "toc-page", "copyright-page", "colophon", "toc", "titlepage", "draftnote"}
VOID = {"br", "img", "hr", "meta", "link", "input"}

def read(p): return pathlib.Path(p).read_text(encoding="utf8")

def top_level(body):
    """yield (tag, attrs, outer_html) for each top-level element of body"""
    pos, depth, start, out = 0, 0, None, []
    for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)([^>]*?)(/?)>", body):
        close, tag, attrs, selfc = m.groups(); tag = tag.lower()
        if tag in VOID or selfc: continue
        if not close:
            if depth == 0: start = m.start(); stag, sattrs = tag, attrs
            depth += 1
        else:
            depth -= 1
            if depth == 0 and start is not None:
                out.append((stag, sattrs, body[start:m.end()])); start = None
    return out

def cls(attrs):
    m = re.search(r'class="([^"]*)"', attrs); return m.group(1).split() if m else []

def split_blocks(css):
    i, n, out = 0, len(css), []
    while i < n:
        j = css.find("{", i)
        if j < 0: break
        pre = css[i:j].strip(); d, k = 1, j+1
        while k < n and d:
            d += (css[k] == "{") - (css[k] == "}"); k += 1
        out.append((pre, css[j+1:k-1])); i = k
    return out

def scope_css(css, sel):
    keep, rootdecl = [], []
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"@font-face\s*\{[^{}]*\}", "", css)
    for pre, body in split_blocks(css):
        p = re.sub(r"\s+", " ", pre)
        if p.startswith("@page") or p.startswith("@font-face"): continue
        if p in ("*", "*, *::before, *::after"): continue
        if p == ":root": rootdecl.append(body); continue
        if re.fullmatch(r"(html, ?body|body|html)", p):
            body = re.sub(r"(margin|padding|background)[^;]*;?", "", body)
            rootdecl.append(body); continue
        keep.append(f"{pre}{{{body}}}")
    return f"{sel}{{{';'.join(rootdecl)};{chr(10).join(keep)}}}"

def words(t): return re.findall(r"\w+", t.lower())

def plain(h): return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", h))).strip()

def heading_of(h):
    m = re.search(r"<h[12][^>]*>(.*?)</h[12]>", h, re.S)
    return plain(m.group(1)) if m else ""

# ---------- English Book 2 de-duplication against Book 1 ----------
def dedupe_b2(sections, b1_text, log):
    k = 6
    b1w = words(plain(b1_text)); sh = {tuple(b1w[i:i+k]) for i in range(len(b1w)-k+1)}
    out = []
    for tag, attrs, h in sections:
        if "chapter" not in cls(attrs): out.append((tag, attrs, h)); continue
        before = len(words(plain(h))); removed = [0]
        def drop(m):
            w = words(plain(m.group(0)))
            if len(w) < 8: return m.group(0)
            g = [tuple(w[i:i+k]) for i in range(len(w)-k+1)]
            if g and sum(x in sh for x in g)/len(g) >= 0.8:
                removed[0] += len(w); return ""
            return m.group(0)
        h2 = re.sub(r"<p\b[^>]*>.*?</p>", drop, h, flags=re.S)
        h2 = re.sub(r'<div class="register-box">(?:(?!<div).)*?</div>', drop, h2, flags=re.S)
        after = len(words(plain(h2)))
        title = heading_of(h)
        keepit = after >= 120 and after/before >= 0.25
        log.append(f"{'KEPT' if keepit else 'DROPPED'}\t{title}\twords {before} -> {after}\t(removed {removed[0]} repeated words)")
        if keepit: out.append((tag, attrs, h2))
    return out

# Book 2 (English) reproduces whole blocks of the original Complete edition of Book 1. To avoid printing them twice,
# those blocks stay in Book Two (as the author's own volume) and are taken out of Book One. Block numbers were found by
# 6-word-shingle matching (review/recovered/omnibus/moved_blocks_en.tsv) and the titles are asserted below.
MOVED = ({26: "Fever War", 28: "Transplant", 43: "Cancer Stem"} | {i: "7g-7j" for i in range(58, 74)}
         | {i: "Second Body / Lost Books" for i in range(160, 170)})
EXPECT = {26: "Fever War", 28: "Transplant", 43: "Cancer Stem", 58: "7g", 62: "7h", 66: "7i", 70: "7j",
          160: "Second Body", 165: "APocrypha", 166: "Lost Books", 169: "Death"}

def remove_moved(body, log):
    parts = re.split(r'(?=<h[12] class="(?:chapter|movement)-title")', body)
    for i, w in EXPECT.items():
        assert w.lower() in heading_of(parts[i]).lower(), (i, w, heading_of(parts[i]))
    out, tot = [], 0
    for i, p in enumerate(parts):
        if i in MOVED:
            n = len(words(plain(p))); tot += n
            log.append(f"MOVED-TO-BOOK-TWO\t{heading_of(p)}\t{n} words")
            out.append("".join(re.findall(r"</?section[^>]*>", p)))  # keep section structure intact
        else: out.append(p)
    log.append(f"TOTAL moved out of Book One\t{tot} words")
    return "".join(out)

FFFD = "\ufffd"
def clean_en(body, log, key):
    """The English Complete-edition PDF contains Arabic passages whose glyphs did not survive text extraction (U+FFFD).
    They cannot be recovered from that PDF (the Arabic edition carries the Arabic). Remove them, repair headings,
    restore O2, and mark unrecoverable exponents as 10^n."""
    n_units = n_words = 0
    def arabic_like(inner):
        t = re.sub(r"<[^>]+>", "", inner); k = t.count(FFFD)
        return k >= 4 and k / max(len(re.sub(r"\s", "", t)), 1) >= .3
    def head(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if FFFD not in inner: return m.group(0)
        c = re.sub(r"\s*[·—–-]\s*" + FFFD + r"[" + FFFD + r"\s—·–.-]*", "", inner)
        c = re.sub(FFFD + "+", "", c).strip(" —·–-")
        if not c or re.fullmatch(r"(?i)arabic translation", c): return ""
        log.append(f"HEADING-REPAIRED\t{key}\t{plain(inner).replace(FFFD,'?')} -> {c}")
        return f"<{tag}{attrs}>{c}</{tag}>"
    body = re.sub(r"<(h[1-4])\b([^>]*)>(.*?)</\1>", head, body, flags=re.S)
    def para(m):
        nonlocal n_units, n_words
        if arabic_like(m.group(0)):
            n_units += 1; n_words += len(plain(m.group(0)).split()); return ""
        return m.group(0)
    body = re.sub(r"<p\b[^>]*>.*?</p>", para, body, flags=re.S)
    for _ in range(3):  # headings left with nothing under them
        body = re.sub(r'<h[23] class="(?:subhead|chapter-title)"[^>]*>(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\.?</h[23]>\s*(?=<h[1-3]|</section>|<div class="chapter-ornament)', "", body)
    k1 = body.count(FFFD)
    body = re.sub(r"\bO" + FFFD, "O₂", body)
    body = re.sub(r"10" + FFFD, "10<sup>n</sup>", body)
    body = re.sub(r"(?<=>)" + FFFD + r"(?=REPUBLIC)|(?<=FREQUENCY)" + FFFD, "", body)
    body = re.sub(r"(?<=[A-Z]" + ")" + FFFD, "", body)
    log.append(f"CORRUPT-ARABIC-REMOVED\t{key}\t{n_units} paragraphs\t{n_words} words\t(remaining U+FFFD after repairs: {body.count(FFFD)})")
    return body

# ---------- assemble ----------
def build(lang, markers, folios):
    ar = lang == "ar"; sel = lambda k: f".{k}"
    css_parts, books, log = [], {}, []
    fonts = ""
    entries = []  # (id, level, label)
    b1_text = read(SRC["en"][1][1]) if not ar else ""
    for key, path in SRC[lang]:
        t = read(path)
        if ar and not fonts: fonts = "\n".join(re.findall(r"@font-face\s*\{[^{}]*\}", t))
        css = re.search(r"<style[^>]*>(.*?)</style>", t, re.S).group(1)
        css_parts.append(scope_css(css, sel(key)))
        body = t[t.find("<body"):]; body = body[body.find(">")+1: body.rfind("</body>")]
        if lang == "en" and key == "b1": body = remove_moved(body, log)
        if lang == "en": body = clean_en(body, log, key)
        secs = [s for s in top_level(body) if not (set(cls(s[1])) & DROP_CLASSES)]
        books[key] = secs

    N = [0]
    def mark(label, level):
        N[0] += 1; i = f"t{N[0]:03d}"
        entries.append((i, level, label))
        return i

    TITLES = {
     "en": {"b0": ("BOOK ZERO · GENESIS", "The First Cell", "“Population: One.”"),
            "b1": ("BOOK ONE", "The Republic of Cells", ""),
            "b2": ("BOOK TWO", "State of War", "")},
     "ar": {"b0": ("الكتاب صفر · التأسيس", "الخلية الأولى", "«التعداد السكّاني: واحد.»"),
            "b1": ("الكتاب الأول", "جمهورية الخلايا", "«لا أحد يعرف الحكاية كاملة.»"),
            "b2": ("الكتاب الثاني", "حالة حرب", "«لا أحد يرى كل شيء.»")}}[lang]
    mk = lambda i: f'<span class="mk" id="{i}">⟦{i}⟧</span>' if markers else f'<span id="{i}"></span>'

    body = []
    for key, _ in SRC[lang]:
        lab, title, epi = TITLES[key]
        pid = mark(f"{lab} — {title}", 0)
        body.append(f'<section class="partpage">{mk(pid)}<div class="plabel">{lab}</div><h1>{title}</h1>'
                    + (f'<div class="pepi">{epi}</div>' if epi else "") + '</section>')
        body.append(f'<div class="bk {key}">')
        seen_mov = set()
        for tag, attrs, h in books[key]:
            c = cls(attrs); label = None
            if key == "b1" and ar:
                if "chapter-page" in c:
                    mv = plain((re.search(r'<div class="chapter-movement">(.*?)</div>', h, re.S) or [0, ""])[1])
                    if mv.startswith("الحركة") and mv not in seen_mov: seen_mov.add(mv); label = mv
                    elif not seen_mov and not label and "استهلال" in heading_of(h): label = heading_of(h); seen_mov.add("pro")
            elif "chapter" in c or "chapter-page" in c:
                label = heading_of(h)
            if label:
                i = mark(label, 1)
                h = re.sub(r"(<[a-z]+[^>]*>)", lambda m: m.group(1) + mk(i), h, count=1)
            body.append(h)
        body.append("</div>")

    # contents
    f = folios or {}
    rows = []
    for i, lvl, label in entries:
        pg = f.get(i, "000")
        rows.append(f'<a class="toc{lvl}" href="#{i}"><span class="tl">{H.escape(label)}</span><span class="tf">{pg}</span></a>')
    toc_title = "المحتويات" if ar else "Contents"
    toc = f'<section class="contents"><h2>{toc_title}</h2>{"".join(rows)}</section>'

    if ar:
        tp = ('<section class="titlepage2"><div class="tsmall">الطبعة الكاملة</div><h1>جمهورية الخلايا</h1><div class="trule"></div>'
              '<div class="tvols">الكتاب صفر · الكتاب الأول · الكتاب الثاني</div><div class="tauth">د. محمد الفاضل</div></section>')
    else:
        tp = ('<section class="titlepage2"><div class="tsmall">THE COMPLETE EDITION</div><h1>The Republic of Cells</h1><div class="trule"></div>'
              '<div class="tvols">Book Zero · Book One · Book Two</div><div class="tauth">Dr. Mohamed El Fadil</div></section>')

    shell_css = f"""
{fonts}
@page {{ size:148mm 210mm; margin:1.85cm 1.95cm 2.1cm 1.95cm; background:#f6f1e7;
  @bottom-center {{ content: counter(page); font-family:{"'Amiri'" if ar else "Georgia"},serif; font-size:8.5pt; color:#7d6738; }} }}
@page nonum {{ margin:0; background:#f6f1e7; @bottom-center {{ content:none; }} }}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{margin:0;padding:0;background:#f6f1e7;color:#1a1410}}
body{{font-family:{"'Amiri','Noto Naskh Arabic',serif" if ar else "Georgia,'Times New Roman',serif"};font-size:{"13pt" if ar else "10.5pt"};line-height:{"2" if ar else "1.72"}}}
.mk{{position:absolute;font:2px/2px Georgia,serif;color:#f6f1e6;white-space:nowrap}}
.titlepage2,.partpage{{page:nonum;height:209mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;break-after:page;break-inside:avoid}}
.titlepage2 h1{{font-size:{"46pt" if ar else "34pt"};color:#7f1717;font-weight:normal;line-height:1.15;margin:.3em 1em}}
.tsmall,.plabel{{color:#7d6738;letter-spacing:{"0" if ar else ".2em"};font-size:{"13pt" if ar else "9pt"}}}
.trule{{width:26mm;height:.6pt;background:#c4a35a;margin:8mm 0}}
.tvols{{font-size:{"15pt" if ar else "11pt"};font-style:{"normal" if ar else "italic"};color:#52483c}}
.tauth{{margin-top:22mm;font-size:{"14pt" if ar else "11pt"}}}
.partpage h1{{font-size:{"38pt" if ar else "30pt"};color:#7f1717;font-weight:normal;margin:.25em 1em}}
.pepi{{margin-top:12mm;color:#52483c;font-style:{"normal" if ar else "italic"}}}
.contents{{break-after:page;padding-top:6mm}}
.contents h2{{text-align:center;color:#7f1717;font-weight:normal;font-size:{"22pt" if ar else "18pt"};margin:0 0 8mm}}
.contents a{{display:flex;gap:3mm;align-items:baseline;text-decoration:none;color:inherit;font-size:{"12pt" if ar else "9.5pt"};line-height:{"1.7" if ar else "1.45"};padding:.5mm 0}}
.contents a.toc0{{margin-top:4mm;color:#7f1717;font-weight:bold}}
.contents a.toc1{{padding-{"right" if ar else "left"}:5mm}}
.contents .tl{{flex:none;max-width:78%}}
.contents a::after{{content:"";order:1;flex:1;border-bottom:1px dotted #a89968;transform:translateY(-3px)}}
.contents .tf{{order:2;font-variant-numeric:tabular-nums;color:#7d6738}}
.bk{{display:block}}
"""
    doc = (f'<!DOCTYPE html><html lang="{lang}" dir="{"rtl" if ar else "ltr"}"><head><meta charset="utf-8">'
           f'<title>{"جمهورية الخلايا — الطبعة الكاملة" if ar else "The Republic of Cells — The Complete Edition"}</title>'
           f'<style>{shell_css}\n' + "\n".join(css_parts) + f'</style></head><body>{tp}{toc}' + "\n".join(body) + '</body></html>')
    return doc, entries, log

if __name__ == "__main__":
    lang, markers, fol = sys.argv[1], sys.argv[2] == "1", sys.argv[3]
    folios = json.load(open(fol)) if fol != "-" else None
    doc, entries, log = build(lang, markers, folios)
    name = {"en": "Republic-of-Cells-Complete-English", "ar": "جمهورية-الخلايا-الطبعة-الكاملة"}[lang]
    out = OUT / (name + (".markers" if markers else "") + ".html")
    out.write_text(doc, encoding="utf8")
    json.dump(entries, open(OUT / f"entries_{lang}.json", "w"), ensure_ascii=False)
    if log: (OUT / "moved_blocks_en.tsv").write_text("\n".join(log), encoding="utf8")
    print(out, len(doc), "entries", len(entries))
