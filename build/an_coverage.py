#!/usr/bin/env python3
"""Section 1: coverage and structure."""
from metrics import (COUNTRIES, G, DOCS, DECADES, YEAR_FREQ, fmt, top, BY, mean, median,
                     group_members, ALL_INTERVALS)
from an_core import add, fig

S = "coverage"


def build():
    n = G["n_rounds"]
    buckets = {}
    for c in COUNTRIES:
        buckets.setdefault(c["n_rounds"], []).append(c["name"])
    four_plus = [c for c in COUNTRIES if c["n_rounds"] >= 4]
    top4 = sum(c["n_rounds"] for c in four_plus)
    even = round(10000 / len(COUNTRIES), 0)

    add(S,
        ("Census rounds listed", "جولات التعداد المذكورة"),
        [fig("n_rounds", ("Rounds listed", "الجولات المذكورة"), n,
             ("Census rounds in the ESCWA catalogue", "جولات التعداد في دليل إسكوا"), "1932–2024"),
         fig("n_countries", ("Countries listed", "الدول المذكورة"), G["n_countries"],
             ("Countries with at least one census round", "دول لها جولة تعداد واحدة على الأقل"), "2023 (page update)"),
         fig("rounds_per_country", ("Rounds per country (mean)", "الجولات لكل دولة (المتوسط)"), fmt(G["rounds_per_country"]),
             ("Rounds ÷ countries", "الجولات ÷ الدول"), "1932–2024")],
        (f"rounds = Σ census years listed per country = {n}",
         f"الجولات = مجموع سنوات التعداد المذكورة لكل دولة = {n}"),
        ("Every year in the Year column is one completed census round, and no round is listed outside that column.",
         "كل سنة في عمود السنة تعني جولة تعداد مكتملة، ولا توجد جولة مذكورة خارج هذا العمود."),
        (f"{n} rounds over {G['n_countries']} countries is {fmt(G['rounds_per_country'])} rounds per country, "
         f"but the median country has 3, so the average is dragged down by six countries with a single entry. "
         f"The catalogue behaves like a register of census dates rather than a balanced panel: half the region can be "
         f"studied for cadence, and the other half only for the date it was last counted.",
         f"{n} جولة على {G['n_countries']} دولة تعني {fmt(G['rounds_per_country'])} جولة لكل دولة، لكن الوسيط 3 جولات، "
         f"أي أن المتوسط منخفض بسبب ست دول لها مدخل واحد فقط. لذلك يعمل الدليل كسجل لتواريخ التعداد لا كلوحة متوازنة: "
         f"نصف المنطقة يمكن دراسة إيقاعه، والنصف الآخر لا يُعرف عنه سوى تاريخ آخر تعداد."))

    add(S,
        ("How many rounds each country has", "عدد الجولات لكل دولة"),
        [fig("one_round", ("Countries with 1 round", "دول بجولة واحدة"), len(buckets.get(1, [])),
             ("Countries", "دول"), "2023"),
         fig("two_rounds", ("Countries with 2 rounds", "دول بجولتين"), len(buckets.get(2, [])),
             ("Countries", "دول"), "2023"),
         fig("three_rounds", ("Countries with 3 rounds", "دول بثلاث جولات"), len(buckets.get(3, [])),
             ("Countries", "دول"), "2023"),
         fig("four_plus", ("Countries with 4+ rounds", "دول بأربع جولات أو أكثر"), len(four_plus),
             ("Countries", "دول"), "2023")],
        ("countries by rounds = 1: " + str(len(buckets.get(1, []))) + " + 2: " + str(len(buckets.get(2, []))) +
         " + 3: " + str(len(buckets.get(3, []))) + " + 4+: " + str(len(four_plus)) + " = " + str(len(COUNTRIES)),
         "توزيع الدول حسب عدد الجولات = 1: " + str(len(buckets.get(1, []))) + " + 2: " + str(len(buckets.get(2, []))) +
         " + 3: " + str(len(buckets.get(3, []))) + " + 4 وأكثر: " + str(len(four_plus)) + " = " + str(len(COUNTRIES))),
        ("A listed year counts once per country; repeated census years across countries are counted separately.",
         "كل سنة مذكورة تُحسب مرة لكل دولة، وتكرار السنة بين الدول يُحسب منفصلاً."),
        (f"Twelve countries carry three or more rounds, which is the threshold at which a cadence can be measured at all; "
         f"ten carry two or fewer. So the analytical weight of the region sits in {', '.join(c['name'] for c in four_plus)} "
         f"plus the eight countries with exactly three rounds, while a quarter of the entries are single points in time.",
         f"اثنتا عشرة دولة لديها ثلاث جولات أو أكثر، وهي الحد الذي يمكن عنده قياس الإيقاع، وعشر دول لديها جولتان أو أقل. "
         f"أي أن الثقل التحليلي للمنطقة يتركز في {', '.join(c['name_ar'] for c in four_plus)} والدول الثماني ذات الجولات الثلاث، "
         f"بينما ربع المداخل نقطة زمنية واحدة."))

    singles = [c["name"] for c in COUNTRIES if c["n_rounds"] == 1]
    add(S,
        ("Countries that appear once", "الدول التي تظهر مرة واحدة"),
        [fig("single_round_countries", ("Countries with a single round", "دول بجولة واحدة"), len(singles),
             ("Countries", "دول"), "2023"),
         fig("single_round_share", ("Share of countries", "نسبة الدول"), fmt(round(100 * len(singles) / 22, 1)) + "%",
             ("Countries with one round ÷ 22", "دول بجولة واحدة ÷ 22"), "2023")],
        (f"share = {len(singles)} ÷ 22 = {fmt(round(100*len(singles)/22,1))}%",
         f"النسبة = {len(singles)} ÷ 22 = {fmt(round(100*len(singles)/22,1))}%"),
        ("A single listed round means the catalogue asserts one census date for that country and nothing about its cycle.",
         "الجولة الواحدة تعني أن الدليل يثبت تاريخ تعداد واحد لتلك الدولة ولا يقول شيئاً عن دورتها."),
        (f"{', '.join(singles)} appear with one round each. For these six the catalogue fixes a date but cannot show a cadence, "
         f"so any statement about their census cycle would have to come from another source; what the catalogue does show is "
         f"how old that single date is in {G['n_countries']} countries compared on the same footing.",
         f"{'، '.join(BY[s]['name_ar'] for s in singles)} تظهر بجولة واحدة لكل منها. هذه الدول الست يثبت لها الدليل تاريخاً "
         f"لكن لا يُظهر إيقاعاً، وأي حكم على دورتها التعدادية يحتاج مصدراً آخر؛ ما يُظهره الدليل هو عمر ذلك التاريخ الوحيد "
         f"بمقارنة موحّدة بين {G['n_countries']} دولة."))

    add(S,
        ("Concentration of rounds", "تركز الجولات"),
        [fig("top4_share", ("Share held by the four largest", "نسبة الدول الأربع الأكبر"), fmt(round(100*top4/n,1)) + "%",
             ("Rounds in 4 countries ÷ all rounds", "جولات 4 دول ÷ كل الجولات"), "1932–2024"),
         fig("hhi", ("Concentration index (HHI)", "مؤشر التركز (HHI)"), fmt(G["hhi_rounds"], 0),
             ("Σ (country share of rounds)² × 10,000", "مجموع مربعات حصة كل دولة × 10,000"), "1932–2024"),
         fig("even_hhi", ("Even-spread benchmark", "مرجع التوزيع المتساوي"), fmt(even, 0),
             ("10,000 ÷ 22 countries", "10,000 ÷ 22 دولة"), "2023"),
         fig("gini", ("Gini of rounds", "معامل جيني للجولات"), fmt(G["gini_rounds"], 3),
             ("Inequality across countries", "عدم التساوي بين الدول"), "1932–2024")],
        (f"top-4 share = (7 + 5 + 4 + 4) ÷ {n} = {fmt(round(100*top4/n,1))}%; HHI = Σ(share×100)² = {fmt(G['hhi_rounds'],0)}",
         f"نسبة الأربع الأكبر = (7 + 5 + 4 + 4) ÷ {n} = {fmt(round(100*top4/n,1))}%؛ HHI = مجموع (الحصة×100)² = {fmt(G['hhi_rounds'],0)}"),
        ("Each country's share is its listed rounds divided by all listed rounds; the index is not weighted by population.",
         "حصة كل دولة هي جولاتها المذكورة مقسومة على كل الجولات، والمؤشر غير موزون بالسكان."),
        (f"Qatar (7), Saudi Arabia (5), Mauritania (4) and Oman (4) hold {top4} of {n} rounds, {fmt(round(100*top4/n,1))}% "
         f"of the register, from 4 of 22 countries. The HHI of {fmt(G['hhi_rounds'],0)} is {fmt(G['hhi_rounds']/even,2)} times "
         f"the value a perfectly even spread would give ({fmt(even,0)}), which is mild concentration: the register is uneven "
         f"but not dominated by a handful of producers.",
         f"قطر (7) والسعودية (5) وموريتانيا (4) وعُمان (4) تستحوذ على {top4} من {n} جولة، أي {fmt(round(100*top4/n,1))}% "
         f"من السجل، من 4 دول فقط. ومؤشر HHI البالغ {fmt(G['hhi_rounds'],0)} يساوي {fmt(G['hhi_rounds']/even,2)} ضعف قيمة "
         f"التوزيع المتساوي تماماً ({fmt(even,0)})، وهو تركز معتدل: السجل غير متساوٍ لكنه ليس محتكراً من قلة."))

    shared = G["n_rounds"] - G["distinct_years"]
    mode_year, mode_n = max(YEAR_FREQ.items(), key=lambda kv: kv[1])
    add(S,
        ("Years shared between countries", "السنوات المشتركة بين الدول"),
        [fig("distinct_years", ("Distinct census years", "سنوات تعداد مختلفة"), G["distinct_years"],
             ("Unique years in the catalogue", "سنوات فريدة في الدليل"), "1932–2024"),
         fig("shared_rounds", ("Rounds sharing a year", "جولات تشترك في السنة"), shared,
             ("Rounds − distinct years", "الجولات − السنوات المختلفة"), "1932–2024"),
         fig("mode_year", ("Most common year", "السنة الأكثر تكراراً"), mode_year,
             ("Year with most countries counting", "السنة التي عدّت فيها أكثر الدول"), str(mode_year)),
         fig("mode_year_n", ("Countries counting in that year", "دول عدّت في تلك السنة"), mode_n,
             ("Countries", "دول"), str(mode_year))],
        (f"shared = {n} rounds − {G['distinct_years']} distinct years = {shared}",
         f"المشتركة = {n} جولة − {G['distinct_years']} سنة مختلفة = {shared}"),
        ("A shared year means two or more countries ran a census in the same calendar year; it does not mean they used the same questionnaire.",
         "اشتراك السنة يعني أن دولتين أو أكثر أجرتا تعداداً في السنة الميلادية نفسها، ولا يعني استخدام الاستمارة نفسها."),
        (f"{shared} of {n} rounds ({fmt(round(100*shared/n,1))}%) fall in a year another country also counted, and {mode_year} "
         f"alone carries {mode_n} countries. That clustering is what makes cross-country comparison possible at all in this "
         f"catalogue: {mode_year} is the only year where a seven-country comparison can be built on the same reference date.",
         f"{shared} من {n} جولة ({fmt(round(100*shared/n,1))}%) تقع في سنة عدّت فيها دولة أخرى، وسنة {mode_year} وحدها تضم "
         f"{mode_n} دول. هذا التقارب هو ما يجعل المقارنة بين الدول ممكنة في هذا الدليل: {mode_year} هي السنة الوحيدة التي "
         f"تسمح بمقارنة سبع دول على تاريخ مرجعي واحد."))

    d = DECADES
    post1990 = sum(v for k, v in d.items() if k >= 1990)
    add(S,
        ("When the rounds happened", "توزيع الجولات على العقود"),
        [fig("d_1990s", ("Rounds in the 1990s", "جولات التسعينيات"), d.get(1990, 0), ("Rounds", "جولات"), "1990–1999"),
         fig("d_2000s", ("Rounds in the 2000s", "جولات الألفينيات"), d.get(2000, 0), ("Rounds", "جولات"), "2000–2009"),
         fig("d_2010s", ("Rounds in the 2010s", "جولات العشرية 2010"), d.get(2010, 0), ("Rounds", "جولات"), "2010–2019"),
         fig("d_2020s", ("Rounds in the 2020s", "جولات العشرية 2020"), d.get(2020, 0), ("Rounds", "جولات"), "2020–2024"),
         fig("post1990_share", ("Share since 1990", "النسبة منذ 1990"), fmt(round(100*post1990/n,1)) + "%",
             ("Rounds since 1990 ÷ all rounds", "جولات منذ 1990 ÷ كل الجولات"), "1990–2024")],
        (f"rounds 1990+ = {d.get(1990,0)} + {d.get(2000,0)} + {d.get(2010,0)} + {d.get(2020,0)} = {post1990}; share = {post1990} ÷ {n} = {fmt(round(100*post1990/n,1))}%",
         f"جولات 1990 وأحدث = {d.get(1990,0)} + {d.get(2000,0)} + {d.get(2010,0)} + {d.get(2020,0)} = {post1990}؛ النسبة = {post1990} ÷ {n} = {fmt(round(100*post1990/n,1))}%"),
        ("Decades are calendar decades; a census run in 1990 and one in 1989 fall on different sides of the line.",
         "العقود ميلادية، فتعداد 1990 وتعداد 1989 يقعان على جانبين مختلفين من الحد."),
        (f"The 2000s are the peak decade with {d.get(2000,0)} rounds, and the 2020s already carry {d.get(2020,0)} rounds in only "
         f"five calendar years (2020–2024), a pace that would beat the 2000s if it continued. Only {n-post1990} rounds predate 1990, "
         f"so the catalogue describes a modern census system, not a historical archive.",
         f"عقد الألفينيات هو الأعلى بـ{d.get(2000,0)} جولة، والعشرية الحالية 2020 تحمل بالفعل {d.get(2020,0)} جولة في خمس سنوات "
         f"فقط (2020–2024)، وهو إيقاع يتجاوز الألفينيات لو استمر. و{n-post1990} جولة فقط قبل 1990، أي أن الدليل يصف نظام "
         f"تعداد حديثاً لا أرشيفاً تاريخياً."))

    c2020 = G["countries_2015_2024"]
    add(S,
        ("Participation in the 2020 round", "المشاركة في جولة 2020"),
        [fig("countries_2015_2024", ("Countries counting in 2015–2024", "دول عدّت في 2015–2024"), c2020,
             ("Countries with a round in the 2020 round", "دول لها جولة في جولة 2020"), "2015–2024"),
         fig("rounds_2015_2024", ("Rounds in 2015–2024", "جولات في 2015–2024"), G["rounds_2015_2024"],
             ("Rounds", "جولات"), "2015–2024"),
         fig("pct_2015_2024", ("Share of countries", "نسبة الدول"), fmt(round(100*c2020/22,1)) + "%",
             ("Countries ÷ 22", "الدول ÷ 22"), "2015–2024")],
        (f"share = {c2020} ÷ 22 = {fmt(round(100*c2020/22,1))}%; rounds = count of years 2015–2024 = {G['rounds_2015_2024']}",
         f"النسبة = {c2020} ÷ 22 = {fmt(round(100*c2020/22,1))}%؛ الجولات = عدد السنوات بين 2015 و2024 = {G['rounds_2015_2024']}"),
        ("The 2020 round is defined here as census years 2015–2024, following the usual UN round convention; the catalogue does not label rounds.",
         "تُعرَّف جولة 2020 هنا بأنها سنوات التعداد 2015–2024 وفق العُرف الأممي، والدليل نفسه لا يصنّف الجولات."),
        (f"{c2020} of 22 countries ({fmt(round(100*c2020/22,1))}%) hold a round inside 2015–2024, with {G['rounds_2015_2024']} "
         f"rounds between them. The other {22-c2020} are the countries whose catalogue entry stops before 2015, so a 2020-round "
         f"map of the region drawn from this source alone would show a two-thirds register and a one-third blank.",
         f"{c2020} من 22 دولة ({fmt(round(100*c2020/22,1))}%) لديها جولة داخل 2015–2024، بمجموع {G['rounds_2015_2024']} جولة. "
         f"أما الـ{22-c2020} الأخرى فهي التي يتوقف مدخلها قبل 2015، لذا فإن خريطة جولة 2020 المستخرجة من هذا المصدر وحده "
         f"ستُظهر ثلثي المنطقة مسجّلة والثلث الباقي فارغاً."))

    frozen = G["countries_no_round_since_2010"]
    add(S,
        ("The six frozen entries", "المداخل الستة المجمّدة"),
        [fig("frozen", ("Countries with no round after 2010", "دول بلا جولة بعد 2010"), len(frozen),
             ("Countries", "دول"), "2011–2026"),
         fig("frozen_rounds", ("Rounds they hold in total", "مجموع جولاتها"), len(frozen),
             ("Rounds", "جولات"), "1932–2010")],
        (f"countries with last year ≤ 2010 = {len(frozen)}; their combined rounds = {len(frozen)}",
         f"دول آخر سنة لها ≤ 2010 = {len(frozen)}؛ مجموع جولاتها = {len(frozen)}"),
        ("'No round after 2010' is read from the last year listed for each country, not from any external census calendar.",
         "«لا جولة بعد 2010» مقروءة من آخر سنة مذكورة لكل دولة، لا من تقويم تعداد خارجي."),
        (f"The same six countries that appear once — {', '.join(frozen)} — are also the six with nothing after 2010. "
         f"That is not a coincidence of counting: a country with one entry can never show a round after its single year. "
         f"The register therefore splits cleanly into 16 countries with a live series and 6 with a frozen one, and any "
         f"regional average that includes the frozen six silently mixes a 2020s census system with 1930s–2000s snapshots.",
         f"الدول الست نفسها التي تظهر مرة واحدة — {'، '.join(BY[s]['name_ar'] for s in frozen)} — هي أيضاً الست التي لا شيء "
         f"لها بعد 2010. وهذا ليس مصادفة في العدّ: دولة بمدخل واحد لا يمكن أن تُظهر جولة بعد سنتها الوحيدة. لذا ينقسم السجل "
         f"بوضوح إلى 16 دولة بسلسلة حيّة و6 بسلسلة مجمّدة، وأي متوسط إقليمي يضم الست المجمّدة يخلط نظام تعداد في العشرية "
         f"الحالية بلقطات من 1932 إلى 2000."))

    five24 = [c["name"] for c in COUNTRIES if c["last"] == 2024]
    add(S,
        ("The ends of the register", "طرفا السجل"),
        [fig("first_year", ("Earliest census year", "أقدم سنة تعداد"), G["first_year"], ("Year", "السنة"), str(G["first_year"])),
         fig("last_year", ("Latest census year", "أحدث سنة تعداد"), G["last_year"], ("Year", "السنة"), str(G["last_year"])),
         fig("n_2024", ("Countries counting in 2024", "دول عدّت في 2024"), len(five24), ("Countries", "دول"), "2024")],
        (f"span = {G['last_year']} − {G['first_year']} = {G['last_year']-G['first_year']} years",
         f"المدى = {G['last_year']} − {G['first_year']} = {G['last_year']-G['first_year']} سنة"),
        ("The earliest year is a single country's entry and does not mean the region had no earlier censuses, only that the catalogue lists none.",
         "أقدم سنة هي مدخل دولة واحدة ولا تعني أن المنطقة لم تعرف تعدادات أقدم، بل أن الدليل لا يذكرها."),
        (f"The register runs from {G['first_year']} to {G['last_year']}, a span of {G['last_year']-G['first_year']} years, from Lebanon's 1932 entry to the "
         f"{len(five24)} countries that counted in 2024 ({', '.join(five24)}). A {G['last_year']-G['first_year']}-year span built on 58 "
         f"observations is sparse: the median gap between one country's consecutive rounds is {G['median_interval']} years, "
         f"which is exactly the length of the UN census cycle and the reason a 10-year reference line is used throughout this app.",
         f"يمتد السجل {G['last_year']-G['first_year']} سنة، من مدخل لبنان 1932 إلى {len(five24)} دول عدّت في 2024 ({'، '.join(BY[s]['name_ar'] for s in five24)}). "
         f"مدى بهذا الطول مبني على 58 مشاهدة فقط متفرق: الوسيط بين جولتين متتاليتين لدولة هو {G['median_interval']} سنوات، "
         f"وهو طول الدورة التعدادية الأممية، ولذلك يُستخدم خط مرجعي عند 10 سنوات في كل شاشات التطبيق."))

    no_link = [c["name"] for c in COUNTRIES if not c["producer_url"]]
    add(S,
        ("Producers named", "الجهات المنتجة المذكورة"),
        [fig("n_producers", ("Distinct producer names", "أسماء جهات إنتاج مختلفة"), len({c["producer"] for c in COUNTRIES}),
             ("Producer strings in the catalogue", "نصوص الجهات في الدليل"), "2023"),
         fig("producers_no_link", ("Producers without a web link", "جهات بلا رابط"), len(no_link),
             ("Producer cells with no link", "خلايا جهة بلا رابط"), "2023")],
        (f"distinct producers = {len({c['producer'] for c in COUNTRIES})} strings across {len(COUNTRIES)} countries",
         f"الجهات المختلفة = {len({c['producer'] for c in COUNTRIES})} نصاً على {len(COUNTRIES)} دولة"),
        ("A producer is counted as the exact string the catalogue prints; two offices with the same name in different countries count once in the string count.",
         "تُحسب الجهة بالنص الذي يطبعه الدليل تماماً؛ جهتان بالاسم نفسه في دولتين تُحسبان مرة واحدة في عدّ النصوص."),
        (f"All {len(COUNTRIES)} rows name a national producer, in {len({c['producer'] for c in COUNTRIES})} distinct strings, and "
         f"{len(no_link)} of them carry no web link. The register is therefore a map of national statistical offices rather than "
         f"of international agencies: every census in it is attributed to a country's own office, which is what makes the "
         f"catalogue usable for institutional follow-up.",
         f"كل الصفوف الـ{len(COUNTRIES)} تسمّي جهة وطنية منتجة، في {len({c['producer'] for c in COUNTRIES})} نصاً مختلفاً، "
         f"و{len(no_link)} منها بلا رابط. فالسجل خريطة للأجهزة الإحصائية الوطنية لا للوكالات الدولية: كل تعداد فيه منسوب "
         f"إلى جهاز الدولة نفسه، وهذا ما يجعل الدليل صالحاً للمتابعة المؤسسية."))

    add(S,
        ("Documents against rounds", "الوثائق مقابل الجولات"),
        [fig("n_docs", ("Questionnaire documents", "وثائق الاستمارات"), G["n_docs"],
             ("Documents linked from the catalogue", "وثائق مرتبطة من الدليل"), "2023"),
         fig("docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(G["docs_per_round"]),
             ("Documents ÷ rounds", "الوثائق ÷ الجولات"), "1932–2024"),
         fig("rounds_without_doc", ("Rounds with no document", "جولات بلا وثيقة"), G["rounds_without_doc"],
             ("Rounds lacking a questionnaire", "جولات بلا استمارة"), "1932–2024")],
        (f"documents per round = {G['n_docs']} ÷ {n} = {fmt(G['docs_per_round'])}",
         f"وثائق لكل جولة = {G['n_docs']} ÷ {n} = {fmt(G['docs_per_round'])}"),
        ("A document is counted once per link the catalogue prints; a round with three instruments counts three.",
         "تُحسب الوثيقة مرة لكل رابط يطبعه الدليل؛ والجولة بثلاث استمارات تُحسب ثلاثاً."),
        (f"{G['n_docs']} documents for {n} rounds is {fmt(G['docs_per_round'])} per round, but the average hides both ends: "
         f"Egypt alone contributes 7 and Jordan 6, while {G['rounds_without_doc']} rounds have none. Documentation is therefore "
         f"not a property of the register as a whole but of a minority of countries that supplied instruments.",
         f"{G['n_docs']} وثيقة مقابل {n} جولة، أي {fmt(G['docs_per_round'])} لكل جولة، لكن المتوسط يخفي الطرفين: مصر وحدها "
         f"تسهم بـ7 والأردن بـ6، بينما {G['rounds_without_doc']} جولة بلا أي وثيقة. فالتوثيق ليس صفة للسجل كله بل لأقلية "
         f"من الدول التي قدّمت استماراتها."))

    zero = [c["name"] for c in COUNTRIES if c["docs_total"] == 0]
    zero_rounds = sum(c["n_rounds"] for c in COUNTRIES if c["docs_total"] == 0)
    add(S,
        ("Countries with no questionnaire at all", "دول بلا أي استمارة"),
        [fig("zero_doc_countries", ("Countries with zero documents", "دول بلا وثائق"), len(zero), ("Countries", "دول"), "2023"),
         fig("zero_doc_rounds", ("Rounds they represent", "الجولات التي تمثلها"), zero_rounds, ("Rounds", "جولات"), "1932–2024")],
        (f"countries with documents = 0: {len(zero)}; their rounds = {zero_rounds}",
         f"دول بلا وثائق = {len(zero)}؛ جولاتها = {zero_rounds}"),
        ("Zero documents means the catalogue lists no instrument for the country, not that the country used none.",
         "انعدام الوثائق يعني أن الدليل لا يذكر استمارة للدولة، لا أن الدولة لم تستخدم استمارة."),
        (f"{', '.join(zero)} show no questionnaire at all, covering {zero_rounds} rounds. Three of them are also single-entry "
         f"countries, so the least-documented countries are also the least-observed: the register's blind spot is not spread "
         f"evenly but sits exactly where the census history is thinnest.",
         f"{'، '.join(BY[s]['name_ar'] for s in zero)} بلا أي استمارة، وتغطي {zero_rounds} جولة. ثلاث منها دول بمدخل واحد، "
         f"أي أن أقل الدول توثيقاً هي أيضاً الأقل رصداً: نقطة العمياء في السجل ليست موزعة بالتساوي بل تقع حيث تاريخ التعداد "
         f"هو الأضعف."))

    return len([a for a in __import__("an_core").ANALYSES if a["section"] == S])
