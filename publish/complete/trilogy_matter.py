"""
Essential Front Matter & Back Matter for the Complete Trilogy Omnibus Editions
(English & Arabic):
- Copyright & Edition Notice
- Dedication
- Epigraph
- A Note on the Four Voices
- Dramatis Personae (Citizens of the Republic)
- Author's Note & Scientific Provenance
- Acknowledgments
- About the Author (sourced from fadil369.github.io)
- Also by the Author (creatively curated from Google Drive `books-store`)
- Fine-Press Colophon
"""

# ============================================================================
# ENGLISH FRONT MATTER & BACK MATTER
# ============================================================================

EN_FRONT_MATTER = """
<section class="copyright-page">
  <div class="cp-block">
    <p class="cp-title"><strong>The Republic of Cells — The Complete Trilogy Edition</strong></p>
    <p><em>Book Zero: The First Cell · Book One: The Republic of Cells · Book Two: State of War</em></p>
    <p class="cp-space">Copyright © 2026 Dr. Mohamed El Fadil, MD. All rights reserved.</p>
    <p>This is a work of literary fiction grounded in contemporary cellular biology, immunology, and genomics. No part of this publication may be reproduced, stored in a retrieval system, or transmitted in any form without the prior written permission of the author, except for brief quotations in critical reviews and scholarly articles.</p>
    <p class="cp-space">First Complete Trilogy Edition · 2026 · Riyadh, Saudi Arabia</p>
    <p>Author Portal: fadil369.github.io · ORCID: 0009-0003-7485-3575</p>
    <p class="cp-quote"><em>“Nobody knows the whole story.”</em></p>
  </div>
</section>

<section class="dedication-page">
  <div class="ded-ornament">✦</div>
  <p class="ded-text">To the thirty trillion silent citizens<br>who kept their shifts through every night I stood in the ICU,<br>to every patient who ever waited for an envelope to open,<br>and to the hand held quietly beside the bed.</p>
</section>

<section class="epigraph-front">
  <div class="epi-quote">“Begin in the dark.<br>Not the dark of a room. The dark before rooms.<br>Before eyes.<br>And then — a heartbeat.”</div>
  <div class="epi-attr">— From the Archives of the First Silence</div>
</section>

<section class="voices-note">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">A Note on the Four Voices</h2>
  <p class="lead">This trilogy is told from inside a civilization of thirty trillion citizens who do not know they belong to a body, a person, or a story. To hear them without breaking their silence, the narrative moves across four distinct registers:</p>
  <div class="voice-card">
    <div class="voice-name">I · Register A — The Broadcast</div>
    <p>Clipped, pronoun-free telemetry dispatched across vascular and neural corridors. It reports pressure, oxygen, breach, and repair without ever asking <em>why</em>.</p>
  </div>
  <div class="voice-card">
    <div class="voice-name">II · Register B — The Citizen</div>
    <p>The intimate interiority of a single cell or organelle — an erythrocyte, a platelet, a macrophage, a mitochondrion — acting with total fidelity toward a whole it can never perceive.</p>
  </div>
  <div class="voice-card">
    <div class="voice-name">III · Register C — The Clinical Record</div>
    <p>Cold institutional prose from the world beyond the skin: embryology logs, surgical pathology reports, flow cytometry, and predictive oncology charts — the external mirror of the Republic's hidden wars.</p>
  </div>
  <div class="voice-card">
    <div class="voice-name">IV · The Silence &amp; The Spokesperson</div>
    <p>The Silence archives phenomena the Republic records yet cannot decode: lullabies, grief, laughter, prayer, peace. Upstairs, the Spokesperson narrates a life it believes it authored — never guessing who truly cast the vote.</p>
  </div>
</section>
"""

EN_BACK_MATTER = {
    "dramatis": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">Citizens of the Republic — A Field Guide</h2>
  <div class="cast-grid">
    <div class="cast-item"><strong>The Zygote (Book Zero)</strong> — <em>“Population: One.”</em> Two half-scriptures meeting in the salt dark; the single room from which thirty trillion citizens descend.</div>
    <div class="cast-item"><strong>Syncytin-1 (ERVW-1)</strong> — <em>“The enemy who stayed to build the wall.”</em> A domesticated ancient retrovirus awakened to fuse the placental bridge.</div>
    <div class="cast-item"><strong>Ery (The Erythrocyte)</strong> — <em>“Carry without knowing.”</em> Surrenders its nucleus in the marrow to carry a billion iron atoms across 250,000 circuits over 120 days.</div>
    <div class="cast-item"><strong>Thrombi (The Platelet)</strong> — <em>“Forty-second hero.”</em> A shard of a megakaryocyte tumbling through the river, waiting for the single tear that will end it.</div>
    <div class="cast-item"><strong>The Sentinel (The Macrophage)</strong> — <em>“Trust kills; paranoia saves.”</em> Descended from embryonic yolk-sac scouts older than bone, inspecting borders through CD47 and pattern sensors.</div>
    <div class="cast-item"><strong>The Neutrophil</strong> — <em>“Act now, understand never.”</em> First responder of the marrow; lives hours in blood, days in tissue, casting its own DNA as a net.</div>
    <div class="cast-item"><strong>The Antibody</strong> — <em>“There is a shape.”</em> Sculpted for one enemy alone, surviving after the war as a living memory of a face.</div>
    <div class="cast-item"><strong>The Hepatocyte (Liver)</strong> — <em>“Nothing is pure.”</em> The Republic's quiet alchemist, converting toxins and entropy into usable currency.</div>
    <div class="cast-item"><strong>The Mitochondrion</strong> — <em>“The Ancient Treaty.”</em> A billion-year-old guest carrying its own circular 37-gene scripture, powering both guardian and traitor alike.</div>
    <div class="cast-item"><strong>The Podocyte (Kidney)</strong> — <em>“There is a balance.”</em> Interlocking molecular judge filtering 180 liters a day to decide what the Republic keeps and discards.</div>
    <div class="cast-item"><strong>The Engineer (CRISPR) &amp; Archivist Tau (Book Two)</strong> — An outside molecular scalpel quoting twenty letters of Scripture, and the microtubule keeper whose tangled roads seal memory shut.</div>
    <div class="cast-item"><strong>The Spokesperson</strong> — The conscious voice upstairs, rehearsing speeches for verdicts already passed by thirty trillion blind citizens below.</div>
  </div>
</section>
""",
    "science": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">Author's Note &amp; Scientific Provenance</h2>
  <p class="lead">Every metaphor in <em>The Republic of Cells</em> rests on verifiable human biology. While the voices of the citizens are works of literary imagination, their lifespans, migrations, treaties, and failures follow contemporary peer-reviewed science:</p>
  <ul class="sci-list">
    <li><strong>Population &amp; Vascular Scale:</strong> Approximately 30 trillion human cells (~25 trillion erythrocytes) and ~38 trillion commensal bacteria (Sender, Fuchs &amp; Milo, <em>PLoS Biology</em> 2016), linked by ~9,000–19,000 km of blood vessels (Poole et al., <em>Microcirculation</em> 2021).</li>
    <li><strong>Genesis &amp; The Viral Placenta:</strong> Human Endogenous Retrovirus <em>ERVW-1</em> (<em>Syncytin-1</em>) enables placental syncytiotrophoblast fusion (Mi et al., <em>Nature</em> 2000); healthy fetal development occurs in a sterile womb with microbial colonization beginning at birth (Kennedy et al., <em>Nature</em> 2023).</li>
    <li><strong>Ancient Residents &amp; Tunneling Nanotubes:</strong> Human mitochondrial DNA encodes 37 genes across 16,569 bp (Anderson et al., <em>Nature</em> 1981). Cancer cells physically siphon mitochondria from attacking CD8⁺ T-cells via actin tunneling nanotubes (Saha et al., <em>Nature Nanotechnology</em> 2022).</li>
    <li><strong>Immunity, Mosaicism &amp; Neurobiology:</strong> Tissue-resident macrophages originate in the embryonic yolk sac and carry epigenetic trained immunity (Gomez Perdiguero et al., <em>Nature</em> 2015; Netea et al., <em>Science</em> 2016); cortical neurons exhibit somatic <em>LINE-1</em> mosaicism (Coufal et al., <em>Nature</em> 2009); mesolimbic dopamine from the midbrain Ventral Tegmental Area (VTA) encodes Reward Prediction Error (Schultz et al., <em>Science</em> 1997).</li>
  </ul>
</section>
""",
    "acknowledgments": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">Acknowledgments</h2>
  <p class="lead">This trilogy was written across quiet hours between hospital shifts, emergency rooms, neurosurgical handovers, intensive care units, and lines of code.</p>
  <p>My deepest gratitude goes to the physicians, nurses, pathologists, and patients whose resilience taught me that every clinical chart conceals an epic civilization fighting silently in the dark. To my mentors in medicine and healthcare improvement, to my colleagues at BrainSAIT in Riyadh, and to every reader who has walked beside Ery, Thrombi, and the Sentinel from the first heartbeat to the last — thank you for listening to the Silence.</p>
</section>
""",
    "about": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">About the Author</h2>
  <p class="lead"><strong>Dr. Mohamed El Fadil, MBBS (MD)</strong> is a physician, author, clinical AI architect, and founder of <strong>BrainSAIT</strong> in Riyadh, Saudi Arabia. His work lives at the intersection of bedside medicine, human-centered systems engineering, and philosophical literature.</p>
  <p>Beginning his medical journey in 2010 and earning his Bachelor of Medicine &amp; Surgery (MBBS) from the International University of Africa, Dr. El Fadil has practiced across some of medicine's highest-acuity frontiers: <strong>Emergency Medicine</strong> (Rafa Medical Center, Riyadh), <strong>Neurosurgery</strong> (Aster Sanad Hospital), <strong>Critical Care &amp; ICU</strong> (Anfas Medical Care Hospital), and corporate clinical governance and revenue-cycle review across six hospital branches (Al Hayat National Hospital). He is an Improvement Advisor fellow with the Institute for Healthcare Improvement (IHI) and holds credentials in Healthcare AI Integration (WHO) and FHIR/HL7 clinical interoperability.</p>
  <p>As Founder &amp; CEO of <strong>BrainSAIT</strong> (established 2019), he architects verifiable, physician-centered healthcare infrastructure — including the BrainSAIT Provider Registry (BPR), ClinicFlow, and Doctor OS (BOS) — and is the author of open-source medical Python packages (<em>brainsait-pyheart</em> and <em>brainsait-pybrain</em>). Across his fiction and technical monographs alike, his guiding thesis remains constant: <em>the human being is never merely data; beneath every system lives a fragile, luminous republic worthy of dignity and craft.</em></p>
  <div class="author-links">Web: fadil369.github.io &nbsp;·&nbsp; ORCID: 0009-0003-7485-3575 &nbsp;·&nbsp; GitHub: github.com/Fadil369</div>
</section>
""",
    "other_books": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">Also by Dr. Mohamed El Fadil</h2>
  <p class="books-intro">From philosophical fiction to clinical AI architecture, the complete library of Dr. Mohamed El Fadil spans four interconnected shelves — each asking how complex systems, biological or digital, serve the human soul:</p>

  <div class="shelf">
    <div class="shelf-title">I · Literary Fiction &amp; Philosophical Novels</div>
    <ul class="book-list">
      <li><strong>Between One Beat and Another</strong> (<em>بين نبضةٍ وأخرى</em> — Arabic &amp; English Editions) — An intimate meditation on the fragile interval between two heartbeats, where memory, love, and clinical vigilance collide.</li>
      <li><strong>The Virtuous State</strong> — A philosophical inquiry into governance, justice, and moral architecture in a fractured modern age.</li>
      <li><strong>All Men</strong> — A literary portrait of duty, endurance, and the unspoken weight carried across generations.</li>
    </ul>
  </div>

  <div class="shelf">
    <div class="shelf-title">II · Healthcare, Medicine &amp; Clinical Intelligence</div>
    <ul class="book-list">
      <li><strong>Leading Joy in Healthcare</strong> · <strong>The Hospital at Home</strong> · <strong>The Decentralized Hospital</strong> — Reimagining compassionate, distributed, physician-led care beyond institutional walls.</li>
      <li><strong>Clinical Code</strong> · <strong>Digital Health Bridge</strong> · <strong>BrainSAIT Health OS</strong> · <strong>Healthcare AI 2025</strong> · <strong>BrainSAIT AI Masterclass</strong> — Practical blueprints for safe, verifiable clinical AI.</li>
      <li><strong>Saudi Health Transformation</strong> · <strong>Saudi Health Innovation Guide</strong> · <strong>Etimad &amp; NPHIES Integration</strong> — Sovereign interoperability and national health-system modernization.</li>
    </ul>
  </div>

  <div class="shelf">
    <div class="shelf-title">III · AI Strategy, Writing &amp; Sovereign Systems</div>
    <ul class="book-list">
      <li><strong>The Outlier Equation</strong> · <strong>From Mind to Market</strong> · <strong>The AI Skill Economy</strong> · <strong>Professional Writing Mastery</strong> — Craft, leverage, and clarity for thinkers and builders in the age of intelligence.</li>
      <li><strong>One Ecosystem, Limitless Intelligence</strong> · <strong>Private AI Blueprint</strong> · <strong>The Ultimate Persistent AI Agent</strong> · <strong>Voice Agent Production Blueprint</strong> · <strong>Solo AI Business Blueprint</strong>.</li>
    </ul>
  </div>

  <div class="shelf">
    <div class="shelf-title">IV · Systems Engineering &amp; Digital Autonomy</div>
    <ul class="book-list">
      <li><strong>Digital Autonomy Blueprint</strong> · <strong>One Million RPS Achieved</strong> · <strong>Apple AI Anatomy</strong> · <strong>The API Blueprint</strong> · <strong>Stealth Python Networking</strong>.</li>
    </ul>
  </div>
</section>
""",
    "colophon": """
<section class="colophon-page">
  <div class="ded-ornament">✦ ✦ ✦</div>
  <div class="colo-title">COLOPHON</div>
  <p>This Complete Trilogy Collector's Edition of <em>The Republic of Cells</em> (Book Zero, Book One, and Book Two) was typeset in Georgia serif and monospace clinical registers on A5 archival-cream pages (148 × 210 mm), with bespoke full-bleed cover and volume divider illustrations.</p>
  <p class="colo-year">Riyadh · 2026</p>
</section>
""",
}


# ============================================================================
# ARABIC FRONT MATTER & BACK MATTER
# ============================================================================

AR_FRONT_MATTER = """
<section class="copyright-page">
  <div class="cp-block">
    <p class="cp-title"><strong>جمهورية الخلايا — الطبعة الكاملة (الثلاثية)</strong></p>
    <p>الكتاب صفر: الخلية الأولى · الكتاب الأول: جمهورية الخلايا · الكتاب الثاني: حالة حرب</p>
    <p class="cp-space">تأليف: الدكتور محمد الفاضل</p>
    <p>جميع الحقوق محفوظة © ٢٠٢٦ للدكتور محمد الفاضل.</p>
    <p>هذا عمل أدبي روائي يستند إلى حقائق علم الأحياء الخلوي والمناعة والجينوم المعاصر. لا يجوز نشر هذا العمل أو نسخه أو تخزينه أو توزيعه بأي وسيلة كانت إلّا بإذنٍ خطّيٍّ مسبق من المؤلف، باستثناء الاقتباسات الموجزة لأغراض النقد والدراسة الأدبية.</p>
    <p class="cp-space">الطبعة الكاملة الأولى · ٢٠٢٦ · الرياض، المملكة العربية السعودية</p>
    <p>بوابة المؤلف: fadil369.github.io · المعرّف البحثي ORCID: 0009-0003-7485-3575</p>
    <p class="cp-quote">«لا أحد يعرف الحكاية كاملة.»</p>
  </div>
</section>

<section class="dedication-page">
  <div class="ded-ornament">✦</div>
  <p class="ded-text">إلى الثلاثين تريليون مواطنٍ صامت<br>الذين ظلّوا في نوباتِ حراستهم كلّ ليلةٍ وقفتُها في العناية المركّزة،<br>وإلى كلّ مريضٍ انتظرَ يومًا أن يُفتَح ظرف،<br>وإلى الكفِّ التي اشتدّت برفقٍ إلى جوار السرير.</p>
</section>

<section class="epigraph-front">
  <div class="epi-quote">«ابدأ من العتمة.<br>ليست عتمةَ غرفة، بل العتمةَ التي سبقت الغُرَف.<br>سبقت العيون.<br>ثمّ — نبضةٌ واحدة.»</div>
  <div class="epi-attr">— من محفوظات الصمت الأوّل</div>
</section>

<section class="voices-note">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">مدخلٌ إلى الأصوات الأربعة</h2>
  <p>تُروى هذه الثلاثية من داخل حضارةٍ تضمّ ثلاثين تريليون مواطن لا يعرفون أنّهم يسكنون جسدًا أو إنسانًا أو حكاية. وكي نسمعهم دون أن نكسر صمتَهم، يتحرّك السرد عبر أربعةِ سجلّاتٍ متمايزة:</p>
  <div class="voice-card">
    <div class="voice-name">أوّلًا · البثّ (السجلّ أ)</div>
    <p>برقيّاتٌ مقتضبةٌ بلا ضمائر تُبَثّ عبر الأنهار الدموية والممرّات العصبية؛ تُبلّغ عن الضغط والأكسجين والاختراق والترميم دون أن تسأل يومًا: <em>لماذا؟</em></p>
  </div>
  <div class="voice-card">
    <div class="voice-name">ثانيًا · المواطن (السجلّ ب)</div>
    <p>العالم الداخليُّ الحميمُ لخليةٍ واحدة أو عُضيّةٍ واحدة — خليةٌ حمراء، صفيحةٌ دموية، حارسٌ بلعميّ، ميتوكوندريون — تؤدّي أمانتها بإخلاصٍ مطلقٍ لكلٍّ لن تُبصره أبدًا.</p>
  </div>
  <div class="voice-card">
    <div class="voice-name">ثالثًا · السجلّ السريريّ (السجلّ ج)</div>
    <p>لغةُ المؤسّسةِ الباردةُ القادمةُ من خارج الجلد: تقارير الأجنّة، خزعات التشريح المرضي، التدفّق الخلوي، ونماذج الأورام التنبّؤية — المرآة الخارجية لحروب الجمهورية الخفية.</p>
  </div>
  <div class="voice-card">
    <div class="voice-name">رابعًا · الصمت والناطق الرسمي</div>
    <p>يُؤرشفُ «الصمت» ظواهرَ تسجّلها الجمهورية وتعجز عن تفسيرها: التهويدات، الحزن، الضحك، الدعاء، السلام. وفي الأعلى، يروي «الناطق الرسمي» حياةً يظنّ أنّه مؤلّفها — دون أن يدري مَن الذي صوّت حقًّا.</p>
  </div>
</section>
"""

AR_BACK_MATTER = {
    "dramatis": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">سجلّ مواطني الجمهورية — دليل الشخصيات</h2>
  <div class="cast-grid">
    <div class="cast-item"><strong>الخلية الأولى / اللاقحة (الكتاب صفر)</strong> — «التعداد: واحد.» نصفا سِفرٍ يلتقيان في العتمة المالحة؛ الغرفةُ الوحيدة التي ينحدر منها ثلاثون تريليون مواطن.</div>
    <div class="cast-item"><strong>سينسيتين-١ (ERVW-1)</strong> — «العدوّ الذي بقي ليبني السور.» فيروسٌ قديمٌ مستأنسٌ أُوقظَ ليصهرَ الجسر المشيميّ.</div>
    <div class="cast-item"><strong>إري (الخلية الحمراء)</strong> — «احمل دون أن تعرف.» تخلع نواتها في النخاع لتحمل أكثر من مليار ذرّة حديد عبر ٢٥٠٬٠٠٠ دورة خلال ١٢٠ يومًا.</div>
    <div class="cast-item"><strong>ثرومبي (الصفيحة الدموية)</strong> — «بطلُ الأربعين ثانية.» شظيةٌ من خلية النوّاء تدور في النهر منتظرةً التمزّق الواحد الذي يُنهيها.</div>
    <div class="cast-item"><strong>الحارس (البَلعَميّة)</strong> — «الثقة تقتل، والارتياب يُنقذ.» سليلُ كشّافة كيس المحّ الأقدم من العظم، يفحص الحدود عبر CD47 ومستشعرات الأنماط.</div>
    <div class="cast-item"><strong>الخلية العَدِلة (Neutrophil)</strong> — «تصرّف الآن، لا تفهم أبدًا.» المستجيبُ الأوّل الذي يعيش ساعاتٍ في الدم وأيامًا في الأنسجة ويُلقي بحمضه النوويّ شبكةً في وجه الغزاة.</div>
    <div class="cast-item"><strong>الجسم المضاد</strong> — «هناك شكل.» يُنحتُ لعدوٍّ واحدٍ بعينه، ويبقى بعد الحرب ذاكرةً حيّةً لوجهٍ لن يُنسى.</div>
    <div class="cast-item"><strong>الخلية الكبدية</strong> — «لا شيء نقي.» خيميائيّ الجمهورية الهادئ الذي يحوّل السموم والفوضى إلى عملةٍ قابلةٍ للحياة.</div>
    <div class="cast-item"><strong>الميتوكوندريون</strong> — «المعاهدة القديمة.» نزيلٌ أقدمُ من الجمهورية بمليار عام يحمل سِفرَه الدائريّ ذا السبعة والثلاثين جينًا، يُشعل النار للحارس والخائن على السواء.</div>
    <div class="cast-item"><strong>الخلية الرِّجلية (الكُلية)</strong> — «هناك توازن.» قاضٍ جزيئيّ يُرشّح ١٨٠ لترًا يوميًا ليقرّر ما تُبقيه الجمهورية وما تطرحه.</div>
    <div class="cast-item"><strong>المهندس (كريسبر) وأمين الأرشيف تاو (الكتاب الثاني)</strong> — مبضعٌ جزيئيٌّ قادمٌ من الخارج يقتبس عشرين حرفًا من السِّفر، وحافظُ السقالات العصبية الذي تُغلق طرقه المتشابكةُ غُرفَ الذاكرة.</div>
    <div class="cast-item"><strong>الناطق الرسمي</strong> — الصوت الواعي في الأعلى، يتدرّب على خطاباتٍ لأحكامٍ أصدرتها بالفعل ثلاثون تريليون خليةٍ صامتة في الأسفل.</div>
  </div>
</section>
""",
    "science": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">كلمة المؤلف والمصادر العلمية</h2>
  <p>تقوم كلُّ استعارةٍ في ثلاثية «جمهورية الخلايا» على حقائق بيولوجية محكّمة. فبينما تنتمي أصواتُ المواطنين إلى الخيال الأدبي، تخضع أعمارهم وهجراتهم ومعاهداتهم لأدقّ ما توصّل إليه العلم المعاصر:</p>
  <ul class="sci-list">
    <li><strong>التعداد السكّاني والشبكة الوعائية:</strong> نحو ٣٠ تريليون خلية بشرية (منها ~٢٥ تريليون خلية حمراء) ونحو ٣٨ تريليون بكتيريا متعايشة (Sender et al., <em>PLoS Biology</em> 2016)، تربطها شبكة أوعية دموية تمتدّ بين ٩٬٠٠٠ و١٩٬٠٠٠ كيلومتر (Poole et al., <em>Microcirculation</em> 2021).</li>
    <li><strong>التأسيس والمشيمة الفيروسية:</strong> يبني الجين الفيروسي المستأنس <em>ERVW-1</em> (سينسيتين-١) الجسرَ المشيميّ (Mi et al., <em>Nature</em> 2000)، وينمو الجنين في رحمٍ معقّمٍ ليبدأ استيطان الميكروبيوم عند لحظة الولادة (Kennedy et al., <em>Nature</em> 2023).</li>
    <li><strong>النزلاء القدامى والأنابيب النانوية:</strong> يحمل جينوم الميتوكوندريا البشري ٣٧ جينًا بالضبط في ١٦٬٥٦٩ زوجًا قاعديًا (Anderson et al., <em>Nature</em> 1981)، وتمدّ الخلايا السرطانية أنابيب نانوية من الأكتين لسرقة الميتوكوندريا من الخلايا التائية القاتلة (Saha et al., <em>Nature Nanotechnology</em> 2022).</li>
    <li><strong>المناعة والتنوّع العصبي:</strong> تنحدر البلاعم المقيمة من كيس المحّ الجنيني وتحمل ذاكرةً مناعيةً فوق-جينية (Gomez Perdiguero 2015؛ Netea 2016)، وتحمل العصبونات القشرية بصماتِ تنوّعٍ جينيّ عبر عناصر <em>LINE-1</em> (Coufal 2009)، بينما يُرمِّز الدوبامين الصادر من المنطقة السقيفية البطنية (VTA) خطأ توقّع المكافأة (Schultz 1997).</li>
  </ul>
</section>
""",
    "acknowledgments": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">شكر وتقدير</h2>
  <p>كُتبت هذه الثلاثية في الساعاتِ الهادئةِ بين نوباتِ الطوارئ، وجراحةِ الأعصاب، والعناية المركّزة، وسطورِ البرمجة.</p>
  <p>أعمقُ الامتنان للأطباء والممرضين وأخصائيي التشريح المرضي، وللمرضى الذين علّمني صمودُهم أنّ خلفَ كلّ ملفٍّ سريريٍّ حضارةً ملحميةً تقاتلُ بصمتٍ في العتمة. وإلى أساتذتي في الطب وتحسين الجودة الصحية، وزملائي في BrainSAIT بالرياض، وإلى كلّ قارئٍ رافقَ إري وثرومبي والحارس من النبضة الأولى حتى الأخيرة — شكرًا لإصغائكم إلى الصمت.</p>
</section>
""",
    "about": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">عن المؤلف</h2>
  <p><strong>الدكتور محمد الفاضل</strong> طبيبٌ، وروائيّ، ومهندسُ أنظمةِ ذكاءٍ اصطناعيٍّ سريريّ، ومؤسّس شركة <strong>BrainSAIT</strong> في الرياض بالمملكة العربية السعودية. يقعُ مشروعه الفكريُّ والأدبيُّ عند نقطةِ الالتقاء بين طبّ السرير، وهندسةِ النظم الصحية الموثّقة، والأدبِ الفلسفيّ.</p>
  <p>بدأت مسيرتُه الطبية عام ٢٠١٠ بحصوله على بكالوريوس الطب والجراحة (MBBS) من جامعة إفريقيا العالمية، وعمل في أشدّ الميادين السريرية حساسيةً وإلحاحًا: <strong>طبّ الطوارئ</strong> (مركز رافا الطبي بالرياض)، و<strong>جراحة الأعصاب</strong> (مستشفى أستر سند)، و<strong>العناية المركّزة والحرجة</strong> (مستشفى أنفاس للرعاية الطبية)، ثمّ طبيبًا مؤسسيًا لمراجعة المطالبات وإدارة دورة الإيرادات عبر ستة فروع لمستشفيات الحياة الوطنية. وهو زميلُ برنامج «مستشار تحسين الجودة» بمعهد تحسين الرعاية الصحية (IHI)، وحاصلٌ على شهادات متخصصة في دمج الذكاء الاصطناعي في الرعاية الصحية (منظمة الصحة العالمية) والتوافق التشغيلي الصحي (FHIR / HL7).</p>
  <p>بصفته المؤسّس والرئيس التنفيذي لـ <strong>BrainSAIT</strong> (منذ ٢٠١٩)، يطوّر بنيةً تحتيةً صحيةً قابلةً للتحقّق تضع الطبيب في مركز القرار — مثل سجلّ مقدّمي الرعاية (BPR) وClinicFlow وDoctor OS — وله حُزَمٌ برمجيةٌ طبية مفتوحة المصدر (<em>brainsait-pyheart</em> و<em>brainsait-pybrain</em>). وبين رواياته ومؤلفاته التقنية، تظلّ أطروحته واحدة: <em>الإنسانُ ليس مجرّد بيانات؛ خلفَ كلّ نظامٍ تسكنُ جمهوريةٌ هشّةٌ ومضيئةٌ تستحقُّ الكرامة والإتقان.</em></p>
  <div class="author-links">الموقع: fadil369.github.io &nbsp;·&nbsp; ORCID: 0009-0003-7485-3575 &nbsp;·&nbsp; GitHub: github.com/Fadil369</div>
</section>
""",
    "other_books": """
<section class="back-chapter">
  <div class="chapter-ornament">✦ ✦ ✦</div>
  <h2 class="chapter-title">أعمالٌ أخرى للدكتور محمد الفاضل</h2>
  <p class="books-intro">من الرواية الفلسفية إلى هندسة الذكاء الاصطناعي السريري، تمتدّ مكتبة الدكتور محمد الفاضل عبر أربعةِ رفوفٍ متكاملة، يطرح كلٌّ منها السؤالَ ذاتَه: كيف تخدمُ الأنظمةُ المعقّدة — حيويةً كانت أم رقمية — كرامةَ الإنسان؟</p>

  <div class="shelf">
    <div class="shelf-title">أوّلًا · الأدب الروائي والفلسفي</div>
    <ul class="book-list">
      <li><strong>بين نبضةٍ وأخرى</strong> (<em>Between One Beat and Another</em> — باللغتين العربية والإنجليزية) — تأمّلٌ روائيٌّ حميمٌ في البرزخ الهشّ بين نبضتَين، حيث تلتقي الذاكرةُ والحبُّ واليقظةُ السريرية.</li>
      <li><strong>الدولة الفاضلة</strong> (<em>The Virtuous State</em>) — استقصاءٌ فلسفيٌّ في الحوكمة والعدالة وبنية المعنى في عالمٍ متشظٍّ.</li>
      <li><strong>كلّ الرجال</strong> (<em>All Men</em>) — لوحةٌ أدبيةٌ عن الواجب والصمود والثقلِ غير المعلَن عبر الأجيال.</li>
    </ul>
  </div>

  <div class="shelf">
    <div class="shelf-title">ثانيًا · الطب والذكاء الاصطناعي الصحي</div>
    <ul class="book-list">
      <li><strong>قيادة البهجة في الرعاية الصحية</strong> (<em>Leading Joy in Healthcare</em>) · <strong>المستشفى في المنزل</strong> (<em>The Hospital at Home</em>) · <strong>المستشفى اللامركزي</strong> (<em>The Decentralized Hospital</em>) — إعادة تصور رعايةٍ صحيةٍ إنسانيةٍ وموزّعة تتجاوز جدران المؤسّسة التقليدية.</li>
      <li><strong>الشيفرة السريرية</strong> (<em>Clinical Code</em>) · <strong>جسر الصحة الرقمية</strong> (<em>Digital Health Bridge</em>) · <strong>نظام BrainSAIT الصحي</strong> · <strong>الذكاء الاصطناعي الصحي ٢٠٢٥</strong>.</li>
      <li><strong>التحوّل الصحي السعودي</strong> · <strong>دليل الابتكار الصحي السعودي</strong> · <strong>تكامل اعتماد ونفيس</strong> (<em>Etimad &amp; NPHIES Integration</em>).</li>
    </ul>
  </div>

  <div class="shelf">
    <div class="shelf-title">ثالثًا · استراتيجية الذكاء الاصطناعي والكتابة الاحترافية</div>
    <ul class="book-list">
      <li><strong>معادلة الاستثنائي</strong> (<em>The Outlier Equation</em>) · <strong>من الفكرة إلى السوق</strong> (<em>From Mind to Market</em>) · <strong>اقتصاد مهارات الذكاء الاصطناعي</strong> · <strong>إتقان الكتابة الاحترافية</strong> (<em>Professional Writing Mastery</em>).</li>
      <li><strong>منظومة واحدة وذكاء بلا حدود</strong> · <strong>مخطط الذكاء الاصطناعي الخاص</strong> · <strong>الوكيل الذكي المستدام</strong> · <strong>هندسة الوكيل الصوتي</strong>.</li>
    </ul>
  </div>

  <div class="shelf">
    <div class="shelf-title">رابعًا · هندسة الأنظمة والاستقلالية الرقمية</div>
    <ul class="book-list">
      <li><strong>مخطط الاستقلالية الرقمية</strong> (<em>Digital Autonomy Blueprint</em>) · <strong>بلوغ مليون طلب في الثانية</strong> (<em>One Million RPS Achieved</em>) · <strong>تشريح ذكاء أبل</strong> (<em>Apple AI Anatomy</em>) · <strong>مخطط واجهات البرمجة</strong> (<em>The API Blueprint</em>).</li>
    </ul>
  </div>
</section>
""",
    "colophon": """
<section class="colophon-page">
  <div class="ded-ornament">✦ ✦ ✦</div>
  <div class="colo-title">بيانات الطبعة</div>
  <p>صُمّمت هذه الطبعة الكاملة للثلاثية (الكتاب صفر، والكتاب الأول، والكتاب الثاني) بخطّ «أميري» العربي الكلاسيكي وبمقاس A5 (١٤٨ × ٢١٠ مم) على خلفية رقّ عتيق، مزوّدةً بأغلفةٍ فنيّةٍ كاملة الهوامش ولوحاتِ فواصلَ مذهّبة لكلّ مجلد.</p>
  <p class="colo-year">الرياض · ٢٠٢٦</p>
</section>
""",
}

MATTER_CSS_COMMON = """
.copyright-page, .dedication-page, .epigraph-front, .colophon-page {
  page-break-before: always;
  page-break-after: always;
  min-height: 162mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 10mm 4mm;
}
.cp-block { max-width: 104mm; font-size: 9.2pt; line-height: 1.75; color: #4a4236; }
.cp-block p { text-align: center; text-indent: 0; margin: 0 0 6px 0; }
.cp-title { font-size: 11pt; color: #8b1a1a; }
.cp-space { margin-top: 12px !important; }
.cp-quote { margin-top: 16px !important; color: #8a7a52; font-style: italic; }
.ded-ornament { color: #c4a35a; font-size: 13pt; letter-spacing: 6px; margin-bottom: 14px; }
.ded-text { max-width: 96mm; text-align: center !important; text-indent: 0 !important; font-style: italic; font-size: 11pt; line-height: 2; color: #2b241c; }
.epi-quote { max-width: 96mm; font-size: 12pt; line-height: 1.95; color: #8b1a1a; font-style: italic; margin-bottom: 12px; }
.epi-attr { font-size: 9pt; color: #8a7a52; letter-spacing: 0.5px; }
.voices-note, .back-chapter { page-break-before: always; }
.voice-card {
  background: #efe7d5;
  border: 0.5pt solid #c4a35a;
  padding: 8px 12px;
  margin: 9px 0;
  break-inside: avoid;
}
.voice-name { color: #8b1a1a; font-weight: bold; font-size: 10pt; margin-bottom: 3px; }
.voice-card p { margin: 0; text-indent: 0; font-size: 9.6pt; line-height: 1.65; }
.cast-grid { display: block; }
.cast-item {
  border-bottom: 0.5pt dotted #c4a35a;
  padding: 5.5px 0;
  font-size: 9.5pt;
  line-height: 1.65;
  break-inside: avoid;
}
.cast-item strong { color: #8b1a1a; }
.sci-list { padding-inline-start: 16px; font-size: 9.4pt; line-height: 1.7; }
.sci-list li { margin-bottom: 8px; text-align: justify; break-inside: avoid; }
.author-links {
  margin-top: 14px;
  padding: 8px 10px;
  background: #efe7d5;
  border-top: 0.6pt solid #c4a35a;
  border-bottom: 0.6pt solid #c4a35a;
  text-align: center;
  font-size: 8.8pt;
  color: #5c5448;
  direction: ltr;
}
.books-intro { font-style: italic; color: #4a4236; text-indent: 0 !important; margin-bottom: 12px !important; }
.shelf { margin: 10px 0 12px 0; break-inside: avoid; }
.shelf-title {
  color: #8b1a1a;
  font-weight: bold;
  font-size: 10pt;
  border-bottom: 0.6pt solid #c4a35a;
  padding-bottom: 3px;
  margin-bottom: 6px;
}
.book-list { padding-inline-start: 16px; margin: 0; font-size: 9.2pt; line-height: 1.68; }
.book-list li { margin-bottom: 5px; text-align: justify; }
.colo-title { color: #8b1a1a; font-size: 10pt; letter-spacing: 2px; margin-bottom: 12px; }
.colophon-page p { max-width: 92mm; text-align: center; text-indent: 0; font-size: 9.5pt; color: #4a4236; line-height: 1.85; }
.colo-year { margin-top: 14px; color: #8a7a52 !important; letter-spacing: 1px; }
"""
