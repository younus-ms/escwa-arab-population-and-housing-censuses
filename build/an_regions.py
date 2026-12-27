#!/usr/bin/env python3
"""Section 5: regional comparison."""
from metrics import COUNTRIES, G, GROUPS, fmt, group_members, group_stat, group_rounds, group_docs, group_stale_median, median
from an_core import add, fig

S = "regions"


def gname(g, lang="en"):
    return GROUPS[g][lang]


def build():
    for g in ["gcc", "maghreb", "mashreq", "other"]:
        mem = group_members(g)
        rounds = group_rounds(g)
        share = round(100 * rounds / G["n_rounds"], 1)
        mean_r = round(rounds / len(mem), 2)
        stale = group_stale_median(g)
        docs = group_docs(g)
        dpr = round(docs / rounds, 2)
        pooled = [i for c in mem for i in c["intervals"]]
        mi = round(sum(pooled) / len(pooled), 2) if pooled else None
        others = {k: round(group_rounds(k) / len(group_members(k)), 2) for k in GROUPS if k != g}
        others_en = ", ".join(gname(k) + " " + fmt(v) for k, v in others.items())
        others_ar = "، ".join(gname(k, "ar") + " " + fmt(v) for k, v in others.items())
        add(S,
            (f"Regional profile: {gname(g)}", f"الصورة الإقليمية: {gname(g,'ar')}"),
            [fig("g_countries", ("Countries", "الدول"), len(mem), ("Countries in the group", "دول المجموعة"), "2023"),
             fig("g_rounds", ("Rounds", "الجولات"), rounds, ("Rounds", "جولات"), "1932–2024"),
             fig("g_rounds_share", ("Share of all rounds", "نسبة من كل الجولات"), fmt(share) + "%",
              ("Group rounds ÷ all rounds", "جولات المجموعة ÷ كل الجولات"), "1932–2024"),
             fig("g_rounds_per_country", ("Rounds per country", "جولات لكل دولة"), fmt(mean_r),
              ("Group rounds ÷ countries", "جولات المجموعة ÷ الدول"), "1932–2024"),
             fig("g_stale_median", ("Median age of last round", "وسيط عمر آخر جولة"), fmt(stale, 1),
              ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2026"),
             fig("g_docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(dpr),
              ("Group documents ÷ group rounds", "وثائق المجموعة ÷ جولاتها"), "2023"),
             fig("g_mean_interval", ("Mean interval (years)", "متوسط الفاصل (سنوات)"), fmt(mi, 2) if mi else "—",
              ("Pooled intervals of the group", "الفواصل المجمّعة للمجموعة"), "1932–2024")],
            (f"rounds per country = {rounds} ÷ {len(mem)} = {fmt(mean_r)}; documents per round = {docs} ÷ {rounds} = {fmt(dpr)}; "
             f"mean interval = Σ intervals ÷ intervals = {fmt(mi,2) if mi else 'n/a'}",
             f"جولات لكل دولة = {rounds} ÷ {len(mem)} = {fmt(mean_r)}؛ وثائق لكل جولة = {docs} ÷ {rounds} = {fmt(dpr)}؛ "
             f"متوسط الفاصل = مجموع الفواصل ÷ عددها = {fmt(mi,2) if mi else 'غير متاح'}"),
            ("Groups are the analyst's geographic grouping of the 22 listed countries (see the method screen); the catalogue itself has no regional field.",
             "المجموعات تجميع جغرافي من المحلل للدول الـ22 المذكورة (انظر شاشة المنهج)، ولا يحتوي الدليل نفسه على حقل إقليمي."),
            (f"{gname(g)} holds {rounds} of {G['n_rounds']} rounds ({fmt(share)}%) across {len(mem)} countries, "
             f"{fmt(mean_r)} rounds per country. Its median last round is {fmt(stale,1)} years old in 2026 and its "
             f"{fmt(dpr)} documents per round "
             f"{'exceed' if dpr > G['docs_per_round'] else 'fall below'} the register average of {fmt(G['docs_per_round'])}. "
             f"Compared with the other groups ({others_en} rounds per country), "
             f"this group is {'above' if mean_r > sum(others.values())/3 else 'below'} the average of the rest on census activity.",
             f"{gname(g,'ar')} تحمل {rounds} من {G['n_rounds']} جولة ({fmt(share)}%) على {len(mem)} دولة، أي {fmt(mean_r)} "
             f"جولة لكل دولة. ووسيط آخر جولة فيها عمره {fmt(stale,1)} سنة في 2026، ومعدل {fmt(dpr)} وثيقة لكل جولة "
             f"{'يتجاوز' if dpr > G['docs_per_round'] else 'يقل عن'} متوسط السجل ({fmt(G['docs_per_round'])}). وبالمقارنة مع "
             f"المجموعات الأخرى ({others_ar} جولة لكل دولة)، فإن هذه "
             f"المجموعة {'أعلى' if mean_r > sum(others.values())/3 else 'أدنى'} من متوسط الباقي في نشاط التعداد."))

    # cross-group comparisons
    stats = {}
    for g in GROUPS:
        mem = group_members(g)
        pooled = [i for c in mem for i in c["intervals"]]
        stats[g] = {
            "rounds_per_country": round(group_rounds(g) / len(mem), 2),
            "mean_interval": round(sum(pooled) / len(pooled), 2) if pooled else None,
            "stale": group_stale_median(g),
            "dpr": round(group_docs(g) / group_rounds(g), 2),
            "doc_cov": round(100 * (group_rounds(g) - sum(len(c["rounds_without_doc"]) for c in mem)) / group_rounds(g), 1),
        }
    fastest = min([g for g in GROUPS if stats[g]["mean_interval"]], key=lambda g: stats[g]["mean_interval"])
    current = min(GROUPS, key=lambda g: stats[g]["stale"])
    documented = max(GROUPS, key=lambda g: stats[g]["doc_cov"])

    add(S,
        ("Which group counts most often", "أي مجموعة تعدّ أكثر"),
        [fig("fastest_group_interval", ("Fastest mean interval (years)", "أقصر متوسط فاصل (سنوات)"),
             fmt(stats[fastest]["mean_interval"], 2), ("Pooled intervals of the fastest group", "الفواصل المجمّعة لأسرع مجموعة"), "1932–2024"),
         fig("fastest_group_rounds", ("Its rounds per country", "جولاتها لكل دولة"), fmt(stats[fastest]["rounds_per_country"]),
             ("Rounds ÷ countries", "الجولات ÷ الدول"), "1932–2024"),
         fig("slowest_group_interval", ("Slowest mean interval (years)", "أطول متوسط فاصل (سنوات)"),
             fmt(max(stats[g]["mean_interval"] for g in GROUPS if stats[g]["mean_interval"]), 2),
             ("Pooled intervals of the slowest group", "الفواصل المجمّعة لأبطأ مجموعة"), "1932–2024")],
        ("group mean interval = Σ all intervals inside the group ÷ their count; groups with no computable interval are excluded",
         "متوسط فاصل المجموعة = مجموع كل فواصلها ÷ عددها؛ وتُستثنى المجموعات بلا فواصل قابلة للحساب"),
        ("Grouping countries mixes different census histories; the pooled mean is a description of the group, not of any one country.",
         "تجميع الدول يخلط تواريخ تعداد مختلفة؛ والمتوسط المجمّع يصف المجموعة لا دولة بعينها."),
        (f"{gname(fastest)} has the shortest pooled interval at {fmt(stats[fastest]['mean_interval'],2)} years, against "
         f"{fmt(max(stats[g]['mean_interval'] for g in GROUPS if stats[g]['mean_interval']),2)} for the slowest group. The gap "
         f"between them is {fmt(round(max(stats[g]['mean_interval'] for g in GROUPS if stats[g]['mean_interval']) - stats[fastest]['mean_interval'],2))} "
         f"years per cycle, which over three cycles is roughly the length of one extra census for the faster group.",
         f"{gname(fastest,'ar')} لديها أقصر فاصل مجمّع ({fmt(stats[fastest]['mean_interval'],2)} سنة) مقابل "
         f"{fmt(max(stats[g]['mean_interval'] for g in GROUPS if stats[g]['mean_interval']),2)} لأبطأ مجموعة. والفارق بينهما "
         f"{fmt(round(max(stats[g]['mean_interval'] for g in GROUPS if stats[g]['mean_interval']) - stats[fastest]['mean_interval'],2))} "
         f"سنة في الدورة، أي ما يعادل تقريباً تعداداً إضافياً للمجموعة الأسرع على مدى ثلاث دورات."))

    add(S,
        ("Which group's data is newest", "أي مجموعة بياناتها أحدث"),
        [fig("newest_group_stale", ("Median age of newest group (years)", "وسيط عمر أحدث مجموعة (سنوات)"),
             fmt(stats[current]["stale"], 1), ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2026"),
         fig("oldest_group_stale", ("Median age of oldest group (years)", "وسيط عمر أقدم مجموعة (سنوات)"),
             fmt(max(stats[g]["stale"] for g in GROUPS), 1), ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2026"),
         fig("newest_group_name_year", ("Its latest census year", "أحدث سنة تعداد فيها"),
             max(c["last"] for c in group_members(current)), ("Year", "السنة"), str(max(c["last"] for c in group_members(current))))],
        ("group age = median of (2026 − last year) across the group's countries",
         "عمر المجموعة = وسيط (2026 − آخر سنة) بين دول المجموعة"),
        ("A median is used because one very old entry would otherwise decide the group's age.",
         "يُستخدم الوسيط لأن مدخلاً واحداً قديماً جداً قد يحدد عمر المجموعة لولا ذلك."),
        (f"{gname(current)} has the newest median entry at {fmt(stats[current]['stale'],1)} years, against "
         f"{fmt(max(stats[g]['stale'] for g in GROUPS),1)} for the oldest group. The spread between groups is "
         f"{fmt(round(max(stats[g]['stale'] for g in GROUPS) - stats[current]['stale'],1))} years, which is more than a full "
         f"census cycle: a regional average across these groups would compare one group's present with another's past.",
         f"{gname(current,'ar')} لديها أحدث وسيط ({fmt(stats[current]['stale'],1)} سنة) مقابل "
         f"{fmt(max(stats[g]['stale'] for g in GROUPS),1)} لأقدم مجموعة. والفارق بين المجموعتين "
         f"{fmt(round(max(stats[g]['stale'] for g in GROUPS) - stats[current]['stale'],1))} سنة، أي أكثر من دورة تعداد كاملة: "
         f"والمتوسط الإقليمي عبر هذه المجموعات سيقارن حاضر مجموعة بماضي أخرى."))

    add(S,
        ("Which group documents its censuses", "أي مجموعة توثّق تعداداتها"),
        [fig("best_group_doc_cov", ("Best round coverage", "أفضل تغطية للجولات"), fmt(stats[documented]["doc_cov"], 1) + "%",
             ("Documented rounds ÷ rounds", "الجولات الموثقة ÷ الجولات"), "1932–2024"),
         fig("worst_group_doc_cov", ("Weakest round coverage", "أضعف تغطية للجولات"),
             fmt(min(stats[g]["doc_cov"] for g in GROUPS), 1) + "%", ("Documented rounds ÷ rounds", "الجولات الموثقة ÷ الجولات"), "1932–2024"),
         fig("best_group_dpr", ("Documents per round (best group)", "وثائق لكل جولة (أفضل مجموعة)"),
             fmt(stats[documented]["dpr"]), ("Documents ÷ rounds", "الوثائق ÷ الجولات"), "2023")],
        ("group document coverage = (rounds − rounds without a document) ÷ rounds, computed inside the group",
         "تغطية التوثيق للمجموعة = (الجولات − الجولات بلا وثيقة) ÷ الجولات، محسوبة داخل المجموعة"),
        ("Coverage is counted by round so a country with many instruments in one round cannot lift the group on its own.",
         "تُحسب التغطية بالجولة حتى لا ترفع دولة ذات استمارات كثيرة في جولة واحدة مجموعتها وحدها."),
        (f"{gname(documented)} documents {fmt(stats[documented]['doc_cov'],1)}% of its rounds, against "
         f"{fmt(min(stats[g]['doc_cov'] for g in GROUPS),1)}% in the weakest group. The spread of "
         f"{fmt(round(stats[documented]['doc_cov'] - min(stats[g]['doc_cov'] for g in GROUPS),1))} percentage points is the "
         f"difference between a group whose census content can be studied and one whose dates can only be counted.",
         f"{gname(documented,'ar')} توثّق {fmt(stats[documented]['doc_cov'],1)}% من جولاتها، مقابل "
         f"{fmt(min(stats[g]['doc_cov'] for g in GROUPS),1)}% في أضعف مجموعة. والفارق "
         f"{fmt(round(stats[documented]['doc_cov'] - min(stats[g]['doc_cov'] for g in GROUPS),1))} نقطة مئوية هو الفرق بين "
         f"مجموعة يمكن دراسة مضمون تعدادها وأخرى لا يمكن إلا عدّ تواريخها."))

    add(S,
        ("Group size against group output", "حجم المجموعة مقابل نتاجها"),
        [fig("gcc_rounds", ("GCC rounds per country", "جولات الخليج لكل دولة"), fmt(stats["gcc"]["rounds_per_country"]),
             ("Rounds ÷ countries", "الجولات ÷ الدول"), "1932–2024"),
         fig("maghreb_rounds", ("Maghreb rounds per country", "جولات المغرب العربي لكل دولة"), fmt(stats["maghreb"]["rounds_per_country"]),
             ("Rounds ÷ countries", "الجولات ÷ الدول"), "1932–2024"),
         fig("mashreq_rounds", ("Mashreq rounds per country", "جولات المشرق لكل دولة"), fmt(stats["mashreq"]["rounds_per_country"]),
             ("Rounds ÷ countries", "الجولات ÷ الدول"), "1932–2024"),
         fig("other_rounds", ("Other group rounds per country", "جولات المجموعة الأخرى لكل دولة"), fmt(stats["other"]["rounds_per_country"]),
             ("Rounds ÷ countries", "الجولات ÷ الدول"), "1932–2024")],
        ("rounds per country = group rounds ÷ group countries",
         "جولات لكل دولة = جولات المجموعة ÷ دول المجموعة"),
        ("The groups differ in size from 5 to 6 countries, so rounds per country is used instead of the raw count.",
         "تختلف أحجام المجموعات بين 5 و6 دول، لذا يُستخدم معدل الجولات لكل دولة بدل العدد الخام."),
        (f"On rounds per country the four groups run {fmt(stats['gcc']['rounds_per_country'])} (GCC), "
         f"{fmt(stats['maghreb']['rounds_per_country'])} (Maghreb), {fmt(stats['mashreq']['rounds_per_country'])} (Mashreq) and "
         f"{fmt(stats['other']['rounds_per_country'])} (other). The GCC leads because two of its six countries (Qatar, Oman) "
         f"counted repeatedly, while the other group is held down by four single-entry countries.",
         f"في معدل الجولات لكل دولة تسجل المجموعات: {fmt(stats['gcc']['rounds_per_country'])} (الخليج)، "
         f"{fmt(stats['maghreb']['rounds_per_country'])} (المغرب العربي)، {fmt(stats['mashreq']['rounds_per_country'])} (المشرق)، "
         f"{fmt(stats['other']['rounds_per_country'])} (الأخرى). وتتصدر دول الخليج لأن دولتين من ست (قطر وعُمان) عدّتا مراراً، "
         f"بينما تُثقل المجموعة الأخرى بأربع دول بمدخل واحد."))
