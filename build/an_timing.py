#!/usr/bin/env python3
"""Section 2: timing and cadence."""
from metrics import COUNTRIES, G, ALL_INTERVALS, fmt, mean, median, pstdev
from an_core import add, fig

S = "timing"
MULTI = [c for c in COUNTRIES if c["mean_interval"] is not None]
PAIRS = []
for c in COUNTRIES:
    for i, gap in enumerate(c["intervals"]):
        PAIRS.append((c["name"], c["years"][i], c["years"][i + 1], gap))


def rank_mean(name):
    vals = sorted(MULTI, key=lambda c: -c["mean_interval"])
    for i, c in enumerate(vals, 1):
        if c["name"] == name:
            return i
    return None


def build():
    # per-country cadence
    for c in COUNTRIES:
        nm, ar = c["name"], c["name_ar"]
        if c["n_rounds"] == 1:
            add(S,
                (f"No measurable cadence: {nm}", f"لا إيقاع قابل للقياس: {ar}"),
                [fig("last_year", ("Last census year", "آخر سنة تعداد"), c["last"], ("Year", "السنة"), str(c["last"])),
                 fig("stale", ("Years since that round (2026)", "سنوات منذ تلك الجولة (2026)"), c["stale_years"],
                     ("2026 − last year", "2026 − آخر سنة"), "2026"),
                 fig("docs_total", ("Questionnaire documents", "وثائق الاستمارات"), c["docs_total"],
                     ("Documents linked", "وثائق مرتبطة"), "2023")],
                (f"interval = (last − first) ÷ (rounds − 1) = 0 ÷ 0 — undefined with one round",
                 f"الفاصل = (الأخير − الأول) ÷ (الجولات − 1) = 0 ÷ 0 — غير معرّف بجولة واحدة"),
                ("A cadence needs two rounds; a single listed year supports no interval, average or projection.",
                 "الإيقاع يحتاج جولتين، وسنة واحدة مذكورة لا تدعم أي فاصل أو متوسط أو إسقاط."),
                (f"{nm} has one listed round, in {c['last']}, which is {c['stale_years']} years before 2026. The catalogue "
                 f"cannot say how often the country counts; it only fixes the date. Anyone using this register for "
                 f"{nm} has to treat {c['last']} as a single observation, not as a series point.",
                 f"لدى {ar} جولة واحدة في {c['last']}، أي قبل 2026 بـ{c['stale_years']} سنة. لا يستطيع الدليل أن يقول كم مرة "
                 f"تعدّ الدولة؛ إنه يثبت التاريخ فقط. ومن يستخدم السجل بشأن {ar} عليه أن يعامل {c['last']} كمشاهدة واحدة "
                 f"لا كنقطة في سلسلة."),
                country=nm)
            continue

        diff = round(abs(c["mean_interval"] - 10), 1)
        speed_en = "faster" if c["mean_interval"] < 10 else "slower"
        speed_ar = "أسرع" if c["mean_interval"] < 10 else "أبطأ"
        sd = c["sd_interval"]
        if sd is None:
            reg_en = ""
            reg_ar = ""
        elif sd == 0:
            reg_en = "; the intervals are identical, a textbook cycle"
            reg_ar = "; الفواصل متطابقة، أي دورة نموذجية"
        elif sd < 1.5:
            reg_en = f"; dispersion is tight (standard deviation {fmt(sd,2)} years)"
            reg_ar = f"; التشتت ضيق (الانحراف المعياري {fmt(sd,2)} سنة)"
        else:
            reg_en = f"; dispersion is wide (standard deviation {fmt(sd,2)} years), so the cadence is not a rule the country follows"
            reg_ar = f"; التشتت واسع (الانحراف المعياري {fmt(sd,2)} سنة)، فالإيقاع ليس قاعدة تتبعها الدولة"
        proj = int(round(c["last"] + c["mean_interval"]))
        rk = rank_mean(nm)
        add(S,
            (f"Mean census interval: {nm}", f"متوسط الفاصل بين التعدادات: {ar}"),
            [fig("mean_interval", ("Mean interval (years)", "متوسط الفاصل (سنوات)"), fmt(c["mean_interval"], 1),
                 ("Span ÷ intervals", "المدى ÷ الفواصل"), f"{c['first']}–{c['last']}"),
             fig("n_intervals", ("Intervals observed", "الفواصل المرصودة"), len(c["intervals"]),
                 ("Rounds − 1", "الجولات − 1"), f"{c['first']}–{c['last']}"),
             fig("min_interval", ("Shortest interval", "أقصر فاصل"), c["min_interval"],
                 ("Years between two consecutive rounds", "سنوات بين جولتين متتاليتين"), f"{c['first']}–{c['last']}"),
             fig("max_interval", ("Longest interval", "أطول فاصل"), c["max_interval"],
                 ("Years between two consecutive rounds", "سنوات بين جولتين متتاليتين"), f"{c['first']}–{c['last']}"),
             fig("sd_interval", ("Standard deviation", "الانحراف المعياري"), fmt(sd, 2) if sd is not None else "—",
                 ("Dispersion of intervals", "تشتت الفواصل"), f"{c['first']}–{c['last']}"),
             fig("proj_next", ("Projected next round", "الجولة التالية المتوقعة"), proj,
                 ("Last year + mean interval (projection)", "آخر سنة + متوسط الفاصل (إسقاط)"), str(proj))],
            (f"mean interval = (last − first) ÷ (rounds − 1) = ({c['last']} − {c['first']}) ÷ ({c['n_rounds']} − 1) = "
             f"{c['span']} ÷ {c['n_rounds']-1} = {fmt(c['mean_interval'],1)} years",
             f"متوسط الفاصل = (الأخير − الأول) ÷ (الجولات − 1) = ({c['last']} − {c['first']}) ÷ ({c['n_rounds']} − 1) = "
             f"{c['span']} ÷ {c['n_rounds']-1} = {fmt(c['mean_interval'],1)} سنة"),
            ("Listed years are the only census dates; a missing round between two listed ones would lengthen the computed interval.",
             "السنوات المذكورة هي تواريخ التعداد الوحيدة؛ وأي جولة ناقصة بين سنتين مذكورتين ستطيل الفاصل المحسوب."),
            (f"{nm} averages {fmt(c['mean_interval'],1)} years between rounds over {len(c['intervals'])} intervals "
             f"({c['span']} years from {c['first']} to {c['last']}). That is {fmt(diff,1)} years {speed_en} than the 10-year "
             f"reference and ranks {rk} of {len(MULTI)} on interval length{reg_en}. With the last round in {c['last']}, the same "
             f"cadence points to a next count around {proj}, and the {c['stale_years']}-year age of the last round in 2026 is "
             f"{'already past' if c['stale_years'] > c['mean_interval'] else 'still inside'} that rhythm.",
             f"يبلغ متوسط الفاصل بين جولات {ar} {fmt(c['mean_interval'],1)} سنة على {len(c['intervals'])} فواصل "
             f"({c['span']} سنة من {c['first']} إلى {c['last']}). وهذا {fmt(diff,1)} سنة {speed_ar} من المرجع العشري، ويحتل "
             f"المرتبة {rk} من {len(MULTI)} في طول الفاصل{reg_ar}. وبما أن آخر جولة في {c['last']}، يشير الإيقاع نفسه إلى جولة "
             f"تالية نحو {proj}، وعمر الجولة الأخيرة ({c['stale_years']} سنة في 2026) "
             f"{'تجاوز هذا الإيقاع بالفعل' if c['stale_years'] > c['mean_interval'] else 'لا يزال داخل هذا الإيقاع'}."),
            country=nm)

    # pooled intervals
    add(S,
        ("All intervals pooled", "كل الفواصل مجتمعة"),
        [fig("n_intervals_all", ("Intervals observed", "الفواصل المرصودة"), G["n_intervals"],
             ("Consecutive round pairs across all countries", "أزواج الجولات المتتالية في كل الدول"), "1932–2024"),
         fig("mean_interval_all", ("Mean interval (years)", "متوسط الفاصل (سنوات)"), fmt(G["mean_interval"], 2),
             ("Σ intervals ÷ intervals", "مجموع الفواصل ÷ عدد الفواصل"), "1932–2024"),
         fig("median_interval_all", ("Median interval (years)", "وسيط الفاصل (سنوات)"), fmt(G["median_interval"], 1),
             ("Middle value of intervals", "القيمة الوسطى للفواصل"), "1932–2024"),
         fig("sd_interval_all", ("Standard deviation", "الانحراف المعياري"), fmt(G["sd_interval"], 2),
             ("Dispersion of all intervals", "تشتت كل الفواصل"), "1932–2024")],
        (f"intervals = rounds − countries = {G['n_rounds']} − {G['n_countries']} = {G['n_intervals']}; "
         f"mean = Σ gaps ÷ {G['n_intervals']} = {fmt(G['mean_interval'],2)}",
         f"الفواصل = الجولات − الدول = {G['n_rounds']} − {G['n_countries']} = {G['n_intervals']}؛ "
         f"المتوسط = مجموع الفواصل ÷ {G['n_intervals']} = {fmt(G['mean_interval'],2)}"),
        ("Every pair of consecutive rounds in the same country is one interval; intervals are not weighted by population.",
         "كل زوج جولات متتاليتين في الدولة نفسها فاصل واحد، والفواصل غير موزونة بالسكان."),
        (f"The {G['n_intervals']} intervals average {fmt(G['mean_interval'],2)} years against a median of "
         f"{fmt(G['median_interval'],1)}: the mean sits {fmt(round(G['mean_interval']-G['median_interval'],2))} years above the "
         f"middle value, which is the signature of a right tail. Most countries count on a ten-year rhythm and a few very long "
         f"gaps pull the average up, so a 'typical' census interval in this register is 10 years, not 11.4.",
         f"متوسط الفواصل الـ{G['n_intervals']} هو {fmt(G['mean_interval'],2)} سنة مقابل وسيط {fmt(G['median_interval'],1)}: "
         f"المتوسط أعلى من القيمة الوسطى بـ{fmt(round(G['mean_interval']-G['median_interval'],2))} سنة، وهي بصمة ذيل يميني. "
         f"معظم الدول تعدّ بإيقاع عشري وقليل من الفواصل الطويلة جداً يرفع المتوسط، لذا فالفاصل «النموذجي» في هذا السجل "
         f"هو 10 سنوات لا 11.4."))

    near = [p for p in PAIRS if 9 <= p[3] <= 11]
    add(S,
        ("Compliance with the 10-year norm", "الالتزام بالدورة العشرية"),
        [fig("intervals_9_11", ("Intervals of 9–11 years", "فواصل بين 9 و11 سنة"), len(near),
             ("Intervals", "فواصل"), "1932–2024"),
         fig("intervals_9_11_pct", ("Share of all intervals", "نسبة من كل الفواصل"), fmt(round(100*len(near)/len(PAIRS),1)) + "%",
             ("9–11 intervals ÷ all intervals", "فواصل 9–11 ÷ كل الفواصل"), "1932–2024")],
        (f"share = {len(near)} ÷ {len(PAIRS)} = {fmt(round(100*len(near)/len(PAIRS),1))}%",
         f"النسبة = {len(near)} ÷ {len(PAIRS)} = {fmt(round(100*len(near)/len(PAIRS),1))}%"),
        ("The 10-year norm is a reference band of 9–11 years, chosen to absorb timing slippage around a decennial cycle.",
         "المرجع العشري نطاق بين 9 و11 سنة، اختير لاستيعاب الانزلاق الزمني حول دورة عشرية."),
        (f"{len(near)} of {len(PAIRS)} intervals ({fmt(round(100*len(near)/len(PAIRS),1))}%) fall inside the 9–11 band. "
         f"So a clear majority of observed transitions follow the decennial model, and the exceptions — not the rule — are what "
         f"move the regional average: fixing the {len(PAIRS)-len(near)} off-band intervals is the whole of any convergence "
         f"story in this register.",
         f"{len(near)} من {len(PAIRS)} فاصلاً ({fmt(round(100*len(near)/len(PAIRS),1))}%) تقع داخل نطاق 9–11 سنة. أي أن أغلبية "
         f"واضحة من الانتقالات تتبع النموذج العشري، والاستثناءات — لا القاعدة — هي ما يحرك المتوسط الإقليمي: معالجة الفواصل "
         f"الـ{len(PAIRS)-len(near)} الخارجة عن النطاق هي كل قصة التقارب في هذا السجل."))

    short = sorted([p for p in PAIRS if p[3] < 5], key=lambda p: p[3])
    add(S,
        ("The sub-five-year gaps", "الفواصل الأقل من خمس سنوات"),
        [fig("intervals_lt5", ("Intervals under 5 years", "فواصل أقل من 5 سنوات"), len(short),
             ("Intervals", "فواصل"), "1932–2024"),
         fig("shortest_interval", ("Shortest interval (years)", "أقصر فاصل (سنوات)"), G["min_interval"],
             ("Minimum gap between two rounds", "أقل فرق بين جولتين"), "1986–2024")],
        (f"intervals under 5 years = {len(short)}; shortest = {G['min_interval']} years",
         f"فواصل أقل من 5 سنوات = {len(short)}؛ الأقصر = {G['min_interval']} سنة"),
        ("A gap under five years is read as a second count inside the same decade, not as a normal cycle.",
         "الفاصل الأقل من خمس سنوات يُقرأ كتعداد ثانٍ داخل العقد نفسه، لا كدورة عادية."),
        (f"Only {len(short)} interval{'s' if len(short)!=1 else ''} in the register fall below five years: "
         + "; ".join(f"{p[0]} {p[1]}→{p[2]} ({p[3]} years)" for p in short) +
         f". Such a short gap means two counts inside one decade, which is a deliberate extra round rather than a fast cycle; "
         f"it also inflates a country's round count without telling us anything about its long-run rhythm.",
         f"{len(short)} فاصل فقط في السجل أقل من خمس سنوات: "
         + "؛ ".join(f"{p[0]} {p[1]}→{p[2]} ({p[3]} سنة)" for p in short) +
         f". مثل هذا الفاصل القصير يعني تعدادين داخل عقد واحد، أي جولة إضافية مقصودة لا دورة سريعة، وهو يرفع عدد جولات "
         f"الدولة دون أن يقول شيئاً عن إيقاعها الطويل."))

    longg = sorted([p for p in PAIRS if p[3] > 15], key=lambda p: -p[3])
    add(S,
        ("The intervals beyond fifteen years", "الفواصل التي تتجاوز خمس عشرة سنة"),
        [fig("intervals_gt15", ("Intervals over 15 years", "فواصل أكثر من 15 سنة"), len(longg),
             ("Intervals", "فواصل"), "1932–2024"),
         fig("longest_interval", ("Longest interval (years)", "أطول فاصل (سنوات)"), G["max_interval"],
             ("Maximum gap between two rounds", "أقصى فرق بين جولتين"), "1932–2024")],
        (f"intervals over 15 years = {len(longg)}; longest = {G['max_interval']} years ({longg[0][0]} {longg[0][1]}→{longg[0][2]})",
         f"فواصل أكثر من 15 سنة = {len(longg)}؛ الأطول = {G['max_interval']} سنة ({longg[0][0]} {longg[0][1]}→{longg[0][2]})"),
        ("These are observed gaps between two listed rounds, not gaps inferred from a missing entry.",
         "هذه فواصل مرصودة بين جولتين مذكورتين، لا فجوات مستنتجة من مدخل ناقص."),
        (f"{len(longg)} intervals exceed fifteen years: " + "; ".join(f"{p[0]} {p[1]}→{p[2]} ({p[3]})" for p in longg) +
         f". Each one is a break in the country's series, and together they are the reason the pooled mean ({fmt(G['mean_interval'],2)}) "
         f"sits above the pooled median ({fmt(G['median_interval'],1)}).",
         f"{len(longg)} فواصل تتجاوز خمس عشرة سنة: " + "؛ ".join(f"{p[0]} {p[1]}→{p[2]} ({p[3]})" for p in longg) +
         f". كل واحد منها انقطاع في سلسلة الدولة، وهي مجتمعة سبب ارتفاع المتوسط المجمّع ({fmt(G['mean_interval'],2)}) فوق "
         f"الوسيط المجمّع ({fmt(G['median_interval'],1)})."))

    zero_sd = [c["name"] for c in MULTI if c["sd_interval"] == 0]
    add(S,
        ("Textbook cycles", "الدورات النموذجية"),
        [fig("zero_sd", ("Countries with identical intervals", "دول بفواصل متطابقة"), len(zero_sd),
             ("Countries with standard deviation 0", "دول بانحراف معياري صفر"), "1932–2024"),
         fig("all_9_11", ("Countries with every interval in 9–11", "دول كل فواصلها بين 9 و11"),
             len([c for c in MULTI if all(9 <= i <= 11 for i in c["intervals"])]),
             ("Countries", "دول"), "1932–2024")],
        (f"countries with sd(intervals) = 0: {len(zero_sd)}; countries with all intervals in 9–11: "
         f"{len([c for c in MULTI if all(9 <= i <= 11 for i in c['intervals'])])}",
         f"دول بانحراف معياري = 0: {len(zero_sd)}؛ دول كل فواصلها بين 9 و11: "
         f"{len([c for c in MULTI if all(9 <= i <= 11 for i in c['intervals'])])}"),
        ("Standard deviation is computed on a country's own intervals, so a country with two rounds has one interval and no dispersion.",
         "يُحسب الانحراف المعياري على فواصل الدولة نفسها، فالدولة بجولتين لها فاصل واحد وبلا تشتت."),
        (f"{', '.join(zero_sd)} have intervals that do not vary at all, and "
         f"{len([c for c in MULTI if all(9 <= i <= 11 for i in c['intervals'])])} countries keep every interval inside the 9–11 band. "
         f"These are the countries where a projection from the mean is least risky; for the wide-dispersion countries the same "
         f"method produces a date the country's own history would not support.",
         f"{'، '.join(zero_sd)} فواصلها لا تتغير إطلاقاً، و{len([c for c in MULTI if all(9 <= i <= 11 for i in c['intervals'])])} "
         f"دولة تحافظ على كل فواصلها داخل نطاق 9–11. هذه هي الدول التي يكون فيها الإسقاط من المتوسط أقل خطراً؛ أما الدول ذات "
         f"التشتت الواسع فإن الطريقة نفسها تنتج تاريخاً لا يدعمه تاريخ الدولة."))

    # participation by decade
    dcountry = {}
    for c in COUNTRIES:
        for y in c["years"]:
            dcountry.setdefault((y // 10) * 10, set()).add(c["name"])
    best = max(dcountry.items(), key=lambda kv: len(kv[1]))
    add(S,
        ("How many countries counted in each decade", "عدد الدول التي عدّت في كل عقد"),
        [fig("dec_1990_countries", ("Countries counting in the 1990s", "دول عدّت في التسعينيات"), len(dcountry.get(1990, set())),
             ("Countries", "دول"), "1990–1999"),
         fig("dec_2000_countries", ("Countries counting in the 2000s", "دول عدّت في الألفينيات"), len(dcountry.get(2000, set())),
             ("Countries", "دول"), "2000–2009"),
         fig("dec_2010_countries", ("Countries counting in the 2010s", "دول عدّت في العشرية 2010"), len(dcountry.get(2010, set())),
             ("Countries", "دول"), "2010–2019"),
         fig("dec_2020_countries", ("Countries counting in the 2020s", "دول عدّت في العشرية 2020"), len(dcountry.get(2020, set())),
             ("Countries", "دول"), "2020–2024")],
        (f"countries per decade = distinct countries with at least one listed year in that decade; "
         f"peak = {best[0]}s with {len(best[1])} countries",
         f"دول كل عقد = الدول التي لها سنة واحدة على الأقل في ذلك العقد؛ الذروة = عقد {best[0]} بـ{len(best[1])} دولة"),
        ("A country counting twice in a decade counts once here; the measure is participation, not volume.",
         "الدولة التي عدّت مرتين في العقد تُحسب مرة واحدة هنا؛ المقياس مشاركة لا حجم."),
        (f"Participation peaks in the {best[0]}s at {len(best[1])} countries, while the 2020s have reached "
         f"{len(dcountry.get(2020, set()))} in five calendar years. The 2010s were thinner ({len(dcountry.get(2010, set()))}), "
         f"which is consistent with a regional cycle where countries that counted late in the 2000s counted again after 2015.",
         f"تصل المشاركة إلى ذروتها في عقد {best[0]} بـ{len(best[1])} دولة، بينما بلغت العشرية 2020 عدد "
         f"{len(dcountry.get(2020, set()))} في خمس سنوات ميلادية. وكانت العشرية 2010 أضعف ({len(dcountry.get(2010, set()))})، "
         f"وهذا يتسق مع دورة إقليمية عدّت فيها الدول التي تأخرت في الألفينيات بعد 2015."))

    add(S,
        ("The right tail in numbers", "الذيل اليميني بالأرقام"),
        [fig("mean_median_gap", ("Mean − median (years)", "المتوسط − الوسيط (سنوات)"),
             fmt(round(G["mean_interval"] - G["median_interval"], 2)),
             ("Right-tail pull on the average", "سحب الذيل اليميني للمتوسط"), "1932–2024"),
         fig("outlier_share", ("Intervals over 15 years", "فواصل أكثر من 15 سنة"), len(longg),
             ("Intervals", "فواصل"), "1932–2024"),
         fig("outlier_rounds_share", ("Share of intervals they represent", "نسبتها من الفواصل"),
             fmt(round(100*len(longg)/len(PAIRS),1)) + "%", ("÷ all intervals", "÷ كل الفواصل"), "1932–2024")],
        (f"mean − median = {fmt(G['mean_interval'],2)} − {fmt(G['median_interval'],1)} = "
         f"{fmt(round(G['mean_interval']-G['median_interval'],2))} years",
         f"المتوسط − الوسيط = {fmt(G['mean_interval'],2)} − {fmt(G['median_interval'],1)} = "
         f"{fmt(round(G['mean_interval']-G['median_interval'],2))} سنة"),
        ("Removing the long intervals would change the mean but not the median, which is why both are reported.",
         "حذف الفواصل الطويلة يغير المتوسط ولا يغير الوسيط، ولهذا يُعرض الاثنان."),
        (f"{len(longg)} intervals — {fmt(round(100*len(longg)/len(PAIRS),1))}% of all — are long enough to add "
         f"{fmt(round(G['mean_interval']-G['median_interval'],2))} years to the mean on their own. Any regional claim built on "
         f"the mean interval is therefore a claim about those {len(longg)} cases; the median is the safer summary of what a "
         f"country in this register typically does.",
         f"{len(longg)} فواصل — أي {fmt(round(100*len(longg)/len(PAIRS),1))}% من الكل — طويلة بما يكفي لإضافة "
         f"{fmt(round(G['mean_interval']-G['median_interval'],2))} سنة إلى المتوسط وحدها. لذا فأي حكم إقليمي مبني على متوسط "
         f"الفاصل هو في الحقيقة حكم على تلك الحالات الـ{len(longg)}، والوسيط هو الملخص الأكثر أماناً لما تفعله الدولة عادة."))
