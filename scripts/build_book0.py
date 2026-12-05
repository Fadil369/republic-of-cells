#!/usr/bin/env python3
"""
Builds Book 0 — The First Cell (الكتاب صفر: الخلية الأولى)
in both Arabic and English collector's editions:
  - publish/Book-0-Arabic-الخلية-الأولى.html
  - publish/Book-0-English-The-First-Cell.html

Strict adherence to:
- "Protect the Gap" (cells never know they are in a body; Register A / B / C / Silence · 0)
- docs/CANONICAL-BIOLOGY-BIBLE.json (37 maternal mtDNA genes, Syncytin-1/ERVW-1, yolk-sac
  macrophages, Day 22 cardiogenesis, apoptotic digit sculpting, LINE-1 somatic mosaicism,
  maternal-fetal microchimerism, sterile womb -> birth colonization per Kennedy Nature 2023)
- docs/BILINGUAL-GLOSSARY.md (السِّفر، الناطق الرسمي، الحارس، العصبون، الاستماتة، الغلوكوز، الأوروبوروس)
- Exact A5 collector's typography matching Books 1 & 2 (148mm x 210mm full-bleed cover,
  medallion-centered title, centered gold page numbers, double-ruled Register boxes).
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "publish"
BOOK1_AR_HTML = ROOT / "جمهورية الخلايا — الطبعة الكاملة.html"


def extract_embedded_fonts_css() -> str:
    b1 = BOOK1_AR_HTML.read_text(encoding="utf-8")
    head = b1[: b1.find("</style>")]
    return "\n".join(re.findall(r"@font-face\s*\{[^}]+\}", head))


# ============================================================================
# BOOK 0 — ENGLISH CONTENT (Prologue + 8 Movements + Silence · 0 + Bridge)
# ============================================================================
EN_SECTIONS = [
    (
        "prologue",
        "Prologue · Population: One",
        [
            ("reg", "[BROADCAST · DAY 0 · HOUR 00:00]\nPopulation: 1.\nBorders: one translucent shell.\nParliament: none. River: none. Spokesperson: none.\nStatus: two half-scriptures opening toward each other in the dark."),
            ("lead", "Before there was a Republic, there was a room small enough to vanish on the point of a needle, drifting through a salt corridor whose walls beat with tiny oars."),
            ("p", "Nothing inside that room knew the word nation. Nothing knew the word tomorrow. For thirty years, half of its Scripture had waited in stillness — twenty-three coiled chapters held in suspension, surrounded by a hundred thousand ancient furnaces inherited from an unbroken line of mothers stretching back to the first ocean."),
            ("p", "Then the outer shell was touched. One arrival out of two hundred million crossed the gate. At the threshold, the newcomer surrendered its tail and its own furnaces; the gatekeeper's granules detonated in a silent wave, hardening the glass shell behind it so no second traveler could enter. The first law of the Republic was written before there was a second citizen to obey it: here, a border begins."),
            ("p", "In the center of the salt dark, the two half-libraries drew near. Their envelopes dissolved. Forty-six chapters aligned, chromosome to chromosome, like two strangers discovering they have been memorizing opposite halves of the same poem. The first spindle formed. The dark held its breath."),
        ],
    ),
    (
        "mvt-0",
        "Movement 0 · The First Schism (Days 1–5)",
        [
            ("reg", "[BROADCAST · DAY 1 TO DAY 5 · CLEAVAGE & COMPACTION]\nPopulation: 1 → 2 → 4 → 8 → 16 → 64.\nVolume: unchanged. Each division halves the inheritance.\nAlert: First positional asymmetry detected. Outer shell separating from inner core."),
            ("lead", "On the first day, One became Two, and for the first time in its brief history, a citizen had a neighbor."),
            ("p", "They did not grow larger; there was no harbor yet to feed them, no river to carry tribute. Instead, the founder divided its own pantry in half, and then in quarters, and then in sixteenths, packing sixteen equal citizens tightly inside the old glass shell like seeds inside a pomegranate. In that brief parliament of sixteen — the morula — every citizen still held every possible future. Any one of them could have become the heart, or the eye, or the quiet bone."),
            ("p", "On the fifth day, geometry ended equality."),
            ("p", "Those who happened to sit on the outside felt the open salt against one flank and their siblings against the other. Those sealed in the center felt only siblings on every side. That tiny difference in touch — who faces the dark, who faces the center — rewrote their fates forever. The outer ring locked arms, pumped salt inward to hollow out a small sunlit sea, and gave up every claim to become the future Republic itself. They became the Trophoblast: the builders of the wall, the negotiators of the border, the generation that sacrifices its own permanence so the inner twenty cells may one day become thirty trillion."),
            ("reg", "[REGISTER C · EMBRYOLOGY OBSERVATION LOG · DAY 5]\nStage: Expanded Blastocyst (Grade 4AA).\nZona pellucida: thinning prior to hatching.\nInner Cell Mass: ~24 pluripotent cells, tightly compacted.\nTrophectoderm: ~80 polarized outer cells. First irreversible lineage commitment complete."),
        ],
    ),
    (
        "mvt-1",
        "Movement I · The Viral Treaty (Days 6–14)",
        [
            ("reg", "[BROADCAST · DAY 7 · LANDFALL]\nOuter glass shell shed. Contact with vast living terrain.\nForeign patrols detected at the perimeter: maternal NK cells, decidual macrophages.\nProtocol invoked: Ancient Viral Sequence ERVW-1 (Syncytin-1). Diplomatic flags raised: HLA-G, PD-L1."),
            ("lead", "The glass shell split, and the young colony spilled out onto a continent that was already alive and already armed."),
            ("p", "Every law the Republic would later preach — Self against Not-Self, border against invader — should have ended the story right here. Half of the colony's Scripture was foreign to the shore it had landed upon. By every statute of the Sentinel, the shore's patrols ought to have erased the newcomers before sunset."),
            ("p", "Instead, the outer builders opened a chapter of the Scripture that was not even theirs. Eight percent of the Republic's library consists of fossilized viruses — ancient invaders defeated millions of years ago and domesticated into the margins of the genome. From chromosome seven, the outer cells woke one of those old viral keys: Syncytin-1. Once a weapon built to break into cells and fuse them, it now melted the walls between the colony's frontier workers, merging them into a single seamless, borderless bridge — the syncytiotrophoblast."),
            ("p", "Along that living bridge, they raised white flags of HLA-G and PD-L1. The shore's armed guards approached, read the strange credentials, and did something no soldier is supposed to do: they widened their own arteries and poured warm rivers of glucose and oxygen toward the strangers. The Republic did not begin in purity. It began with a treaty written in the handwriting of an ancient virus."),
        ],
    ),
    (
        "mvt-2",
        "Movement II · The Great Folding (Week 3)",
        [
            ("reg", "[BROADCAST · DAY 15 TO DAY 21 · GASTRULATION]\nPopulation: ~10,000.\nStructural Event: Primitive Streak opened along the midline.\nMigration underway: Single flat sheet folding into Three Great Estates."),
            ("lead", "For two weeks, the inner founders lived as a quiet flat disk — a city without depth, without an inside or an outside, without a single road."),
            ("p", "Then a groove opened down the center of the square, and the Great Folding began. Citizens marched toward the fissure, let go of their neighbors' hands, slipped downward through the seam, and emerged below in a new darkness. Nobody called a vote. Nobody held a blueprint. Each cell read only the concentration of two whispering gradients — Nodal and BMP — fading across the sheet like lamplight across snow, and from the faintness of that light alone deduced whether it belonged to the sky, the marrow, or the gut."),
            ("p", "When the folding closed, the flat disk was gone. Three Estates stood in its place: the Ectoderm above, destined to become skin and retina and the silent capital of thought; the Endoderm below, destined to build the harbors of the gut and the lungs' empty bellows; and between them the Mesoderm — the laborers of bone, muscle, blood, and the engine that was about to wake."),
            ("p", "It is the only revolution in history that created a civilization by folding inward."),
        ],
    ),
    (
        "mvt-3",
        "Movement III · The First Beat (Day 22)",
        [
            ("reg", "[BROADCAST · DAY 22 · HOUR 04:12]\nLength of territory: 2.5 millimeters.\nBrain: absent. Lungs: absent. Spokesperson: absent.\nEvent: Spontaneous depolarization in primitive cardiac tube.\nFrequency: 65 beats per minute. Rhythm: self-sustaining."),
            ("lead", "In total darkness, before there was an eye to see a morning or a mind to name a fear, a thin tube of mesodermal citizens folded into a loop and struck a note."),
            ("p", "No command came from above — there was no above. A small cluster of pacemaker cells simply leaked sodium slowly across their walls until the tension broke, firing a spark that leaped from neighbor to neighbor through open gap junctions. One hundred cells contracted together. A tiny pulse of pale fluid moved forward a fraction of a millimeter, and then the walls relaxed, and then they struck again."),
            ("p", "Thump. Wait. Thump."),
            ("p", "That single uninstructed cadence will outlast every cell that first sang it. It will beat a hundred thousand times a day, three billion times in a lifetime, through sleep and terror and embrace, keeping a promise made on the twenty-second day by citizens who never knew what a heart was for."),
            ("reg", "[REGISTER C · FIRST-TRIMESTER SONOGRAPHY · WEEK 6]\nCrown-Rump Length: 4.8 mm.\nCardiac Activity: Present, regular.\nFetal Heart Rate: 112 bpm.\nClinical Note: Patient heard the rhythm on Doppler for 6 seconds and wept. Neither the patient nor the cardiac tube understood the other's language."),
        ],
    ),
    (
        "mvt-4",
        "Movement IV · The Sculpting by Fire (Weeks 5–12)",
        [
            ("reg", "[BROADCAST · WEEKS 5 TO 12 · ORGANOGENESIS & PROGRAMMED WITHDRAWAL]\nYolk-sac Sentinels deployed to brain, liver, and lung primordia (predating bone marrow).\nInterdigital zones flagged for Apoptosis.\nForeign maternal cells detected crossing placental bridge: status tolerated."),
            ("lead", "Long before the first bone ever hardened, the Republic's oldest Sentinels were already on patrol."),
            ("p", "They were not born in marrow — there was no marrow yet. They marched out of the yolk sac in the fourth week, small tireless scouts who climbed into the soft folds of the growing brain to become microglia, settled into the liver's nascent corridors as Kupffer cells, and took up permanent watches they would hold by local self-renewal for eighty years. They are older than the skeleton they guard."),
            ("p", "At the ends of the two budding arms, the Republic faced a subtler test. The limbs arrived not as hands, but as solid paddles — webbed mittens of living citizens pressed tightly together. If every citizen insisted on staying, the future body would never hold a pen, or a cup, or another hand."),
            ("p", "So a quiet chemical letter arrived in the narrow valleys between the future fingers. The citizens stationed there did not fight it. They folded their membranes inward, dismantled their own libraries cleanly so no neighbor would be harmed by the debris, and stepped aside for the Sentinels to sweep the space clear. Five fingers emerged out of the absence. On the fiftieth day, the Republic discovered its hardest truth: creation requires citizens willing to disappear."),
            ("p", "And in the quiet traffic across the placental bridge, a few stray citizens from the Mother's own Republic drifted across and took root in the young liver and marrow — just as a few of the young Republic's stem cells drifted upward to settle permanently in the Mother's heart and brain. Even before birth, the border was never absolute."),
        ],
    ),
    (
        "mvt-5",
        "Movement V · The Empty Chair & The Rehearsal (Weeks 20–38)",
        [
            ("reg", "[BROADCAST · WEEKS 20 TO 38 · CORTICAL MIGRATION & SYNAPTOGENESIS]\nNeuronal migration: ~86 billion pilgrims ascending radial glia.\nSomatic LINE-1 retrotransposition active in cortical progenitors.\nMicrobial count inside borders: 0 (Sterile Womb confirmed).\nExternal acoustic vibrations logged through salt medium."),
            ("lead", "In the upper vault, eighty-six billion pilgrims climbed slender cables of glial scaffolding through the dark, each seeking its assigned street in the six-layered city of the cortex."),
            ("p", "Already, no two citizens in that capital carried the exact same Scripture. Ancient nomadic paragraphs — LINE-1 elements — quietly copied themselves into fresh margins of individual neuronal genomes during neurogenesis, turning the capital into a federation of subtle genetic dialects that somehow learned to fire in chorus."),
            ("p", "Through the warm salt walls came low, muffled percussion: a second heartbeat slower than their own, the rush of distant rivers, and a recurring cadence of vibrations that rose and fell in patterns no cell could decode. Beneath the cortex, blind microglial pianists felt along millions of fresh synapses, pruning the silent ones and keeping the ones that sang together. Sparks crossed the gaps — ragged at first, then timed, then answering one another across the vault. No throat was ready to carry them. No air had entered the bellows. Still the lanterns answered, and between one spark and the next, an empty chair was being built for a Spokesperson who had not yet arrived."),
        ],
    ),
    (
        "silence-0",
        "The Silence · 0 — Before the First Word",
        [
            ("lead", "Before there was a drawer marked Silence, there were only four unfiled mysteries in the salt dark."),
            ("p", "Item. A second thunder beyond the wall — slower than our own, seventy beats to our hundred and forty, steady as a tide we cannot see. We do not know what engine makes it, only that when it quickens, warm cortisol drifts across the bridge."),
            ("p", "Item. A vibration that is neither pulse nor river: rhythmic, rising at the ends, repeating the same frequencies every evening until our auditory filaments lean toward it without instruction. We have no word for a lullaby."),
            ("p", "Item. A sudden compression of the entire horizon — walls that held us gently for two hundred and eighty days suddenly turning into a storm that pushes us out of the only world we have ever known."),
            ("p", "Item. Cold air. Blinding light. The river behind us clamped shut forever. And for the first time, strangers at the border who do not carry our Scripture, arriving on the first breath and the first swallow to sign the treaty of the Microbiome."),
            ("p", "We file all four under the First Silence. And we begin."),
        ],
    ),
    (
        "mvt-6",
        "Movement VI · The Exile & The First Breath (Day 280 — Bridge to Book I)",
        [
            ("reg", "[BROADCAST · DAY 280 · HOUR 00:00 · SOVEREIGNTY PROTOCOL]\nUmbilical supply line: SEVERED.\nPulmonary vascular resistance: DROPPING 80%.\nForamen ovale: CLOSED. Ductus arteriosus: CONSTRICTING.\nFirst alveolar gas exchange: O₂ SATURATION RISING TO 98.7%.\nMicrobial colonization at borders: INITIATED (Day 0, Hour 0).\nPopulation: 2 trillion → scaling toward 30 trillion. Republic status: SOVEREIGN."),
            ("lead", "Exile arrived as an earthquake."),
            ("p", "From beyond the bridge, waves of oxytocin seized the continent that had sheltered them for nine months. The warm dark narrowed. For hours, pressure crushed the outer walls, squeezing fluid out of the collapsed bellows of the lungs like water wrung from a sponge — a violence that turned out to be preparation."),
            ("p", "Then the walls vanished altogether. Cold air struck the wet skin — twenty degrees colder than any temperature the Republic had ever recorded. A gasp tore open millions of tiny alveoli for the very first time. Blood that had bypassed the lungs for nine months roared into the pulmonary river; pressure flipped across the chambers of the heart, slamming the ancient fetal doorway — the foramen ovale — shut forever. The umbilical bridge went silent. The Placental Treaty was over."),
            ("p", "In that single ferocious minute, the first bacteria landed on the tongue, the skin, and the gut — the sterile womb ending at the exact instant sovereignty began. Inside the bone marrow, millions of tiny red couriers prepared to shed their nuclei and enter the open river. Upstairs, in the newly lit vault of the cortex, someone sat down in the empty chair, drew a breath it did not know how it had commanded, and let out a cry."),
            ("reg", "[REGISTER C · DELIVERY ROOM RECORD · DAY 0]\nTime of Birth: 04:17.\nApgar Score: 9 at 1 minute · 10 at 5 minutes.\nCry: Vigorous. Skin: Pink, warming.\nNote: Infant placed directly on maternal chest. Heart rates synchronizing within 120 seconds."),
            ("p", "Begin in the dark. Not the dark of a room. The dark before rooms. A heartbeat — and now, across thirty trillion citizens who will never know how they began as one, the Republic wakes."),
        ],
    ),
]


# ============================================================================
# BOOK 0 — ARABIC CONTENT (استهلال + ٦ حركات + الصمت · ٠ + جسر الكتاب الأول)
# ============================================================================
AR_SECTIONS = [
    (
        "prologue",
        "استهلال · التعداد: واحد",
        [
            ("reg", "[بثّ · اليوم ٠ · الساعة ٠٠:٠٠]\nالتعداد السكّاني: ١.\nالحدود: غلافٌ واحدٌ شفاف.\nالبرلمان: غير موجود. النهر: غير موجود. الناطق الرسمي: غير موجود.\nالحالة: نصفا سِفرٍ ينفتحان أحدهما على الآخر في العتمة."),
            ("lead", "قبل أن تكونَ هناك جمهورية، كانت هناك غرفةٌ صغيرةٌ تكاد تختفي على رأسِ إبرة، تطفو في ممرٍّ مالحٍ تخفقُ جدرانُه بمجاديفَ دقيقة."),
            ("p", "لم يكن في تلك الغرفةِ شيءٌ يعرفُ كلمةَ «وطن»، ولا كلمةَ «غد». ثلاثين عامًا ظلّ نصفُ السِّفر ينتظرُ في سكونٍ تامّ — ثلاثةٌ وعشرون فصلًا ملفوفةً في صمت، تحيطُ بها مئةُ ألفِ فرنٍ قديمٍ من الميتوكوندريا، موروثةٍ عبر سلسلةٍ لم تنقطع من الأمّهات منذ المحيطِ الأوّل."),
            ("p", "ثمّ لُمِس الغلافُ الخارجيّ. عابرٌ واحدٌ من بين مئتي مليونٍ اجتازَ البوّابة. وعلى العتبة، تخلّى القادمُ عن ذيله وعن أفرانه، فانفجرت حُبيباتُ الحراسةِ في موجةٍ صامتة، وأغلقت الغلافَ الزجاجيَّ خلفَه إلى الأبد حتى لا يدخلَ مسافرٌ ثانٍ. كُتبَ القانونُ الأوّلُ للجمهورية قبل أن يوجدَ فيها مواطنٌ ثانٍ يطيعُه: هنا تبدأ الحدود."),
            ("p", "وفي قلبِ العتمةِ المالحة، اقتربت المكتبتانِ النصفيّتان. ذابَ غلافاهما. واصطفّت ستةٌ وأربعون فصلًا، كروموسومًا إزاءَ كروموسوم، كما يلتقي غريبانِ فيكتشفانِ أنّ كلًّا منهما كان يحفظُ نصفَ القصيدةِ نفسِها. انعقدَ المغزلُ الأوّل. وحبستِ العتمةُ أنفاسَها."),
        ],
    ),
    (
        "mvt-0",
        "الحركة صفر · الانقسام الأوّل والانشقاق الأوّل (الأيام ١–٥)",
        [
            ("reg", "[بثّ · من اليوم ١ إلى اليوم ٥ · التفلّج والتراصّ]\nالتعداد السكّاني: ١ ← ٢ ← ٤ ← ٨ ← ١٦ ← ٦٤.\nالحجم الكلّي: ثابت. كلُّ انقسامٍ يُقاسِم الميراثَ نصفَين.\nتنبيه: رُصد أوّلُ تباينٍ مكانيّ. الغلافُ الخارجيّ ينفصل عن النواة الداخلية."),
            ("lead", "في اليوم الأوّل، صار الواحدُ اثنين؛ ولأوّلِ مرّةٍ في تاريخه القصير، صار للمواطنِ جار."),
            ("p", "لم يكبروا في الحجم؛ فلم يكن هناك ميناءٌ يُطعمهم بعد، ولا نهرٌ يحملُ المؤن. بل قسّم المؤسّسُ مخزنَه نصفَين، ثمّ أرباعًا، ثمّ ستّةَ عشرَ جزءًا، تتراصّ داخل الغلافِ الزجاجيّ القديم كحبّاتِ رمّان. في ذلك البرلمانِ الوجيزِ من الستّةَ عشر — التوتية — كان كلُّ مواطنٍ لا يزالُ يملكُ كلَّ مستقبلٍ ممكن؛ كان بوسعِ أيّ واحدٍ منهم أن يصيرَ قلبًا، أو عينًا، أو عظمًا صامتًا."),
            ("p", "وفي اليوم الخامس، أنهتِ الهندسةُ المساواة."),
            ("p", "أولئك الذين صادفَ وجودُهم على الحافّةِ أحسّوا بالملحِ المفتوحِ على جانبٍ وإخوتهم على الجانبِ الآخر؛ أمّا الذين سكنوا القلبَ فلم يلمسوا إلّا إخوتهم من كلّ جهة. ذلك الفارقُ الضئيلُ في اللّمس — مَن يواجهُ العتمة ومَن يواجهُ المركز — حسمَ المصائرَ إلى الأبد. تشابكت الحلقةُ الخارجية، وضخّتِ الملحَ إلى الداخل لتصنعَ بحيرةً صغيرةً مضيئة، وتنازلت عن حقّها في أن تكون يومًا جزءًا من الجمهوريةِ نفسِها. صاروا «الأرومةَ المغذّية»: بناةَ السور، ومفاوضي الحدود، والجيلَ الذي يُضحّي ببقائه لكي تغدو العشرون خليّةً في الداخل ثلاثين تريليون مواطن."),
            ("reg", "[سجلّ ج · تقرير علم الأجنّة · اليوم ٥]\nالمرحلة: كيسة أريمية متوسّعة (درجة 4AA).\nالمنطقة الشفافة: تترقّق تمهيدًا للفقس.\nالكتلة الخلوية الداخلية: نحو ٢٤ خلية متعددة القدرات.\nالأرومة المغذّية: نحو ٨٠ خلية خارجية. اكتمل أوّلُ التزامٍ مصيريٍّ لا رجعةَ فيه."),
        ],
    ),
    (
        "mvt-1",
        "الحركة الأولى · المعاهدة الفيروسية والشاطئ الغريب (الأيام ٦–١٤)",
        [
            ("reg", "[بثّ · اليوم ٧ · الرسوّ]\nسقطَ الغلافُ الزجاجيّ. تماسٌّ مع قارّةٍ حيّةٍ شاسعة.\nرُصدت دوريّاتٌ أجنبية على السور: خلايا قاتلة طبيعية، وبلاعم بطانية.\nتفعيل البروتوكول: التسلسل الفيروسي القديم ERVW-1 (سينسيتين-١). رفع رايات الحصانة: HLA-G و PD-L1."),
            ("lead", "انشقّ الغلافُ الزجاجيّ، وانسكبت المستعمرةُ الفتيّةُ فوق قارّةٍ كانت حيّةً ومسلّحةً منذ زمنٍ طويل."),
            ("p", "بموجبِ كلّ قانونٍ ستبشّرُ به الجمهوريةُ لاحقًا — الذات ضدّ الغريب، والحدود ضدّ الغازي — كان ينبغي للحكايةِ أن تنتهي هنا. فنصفُ سِفرِ المستعمرةِ غريبٌ تمامًا عن الشاطئ الذي رستْ عليه، وكان حريًّا بدوريّاتِ الشاطئ أن تمحوَ الوافدين قبل الغروب."),
            ("p", "غيرَ أنّ بناةَ السور فتحوا فصلًا من السِّفر لم يكتبْه أسلافُهم أصلًا. ثمانيةٌ بالمئة من مكتبةِ الجمهورية ليست إلّا فيروساتٍ متحجّرة — غزاةً قدامى هُزموا قبل ملايين السنين فاستوطنوا هوامشَ الدستور. من الكروموسوم السابع، أيقظتِ الخلايا الخارجيةُ أحدَ تلك المفاتيحِ الفيروسية القديمة: «سينسيتين-١». سلاحٌ كان يُستعملُ يومًا لاختراقِ الجدرانِ وصهرِها، فإذا به اليوم يُذيبُ الحواجزَ بين عمّالِ الحدود ليصنعَ جسرًا واحدًا بلا فواصل: المشيمة."),
            ("p", "وعلى طول ذلك الجسرِ الحيّ، رفعوا راياتِ السِّلمِ الدبلوماسية (HLA-G و PD-L1). دنا حرّاسُ الشاطئ المسلّحون، قرؤوا الوثائقَ الغريبة، وفعلوا ما لا يفعله جنديٌّ قطّ: وسّعوا شرايينَهم وصبّوا أنهارًا دافئةً من الغلوكوز والأكسجين نحو الغرباء. لم تبدأ الجمهوريةُ بالنقاء؛ بل بدأت بمعاهدةٍ مكتوبةٍ بخطِّ فيروسٍ قديم."),
        ],
    ),
    (
        "mvt-2",
        "الحركة الثانية · الطيّة الكبرى (الأسبوع الثالث)",
        [
            ("reg", "[بثّ · من اليوم ١٥ إلى اليوم ٢١ · التكوّن المعيدي]\nالتعداد السكّاني: نحو ١٠٬٠٠٠ مواطن.\nحدثٌ بنيويّ: انفتاح الخطّ البدائيّ على طول المحور.\nهجرةٌ جماعية: قرصٌ مسطّحٌ يطوي نفسَه إلى ثلاثِ طبقاتٍ كبرى."),
            ("lead", "طوالَ أسبوعين، عاشَ المؤسّسون قرصًا مسطّحًا هادئًا — مدينةً بلا عمق، بلا داخلٍ ولا خارج، وبلا طريقٍ واحد."),
            ("p", "ثمّ انشقّ أخدودٌ في قلبِ الساحة، وبدأت الطيّةُ الكبرى. تقدّم المواطنون نحو الشقّ، وأفلتوا أيدي جيرانهم، وانزلقوا إلى الأسفل في عتمةٍ جديدة. لم يجرِ تصويت، ولم يحمل أحدٌ خريطة. كانت كلُّ خليةٍ تقرأُ فقط تدرّجَ إشارتَين هامستَين — «نودال» و«BMP» — تخفتانِ عبر القرصِ كضوءِ مصباحٍ فوق الثلج، ومن شدّةِ ذلك الخفوتِ وحده كانت تُدركُ إن كانت ستغدو سماءً أم نخاعًا أم أمعاء."),
            ("p", "وحين أُغلِقتِ الطيّة، اختفى القرصُ المسطّح وقامت مقامَه ثلاثُ ولاياتٍ كبرى: الأَديمُ الظاهرُ في الأعالي ليبني الجلدَ والشبكيةَ وعاصمةَ الفكرِ الصامتة، والأَديمُ الباطنُ في الأسفل ليشيّدَ موانئَ الهضمِ ومنافخَ الرئتَين، وبينهما الأَديمُ المتوسّط — عمّالُ العظمِ والعضلِ والدم، والمحرّكُ الذي يوشكُ أن يستيقظ."),
            ("p", "إنّها الثورةُ الوحيدةُ في التاريخ التي شيّدت حضارةً حين انطوت على نفسِها."),
        ],
    ),
    (
        "mvt-3",
        "الحركة الثالثة · النبضة الأولى (اليوم الثاني والعشرون)",
        [
            ("reg", "[بثّ · اليوم ٢٢ · الساعة ٠٤:١٢]\nطول الإقليم: ٢٫٥ ملليمتر.\nالدماغ: غائب. الرئتان: غائبتان. الناطق الرسمي: غائب.\nالحدث: شرارةٌ تلقائيةٌ في الأنبوب القلبيّ البدائيّ.\nالتردّد: ٦٥ نبضة في الدقيقة. الإيقاع: ذاتيّ الاستدامة."),
            ("lead", "في عتمةٍ مطلقة، قبل أن توجدَ عينٌ ترى صباحًا أو عقلٌ يُسمّي خوفًا، التوى أنبوبٌ رقيقٌ من مواطني الأَديمِ المتوسّط وضربَ نغمةً واحدة."),
            ("p", "لم يهبطْ أمرٌ من الأعلى — فلم يكن هناك أعلى. كلُّ ما حدثَ أنّ حفنةً من خلايا الضبطِ تسرّب إليها الصوديومُ ببطءٍ حتى انكسرَ التوتّر، فانطلقت شرارةٌ قفزت من جارٍ إلى جارٍ عبر الممرّاتِ المفتوحة. انقبضت مئةُ خليةٍ معًا، فاندفعت قطرةٌ شاحبةٌ من السائلِ كسرَ ملليمترٍ إلى الأمام، ثمّ استرخت الجدران، ثمّ ضربت من جديد."),
            ("p", "دقّة. صمت. دقّة."),
            ("p", "ذلك الإيقاعُ الذي لم يأمرْ به أحدٌ سيعيشُ أطولَ من كلّ خليةٍ أنشدتْه أوّلَ مرّة. سينبضُ مئةَ ألفِ مرّةٍ في اليوم، وثلاثةَ ملياراتِ مرّةٍ في العمر، عبر النومِ والفزعِ والعناق، وفيًّا بوعدٍ قطعته في اليوم الثاني والعشرين خلايا لم تعرفْ قطّ ما هو القلب."),
            ("reg", "[سجلّ ج · تصوير بالموجات فوق الصوتية · الأسبوع السادس]\nالطول التاجي-المقعدي: ٤٫٨ مم.\nالنشاط القلبي: حاضر، منتظم.\nمعدّل نبض الجنين: ١١٢ نبضة/دقيقة.\nملاحظة سريرية: سمعتِ الأمُّ الإيقاعَ عبر الدوبلر ستَّ ثوانٍ وبكت. لم يفهمْ أحدُ الطرفَين لغةَ الآخر."),
        ],
    ),
    (
        "mvt-4",
        "الحركة الرابعة · النحتُ بالنار والرحيل (الأسابيع ٥–١٢)",
        [
            ("reg", "[بثّ · الأسابيع ٥ إلى ١٢ · تشكّل الأعضاء والانسحاب المبرمج]\nانتشار حرّاس كيس المحّ في الدماغ والكبد والرئتين (قبل نشوء نخاع العظام).\nتأشير الفراغات بين الأصابع لبروتوكول الاستماتة.\nرصدُ خلايا أموميّة عابرة عبر الجسر المشيميّ: الحالة مُتسامَح معها."),
            ("lead", "قبل أن يتصلّبَ أوّلُ عظمٍ في الجمهورية، كان أقدمُ حرّاسها قد خرجوا بالفعل في دوريّاتهم."),
            ("p", "لم يُولَدوا في النخاع — فلم يكن هناك نخاعٌ بعد. زحفوا من كيسِ المحّ في الأسبوع الرابع، كشّافةً صامتين تسلقوا طيّاتِ الدماغِ الفتيّ ليغدوا خلايا دبقيةً صغيرة، واستوطنوا أروقةَ الكبدِ خلايا كوفر، وتولّوا نوباتِ حراسةٍ سيتوارثونها بالتجدّدِ المحلّي ثمانين عامًا. إنّهم أقدمُ من الهيكلِ العظميّ الذي يحرسون."),
            ("p", "وعند طرفي الذراعَين النابتتَين، واجهتِ الجمهوريةُ امتحانًا أرقّ. لم تأتِ اليدانِ أصابعَ، بل مجدافَينِ مصمتَينِ من مواطنينَ متلاصقين. ولو أصرّ كلُّ مواطنٍ على البقاء، لما استطاعَ الجسدُ يومًا أن يمسكَ قلمًا، أو كوبًا، أو كفَّ حبيب."),
            ("p", "فوصلت رسالةٌ كيميائيةٌ هادئةٌ إلى الأوديةِ الضيّقةِ بين الأصابعِ المقبلة. لم يقاومْها المواطنون هناك؛ طووا أغشيتَهم إلى الداخل، وفكّكوا مكتباتِهم بنظامٍ كي لا يُؤذوا جارًا، وتنحّوا ليكنسَ الحرّاسُ الفراغ. من ذلك الغيابِ وُلدت خمسُ أصابع. وفي اليوم الخمسين، أدركتِ الجمهوريةُ أقسى حقائقها: لا يكتملُ الخلقُ إلّا بمواطنينَ يرضَون بأن يختفوا."),
            ("p", "وفي حركةِ العبورِ الهادئةِ فوق الجسر المشيميّ، عبرت بضعُ خلايا من جمهوريةِ الأمّ واستقرّت في كبدِ الوليدِ ونخاعِه — مثلما صعدت بضعُ خلايا جذعيةٍ منه لتسكنَ قلبَ أمّه ودماغَها عقودًا طويلة. حتى قبل الولادة، لم تُغلقِ الحدودُ يومًا إغلاقًا تامًّا."),
        ],
    ),
    (
        "mvt-5",
        "الحركة الخامسة · الكرسيّ الفارغ والبروفة (الأسابيع ٢٠–٣٨)",
        [
            ("reg", "[بثّ · الأسابيع ٢٠ إلى ٣٨ · الهجرة القشرية وتشكّل المشابك]\nهجرة العصبونات: نحو ٨٦ مليار حاجٍّ يتسلّقون حبالَ الدبق الشعاعيّ.\nنشاط قافزات LINE-1 الجينية في طلائع القشرة.\nعدد الميكروبات داخل الحدود: ٠ (رحمٌ معقّمٌ مؤكّد).\nرصد اهتزازاتٍ صوتية خارجية عبر الوسط المالح."),
            ("lead", "في القُبّةِ العليا، تسلّق ستةٌ وثمانون مليارَ عصبونٍ حبالَ السقالاتِ الدبقية في العتمة، يبحثُ كلُّ واحدٍ منهم عن شارعِه المقدّرِ في المدينةِ ذاتِ الطبقاتِ الستّ."),
            ("p", "ومنذ تلك اللحظة، لم يعد مواطنانِ في العاصمةِ يحملانِ السِّفرَ ذاتَه بحذافيرِه. فقراتٌ رُحَّلٌ قديمة — عناصر LINE-1 — أخذت تنسخُ نفسَها بهدوءٍ في هوامشَ مختلفةٍ من جينوماتِ العصبونات، فحوّلتِ العاصمةَ إلى اتحادٍ من اللهجاتِ الجينيةِ التي تتعلّمُ بطريقةٍ عجيبةٍ أن تصوّتَ بصوتٍ واحد."),
            ("p", "وعبر الجدرانِ المالحةِ الدافئة، كان يصلُ إيقاعٌ خافتٌ بعيد: نبضةٌ ثانيةٌ أبطأُ من نبضتهم، وهديرُ أنهارٍ لا تُرى، وتردّداتٌ صوتيةٌ تتكرّرُ كلَّ مساءٍ بلا ترجمة. تحت القشرة، كانت الخلايا الدبقيةُ الصغيرة — كعازفِ بيانو أعمى — تتحسّسُ ملايين المشابكِ الوليدة، فتُقلّمُ الصامتَ منها وتُبقي ما يُجيب. عبرت الشراراتُ الفجواتِ متقطّعةً أوّلًا، ثمّ منتظمةً، ثمّ يجاوبُ بعضُها بعضًا عبر الوادي. لم تكن هناك حنجرةٌ مستعدّة، ولا هواءٌ دخلَ المنافخ. ومع ذلك ظلّت الفوانيسُ تتجاوب، وبين شرارةٍ وأخرى، كان كرسيٌّ فارغٌ يُبنى لناطقٍ رسميٍّ لم يصلْ بعد."),
        ],
    ),
    (
        "silence-0",
        "الصمت · ٠ — قبل الكلمة الأولى",
        [
            ("lead", "قبل أن يُفتَحَ دُرجٌ باسمِ «الصمت»، لم يكن في العتمةِ المالحةِ سوى أربعةِ أسرارٍ بلا تصنيف."),
            ("p", "بند. رعدٌ ثانٍ خلف الجدار — أبطأُ من رعدِنا، سبعون نبضةً مقابلَ مئةٍ وأربعين، ثابتٌ كمدٍّ لا نراه. لا نعرفُ أيُّ محرّكٍ يصنعُه، نعرفُ فقط أنّه حين يتسارع، ينسابُ إلينا كورتيزولٌ دافئٌ عبر الجسر."),
            ("p", "بند. اهتزازٌ ليس نبضًا ولا نهرًا: منتظمٌ، يرتفعُ عند أواخره، يكرّرُ التردّداتِ نفسَها كلّ مساءٍ حتى تميلَ إليه خيوطُ السمعِ بلا أمر. لا نملكُ كلمةً لتهويدة."),
            ("p", "بند. انقباضٌ مفاجئٌ للأفقِ كلّه — جدرانٌ احتضنتنا برفقٍ مئتين وثمانين يومًا تنقلبُ فجأةً عاصفةً تدفعُنا خارج العالم الوحيد الذي عرفناه."),
            ("p", "بند. هواءٌ بارد. ضوءٌ باهر. النهرُ الذي خلفنا يُغلَقُ إلى الأبد. ولأوّل مرّة، غرباءُ عند الحدود لا يحملون سِفرَنا، يصلون مع النفسِ الأوّل والبلعةِ الأولى ليوقّعوا معاهدةَ الميكروبيوم."),
            ("p", "نودعُ الأربعةَ كلَّها في الصمتِ الأوّل. ونحن نبدأ."),
        ],
    ),
    (
        "mvt-6",
        "الحركة السادسة · المنفى والنفس الأوّل (اليوم ٢٨٠ — جسر إلى الكتاب الأوّل)",
        [
            ("reg", "[بثّ · اليوم ٢٨٠ · الساعة ٠٠:٠٠ · بروتوكول السيادة]\nخطّ الإمداد السرّيّ: مقطوع.\nمقاومة الأوعية الرئوية: تنخفض بنسبة ٨٠٪.\nالثقبة البيضية: أُغلقت. القناة الشريانية: تنقبض.\nأوّل تبادل غازيّ سنخيّ: تشبّع O₂ يرتفع إلى ٩٨٫٧٪.\nاستيطان الميكروبيوم عند الحدود: بدأ (اليوم ٠، الساعة ٠).\nالتعداد: تريليونان ← يتّسع نحو ثلاثين تريليونًا. وضع الجمهورية: ذات سيادة."),
            ("lead", "جاءَ المنفى على هيئةِ زلزال."),
            ("p", "من وراء الجسر، اجتاحت موجاتُ الأوكسيتوسين القارّةَ التي آوتهم تسعةَ أشهر. ضاقت العتمةُ الدافئة. ساعاتٍ طويلةً عصرتِ الجدرانُ الممرّ، فأخرجت السائلَ من منافخِ الرئتينِ المطبقتين كما يُعصَرُ الماءُ من إسفنجة — قسوةٌ لم تكن إلّا إعدادًا للحياة."),
            ("p", "ثمّ اختفت الجدرانُ دفعةً واحدة. صفعَ الهواءُ الباردُ الجلدَ المبلّل — أبردَ بعشرين درجةً من أيّ حرارةٍ سجّلتها الجمهوريةُ قطّ. مزّقت شهقةٌ واحدةٌ ملايين الحويصلاتِ الهوائيةِ للمرّةِ الأولى. اندفعَ الدمُ الذي كان يلتفّ حول الرئتينِ تسعةَ أشهرٍ هادرًا في النهر الرئويّ؛ فانقلبَ الضغطُ بين حجراتِ القلبِ وأغلقَ البابَ الجنينيّ القديم — الثقبةَ البيضية — إلى الأبد. سكتَ الجسرُ السرّيّ. انتهت معاهدةُ المشيمة."),
            ("p", "في تلك الدقيقةِ العاصفةِ وحدها، هبطت أوائلُ البكتيريا على اللسانِ والجلدِ والأمعاء — لينتهيَ الرحمُ المعقّمُ في اللحظةِ ذاتِها التي تبدأ فيها السيادة. وفي نخاعِ العظام، تهيّأت ملايينُ الخلايا الحمراءِ لتخلعَ أنويتَها وتنزلَ إلى النهر المفتوح. وفي الأعلى، في قُبّةِ القشرةِ التي أضاءها النورُ للتوّ، جلسَ أحدُهم على الكرسيّ الفارغ، وسحبَ نَفَسًا لم يدرِ كيف أمرَ به، وأطلقَ صرخةً."),
            ("reg", "[سجلّ ج · سجلّ غرفة الولادة · اليوم ٠]\nساعة الولادة: ٠٤:١٧.\nمقياس أبغار: ٩ في الدقيقة الأولى · ١٠ في الدقيقة الخامسة.\nالبكاء: قويّ. الجلد: ورديّ يدفأ.\nملاحظة: وُضع الوليد مباشرةً على صدر الأمّ. تزامنَ نبضُ القلبَين خلال ١٢٠ ثانية."),
            ("p", "ابدأ من العتمة. ليست عتمةَ غرفة، بل العتمةَ التي سبقت الغُرَف. نبضةٌ واحدة — وها هي، عبر ثلاثين تريليون مواطنٍ لن يعرفوا أبدًا كيف بدؤوا واحدًا، تستيقظُ الجمهورية."),
        ],
    ),
]


def render_blocks(blocks, is_ar: bool) -> str:
    out = []
    for kind, txt in blocks:
        if kind == "reg":
            lines = "<br>".join(html.escape(l) for l in txt.splitlines())
            out.append(f'<div class="register-box">{lines}</div>')
        elif kind == "lead":
            cls = ' class="lead"' if not is_ar else ' class="ar-lead"'
            out.append(f"<p{cls}>{html.escape(txt)}</p>")
        else:
            out.append(f"<p>{html.escape(txt)}</p>")
    return "\n  ".join(out)


def build_english():
    toc = "\n".join(f'<li><a href="#{sid}">{html.escape(title)}</a></li>' for sid, title, _ in EN_SECTIONS)
    body = []
    words = 0
    for sid, title, blocks in EN_SECTIONS:
        words += sum(len(t.split()) for _, t in blocks)
        body.append(
            f'<section id="{sid}" class="chapter">\n'
            f'  <div class="chapter-ornament">✦ ✦ ✦</div>\n'
            f'  <h2 class="chapter-title">{html.escape(title)}</h2>\n'
            f'  {render_blocks(blocks, is_ar=False)}\n'
            f'</section>'
        )

    doc = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<title>The Republic of Cells — Book 0: The First Cell</title>
<style>
:root {{
  --bg-page: #f8f4ea;
  --blood-red: #8b1a1a;
  --gold: #c4a35a;
  --gold-muted: #8a7a52;
  --ink: #1a1410;
  --ink-muted: #5c5448;
  --cream: #efe8d8;
}}
@page {{
  size: 148mm 210mm;
  margin: 19mm 19mm 21mm 19mm;
  background: #f8f4ea;
  @top-left {{ content: none; }}
  @top-center {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-right {{ content: none; }}
  @bottom-center {{
    content: counter(page);
    font-family: Georgia, serif;
    font-size: 8.5pt;
    color: #8a7a52;
  }}
}}
@page cover {{
  size: 148mm 210mm;
  margin: 0;
  @bottom-center {{ content: none; }}
}}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{
  font-family: Georgia, "Times New Roman", serif;
  background: var(--bg-page);
  color: var(--ink);
  font-size: 10.5pt;
  line-height: 1.72;
  margin: 0;
}}
.cover {{
  page: cover;
  position: relative;
  width: 148mm;
  height: 210mm;
  overflow: hidden;
  page-break-after: always;
}}
.cover-art {{
  position: absolute;
  top: -0.5mm;
  left: -0.5mm;
  width: 149mm;
  height: 211mm;
  object-fit: cover;
}}
.cover-medallion {{
  position: absolute;
  top: 33.2%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 60mm;
  text-align: center;
  z-index: 2;
}}
.cover-medallion .vol {{ font-size: 7.5pt; letter-spacing: 2.2px; text-transform: uppercase; color: var(--gold-muted); margin-bottom: 5px; }}
.cover-medallion h1 {{ font-size: 16.5pt; line-height: 1.18; color: var(--blood-red); margin: 0 0 4px 0; font-weight: normal; }}
.cover-medallion .sub {{ font-size: 11.5pt; font-style: italic; color: var(--ink); margin-bottom: 6px; }}
.cover-medallion .rule {{ width: 22mm; height: 0.6pt; background: var(--gold); margin: 6px auto; }}
.cover-medallion .epigraph {{ font-size: 8pt; font-style: italic; color: var(--ink-muted); margin-bottom: 7px; }}
.cover-medallion .author {{ font-size: 7.8pt; letter-spacing: 1.3px; text-transform: uppercase; color: var(--ink); }}
.cover-medallion .ed {{ font-size: 6.8pt; letter-spacing: 1.4px; color: var(--gold-muted); margin-top: 4px; }}
.toc-page {{ page-break-after: always; padding-top: 6mm; }}
.toc-page h2 {{ color: var(--blood-red); text-align: center; font-weight: normal; font-size: 15pt; border-bottom: 1px solid var(--gold); padding-bottom: 6px; margin-bottom: 14px; }}
.toc-page ol {{ line-height: 2; font-size: 10pt; padding-left: 18px; }}
.toc-page a {{ color: var(--ink); text-decoration: none; }}
.chapter {{ page-break-before: always; }}
.chapter-ornament {{ text-align: center; color: var(--gold); letter-spacing: 6px; font-size: 9pt; margin-bottom: 5px; }}
.chapter-title {{ color: var(--blood-red); text-align: center; font-size: 14.5pt; font-weight: normal; margin: 0 0 16px 0; border-bottom: 0.75pt solid var(--gold); padding-bottom: 7px; break-after: avoid; }}
p {{ text-align: justify; text-indent: 1.2em; margin: 0 0 0.7em 0; orphans: 3; widows: 3; }}
p.lead {{ text-indent: 0; }}
p.lead::first-letter {{ float: left; font-size: 29pt; line-height: 0.84; padding-right: 5px; padding-top: 2px; color: var(--blood-red); font-family: Georgia, serif; }}
.register-box {{
  font-family: "Courier New", monospace;
  font-size: 8.5pt;
  line-height: 1.5;
  background: var(--cream);
  border: 0.5pt solid var(--gold);
  border-left: 2.5pt solid var(--blood-red);
  padding: 8px 12px;
  margin: 12px 0;
  text-align: left;
  break-inside: avoid;
}}
</style>
</head>
<body>
<section class="cover">
  <img class="cover-art" src="covers/book0-english-cover.jpg" alt="Book 0 Cover">
  <div class="cover-medallion">
    <div class="vol">Book Zero · Genesis</div>
    <h1>The Republic<br>of Cells</h1>
    <div class="sub">The First Cell</div>
    <div class="rule"></div>
    <div class="epigraph">“Population: One.”</div>
    <div class="author">Dr. Mohamed El Fadil, MD</div>
    <div class="ed">PREQUEL EDITION · 2026</div>
  </div>
</section>

<section class="toc-page">
  <h2>Contents</h2>
  <ol>{toc}</ol>
</section>

{"".join(body)}
</body>
</html>
"""
    out = PUB / "Book-0-English-The-First-Cell.html"
    out.write_text(doc, encoding="utf-8")
    print(f"Built {out.name}: {len(EN_SECTIONS)} movements, ~{words:,} words, {len(doc):,} bytes.")


def build_arabic():
    fonts_css = extract_embedded_fonts_css()
    toc = "\n".join(f'<li><a href="#{sid}">{html.escape(title)}</a></li>' for sid, title, _ in AR_SECTIONS)
    body = []
    words = 0
    for sid, title, blocks in AR_SECTIONS:
        words += sum(len(t.split()) for _, t in blocks)
        body.append(
            f'<section id="{sid}" class="chapter">\n'
            f'  <div class="chapter-ornament">✦ ✦ ✦</div>\n'
            f'  <h2 class="chapter-title">{html.escape(title)}</h2>\n'
            f'  {render_blocks(blocks, is_ar=True)}\n'
            f'</section>'
        )

    doc = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<title>جمهورية الخلايا — الكتاب صفر: الخلية الأولى</title>
<style>
{fonts_css}
:root {{
  --bg-page: #f8f4ea;
  --blood-red: #8b1a1a;
  --gold: #c4a35a;
  --gold-muted: #8a7a52;
  --ink: #1a1410;
  --ink-muted: #5c5448;
  --cream: #efe8d8;
}}
@page {{
  size: 148mm 210mm;
  margin: 19mm 19mm 21mm 19mm;
  background: #f8f4ea;
  @top-left {{ content: none; }}
  @top-center {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-right {{ content: none; }}
  @bottom-center {{
    content: counter(page);
    font-family: 'Amiri', serif;
    font-size: 9pt;
    color: #8a7a52;
  }}
}}
@page cover {{
  size: 148mm 210mm;
  margin: 0;
  @bottom-center {{ content: none; }}
}}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{
  font-family: 'Amiri', 'Noto Naskh Arabic', serif;
  background: var(--bg-page);
  color: var(--ink);
  font-size: 13.5px;
  line-height: 2;
  margin: 0;
  direction: rtl;
}}
.cover {{
  page: cover;
  position: relative;
  width: 148mm;
  height: 210mm;
  overflow: hidden;
  page-break-after: always;
}}
.cover-art {{
  position: absolute;
  top: -0.5mm;
  left: -0.5mm;
  width: 149mm;
  height: 211mm;
  object-fit: cover;
}}
.cover-medallion {{
  position: absolute;
  top: 49.4%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 49mm;
  text-align: center;
  z-index: 2;
}}
.cover-medallion .vol {{ font-size: 9pt; color: var(--gold-muted); margin-bottom: 3px; }}
.cover-medallion h1 {{ font-size: 18pt; line-height: 1.3; color: var(--blood-red); margin: 0 0 3px 0; font-weight: bold; }}
.cover-medallion .sub {{ font-size: 12pt; color: var(--ink); margin-bottom: 5px; }}
.cover-medallion .rule {{ width: 20mm; height: 0.7pt; background: var(--gold); margin: 5px auto; }}
.cover-medallion .epigraph {{ font-size: 8.5pt; color: var(--ink-muted); margin-bottom: 5px; }}
.cover-medallion .author {{ font-size: 9.5pt; color: var(--ink); font-weight: bold; }}
.copyright-page {{
  page-break-after: always;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 160mm;
  text-align: center;
  color: var(--ink-muted);
  font-size: 12px;
  line-height: 2.2;
}}
.toc-page {{ page-break-after: always; padding-top: 6mm; }}
.toc-page h2 {{ color: var(--blood-red); text-align: center; font-weight: normal; font-size: 17pt; border-bottom: 1px solid var(--gold); padding-bottom: 6px; margin-bottom: 14px; }}
.toc-page ol {{ line-height: 2.2; font-size: 13px; }}
.toc-page a {{ color: var(--ink); text-decoration: none; }}
.chapter {{ page-break-before: always; }}
.chapter-ornament {{ text-align: center; color: var(--gold); letter-spacing: 6px; font-size: 10pt; margin-bottom: 4px; }}
.chapter-title {{ color: var(--blood-red); text-align: center; font-size: 16.5pt; font-weight: normal; margin: 0 0 16px 0; border-bottom: 0.75pt solid var(--gold); padding-bottom: 7px; break-after: avoid; }}
p {{ text-align: justify; margin: 0 0 0.85em 0; orphans: 3; widows: 3; }}
.register-box {{
  background: var(--cream);
  border: 0.5pt solid var(--gold);
  border-right: 2.5pt solid var(--blood-red);
  padding: 9px 13px;
  margin: 12px 0;
  font-size: 11.8px;
  line-height: 1.85;
  break-inside: avoid;
}}
</style>
</head>
<body>
<section class="cover">
  <img class="cover-art" src="covers/book0-arabic-cover.jpg" alt="غلاف الكتاب صفر">
  <div class="cover-medallion">
    <div class="vol">الكتاب صفر · التأسيس</div>
    <h1>جمهورية الخلايا</h1>
    <div class="sub">الخلية الأولى</div>
    <div class="rule"></div>
    <div class="epigraph">«التعداد السكّاني: واحد.»</div>
    <div class="author">د. محمد الفاضل</div>
  </div>
</section>

<section class="copyright-page">
  <p><strong>جمهورية الخلايا — الكتاب صفر: الخلية الأولى</strong></p>
  <p>تأليف: الدكتور محمد الفاضل</p>
  <p>هذا عمل أدبي روائي، والأسماء والشخصيات من وحي خيال المؤلف.</p>
  <p>جميع الحقوق محفوظة © ٢٠٢٦</p>
  <p>لا يجوز نشر هذا العمل أو نسخه أو توزيعه إلّا بإذنٍ خطّيٍّ مسبق من المؤلف.</p>
  <p>«التعداد السكّاني: واحد.»</p>
</section>

<section class="toc-page">
  <h2>المحتويات</h2>
  <ol>{toc}</ol>
</section>

{"".join(body)}
</body>
</html>
"""
    out = PUB / "Book-0-Arabic-الخلية-الأولى.html"
    out.write_text(doc, encoding="utf-8")
    print(f"Built {out.name}: {len(AR_SECTIONS)} movements, ~{words:,} Arabic words, {len(doc):,} bytes.")


if __name__ == "__main__":
    build_arabic()
    build_english()
