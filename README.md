# Republic of Cells (جمهورية الخلايا)

A bilingual (Arabic/English) novel by Dr. Mohamed El Fadil, MD, narrating the human body as a republic of ~30 trillion citizens — cells that faithfully serve a whole they can never perceive or understand.

## Status

The Arabic edition (`جمهورية الخلايا — الطبعة الكاملة`) is structurally complete: ~148,000 words across ~1,378 printed A5 pages, covering all nine Movements, the Prologue and Closing, the three standalone chapters (the Liver, the Antibody, the Neutral Cell), the additional "New Chapters" (the Vaccine, the Microbiome, the lab-report chapter), the Arabic-only additions (the Mitochondrion, the Kidney, the Second Body), and the three Lost Books (Sleep, Dream, Death). Final production page numbers in the Table of Contents are pending a last pagination pass once content is frozen — see `docs/AUDIT-REPORT.md`.

## Contents

- `THE-REPUBLIC-OF-CELLS-English-Complete-v2.pdf` — the English edition.
- `جمهورية الخلايا — الطبعة الكاملة.pdf` / `.html` — the complete Arabic edition.
- `Republic of Cells Audit Report.txt` — the raw, unedited export of a structural/literary/translation audit of the manuscript-in-progress, plus a reading companion, an original inspired-by short story, and a premium book layout template. Kept as-is for the record.
- `docs/AUDIT-REPORT.md` — a cleaned, de-duplicated, and reorganized edition of the audit above: completeness status, consistency/error findings, literary analysis, the Arabic translation audit, and a de-duplicated priority action list.
- `docs/DEVELOPMENT-ROADMAP.md` — the forward-looking companion: a fix-first checklist, a chapter-outline proposal for the underdeveloped Movement IX, new character concept sketches (the Antibody, the Neutrophil, the Mitochondrion, the Hepatocyte, the Podocyte, the Messenger Hormone), and structural/production ideas for future drafting sessions.
- `docs/WORLD-PRIZE-MASTER-AUDIT.md` — comprehensive 5-agent bilingual (Arabic & English), scientific/genomics, and world-prize architectural audit across Book 1 and Book 2.
- `docs/BOOK-2-STATE-OF-WAR-BLUEPRINT.md` — forensic OCR audit of Part 2 (*حالة حرب / State of War*), 5-Act ~88k-word expansion architecture, original creative scenes (with side-by-side Arabic/English sample), and the 5-plugin editorial studio SOP.
- `docs/BILINGUAL-GLOSSARY.md` — canonical Arabic–English literary and biomedical terminology standard.
- `docs/CANONICAL-BIOLOGY-BIBLE.json` — machine-readable biological and genomic constants with peer-reviewed citations (PMID/DOI) enforced across both books.
- `scripts/clean_arabic_html.py`, `scripts/build_book1_english.py`, `scripts/build_book2_arabic.py`, `scripts/build_book2_english.py`, & `scripts/audit_manuscript.py` — reproducible build pipeline and 46-gate automated QA linter across all 4 Arabic & English HTML/PDF editions.

## Publishable Editions (`publish/`) — The Complete Trilogy (Books 0, 1 & 2)

All six publishable editions (Arabic & English across the full trilogy) are built with bespoke full-bleed collector covers, 100% selectable Unicode, zero encoding/BiDi defects, verified scientific constants, and print-ready A5 typography:

- `publish/Book-0-Arabic-الخلية-الأولى.html` / `.pdf` — **Book 0 · Arabic (*الخلية الأولى* — Genesis Prequel)** from 1 zygote cell (`التعداد السكّاني: واحد`) through 280 days to the first breath (also synced to root `جمهورية_الخلايا_الكتاب_صفر_الخلية_الأولى.pdf`).
- `publish/Book-0-English-The-First-Cell.html` / `.pdf` — **Book 0 · English (*The First Cell* — Genesis Prequel)** in strict 4-voice Register A/B/C/Silence architecture (also synced to root `THE-REPUBLIC-OF-CELLS-Book-0-The-First-Cell-English.pdf`).
- `publish/Book-1-Arabic-جمهورية-الخلايا.html` / `.pdf` — **Book 1 · Arabic** Complete Edition (also synced to root `جمهورية الخلايا — الطبعة الكاملة.pdf`).
- `publish/Book-1-English-The-Republic-of-Cells.html` / `.pdf` — **Book 1 · English** Clean Publishable Edition (also synced to root `THE-REPUBLIC-OF-CELLS-English-Complete-v2.pdf`; 0 `U+FFFF` tofu, deduplicated, Silence II restored, Closing placed at end).
- `publish/Book-2-Arabic-حالة-حرب.html` / `.pdf` — **Book 2 · Arabic (*حالة حرب* / *State of War*)**, 100% selectable Unicode, scientific fixes + Act I TNT bonus scene.
- `publish/Book-2-English-State-of-War.html` / `.pdf` — **Book 2 · English (*State of War*)**, post-envelope war chapters + *The Age of Machines* + *The Heist of the Ancient Residents* + *The Lost Books*.

## License

MIT — see `LICENSE`.