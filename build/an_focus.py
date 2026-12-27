#!/usr/bin/env python3
"""Section 6: country focus (Egypt first, then Saudi Arabia, Morocco, Jordan)."""
from metrics import COUNTRIES, BY, G, fmt
from an_core import add, fig

S = "focus"


def docs_for(c, year):
    return [d for d in c["docs"] if d["year"] == year]


def langs_for(c, year):
    out = []
    for d in docs_for(c, year):
        out.extend(d["langs"] or ["?"])
    return out


def build():
    e = BY["Egypt"]
    proj = int(round(e["last"] + e["mean_interval"]))
    add(S,
        ("Egypt: a decade-long cadence", "مصر: إيقاع عقدي"),
        [fig("eg_rounds", ("Rounds listed", "الجولات المذكورة"), e["n_rounds"], ("Rounds", "جولات"), "1996–2017"),
         fig("eg_mean_interval", ("Mean interval (years)", "متوسط الفاصل (سنوات)"), fmt(e["mean_interval"], 1),
             ("Span ÷ intervals", "المدى ÷ الفواصل"), "1996–2017"),
         fig("eg_span", ("Span (years)", "المدى (سنوات)"), e["span"], ("Last − first", "الأخير − الأول"), "1996–2017"),
         fig("eg_proj", ("Projected next round", "الجولة التالية المتوقعة"), proj,
             ("Last + mean interval (projection)", "الأخير + متوسط الفاصل (إسقاط)"), str(proj))],
        (f"mean interval = (2017 − 1996) ÷ (3 − 1) = 21 ÷ 2 = {fmt(e['mean_interval'],1)} years",
         f"متوسط الفاصل = (2017 − 1996) ÷ (3 − 1) = 21 ÷ 2 = {fmt(e['mean_interval'],1)} سنة"),
        ("The two observed intervals are 1996→2006 and 2006→2017; the projection assumes the same average continues.",
         "الفاصلان المرصودان هما 1996→2006 و2006→2017، والإسقاط يفترض استمرار المتوسط نفسه."),
        (f"Egypt's three rounds are 10 and 11 years apart, a mean of {fmt(e['mean_interval'],1)} years with a standard "
         f"deviation of {fmt(e['sd_interval'],2)}: the tightest decennial rhythm among the larger countries in the register. "
         f"Continuing it puts the next count around {proj}, which is {proj-2026} years from the snapshot year; the country's "
         f"catalogue entry is therefore not late by its own rhythm, but the series stops in 2017 and nothing in the register "
         f"covers 2018–2026.",
         f"جولات مصر الثلاث تفصلها 10 و11 سنة، بمتوسط {fmt(e['mean_interval'],1)} سنة وانحراف معياري {fmt(e['sd_interval'],2)}: "
         f"وهو أنظم إيقاع عشري بين الدول الكبرى في السجل. واستمراره يضع التعداد التالي نحو {proj}، أي بعد {proj-2026} سنة من "
         f"سنة اللقطة؛ فمدخل الدولة ليس متأخراً بحسب إيقاعها، لكن السلسلة تتوقف في 2017 ولا شيء في السجل يغطي 2018–2026."),
        country="Egypt")

    add(S,
        ("Egypt: the age of the entry", "مصر: عمر المدخل"),
        [fig("eg_stale", ("Years since last round", "سنوات منذ آخر جولة"), e["stale_years"],
             ("2026 − 2017", "2026 − 2017"), "2026"),
         fig("eg_stale_gap", ("Years above the regional median", "سنوات فوق الوسيط الإقليمي"),
             fmt(round(e["stale_years"] - G["stale_median"], 1)), ("Entry age − median", "عمر المدخل − الوسيط"), "2026"),
         fig("eg_rank_age", ("Rank on age (1 = oldest)", "المرتبة في العمر (1 = الأقدم)"),
             sorted([c["stale_years"] for c in COUNTRIES], reverse=True).index(e["stale_years"]) + 1,
             ("Rank among 22", "المرتبة بين 22"), "2026")],
        ("age = 2026 − 2017 = 9 years",
         "العمر = 2026 − 2017 = 9 سنوات"),
        ("Nothing later than 2017 is assumed to have happened; the age measures the register, not the country.",
         "لا يُفترض حدوث شيء بعد 2017؛ والعمر يقيس السجل لا الدولة."),
        (f"At {e['stale_years']} years, Egypt's entry is {fmt(round(e['stale_years']-G['stale_median'],1))} years older than the "
         f"regional median of {fmt(G['stale_median'],1)} and ranks "
         f"{sorted([c['stale_years'] for c in COUNTRIES], reverse=True).index(e['stale_years'])+1} of 22. For Egypt that is the "
         f"most consequential single number in this project: it is the country the user asked to see first, and its data are "
         f"almost a decade old, so every Egypt figure here describes 2017, not 2026.",
         f"بعمر {e['stale_years']} سنوات، مدخل مصر أقدم من الوسيط الإقليمي ({fmt(G['stale_median'],1)}) بـ"
         f"{fmt(round(e['stale_years']-G['stale_median'],1))} سنة، ويحتل المرتبة "
         f"{sorted([c['stale_years'] for c in COUNTRIES], reverse=True).index(e['stale_years'])+1} من 22. وهذا أهم رقم منفرد في "
         f"هذا المشروع بالنسبة لمصر: فهي الدولة المطلوب عرضها أولاً، وبياناتها تقارب عقداً من العمر، لذا فكل رقم عن مصر هنا "
         f"يصف 2017 لا 2026."),
        country="Egypt")

    add(S,
        ("Egypt: the instruments and their languages", "مصر: الاستمارات ولغاتها"),
        [fig("eg_docs", ("Documents listed", "الوثائق المذكورة"), e["docs_total"], ("Documents", "وثائق"), "1996–2017"),
         fig("eg_docs_2006", ("Documents for the 2006 round", "وثائق جولة 2006"), len(docs_for(e, 2006)),
             ("Documents", "وثائق"), "2006"),
         fig("eg_docs_en", ("Documents in English", "وثائق بالإنجليزية"),
             sum(1 for d in e["docs"] if "EN" in d["langs"]), ("Documents", "وثائق"), "1996–2017"),
         fig("eg_docs_ar", ("Documents in Arabic", "وثائق بالعربية"),
             sum(1 for d in e["docs"] if "AR" in d["langs"]), ("Documents", "وثائق"), "1996–2017")],
        (f"documents = {e['docs_total']}; 2006 round = {len(docs_for(e,2006))}; English tags = "
         f"{sum(1 for d in e['docs'] if 'EN' in d['langs'])}; Arabic tags = {sum(1 for d in e['docs'] if 'AR' in d['langs'])}",
         f"الوثائق = {e['docs_total']}؛ جولة 2006 = {len(docs_for(e,2006))}؛ وسم إنجليزي = "
         f"{sum(1 for d in e['docs'] if 'EN' in d['langs'])}؛ وسم عربي = {sum(1 for d in e['docs'] if 'AR' in d['langs'])}"),
        ("Each document is counted once per link; the 2006 round's three English documents are separate instruments (building register, foreigners form, household form).",
         "تُحسب كل وثيقة مرة لكل رابط؛ ووثائق 2006 الإنجليزية الثلاث استمارات منفصلة (سجل المباني، استمارة الأجانب، استمارة الأسرة)."),
        (f"Egypt is the most documented country in the register with {e['docs_total']} documents, four of them for the 2006 "
         f"round alone. Arabic is present for all three rounds, but English appears only in 1996 and 2006: the 2017 instrument "
         f"is Arabic-only. An English-reading analyst therefore has a documented Egypt up to 2006 and an Arabic-only Egypt for "
         f"2017, which is exactly the round the register's Egypt data now rests on.",
         f"مصر أكثر دولة موثقة في السجل بـ{e['docs_total']} وثيقة، أربع منها لجولة 2006 وحدها. والعربية موجودة في الجولات الثلاث، "
         f"أما الإنجليزية فتظهر في 1996 و2006 فقط: استمارة 2017 عربية فقط. أي أن المحلل الذي يقرأ بالإنجليزية لديه مصر موثقة "
         f"حتى 2006 ومصر بالعربية فقط في 2017، وهي الجولة التي تستند إليها بيانات مصر في السجل الآن."),
        country="Egypt")

    s = BY["Saudi Arabia"]
    add(S,
        ("Saudi Arabia: five rounds, uneven spacing", "السعودية: خمس جولات بتباعد غير منتظم"),
        [fig("sa_rounds", ("Rounds listed", "الجولات المذكورة"), s["n_rounds"], ("Rounds", "جولات"), "1974–2022"),
         fig("sa_mean_interval", ("Mean interval (years)", "متوسط الفاصل (سنوات)"), fmt(s["mean_interval"], 1),
             ("Span ÷ intervals", "المدى ÷ الفواصل"), "1974–2022"),
         fig("sa_sd", ("Standard deviation (years)", "الانحراف المعياري (سنوات)"), fmt(s["sd_interval"], 2),
             ("Dispersion of intervals", "تشتت الفواصل"), "1974–2022"),
         fig("sa_proj", ("Projected next round", "الجولة التالية المتوقعة"), int(round(s["last"] + s["mean_interval"])),
             ("Last + mean interval", "الأخير + متوسط الفاصل"), str(int(round(s["last"] + s["mean_interval"]))))],
        (f"mean interval = (2022 − 1974) ÷ (5 − 1) = 48 ÷ 4 = {fmt(s['mean_interval'],1)} years; "
         f"intervals = {', '.join(str(i) for i in s['intervals'])}",
         f"متوسط الفاصل = (2022 − 1974) ÷ (5 − 1) = 48 ÷ 4 = {fmt(s['mean_interval'],1)} سنة؛ "
         f"الفواصل = {'، '.join(str(i) for i in s['intervals'])}"),
        ("The mean is an average of four very different gaps; it is not the country's rule.",
         "المتوسط هو معدل أربعة فواصل مختلفة جداً، وليس قاعدة الدولة."),
        (f"Saudi Arabia's five rounds give intervals of {', '.join(str(i) for i in s['intervals'])} years, a mean of "
         f"{fmt(s['mean_interval'],1)} with a standard deviation of {fmt(s['sd_interval'],2)} — the widest dispersion among the "
         f"four countries with four or more rounds. A projection from that mean ({int(round(s['last']+s['mean_interval']))}) "
         f"carries little weight: the same series contains a 6-year gap and an 18-year gap, so the next round could plausibly "
         f"fall anywhere in a decade.",
         f"جولات السعودية الخمس تعطي فواصل {', '.join(str(i) for i in s['intervals'])} سنة، بمتوسط {fmt(s['mean_interval'],1)} "
         f"وانحراف معياري {fmt(s['sd_interval'],2)} — وهو أوسع تشتت بين الدول الأربع ذات الأربع جولات أو أكثر. والإسقاط من هذا "
         f"المتوسط ({int(round(s['last']+s['mean_interval']))}) ضعيف الوزن: فالسلسلة نفسها تضم فاصلاً من 6 سنوات وآخر من 18، "
         f"لذا يمكن أن تقع الجولة التالية في أي مكان داخل عقد."),
        country="Saudi Arabia")

    add(S,
        ("Saudi Arabia: the 2004→2010 short cycle", "السعودية: الدورة القصيرة 2004→2010"),
        [fig("sa_short", ("Shortest interval (years)", "أقصر فاصل (سنوات)"), s["min_interval"],
             ("Minimum gap", "أقل فرق"), "2004–2010"),
         fig("sa_long", ("Longest interval (years)", "أطول فاصل (سنوات)"), s["max_interval"],
             ("Maximum gap", "أقصى فرق"), "1974–1992"),
         fig("sa_ratio", ("Longest ÷ shortest", "الأطول ÷ الأقصر"), fmt(round(s["max_interval"]/s["min_interval"],1)),
             ("Ratio of extremes", "نسبة الطرفين"), "1974–2010")],
        (f"longest ÷ shortest = {s['max_interval']} ÷ {s['min_interval']} = {fmt(round(s['max_interval']/s['min_interval'],1))}",
         f"الأطول ÷ الأقصر = {s['max_interval']} ÷ {s['min_interval']} = {fmt(round(s['max_interval']/s['min_interval'],1))}"),
        ("Both gaps are observed between consecutive listed rounds; no round is assumed to be missing between them.",
         "الفاصلان مرصودان بين جولتين متتاليتين مذكورتين، ولا يُفترض وجود جولة ناقصة بينهما."),
        (f"Saudi Arabia's longest gap is {fmt(round(s['max_interval']/s['min_interval'],1))} times its shortest: 18 years from "
         f"1974 to 1992, then 6 years from 2004 to 2010. A 6-year gap is a mid-decade count, not a faster cycle, and it is the "
         f"reason the country's five rounds span 48 years rather than the 40 a decennial rhythm would need.",
         f"أطول فاصل للسعودية يساوي {fmt(round(s['max_interval']/s['min_interval'],1))} ضعف أقصرها: 18 سنة من 1974 إلى 1992، ثم "
         f"6 سنوات من 2004 إلى 2010. والفاصل القصير تعداد منتصف العقد لا دورة أسرع، وهو سبب امتداد جولات الدولة الخمس على 48 "
         f"سنة بدل 40 يحتاجها الإيقاع العشري."),
        country="Saudi Arabia")

    add(S,
        ("Saudi Arabia: thin documentation", "السعودية: توثيق ضعيف"),
        [fig("sa_docs", ("Documents listed", "الوثائق المذكورة"), s["docs_total"], ("Documents", "وثائق"), "2010–2022"),
         fig("sa_docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(s["docs_per_round"]),
             ("Documents ÷ rounds", "الوثائق ÷ الجولات"), "1974–2022"),
         fig("sa_undocumented", ("Rounds without a document", "جولات بلا وثيقة"), len(s["rounds_without_doc"]),
             ("Rounds", "جولات"), "1974–2022")],
        (f"documents per round = {s['docs_total']} ÷ {s['n_rounds']} = {fmt(s['docs_per_round'])}; "
         f"undocumented rounds = {len(s['rounds_without_doc'])}",
         f"وثائق لكل جولة = {s['docs_total']} ÷ {s['n_rounds']} = {fmt(s['docs_per_round'])}؛ "
         f"جولات بلا وثيقة = {len(s['rounds_without_doc'])}"),
        ("Only documents linked from the catalogue are counted; the national office may publish more that the catalogue does not list.",
         "تُحسب الوثائق المرتبطة من الدليل فقط؛ وقد ينشر الجهاز الوطني أكثر مما يذكره الدليل."),
        (f"Saudi Arabia lists {s['docs_total']} documents for {s['n_rounds']} rounds ({fmt(s['docs_per_round'])} per round), "
         f"leaving {len(s['rounds_without_doc'])} rounds — {', '.join(str(y) for y in s['rounds_without_doc'])} — with no "
         f"instrument at all. The two it does have are in different languages (2010 in Arabic, 2022 in English), so there is no "
         f"single language in which a reader can compare two Saudi questionnaires.",
         f"تذكر السعودية {s['docs_total']} وثيقة لـ{s['n_rounds']} جولات ({fmt(s['docs_per_round'])} لكل جولة)، ما يترك "
         f"{len(s['rounds_without_doc'])} جولات — {'، '.join(str(y) for y in s['rounds_without_doc'])} — بلا أي استمارة. "
         f"والوثيقتان الموجودتان بلغتين مختلفتين (2010 بالعربية و2022 بالإنجليزية)، فلا توجد لغة واحدة يستطيع القارئ أن يقارن "
         f"فيها استمارتين سعوديتين."),
        country="Saudi Arabia")

    m = BY["Morocco"]
    add(S,
        ("Morocco: a perfect decennial series", "المغرب: سلسلة عشرية كاملة"),
        [fig("mo_rounds", ("Rounds listed", "الجولات المذكورة"), m["n_rounds"], ("Rounds", "جولات"), "2004–2024"),
         fig("mo_interval", ("Interval (years)", "الفاصل (سنوات)"), fmt(m["mean_interval"], 1),
             ("Span ÷ intervals", "المدى ÷ الفواصل"), "2004–2024"),
         fig("mo_sd", ("Standard deviation", "الانحراف المعياري"), fmt(m["sd_interval"], 2),
             ("Dispersion of intervals", "تشتت الفواصل"), "2004–2024"),
         fig("mo_stale", ("Years since last round", "سنوات منذ آخر جولة"), m["stale_years"], ("2026 − 2024", "2026 − 2024"), "2026")],
        ("intervals = 2014 − 2004 and 2024 − 2014 = 10 and 10; mean = 10; standard deviation = 0",
         "الفواصل = 2014 − 2004 و2024 − 2014 = 10 و10؛ المتوسط = 10؛ الانحراف المعياري = 0"),
        ("Three listed rounds are enough for one dispersion measure; a fourth would be needed to call the cycle stable over a longer run.",
         "ثلاث جولات مذكورة تكفي لمقياس تشتت واحد، ويلزم رابع للحكم على استقرار الدورة على مدى أطول."),
        (f"Morocco's rounds fall exactly ten years apart, 2004, 2014 and 2024, giving a mean of {fmt(m['mean_interval'],1)} and a "
         f"standard deviation of {fmt(m['sd_interval'],2)}. It is the cleanest decennial series in the register and, with a "
         f"{m['stale_years']}-year-old last round, one of the five most current entries — the case where the catalogue's date "
         f"and the country's present nearly coincide.",
         f"تقع جولات المغرب على مسافة عشر سنوات بالضبط: 2004 و2014 و2024، بمتوسط {fmt(m['mean_interval'],1)} وانحراف معياري "
         f"{fmt(m['sd_interval'],2)}. وهي أنظف سلسلة عشرية في السجل، ومع آخر جولة عمرها {m['stale_years']} سنة فهي من أحدث خمسة "
         f"مداخل — الحالة التي يتقارب فيها تاريخ الدليل مع حاضر الدولة."),
        country="Morocco")

    add(S,
        ("Morocco: bilingual documentation", "المغرب: توثيق ثنائي اللغة"),
        [fig("mo_docs", ("Documents listed", "الوثائق المذكورة"), m["docs_total"], ("Documents", "وثائق"), "2004–2024"),
         fig("mo_docs_2004", ("Documents for 2004", "وثائق 2004"), len(docs_for(m, 2004)), ("Documents", "وثائق"), "2004"),
         fig("mo_docs_fr", ("Documents tagged French", "وثائق موسومة بالفرنسية"),
             sum(1 for d in m["docs"] if "FR" in d["langs"]), ("Documents", "وثائق"), "2004–2024"),
         fig("mo_docs_ar", ("Documents tagged Arabic", "وثائق موسومة بالعربية"),
             sum(1 for d in m["docs"] if "AR" in d["langs"]), ("Documents", "وثائق"), "2004–2024")],
        (f"documents = {m['docs_total']}; 2004 round = {len(docs_for(m,2004))}; French tags = "
         f"{sum(1 for d in m['docs'] if 'FR' in d['langs'])}; Arabic tags = {sum(1 for d in m['docs'] if 'AR' in d['langs'])}",
         f"الوثائق = {m['docs_total']}؛ جولة 2004 = {len(docs_for(m,2004))}؛ وسم فرنسي = "
         f"{sum(1 for d in m['docs'] if 'FR' in d['langs'])}؛ وسم عربي = {sum(1 for d in m['docs'] if 'AR' in d['langs'])}"),
        ("The 2004 round has four documents: two instruments, each linked in a French version and an Arabic version.",
         "جولة 2004 لها أربع وثائق: استمارتان، كل واحدة مرتبطة بنسخة فرنسية وأخرى عربية."),
        (f"Morocco lists {m['docs_total']} documents, four of them for 2004 in two instruments × two languages. That is the only "
         f"round in the register where the same instrument is linked in Arabic and French as separate documents, which makes "
         f"Morocco the best place to compare how a Maghreb census translates its questions. The 2024 round, by contrast, has a "
         f"single untagged document.",
         f"يذكر المغرب {m['docs_total']} وثيقة، أربع منها لجولة 2004: استمارتان × لغتان. وهي الجولة الوحيدة في السجل التي "
         f"تُربط فيها الاستمارة نفسها بنسخة عربية وأخرى فرنسية كوثيقتين منفصلتين، ما يجعل المغرب أفضل موضع لمقارنة كيف يترجم "
         f"تعداد مغاربي أسئلته. أما جولة 2024 فلها وثيقة واحدة غير موسومة."),
        country="Morocco")

    j = BY["Jordan"]
    add(S,
        ("Jordan: two rounds and a long wait", "الأردن: جولتان وانتظار طويل"),
        [fig("jo_rounds", ("Rounds listed", "الجولات المذكورة"), j["n_rounds"], ("Rounds", "جولات"), "2004–2015"),
         fig("jo_interval", ("Interval (years)", "الفاصل (سنوات)"), j["mean_interval"], ("2015 − 2004", "2015 − 2004"), "2004–2015"),
         fig("jo_stale", ("Years since last round", "سنوات منذ آخر جولة"), j["stale_years"], ("2026 − 2015", "2026 − 2015"), "2026")],
        ("interval = 2015 − 2004 = 11 years; age = 2026 − 2015 = 11 years",
         "الفاصل = 2015 − 2004 = 11 سنة؛ العمر = 2026 − 2015 = 11 سنة"),
        ("Two rounds give one interval, so no dispersion can be computed and no cadence can be called stable.",
         "جولتان تعطيان فاصلاً واحداً، فلا يمكن حساب تشتت ولا وصف الإيقاع بالاستقرار."),
        (f"Jordan's single observed interval is {j['mean_interval']} years, and its last round is now {j['stale_years']} years "
         f"old — the same number twice, because the country has been waiting exactly one interval since 2015. It is the oldest "
         f"entry among the 16 countries that have a live series, which puts Jordan at the boundary where a register stops "
         f"describing the present.",
         f"الفاصل الوحيد المرصود للأردن {j['mean_interval']} سنة، وآخر جولة له عمرها الآن {j['stale_years']} سنة — الرقم نفسه "
         f"مرتين، لأن الدولة تنتظر فاصلاً كاملاً منذ 2015. وهو أقدم مدخل بين الدول الـ16 ذات السلسلة الحيّة، ما يضع الأردن "
         f"على الحد الذي يتوقف عنده السجل عن وصف الحاضر."),
        country="Jordan")

    add(S,
        ("Jordan: the register's densest instrument set", "الأردن: أكثف مجموعة استمارات في السجل"),
        [fig("jo_docs", ("Documents listed", "الوثائق المذكورة"), j["docs_total"], ("Documents", "وثائق"), "2004–2015"),
         fig("jo_docs_2004", ("Documents for 2004", "وثائق 2004"), len(docs_for(j, 2004)), ("Documents", "وثائق"), "2004"),
         fig("jo_docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(j["docs_per_round"]),
             ("Documents ÷ rounds", "الوثائق ÷ الجولات"), "2004–2015")],
        (f"documents per round = {j['docs_total']} ÷ {j['n_rounds']} = {fmt(j['docs_per_round'])}; 2004 documents = {len(docs_for(j,2004))}",
         f"وثائق لكل جولة = {j['docs_total']} ÷ {j['n_rounds']} = {fmt(j['docs_per_round'])}؛ وثائق 2004 = {len(docs_for(j,2004))}"),
        ("The five 2004 documents are five instruments, each tagged EN / AR, not five copies of one form.",
         "وثائق 2004 الخمس هي خمس استمارات، كل واحدة موسومة EN / AR، وليست خمس نسخ من استمارة واحدة."),
        (f"Jordan has the highest documents-per-round figure in the register, {fmt(j['docs_per_round'])}, because its 2004 round "
         f"is documented with five bilingual instruments and 2015 with one English document. Documentation density and recency "
         f"are opposites here: the best-documented Jordanian round is 22 years old, and the recent one has a single document.",
         f"للأردن أعلى معدل وثائق لكل جولة في السجل ({fmt(j['docs_per_round'])})، لأن جولة 2004 موثقة بخمس استمارات ثنائية "
         f"اللغة وجولة 2015 بوثيقة إنجليزية واحدة. كثافة التوثيق والحداثة متعاكستان هنا: أفضل جولة أردنية توثيقاً عمرها 22 سنة، "
         f"والجولة الحديثة لها وثيقة واحدة."),
        country="Jordan")

    add(S,
        ("The four focus countries side by side", "الدول الأربع المحورية جنباً إلى جنب"),
        [fig("f_eg_mean", ("Egypt mean interval", "متوسط فاصل مصر"), fmt(BY['Egypt']['mean_interval'], 1),
             ("Years", "سنوات"), "1996–2017"),
         fig("f_sa_mean", ("Saudi mean interval", "متوسط فاصل السعودية"), fmt(BY['Saudi Arabia']['mean_interval'], 1),
             ("Years", "سنوات"), "1974–2022"),
         fig("f_mo_mean", ("Morocco mean interval", "متوسط فاصل المغرب"), fmt(BY['Morocco']['mean_interval'], 1),
             ("Years", "سنوات"), "2004–2024"),
         fig("f_jo_mean", ("Jordan mean interval", "متوسط فاصل الأردن"), fmt(BY['Jordan']['mean_interval'], 1),
             ("Years", "سنوات"), "2004–2015"),
         fig("f_stale_sum", ("Combined age of their entries (years)", "مجموع أعمار مداخلها (سنوات)"),
             sum(BY[k]["stale_years"] for k in ("Egypt", "Saudi Arabia", "Morocco", "Jordan")),
             ("Sum of years since last round", "مجموع السنوات منذ آخر جولة"), "2026")],
        ("intervals: Egypt (2017−1996)÷2 = 10.5; Saudi (2022−1974)÷4 = 12; Morocco (2024−2004)÷2 = 10; Jordan 2015−2004 = 11",
         "الفواصل: مصر (2017−1996)÷2 = 10.5؛ السعودية (2022−1974)÷4 = 12؛ المغرب (2024−2004)÷2 = 10؛ الأردن 2015−2004 = 11"),
        ("The four are compared on their own listed rounds; the comparison does not adjust for population size.",
         "تُقارن الدول الأربع على جولاتها المذكورة فقط، دون تعديل بحجم السكان."),
        (f"The four requested countries all sit within two years of a decennial rhythm — Egypt {fmt(BY['Egypt']['mean_interval'],1)}, "
         f"Saudi Arabia {fmt(BY['Saudi Arabia']['mean_interval'],1)}, Morocco {fmt(BY['Morocco']['mean_interval'],1)}, Jordan "
         f"{fmt(BY['Jordan']['mean_interval'],1)} — so cadence does not separate them. Their entries do: {BY['Morocco']['stale_years']} "
         f"years for Morocco against {BY['Saudi Arabia']['stale_years']} for Saudi Arabia, {BY['Egypt']['stale_years']} for Egypt and "
         f"{BY['Jordan']['stale_years']} for Jordan. The combined age of the four entries is "
         f"{sum(BY[k]['stale_years'] for k in ('Egypt','Saudi Arabia','Morocco','Jordan'))} years, and that, not the interval, is "
         f"what limits a 2026 comparison.",
         f"الدول الأربع المطلوبة كلها في نطاق سنتين من الإيقاع العشري — مصر {fmt(BY['Egypt']['mean_interval'],1)} والسعودية "
         f"{fmt(BY['Saudi Arabia']['mean_interval'],1)} والمغرب {fmt(BY['Morocco']['mean_interval'],1)} والأردن "
         f"{fmt(BY['Jordan']['mean_interval'],1)} — أي أن الإيقاع لا يفصل بينها. أما مداخلها فتفصل: {BY['Morocco']['stale_years']} "
         f"سنة للمغرب مقابل {BY['Saudi Arabia']['stale_years']} للسعودية و{BY['Egypt']['stale_years']} لمصر و{BY['Jordan']['stale_years']} "
         f"للأردن. ومجموع أعمار المداخل الأربعة "
         f"{sum(BY[k]['stale_years'] for k in ('Egypt','Saudi Arabia','Morocco','Jordan'))} سنة، وهو — لا الفاصل — ما يحدّ من "
         f"مقارنة في 2026."))
