#!/usr/bin/env python3
"""Section 3: recency and gaps."""
from metrics import COUNTRIES, G, fmt, median
from an_core import add, fig

S = "recency"


def build():
    stale = sorted([c["stale_years"] for c in COUNTRIES])
    for c in COUNTRIES:
        nm, ar, st = c["name"], c["name_ar"], c["stale_years"]
        rk = stale[::-1].index(st) + 1
        if st <= 2:
            verdict_en = "among the most current entries in the register, inside the 2020 round"
            verdict_ar = "من أحدث المداخل في السجل، وداخل جولة 2020"
        elif st <= 5:
            verdict_en = "inside the 2020 round, though already a few years old"
            verdict_ar = "داخل جولة 2020، وإن أصبح عمره بضع سنوات"
        elif st <= 10:
            verdict_en = "within one census cycle, so it is still usable as current"
            verdict_ar = "داخل دورة تعداد واحدة، ولا يزال صالحاً كبيانات حالية"
        elif st <= 15:
            verdict_en = "beyond a full census cycle, so the entry no longer describes the country's present"
            verdict_ar = "يتجاوز دورة تعداد كاملة، فالمدخل لم يعد يصف حاضر الدولة"
        else:
            verdict_en = "older than one full cycle by a wide margin, so it is a historical date rather than a current one"
            verdict_ar = "أقدم من دورة كاملة بفارق كبير، فهو تاريخي لا حالي"
        add(S,
            (f"Age of the last census: {nm}", f"عمر آخر تعداد: {ar}"),
            [fig("stale", ("Years since last round (2026)", "سنوات منذ آخر جولة (2026)"), st,
                 ("2026 − last listed year", "2026 − آخر سنة مذكورة"), "2026"),
             fig("last_year", ("Last listed year", "آخر سنة مذكورة"), c["last"], ("Year", "السنة"), str(c["last"])),
             fig("stale_rank", ("Rank on age (1 = oldest)", "المرتبة في العمر (1 = الأقدم)"), rk,
                 ("Rank among 22 countries", "المرتبة بين 22 دولة"), "2026"),
             fig("stale_median", ("Regional median age", "الوسيط الإقليمي للعمر"), fmt(G["stale_median"], 1),
                 ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2026")],
            (f"years since last round = 2026 − {c['last']} = {st}",
             f"السنوات منذ آخر جولة = 2026 − {c['last']} = {st}"),
            ("Age is counted in whole calendar years to 2026, the snapshot year; no round after the last listed one is assumed.",
             "يُحسب العمر بسنوات ميلادية كاملة حتى 2026، سنة اللقطة، ولا يُفترض أي جولة بعد آخر سنة مذكورة."),
            (f"{nm}'s last listed round is {c['last']}, {st} years before 2026, "
             + (f"exactly the regional median of {fmt(G['stale_median'],1)}" if st == G["stale_median"] else
                f"{fmt(abs(st - G['stale_median']), 1)} years {'older' if st > G['stale_median'] else 'younger'} than the regional median of {fmt(G['stale_median'],1)}")
             + f", and ranks {rk} of 22 on age. The entry is {verdict_en}.",
             f"آخر جولة مذكورة لـ{ar} هي {c['last']}، أي قبل 2026 بـ{st} سنة، "
             + (f"وهو مطابق للوسيط الإقليمي ({fmt(G['stale_median'],1)})" if st == G["stale_median"] else
                f"وهو {fmt(abs(st - G['stale_median']),1)} سنة {'أقدم' if st > G['stale_median'] else 'أحدث'} من الوسيط الإقليمي ({fmt(G['stale_median'],1)})")
             + f"، والمرتبة {rk} من 22 في العمر. والمدخل {verdict_ar}."),
            country=nm)

    n10 = len([c for c in COUNTRIES if c["stale_years"] > 10])
    n20 = len([c for c in COUNTRIES if c["stale_years"] > 20])
    p10 = "دول" if 3 <= n10 <= 10 else "دولة"
    p20 = "دول" if 3 <= n20 <= 10 else "دولة"
    add(S,
        ("The regional age profile", "صورة الأعمار إقليمياً"),
        [fig("stale_median_all", ("Median age (years)", "وسيط العمر (سنوات)"), fmt(G["stale_median"], 1),
             ("Median years since last round", "وسيط السنوات منذ آخر جولة"), "2026"),
         fig("stale_mean_all", ("Mean age (years)", "متوسط العمر (سنوات)"), fmt(G["stale_mean"], 2),
             ("Mean years since last round", "متوسط السنوات منذ آخر جولة"), "2026"),
         fig("stale_over10", ("Countries over 10 years", "دول تجاوزت 10 سنوات"),
             len([c for c in COUNTRIES if c["stale_years"] > 10]), ("Countries", "دول"), "2026"),
         fig("stale_over20", ("Countries over 20 years", "دول تجاوزت 20 سنة"),
             len([c for c in COUNTRIES if c["stale_years"] > 20]), ("Countries", "دول"), "2026")],
        (f"median = {fmt(G['stale_median'],1)}; mean = {fmt(G['stale_mean'],2)}; over 10 years = "
         f"{len([c for c in COUNTRIES if c['stale_years'] > 10])}; over 20 years = {len([c for c in COUNTRIES if c['stale_years'] > 20])}",
         f"الوسيط = {fmt(G['stale_median'],1)}؛ المتوسط = {fmt(G['stale_mean'],2)}؛ أكثر من 10 سنوات = "
         f"{len([c for c in COUNTRIES if c['stale_years'] > 10])}؛ أكثر من 20 سنة = {len([c for c in COUNTRIES if c['stale_years'] > 20])}"),
        ("Ages are measured from each country's last listed round to 2026; the median is robust to the single 1932 entry, the mean is not.",
         "تُقاس الأعمار من آخر جولة مذكورة لكل دولة حتى 2026؛ الوسيط محصّن ضد مدخل 1932 الوحيد، والمتوسط ليس كذلك."),
        (f"The median country's last census is {fmt(G['stale_median'],1)} years old, but the mean is {fmt(G['stale_mean'],2)}: "
         f"one entry (Lebanon, 94 years) alone adds about {fmt(round(94/22,1))} years to the average. {len([c for c in COUNTRIES if c['stale_years'] > 10])} "
         f"countries are more than a decade past their last round and {len([c for c in COUNTRIES if c['stale_years'] > 20])} are more than two "
         f"decades past it, which is the real coverage limit of a register updated in April 2023.",
         f"آخر تعداد للدولة الوسيطة عمره {fmt(G['stale_median'],1)} سنة، لكن المتوسط {fmt(G['stale_mean'],2)}: مدخل واحد "
         f"(لبنان، 94 سنة) يضيف وحده نحو {fmt(round(94/22,1))} سنة إلى المتوسط. و{len([c for c in COUNTRIES if c['stale_years'] > 10])} "
         f"دولة تجاوزت عشر سنوات منذ آخر جولة، و{len([c for c in COUNTRIES if c['stale_years'] > 20])} تجاوزت عشرين سنة، "
         f"وهذا هو الحد الحقيقي لتغطية سجل حُدّث في أبريل 2023."))

    over20 = sorted([c for c in COUNTRIES if c["stale_years"] > 20], key=lambda c: -c["stale_years"])
    add(S,
        ("Entries older than twenty years", "المداخل الأقدم من عشرين سنة"),
        [fig("over20_n", ("Countries", "الدول"), len(over20), ("Countries over 20 years", "دول تجاوزت 20 سنة"), "2026"),
         fig("over20_oldest", ("Oldest entry (years)", "أقدم مدخل (سنوات)"), over20[0]["stale_years"],
             ("Years since last round", "سنوات منذ آخر جولة"), "2026")],
        (f"countries with age > 20 = {len(over20)}; oldest = {over20[0]['name']} {over20[0]['last']} → {over20[0]['stale_years']} years",
         f"دول عمرها > 20 = {len(over20)}؛ الأقدم = {over20[0]['name_ar']} {over20[0]['last']} → {over20[0]['stale_years']} سنة"),
        ("These countries are counted as they appear in the catalogue; a newer census may exist without being listed here.",
         "تُحسب هذه الدول كما تظهر في الدليل؛ وقد يوجد تعداد أحدث غير مذكور فيه."),
        (f"{len(over20)} countries — {', '.join(c['name'] for c in over20)} — are more than twenty years past their last listed "
         f"round, with {over20[0]['name']} at {over20[0]['stale_years']} years. For these the catalogue is an archive entry: it "
         f"cannot support current population totals, and any use of it as present-day data would misstate the region by two decades.",
         f"{len(over20)} دول — {'، '.join(c['name_ar'] for c in over20)} — تجاوزت عشرين سنة منذ آخر جولة مذكورة، وأقدمها "
         f"{over20[0]['name_ar']} بـ{over20[0]['stale_years']} سنة. هذه الدول مداخل أرشيفية: لا يمكن أن تدعم إجماليات سكانية "
         f"حالية، وأي استخدام لها كبيانات معاصرة سيخطئ في وصف المنطقة بعقدين."))

    current = [c for c in COUNTRIES if c["stale_years"] <= 5]
    add(S,
        ("The current core", "النواة الحديثة"),
        [fig("current_n", ("Countries with a round since 2021", "دول لها جولة منذ 2021"),
             len([c for c in COUNTRIES if c["last"] >= 2021]), ("Countries", "دول"), "2021–2024"),
         fig("current_share", ("Share of countries", "نسبة الدول"),
             fmt(round(100*len([c for c in COUNTRIES if c["last"] >= 2021])/22,1)) + "%",
             ("Countries with last year ≥ 2021 ÷ 22", "دول آخر سنة لها ≥ 2021 ÷ 22"), "2021–2024")],
        (f"share = {len([c for c in COUNTRIES if c['last'] >= 2021])} ÷ 22 = "
         f"{fmt(round(100*len([c for c in COUNTRIES if c['last'] >= 2021])/22,1))}%",
         f"النسبة = {len([c for c in COUNTRIES if c['last'] >= 2021])} ÷ 22 = "
         f"{fmt(round(100*len([c for c in COUNTRIES if c['last'] >= 2021])/22,1))}%"),
        ("'Current' here means a listed round in 2021 or later, not that the results are published.",
         "«حديث» هنا يعني جولة مذكورة في 2021 أو بعدها، لا أن نتائجها منشورة."),
        (f"{len([c for c in COUNTRIES if c['last'] >= 2021])} countries counted in 2021–2024: "
         f"{', '.join(c['name'] for c in COUNTRIES if c['last'] >= 2021)}. That group is the only part of the register whose "
         f"dates are inside the current decade, and it is also where the questionnaire coverage is weakest: most of the 2024 "
         f"rounds carry no document yet.",
         f"{len([c for c in COUNTRIES if c['last'] >= 2021])} دولة عدّت في 2021–2024: "
         f"{'، '.join(c['name_ar'] for c in COUNTRIES if c['last'] >= 2021)}. هذه المجموعة هي الجزء الوحيد من السجل الذي تقع "
         f"تواريخه داخل العشرية الحالية، وهي أيضاً حيث تغطية الاستمارات أضعف: معظم جولات 2024 بلا وثيقة بعد."))

    # overdue against own rhythm
    overdue = [c for c in COUNTRIES if c["mean_interval"] is not None and c["stale_years"] > c["mean_interval"]]
    add(S,
        ("Overdue by their own rhythm", "متأخرة حسب إيقاعها"),
        [fig("overdue_n", ("Countries past their own mean interval", "دول تجاوزت متوسط فاصلها"),
             len(overdue), ("Countries", "دول"), "2026"),
         fig("overdue_pct", ("Share of countries with a cadence", "نسبة الدول ذات الإيقاع"),
             fmt(round(100*len(overdue)/len([c for c in COUNTRIES if c['mean_interval'] is not None]),1)) + "%",
             ("Overdue ÷ 16 countries with a cadence", "المتأخرة ÷ 16 دولة لها إيقاع"), "2026")],
        (f"overdue = count of countries where (2026 − last) > mean interval = {len(overdue)}",
         f"المتأخرة = عدد الدول التي (2026 − آخر سنة) > متوسط الفاصل = {len(overdue)}"),
        ("This is a projection test, not a statement about whether a census was held: the catalogue simply has no newer year.",
         "هذا اختبار إسقاط، وليس حكماً على إقامة تعداد من عدمها: الدليل ببساطة لا يذكر سنة أحدث."),
        (f"{len(overdue)} of the 16 countries with a measurable cadence are already past their own mean interval: "
         f"{', '.join(c['name'] for c in overdue)}. Egypt, for example, averages {fmt(by_name('Egypt')['mean_interval'],1)} years "
         f"and its last round is {by_name('Egypt')['stale_years']} years old, so by its own rhythm a 2020s round should already "
         f"have appeared in the register and has not.",
         f"{len(overdue)} من الدول الست عشرة التي لها إيقاع قابل للقياس تجاوزت متوسط فاصلها بالفعل: "
         f"{'، '.join(c['name_ar'] for c in overdue)}. مصر مثلاً متوسطها {fmt(by_name('Egypt')['mean_interval'],1)} سنة وآخر "
         f"جولة لها عمرها {by_name('Egypt')['stale_years']} سنوات، أي أنه بحسب إيقاعها كان يجب أن تظهر جولة في العشرية 2020 "
         f"في السجل ولم تظهر."))

    add(S,
        ("Freshness against documentation", "الحداثة مقابل التوثيق"),
        [fig("new_undoc", ("Rounds since 2015 with no document", "جولات منذ 2015 بلا وثيقة"),
             len([y for c in COUNTRIES for y in c["rounds_without_doc"] if y >= 2015]),
             ("Rounds", "جولات"), "2015–2024"),
         fig("new_rounds", ("Rounds since 2015", "جولات منذ 2015"), G["rounds_2015_2024"], ("Rounds", "جولات"), "2015–2024")],
        (f"rounds 2015+ without a document = {len([y for c in COUNTRIES for y in c['rounds_without_doc'] if y >= 2015])} of {G['rounds_2015_2024']}",
         f"جولات 2015+ بلا وثيقة = {len([y for c in COUNTRIES for y in c['rounds_without_doc'] if y >= 2015])} من {G['rounds_2015_2024']}"),
        ("A recent round with no document may simply not have been submitted to the catalogue yet.",
         "الجولة الحديثة بلا وثيقة قد تكون لم تُرسل إلى الدليل بعد."),
        (f"Of the {G['rounds_2015_2024']} rounds in 2015–2024, {len([y for c in COUNTRIES for y in c['rounds_without_doc'] if y >= 2015])} "
         f"have no questionnaire linked. Recency and documentation therefore pull in opposite directions in this register: the "
         f"newest rounds are the least documented, so a user who filters to current data loses the instruments that explain it.",
         f"من {G['rounds_2015_2024']} جولة بين 2015 و2024، {len([y for c in COUNTRIES for y in c['rounds_without_doc'] if y >= 2015])} "
         f"بلا استمارة مرتبطة. أي أن الحداثة والتوثيق يتجهان في اتجاهين متعاكسين في هذا السجل: أحدث الجولات هي الأقل توثيقاً، "
         f"فمن يفلتر إلى البيانات الحالية يفقد الاستمارات التي تفسرها."))


def by_name(n):
    for c in COUNTRIES:
        if c["name"] == n:
            return c
    return None
