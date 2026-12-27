#!/usr/bin/env python3
"""Section 8: simulations (each separates measured from projected and gives a reverse calculation)."""
from metrics import COUNTRIES, BY, G, fmt, median
from an_core import add, fig

S = "simulations"
MULTI = [c for c in COUNTRIES if c["mean_interval"] is not None]
TARGET_YEAR = 2030


def projected_next(c):
    return int(round(c["last"] + c["mean_interval"]))


def build():
    by2030 = [c for c in MULTI if projected_next(c) <= 2030]
    by2035 = [c for c in MULTI if projected_next(c) <= 2035]
    add(S,
        ("Simulation: next round per country", "محاكاة: الجولة التالية لكل دولة"),
        [fig("sim_next_by2030", ("Countries with a projected round by 2030", "دول بجولة متوقعة حتى 2030"), len(by2030),
             ("Countries", "دول"), "2026–2030"),
         fig("sim_next_by2035", ("Countries with a projected round by 2035", "دول بجولة متوقعة حتى 2035"), len(by2035),
             ("Countries", "دول"), "2026–2035"),
         fig("sim_next_measured", ("Countries with a measured cadence", "دول لها إيقاع مقيس"), len(MULTI),
             ("Countries", "دول"), "1932–2024")],
        ("projected next year = last listed year + mean interval, rounded; e.g. Egypt 2017 + 10.5 = 2028; "
         "reverse: interval needed for a round by 2030 = 2030 − last",
         "السنة التالية المتوقعة = آخر سنة مذكورة + متوسط الفاصل، مقرّبة؛ مثال: مصر 2017 + 10.5 = 2028؛ "
         "والعكس: الفاصل اللازم لجولة حتى 2030 = 2030 − آخر سنة"),
        ("Measured: the listed years and the mean interval. Projected: the next year only. The model assumes each country repeats its own average, which the wide-dispersion countries do not.",
         "المقيس: السنوات المذكورة ومتوسط الفاصل. المتوقع: السنة التالية فقط. ويفترض النموذج أن كل دولة تكرر متوسطها، وهو ما لا تفعله الدول ذات التشتت الواسع."),
        (f"Of the {len(MULTI)} countries with a measurable cadence, {len(by2030)} are projected to count again by 2030 and "
         f"{len(by2035)} by 2035. The remaining {len(MULTI)-len(by2035)} are projected beyond 2035 because their last round is "
         f"old and their average interval long. The projection is a planning device, not a forecast: it says when each country's "
         f"own rhythm falls due, which is exactly the question a 2030-round monitoring plan has to answer.",
         f"من الدول الـ{len(MULTI)} ذات الإيقاع القابل للقياس، يُتوقع أن تعدّ {len(by2030)} حتى 2030 و{len(by2035)} حتى 2035. "
         f"أما الـ{len(MULTI)-len(by2035)} الباقية فإسقاطها بعد 2035 لأن آخر جولة قديمة ومتوسط فاصلها طويل. والإسقاط أداة تخطيط "
         f"لا تنبؤ: يقول متى يحين إيقاع كل دولة، وهو بالضبط السؤال الذي تجيب عنه خطة رصد جولة 2030."))

    # reverse: interval needed for a 2030 round
    rows = []
    for c in COUNTRIES:
        rows.append((c["name"], 2030 - c["last"]))
    rows.sort(key=lambda r: -r[1])
    add(S,
        ("Simulation: the interval needed for a 2030 round", "محاكاة: الفاصل اللازم لجولة في 2030"),
        [fig("sim_need_max", ("Longest interval a country can afford", "أطول فاصل تتحمله دولة"), rows[0][1],
             ("2030 − last year (largest)", "2030 − آخر سنة (الأكبر)"), "2030"),
         fig("sim_need_min", ("Shortest interval any country needs", "أقصر فاصل تحتاجه دولة"), rows[-1][1],
             ("2030 − last year (smallest)", "2030 − آخر سنة (الأصغر)"), "2030"),
         fig("sim_need_ok", ("Countries already inside 10 years of 2030", "دول داخل 10 سنوات من 2030"),
             len([r for r in rows if r[1] <= 10]), ("Countries", "دول"), "2030")],
        ("required interval = 2030 − last listed year; a country can hold a 2030 round only if it has not already exceeded that interval",
         "الفاصل المطلوب = 2030 − آخر سنة مذكورة؛ ولا يمكن للدولة أن تعدّ في 2030 إلا إذا لم تكن تجاوزت ذلك الفاصل بعد"),
        ("Measured: last listed years. Projected: the interval each country would need. No country is assumed to be planning a round.",
         "المقيس: آخر السنوات المذكورة. المتوقع: الفاصل الذي تحتاجه كل دولة. ولا يُفترض أن أي دولة تخطط لجولة."),
        (f"Working backwards from 2030, {len([r for r in rows if r[1] <= 10])} countries would need an interval of 10 years or "
         f"less to count in 2030; {len([r for r in rows if r[1] > 10])} would need longer than a full census cycle. The extreme is "
         f"{rows[0][0]}, which would need {rows[0][1]} years between its last listed round and 2030 — that is, a cycle more than "
         f"double the norm. The reverse calculation shows the scale of the task before any round is planned: 2030 is not a target "
         f"every country in this register can reach by continuing its current rhythm.",
         f"بالحساب العكسي من 2030، تحتاج {len([r for r in rows if r[1] <= 10])} دولة إلى فاصل 10 سنوات أو أقل لتعدّ في 2030، "
         f"و{len([r for r in rows if r[1] > 10])} تحتاج أكثر من دورة تعداد كاملة. والطرف الأقصى هو {rows[0][0]} الذي يحتاج "
         f"{rows[0][1]} سنة بين آخر جولة مذكورة و2030 — أي دورة تزيد على ضعف المعتاد. ويُظهر الحساب العكسي حجم المهمة قبل أي "
         f"تخطيط: 2030 ليس هدفاً يمكن لكل دولة في هذا السجل بلوغه باستمرار إيقاعها الحالي."))

    # decennial model vs actual
    model_total = 0
    actual_total = 0
    for c in COUNTRIES:
        ys = [c["first"] + 10 * k for k in range(0, 40) if 1990 <= c["first"] + 10 * k <= 2024]
        model_total += len(ys)
        actual_total += len([y for y in c["years"] if 1990 <= y <= 2024])
    add(S,
        ("Simulation: a strict decennial model, 1990–2024", "محاكاة: نموذج عشري صارم، 1990–2024"),
        [fig("sim_model_rounds", ("Rounds the model implies", "الجولات التي يفترضها النموذج"), model_total,
             ("Model rounds, 1990–2024", "جولات النموذج، 1990–2024"), "1990–2024"),
         fig("sim_actual_rounds", ("Rounds actually listed", "الجولات المذكورة فعلاً"), actual_total,
             ("Actual rounds, 1990–2024", "الجولات الفعلية، 1990–2024"), "1990–2024"),
         fig("sim_shortfall", ("Shortfall (model − actual)", "العجز (النموذج − الفعلي)"), model_total - actual_total,
             ("Rounds", "جولات"), "1990–2024")],
        ("model rounds = count of years first + 10k inside 1990–2024, summed over countries; actual = listed years in the same window",
         "جولات النموذج = عدد السنوات (الأولى + 10k) داخل 1990–2024 مجموعاً على الدول؛ والفعلي = السنوات المذكورة في النافذة نفسها"),
        ("The model is a counterfactual, not a claim about what should have happened: it anchors each country's cycle on its own first listed round and keeps it strictly decennial.",
         "النموذج افتراض مضاد، لا حكم على ما كان ينبغي حدوثه: يثبت دورة كل دولة على أول جولة مذكورة لها ويبقيها عشرية صارمة."),
        (f"A strict decennial cycle anchored on each country's first listed round implies {model_total} rounds in 1990–2024; the "
         f"register lists {actual_total}. The shortfall of {model_total-actual_total} rounds is the measure of how far the region "
         f"is from a mechanical decennial system, and it is concentrated in the countries with the long gaps and the frozen entries. "
         f"Read the other way, the register contains {actual_total} of the {model_total} rounds a strict cycle would produce — "
         f"{fmt(round(100*actual_total/model_total,1))}%.",
         f"دورة عشرية صارمة مثبتة على أول جولة مذكورة لكل دولة تفترض {model_total} جولة في 1990–2024، بينما يذكر السجل "
         f"{actual_total}. والعجز البالغ {model_total-actual_total} جولة هو مقياس بُعد المنطقة عن نظام عشري آلي، وهو متركز في "
         f"الدول ذات الفواصل الطويلة والمداخل المجمّدة. وبالقراءة المعاكسة، يحتوي السجل {actual_total} من {model_total} جولة "
         f"كانت دورة صارمة ستنتجها، أي {fmt(round(100*actual_total/model_total,1))}%."))

    # documentation gap
    need = G["rounds_without_doc"]
    add(S,
        ("Simulation: closing the documentation gap", "محاكاة: سد فجوة التوثيق"),
        [fig("sim_docs_needed", ("Documents needed for one per round", "وثائق لازمة لوثيقة لكل جولة"), need,
             ("Undocumented rounds", "جولات بلا وثيقة"), "1932–2024"),
         fig("sim_docs_now", ("Coverage now", "التغطية الآن"), fmt(G["doc_coverage"]) + "%",
             ("Documented rounds ÷ rounds", "الجولات الموثقة ÷ الجولات"), "1932–2024"),
         fig("sim_docs_after10", ("Coverage after 10 new documents", "التغطية بعد 10 وثائق جديدة"),
             fmt(round(100*(G["n_rounds"]-need+10)/G["n_rounds"],1)) + "%",
             ("(Documented + 10) ÷ rounds", "(الموثقة + 10) ÷ الجولات"), "1932–2024")],
        (f"documents needed = {G['rounds_without_doc']} undocumented rounds × 1 = {need}; "
         f"coverage after 10 = ({G['n_rounds']-need} + 10) ÷ {G['n_rounds']} = {fmt(round(100*(G['n_rounds']-need+10)/G['n_rounds'],1))}%",
         f"الوثائق اللازمة = {G['rounds_without_doc']} جولة بلا وثيقة × 1 = {need}؛ "
         f"التغطية بعد 10 = ({G['n_rounds']-need} + 10) ÷ {G['n_rounds']} = {fmt(round(100*(G['n_rounds']-need+10)/G['n_rounds'],1))}%"),
        ("One document per undocumented round is the minimum; real coverage of a round often needs two or three instruments.",
         "وثيقة واحدة لكل جولة غير موثقة هي الحد الأدنى، والتغطية الحقيقية للجولة تحتاج غالباً استمارتين أو ثلاثاً."),
        (f"Closing the gap at one document per round takes {need} documents, and ten of them would move coverage from "
         f"{fmt(G['doc_coverage'])}% to {fmt(round(100*(G['n_rounds']-need+10)/G['n_rounds'],1))}%. The reverse calculation is the "
         f"useful one for planning: every 6 documents added is worth about 10 percentage points of coverage, so the register's "
         f"documentation is a small, countable task rather than an open-ended one.",
         f"سد الفجوة بوثيقة لكل جولة يحتاج {need} وثيقة، وعشر منها تنقل التغطية من {fmt(G['doc_coverage'])}% إلى "
         f"{fmt(round(100*(G['n_rounds']-need+10)/G['n_rounds'],1))}%. والحساب العكسي هو المفيد للتخطيط: كل 6 وثائق مضافة تعني "
         f"نحو 10 نقاط مئوية من التغطية، أي أن توثيق السجل مهمة صغيرة قابلة للعدّ لا مهمة مفتوحة."))

    # staleness target simulation
    ages = sorted([c["stale_years"] for c in COUNTRIES], reverse=True)
    need_round = len([a for a in ages if a > 4])
    after10 = ages[:]
    for i in range(10):
        after10[i] = 4
    new_median = median(after10)
    add(S,
        ("Simulation: a census for the ten oldest entries by 2030", "محاكاة: تعداد لأقدم عشرة مداخل بحلول 2030"),
        [fig("sim_old_entries", ("Entries older than 4 years", "مداخل أقدم من 4 سنوات"), need_round,
             ("Countries", "دول"), "2026"),
         fig("sim_median_now", ("Median age now (years)", "وسيط العمر الآن (سنوات)"), fmt(G["stale_median"], 1),
             ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2026"),
         fig("sim_median_after", ("Median age if the ten oldest count in 2030", "وسيط العمر لو عدّت أقدم عشر دول في 2030"),
             fmt(new_median, 1), ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2030")],
        (f"if the 10 oldest entries are replaced by a 2030 round, their age becomes 2030 − 2026 = 4 years; new median of the 22 ages = {fmt(new_median,1)}",
         f"لو استُبدلت أقدم عشرة مداخل بجولة في 2030 لصار عمرها 2030 − 2026 = 4 سنوات؛ والوسيط الجديد للأعمار الـ22 = {fmt(new_median,1)}"),
        ("Measured: current ages. Projected: ages after a hypothetical 2030 round for the ten oldest, holding every other entry fixed.",
         "المقيس: الأعمار الحالية. المتوقع: الأعمار بعد جولة افتراضية في 2030 لأقدم عشرة، مع تثبيت بقية المداخل."),
        (f"{need_round} of 22 entries are older than four years in 2026. Bringing the ten oldest up to date with a single 2030 round "
         f"would move the median age from {fmt(G['stale_median'],1)} to {fmt(new_median,1)} years — a change of "
         f"{fmt(round(G['stale_median']-new_median,1))} years from ten censuses. That is the leverage the register's oldest entries "
         f"have on any regional statement: a handful of counts decides whether the region reads as current or as archival.",
         f"{need_round} من 22 مدخلاً أقدم من أربع سنوات في 2026. وتحديث أقدم عشرة بجولة واحدة في 2030 ينقل وسيط العمر من "
         f"{fmt(G['stale_median'],1)} إلى {fmt(new_median,1)} سنة — تغيير {fmt(round(G['stale_median']-new_median,1))} سنة من "
         f"عشرة تعدادات. وهذا هو أثر أقدم مداخل السجل على أي حكم إقليمي: حفنة من التعدادات تحدد إن كانت المنطقة تُقرأ كحاضرة أم كأرشيف."))

    # language tagging target
    tagged = G["tagged_docs"]
    need80 = max(0, -(-int(0.8 * G["n_docs"]) - tagged))
    need90 = max(0, -(-int(0.9 * G["n_docs"]) - tagged))
    add(S,
        ("Simulation: language tags to a target", "محاكاة: وسوم اللغة حتى هدف"),
        [fig("sim_tagged_now", ("Documents tagged now", "وثائق موسومة الآن"), tagged, ("Documents", "وثائق"), "2023"),
         fig("sim_tag80", ("Tags needed for 80%", "وسوم لازمة لـ80%"), need80, ("Documents", "وثائق"), "2023"),
         fig("sim_tag90", ("Tags needed for 90%", "وسوم لازمة لـ90%"), need90, ("Documents", "وثائق"), "2023"),
         fig("sim_tag_share", ("Share tagged now", "نسبة الموسومة الآن"), fmt(round(100*tagged/G["n_docs"],1)) + "%",
             ("Tagged ÷ documents", "الموسومة ÷ الوثائق"), "2023")],
        (f"tags needed = ceil(target × {G['n_docs']}) − {tagged}: 80% → {need80}; 90% → {need90}",
         f"الوسوم اللازمة = تقريب لأعلى(الهدف × {G['n_docs']}) − {tagged}: 80% → {need80}؛ 90% → {need90}"),
        ("One tag per untagged document is assumed; a bilingual document would already carry two.",
         "يُفترض وسم واحد لكل وثيقة غير موسومة، والوثيقة ثنائية اللغة تحمل وسمين أصلاً."),
        (f"Tagging {need80} of the {G['untagged_docs']} untagged documents would take the register to 80% stated language, and "
         f"{need90} would take it to 90%. The numbers are small because the gap is small: the register's language problem is not "
         f"missing languages but missing labels, which is the cheapest kind of documentation error to fix.",
         f"وسم {need80} من الوثائق الـ{G['untagged_docs']} غير الموسومة يرفع السجل إلى 80% لغة مذكورة، و{need90} إلى 90%. "
         f"الأرقام صغيرة لأن الفجوة صغيرة: مشكلة اللغات في السجل ليست لغات ناقصة بل وسوم ناقصة، وهي أرخص أنواع أخطاء التوثيق إصلاحاً."))

    # missing rounds counterfactual to 2024
    deficits = []
    model_all = 0
    for c in COUNTRIES:
        m = (c["last"] - c["first"]) // 10 + 1
        model_all += m
        deficits.append((c["name"], c["n_rounds"], m, m - c["n_rounds"]))
    deficits.sort(key=lambda r: -r[3])
    add(S,
        ("Simulation: rounds a ten-year cycle would have produced", "محاكاة: الجولات التي كانت دورة عشرية ستنتجها"),
        [fig("sim_model_all", ("Rounds implied from first to last year", "جولات مفترضة من أول سنة إلى آخرها"), model_all,
             ("Model rounds", "جولات النموذج"), "1932–2024"),
         fig("sim_actual_all", ("Rounds actually listed", "جولات مذكورة فعلاً"), G["n_rounds"], ("Rounds", "جولات"), "1932–2024"),
         fig("sim_deficit", ("Largest single deficit", "أكبر عجز منفرد"), deficits[0][3], ("Rounds", "جولات"), deficits[0][0])],
        ("model rounds per country = floor((last − first) ÷ 10) + 1; total = Σ over countries; deficit = model − listed",
         "جولات النموذج لكل دولة = تقريب لأسفل((الأخير − الأول) ÷ 10) + 1؛ والمجموع = Σ على الدول؛ والعجز = النموذج − المذكور"),
        ("Anchoring on each country's own first and last listed years removes the effect of different starting dates; the model still assumes perfect decennial timing.",
         "التثبيت على أول وآخر سنة مذكورة لكل دولة يزيل أثر اختلاف تواريخ البدء، ويظل النموذج مفترضاً توقيتاً عشرياً تاماً."),
        (f"From each country's first to its last listed year, a ten-year cycle implies {model_all} rounds; the register lists "
         f"{G['n_rounds']}. The {model_all-G['n_rounds']}-round deficit is spread unevenly: {deficits[0][0]} alone accounts for "
         f"{deficits[0][3]} rounds and the top three countries for {sum(d[3] for d in deficits[:3])}. Those three are the "
         f"register's real gaps, and any regional total of 'censuses held' is a statement about how they counted, not about how "
         f"often the region counted.",
         f"من أول سنة مذكورة لكل دولة إلى آخرها، تفترض دورة عشرية {model_all} جولة، بينما يذكر السجل {G['n_rounds']}. والعجز "
         f"({model_all-G['n_rounds']} جولة) موزع بشكل غير متساوٍ: {deficits[0][0]} وحده يمثل {deficits[0][3]} جولات وأول ثلاث دول "
         f"{sum(d[3] for d in deficits[:3])}. وهذه الثلاث هي فجوات السجل الحقيقية، وأي إجمالي إقليمي لـ«عدد التعدادات» هو حكم على "
         f"كيف عدّت هذه الدول لا على تكرار عدّ المنطقة."))

    # Egypt reverse
    eg = BY["Egypt"]
    add(S,
        ("Simulation: Egypt's next round and the reverse test", "محاكاة: جولة مصر التالية والاختبار العكسي"),
        [fig("sim_eg_next", ("Projected next round", "الجولة التالية المتوقعة"), projected_next(eg),
             ("2017 + 10.5 (projection)", "2017 + 10.5 (إسقاط)"), "2028"),
         fig("sim_eg_interval_2030", ("Interval needed for a 2030 round", "الفاصل اللازم لجولة 2030"), 2030 - eg["last"],
             ("2030 − 2017", "2030 − 2017"), "2030"),
         fig("sim_eg_drift", ("Years beyond the mean interval for a 2030 round", "سنوات فوق المتوسط لجولة 2030"),
             fmt(round(2030 - eg["last"] - eg["mean_interval"], 1)), ("Needed − mean", "المطلوب − المتوسط"), "2030")],
        ("projected next = 2017 + 10.5 = 2028; reverse: interval for a 2030 round = 2030 − 2017 = 13 years, "
         "which is 13 − 10.5 = 2.5 years beyond Egypt's mean",
         "التالية المتوقعة = 2017 + 10.5 = 2028؛ والعكس: الفاصل لجولة في 2030 = 2030 − 2017 = 13 سنة، أي 13 − 10.5 = 2.5 سنة "
         "فوق متوسط مصر"),
        ("Measured: Egypt's 1996, 2006 and 2017 rounds. Projected: 2028 and the 2030 variant. Both are arithmetic on the country's own mean, not a forecast.",
         "المقيس: جولات مصر 1996 و2006 و2017. المتوقع: 2028 وبديل 2030. وكلاهما حساب على متوسط الدولة نفسه، لا تنبؤ."),
        (f"Egypt's own rhythm points to a round around {projected_next(eg)}, which is {projected_next(eg)-2026} years from the "
         f"snapshot. If the country instead counts in 2030, the interval becomes {2030-eg['last']} years — "
         f"{fmt(round(2030-eg['last']-eg['mean_interval'],1))} years longer than its mean and well outside its observed 10–11 "
         f"band. The reverse test is the useful one here: for Egypt, a 2030 round is not a continuation of the series but a "
         f"departure from it, and any comparison built on 2017 data would then be 13 years behind.",
         f"إيقاع مصر نفسه يشير إلى جولة نحو {projected_next(eg)}، أي بعد {projected_next(eg)-2026} سنة من اللقطة. ولو عدّت "
         f"الدولة في 2030 لصار الفاصل {2030-eg['last']} سنة — أطول بـ{fmt(round(2030-eg['last']-eg['mean_interval'],1))} سنة من "
         f"متوسطها وخارج نطاقها المرصود (10–11) بوضوح. والاختبار العكسي هو المفيد هنا: بالنسبة لمصر، جولة 2030 ليست استمراراً "
         f"للسلسلة بل خروجاً عنها، وأي مقارنة مبنية على بيانات 2017 ستكون حينها متأخرة 13 سنة."),
        country="Egypt")
