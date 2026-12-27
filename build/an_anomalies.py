#!/usr/bin/env python3
"""Section 7: anomalies and data quality."""
from metrics import COUNTRIES, BY, G, fmt, DOCS
from an_core import add, fig

S = "anomalies"


def build():
    q = BY["Qatar"]
    add(S,
        ("Qatar: seven rounds and one two-year gap", "قطر: سبع جولات وفاصل من سنتين"),
        [fig("qa_rounds", ("Rounds listed", "الجولات المذكورة"), q["n_rounds"], ("Rounds", "جولات"), "1986–2020"),
         fig("qa_share", ("Share of all rounds", "نسبة من كل الجولات"), fmt(round(100*q["n_rounds"]/G["n_rounds"],1)) + "%",
             ("Qatar rounds ÷ all rounds", "جولات قطر ÷ كل الجولات"), "1932–2024"),
         fig("qa_min", ("Shortest interval (years)", "أقصر فاصل (سنوات)"), q["min_interval"], ("2008→2010", "2008→2010"), "2008–2010"),
         fig("qa_mean", ("Mean interval (years)", "متوسط الفاصل (سنوات)"), fmt(q["mean_interval"], 1),
             ("Span ÷ intervals", "المدى ÷ الفواصل"), "1986–2020")],
        (f"intervals = {', '.join(str(i) for i in q['intervals'])}; mean = (2020 − 1986) ÷ 6 = {fmt(q['mean_interval'],2)}; "
         f"shortest = {q['min_interval']}",
         f"الفواصل = {'، '.join(str(i) for i in q['intervals'])}؛ المتوسط = (2020 − 1986) ÷ 6 = {fmt(q['mean_interval'],2)}؛ "
         f"الأقصر = {q['min_interval']}"),
        ("Every gap is between two listed rounds; a short gap is read as an extra count, not as a faster national cycle.",
         "كل فاصل بين جولتين مذكورتين، ويُقرأ الفاصل القصير كتعداد إضافي لا كدورة وطنية أسرع."),
        (f"Qatar alone supplies {q['n_rounds']} of {G['n_rounds']} rounds ({fmt(round(100*q['n_rounds']/G['n_rounds'],1))}%) and "
         f"the register's only two-year gap (2008→2010), with a mean interval of {fmt(q['mean_interval'],2)} years. Its cadence "
         f"is therefore not a cycle at all but a series of counts at irregular intervals; including Qatar in any regional mean "
         f"interval pulls the average down by roughly a year, which is why pooled and per-country figures are reported separately here.",
         f"قطر وحدها تقدم {q['n_rounds']} من {G['n_rounds']} جولة ({fmt(round(100*q['n_rounds']/G['n_rounds'],1))}%)، وفيها "
         f"الفاصل الوحيد في السجل من سنتين (2008→2010)، بمتوسط {fmt(q['mean_interval'],2)} سنة. فإيقاعها ليس دورة بل سلسلة "
         f"تعدادات على فواصل غير منتظمة؛ وإدخال قطر في أي متوسط إقليمي يخفض المتوسط نحو سنة، ولهذا تُعرض الأرقام المجمّعة "
         f"ولكل دولة منفصلة هنا."),
        country="Qatar")

    so = BY["Somalia"]
    add(S,
        ("Somalia: a thirty-seven-year gap", "الصومال: فاصل سبع وثلاثين سنة"),
        [fig("so_gap", ("Interval (years)", "الفاصل (سنوات)"), so["mean_interval"], ("1987→2024", "1987→2024"), "1987–2024"),
         fig("so_rounds", ("Rounds listed", "الجولات المذكورة"), so["n_rounds"], ("Rounds", "جولات"), "1987–2024"),
         fig("so_docs", ("Documents listed", "الوثائق المذكورة"), so["docs_total"], ("Documents", "وثائق"), "1987–2024")],
        ("interval = 2024 − 1987 = 37 years",
         "الفاصل = 2024 − 1987 = 37 سنة"),
        ("The 37-year gap is the difference between two listed rounds; the catalogue says nothing about counts in between.",
         "فاصل 37 سنة هو الفرق بين جولتين مذكورتين، ولا يقول الدليل شيئاً عن تعدادات بينهما."),
        (f"Somalia's two rounds are {so['mean_interval']} years apart, the longest interval in the register and "
         f"{fmt(round(so['mean_interval']/G['median_interval'],1))} times the regional median of {G['median_interval']}. It also "
         f"has no questionnaire for either round. The pair is best read as a return to counting in 2024 after a very long "
         f"break, not as a cadence: the 2024 round is the most recent entry in the register and the 1987 one is 39 years old.",
         f"جولتا الصومال تفصلهما {so['mean_interval']} سنة، وهو أطول فاصل في السجل و{fmt(round(so['mean_interval']/G['median_interval'],1))} "
         f"ضعف الوسيط الإقليمي ({G['median_interval']}). ولا توجد استمارة لأي من الجولتين. والأفضل قراءة الزوج كعودة إلى العدّ في "
         f"2024 بعد انقطاع طويل جداً، لا كإيقاع: فجولة 2024 أحدث مدخل في السجل وجولة 1987 عمرها 39 سنة."),
        country="Somalia")

    le = BY["Lebanon"]
    add(S,
        ("Lebanon: the 1932 entry", "لبنان: مدخل 1932"),
        [fig("le_stale", ("Years since that round", "سنوات منذ تلك الجولة"), le["stale_years"], ("2026 − 1932", "2026 − 1932"), "2026"),
         fig("le_share_of_register_age", ("Its share of the mean entry age", "نصيبه من متوسط عمر المداخل"),
             fmt(round(100*le["stale_years"]/(G["stale_mean"]*22),1)) + "%",
             ("Its age ÷ sum of all ages", "عمره ÷ مجموع الأعمار"), "2026"),
         fig("le_docs", ("Documents", "الوثائق"), le["docs_total"], ("Documents", "وثائق"), "1932")],
        ("age = 2026 − 1932 = 94 years; its share of the sum of all 22 ages = 94 ÷ " + fmt(G["stale_mean"]*22, 0),
         "العمر = 2026 − 1932 = 94 سنة؛ ونصيبه من مجموع أعمار الـ22 = 94 ÷ " + fmt(G["stale_mean"]*22, 0)),
        ("The 1932 date is what the catalogue lists; it is not evidence that Lebanon has held no census since.",
         "تاريخ 1932 هو ما يذكره الدليل، وليس دليلاً على أن لبنان لم يُجرِ تعداداً بعده."),
        (f"Lebanon's only listed round is 1932, {le['stale_years']} years before 2026, and it carries no questionnaire. One entry "
         f"accounts for {fmt(round(100*le['stale_years']/(G['stale_mean']*22),1))}% of the combined age of all 22 countries, and "
         f"it lifts the regional mean entry age from the median of {fmt(G['stale_median'],1)} to {fmt(G['stale_mean'],2)}. The "
         f"register is therefore not wrong about Lebanon so much as silent: a 94-year-old date is a gap in the catalogue, and "
         f"the honest reading is that Lebanon's census history is not covered here.",
         f"جولة لبنان الوحيدة المذكورة هي 1932، أي قبل 2026 بـ{le['stale_years']} سنة، وبلا استمارة. ومدخل واحد يمثل "
         f"{fmt(round(100*le['stale_years']/(G['stale_mean']*22),1))}% من مجموع أعمار الدول الـ22، وهو يرفع متوسط عمر المداخل "
         f"من وسيط {fmt(G['stale_median'],1)} إلى {fmt(G['stale_mean'],2)}. فالسجل ليس مخطئاً في شأن لبنان بقدر ما هو صامت: "
         f"تاريخ عمره 94 سنة فجوة في الدليل، والقراءة الأمينة أن تاريخ التعداد اللبناني غير مغطى هنا."),
        country="Lebanon")

    su = BY["The Sudan"]
    add(S,
        ("Sudan: documented but single", "السودان: موثق لكنه وحيد"),
        [fig("su_rounds", ("Rounds listed", "الجولات المذكورة"), su["n_rounds"], ("Rounds", "جولات"), "2008"),
         fig("su_docs", ("Documents listed", "الوثائق المذكورة"), su["docs_total"], ("Documents", "وثائق"), "2008"),
         fig("su_docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(su["docs_per_round"]),
             ("Documents ÷ rounds", "الوثائق ÷ الجولات"), "2008"),
         fig("su_stale", ("Years since 2008", "سنوات منذ 2008"), su["stale_years"], ("2026 − 2008", "2026 − 2008"), "2026")],
        (f"documents per round = {su['docs_total']} ÷ {su['n_rounds']} = {fmt(su['docs_per_round'])}; age = 2026 − 2008 = {su['stale_years']}",
         f"وثائق لكل جولة = {su['docs_total']} ÷ {su['n_rounds']} = {fmt(su['docs_per_round'])}؛ العمر = 2026 − 2008 = {su['stale_years']}"),
        ("Three documents for one round means several instruments (Arabic household form plus two others), not three copies.",
         "ثلاث وثائق لجولة واحدة تعني عدة استمارات (استمارة أسرية عربية وأخريان)، لا ثلاث نسخ."),
        (f"Sudan lists a single round, 2008, with {su['docs_total']} documents — {fmt(su['docs_per_round'])} per round, the highest "
         f"ratio of any single-entry country. It is the counter-example to the idea that documentation follows recency: a country "
         f"can be well documented for a round {su['stale_years']} years old and still have nothing since.",
         f"يذكر السودان جولة واحدة (2008) بـ{su['docs_total']} وثائق — {fmt(su['docs_per_round'])} لكل جولة، وهي أعلى نسبة بين "
         f"دول المدخل الواحد. وهو المثال المضاد لفكرة أن التوثيق يتبع الحداثة: يمكن أن تكون الدولة موثقة جيداً لجولة عمرها "
         f"{su['stale_years']} سنة ومع ذلك لا شيء بعدها."),
        country="The Sudan")

    iq = BY["Iraq"]
    add(S,
        ("Iraq: a twenty-seven-year gap between documented ends", "العراق: فاصل سبع وعشرين سنة بين طرفين موثقين"),
        [fig("iq_gap", ("Interval (years)", "الفاصل (سنوات)"), iq["mean_interval"], ("1997→2024", "1997→2024"), "1997–2024"),
         fig("iq_docs", ("Documents listed", "الوثائق المذكورة"), iq["docs_total"], ("Documents", "وثائق"), "1997–2024"),
         fig("iq_docs_1997", ("Documents for 1997", "وثائق 1997"), sum(1 for d in iq["docs"] if d["year"] == 1997),
             ("Documents", "وثائق"), "1997")],
        ("interval = 2024 − 1997 = 27 years; documents = 3, two of them for 1997",
         "الفاصل = 2024 − 1997 = 27 سنة؛ الوثائق = 3، اثنتان منها لـ1997"),
        ("Both ends of the gap are documented; nothing in the catalogue covers the years between.",
         "طرفا الفاصل موثقان، ولا شيء في الدليل يغطي السنوات بينهما."),
        (f"Iraq's two rounds are {iq['mean_interval']} years apart — the second-longest interval in the register after Somalia — "
         f"and both ends carry documents ({sum(1 for d in iq['docs'] if d['year']==1997)} for 1997, "
         f"{sum(1 for d in iq['docs'] if d['year']==2024)} for 2024). It is the clearest case where documentation of the endpoints "
         f"gives no information about the middle: the register can show what Iraq asked in 1997 and 2024 but nothing about 2000–2023.",
         f"جولتا العراق تفصلهما {iq['mean_interval']} سنة — ثاني أطول فاصل في السجل بعد الصومال — والطرفان موثقان "
         f"({sum(1 for d in iq['docs'] if d['year']==1997)} لوثائق 1997 و{sum(1 for d in iq['docs'] if d['year']==2024)} لـ2024). "
         f"وهو أوضح حالة يكون فيها توثيق الطرفين بلا معلومات عن الوسط: يظهر السجل ما سأله العراق في 1997 و2024 ولا شيء عن 2000–2023."),
        country="Iraq")

    mr = BY["Mauritania"]
    add(S,
        ("Mauritania: four rounds, half documented", "موريتانيا: أربع جولات نصفها موثق"),
        [fig("mr_rounds", ("Rounds listed", "الجولات المذكورة"), mr["n_rounds"], ("Rounds", "جولات"), "1988–2023"),
         fig("mr_undoc", ("Rounds without a document", "جولات بلا وثيقة"), len(mr["rounds_without_doc"]), ("Rounds", "جولات"), "1988–2023"),
         fig("mr_docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(mr["docs_per_round"]),
             ("Documents ÷ rounds", "الوثائق ÷ الجولات"), "1988–2023")],
        (f"documents per round = {mr['docs_total']} ÷ {mr['n_rounds']} = {fmt(mr['docs_per_round'])}; undocumented years = "
         f"{', '.join(str(y) for y in mr['rounds_without_doc'])}",
         f"وثائق لكل جولة = {mr['docs_total']} ÷ {mr['n_rounds']} = {fmt(mr['docs_per_round'])}؛ السنوات غير الموثقة = "
         f"{'، '.join(str(y) for y in mr['rounds_without_doc'])}"),
        ("The two missing documents are the earliest and the latest rounds, not the middle ones.",
         "الوثيقتان الغائبتان تعودان إلى أول جولة وآخرها، لا إلى الجولات الوسطى."),
        (f"Mauritania has {mr['n_rounds']} rounds but only {mr['docs_total']} documents, for 2000 and 2013; the 1988 and 2023 "
         f"rounds have none. The country therefore has a usable series of dates (mean interval {fmt(mr['mean_interval'],2)} years) "
         f"but no instrument for either its first or its most recent census, which is the worst combination for methodological work.",
         f"لموريتانيا {mr['n_rounds']} جولات لكن وثيقتين فقط لـ2000 و2013، ولا شيء لجولتي 1988 و2023. فللدولة "
         f"سلسلة تواريخ صالحة (متوسط الفاصل {fmt(mr['mean_interval'],2)} سنة) لكن بلا استمارة لأول تعداداتها ولا لأحدثها، وهي أسوأ "
         f"تركيبة للعمل المنهجي."),
        country="Mauritania")

    om = BY["Oman"]
    add(S,
        ("Oman: a seven-year step and a missing 2020 instrument", "عُمان: خطوة سبع سنوات واستمارة 2020 الغائبة"),
        [fig("om_min", ("Shortest interval (years)", "أقصر فاصل (سنوات)"), om["min_interval"], ("2003→2010", "2003→2010"), "2003–2010"),
         fig("om_undoc", ("Rounds without a document", "جولات بلا وثيقة"), len(om["rounds_without_doc"]), ("Rounds", "جولات"), "1993–2020"),
         fig("om_rounds", ("Rounds listed", "الجولات المذكورة"), om["n_rounds"], ("Rounds", "جولات"), "1993–2020")],
        (f"shortest interval = {om['min_interval']} years; undocumented rounds = {', '.join(str(y) for y in om['rounds_without_doc'])}",
         f"أقصر فاصل = {om['min_interval']} سنة؛ الجولات غير الموثقة = {'، '.join(str(y) for y in om['rounds_without_doc'])}"),
        ("The 7-year gap is observed between two listed rounds and is not an inferred missing census.",
         "فاصل السبع سنوات مرصود بين جولتين مذكورتين وليس تعداداً ناقصاً مستنتجاً."),
        (f"Oman lists four rounds with a mean interval of {fmt(om['mean_interval'],2)} years, but one gap is 7 years (2003→2010) "
         f"and {len(om['rounds_without_doc'])} of its rounds have no document, including 2020 — the most recent one. Oman is the "
         f"clearest example in the register of a country that counts regularly and documents unevenly.",
         f"تذكر عُمان أربع جولات بمتوسط فاصل {fmt(om['mean_interval'],2)} سنة، لكن أحد الفواصل 7 سنوات (2003→2010)، و"
         f"{len(om['rounds_without_doc'])} من جولاتها بلا وثيقة، منها 2020 — الأحدث. وعُمان أوضح مثال في السجل على دولة تعدّ "
         f"بانتظام وتوثق بشكل غير متساوٍ."),
        country="Oman")

    add(S,
        ("Results links: only a third of rounds", "روابط النتائج: ثلث الجولات فقط"),
        [fig("links", ("Rounds with a results link", "جولات لها رابط نتائج"), G["rounds_with_link"],
             ("Rounds", "جولات"), "1932–2024"),
         fig("links_share", ("Share of rounds", "نسبة الجولات"), fmt(G["link_share"]) + "%",
             ("Rounds with a link ÷ all rounds", "جولات لها رابط ÷ كل الجولات"), "1932–2024"),
         fig("links_absent_countries", ("Countries with no link at all", "دول بلا أي رابط"),
             len([c for c in COUNTRIES if c["rounds_with_link"] == 0]), ("Countries", "دول"), "2023")],
        (f"share = {G['rounds_with_link']} ÷ {G['n_rounds']} = {fmt(G['link_share'])}%",
         f"النسبة = {G['rounds_with_link']} ÷ {G['n_rounds']} = {fmt(G['link_share'])}%"),
        ("A results link is a hyperlink on the census year itself; it may point to a results page, a PDF or a national data portal.",
         "رابط النتائج هو ارتباط تشعبي على سنة التعداد نفسها، وقد يشير إلى صفحة نتائج أو ملف أو بوابة بيانات وطنية."),
        (f"{G['rounds_with_link']} of {G['n_rounds']} rounds ({fmt(G['link_share'])}%) carry a link on the year, leaving "
         f"{G['n_rounds']-G['rounds_with_link']} rounds as bare dates, and "
         f"{len([c for c in COUNTRIES if c['rounds_with_link']==0])} countries "
         f"({', '.join(c['name'] for c in COUNTRIES if c['rounds_with_link']==0)}) have no link for any round. A link is not a "
         f"result: it is the catalogue's only route to one, and two thirds of the register has no route at all.",
         f"{G['rounds_with_link']} من {G['n_rounds']} جولة ({fmt(G['link_share'])}%) تحمل رابطاً على السنة، ما يترك "
         f"{G['n_rounds']-G['rounds_with_link']} جولة كتواريخ عارية، و{len([c for c in COUNTRIES if c['rounds_with_link']==0])} "
         f"دولاً ({'، '.join(c['name_ar'] for c in COUNTRIES if c['rounds_with_link']==0)}) بلا رابط لأي جولة. والرابط ليس نتيجة، "
         f"بل هو الطريق الوحيد في الدليل إلى نتيجة، وثلثا السجل بلا طريق إطلاقاً."))

    add(S,
        ("A broken results link: Egypt 2017", "رابط نتائج معطوب: مصر 2017"),
        [fig("eg_link_target", ("Pages the link resolves to", "الصفحات التي يصل إليها الرابط"), 1,
             ("Link destinations checked", "وجهات الروابط المفحوصة"), "2026"),
         fig("eg_link_results", ("Census results found there", "نتائج تعداد موجودة هناك"), 0,
             ("Results pages found", "صفحات نتائج موجودة"), "2026")],
        ("checked: the Egypt 2017 year link (capmas.gov.eg/party/party.html) opened on 2026-12-26; the page shows only the agency's contact block",
         "المفحوص: رابط سنة 2017 لمصر (capmas.gov.eg/party/party.html) فُتح في 2026-12-26، ولا تعرض الصفحة إلا بيانات التواصل مع الجهاز"),
        ("One link was opened; the finding applies to that link only and says nothing about other links in the catalogue.",
         "فُتح رابط واحد، والنتيجة تخص ذلك الرابط فقط ولا تقول شيئاً عن بقية روابط الدليل."),
        (f"The year link the catalogue attaches to Egypt's 2017 round resolves to a CAPMAS page whose only content is the "
         f"agency's address, phone and email — no census results. It is the one concrete link defect found and it matters "
         f"because Egypt is the first country this project reports on: a reader who follows the catalogue's own route to the "
         f"2017 results lands on a contact page, and the register's Egypt data cannot be checked from that link.",
         f"رابط السنة الذي يربطه الدليل بجولة مصر 2017 يصل إلى صفحة في الجهاز المركزي لا تعرض إلا العنوان والهاتف والبريد — بلا "
         f"نتائج تعداد. وهو العيب الملموس الوحيد الذي عُثر عليه في الروابط، وأهميته أن مصر أول دولة يعرضها هذا المشروع: من يتبع "
         f"طريق الدليل إلى نتائج 2017 يصل إلى صفحة تواصل، ولا يمكن التحقق من بيانات مصر في السجل من ذلك الرابط."),
        country="Egypt")

    add(S,
        ("Countries with no results link", "دول بلا رابط نتائج"),
        [fig("nolink_countries", ("Countries", "الدول"),
             len([c for c in COUNTRIES if c["rounds_with_link"] == 0]), ("Countries", "دول"), "2023"),
         fig("nolink_rounds", ("Rounds represented", "الجولات الممثلة"),
             sum(c["n_rounds"] for c in COUNTRIES if c["rounds_with_link"] == 0), ("Rounds", "جولات"), "1932–2024")],
        ("countries with 0 linked rounds = " + str(len([c for c in COUNTRIES if c["rounds_with_link"] == 0])),
         "دول بلا جولات مرتبطة = " + str(len([c for c in COUNTRIES if c["rounds_with_link"] == 0]))),
        ("A country can still have questionnaires linked while its census years carry no results link; the two link types are counted separately.",
         "قد تكون للدولة استمارات مرتبطة بينما لا تحمل سنوات تعدادها رابط نتائج؛ ونوعا الروابط يُحسبان منفصلين."),
        (f"{', '.join(c['name'] for c in COUNTRIES if c['rounds_with_link']==0)} have no results link on any round, "
         f"{sum(c['n_rounds'] for c in COUNTRIES if c['rounds_with_link']==0)} rounds between them. Both also rank among the "
         f"least documented countries, so the same countries are missing from the register on three counts at once: no cadence, "
         f"no instrument, no results link.",
         f"{'، '.join(c['name_ar'] for c in COUNTRIES if c['rounds_with_link']==0)} بلا رابط نتائج في أي جولة، أي "
         f"{sum(c['n_rounds'] for c in COUNTRIES if c['rounds_with_link']==0)} جولة بينهما. وكلتاهما من أقل الدول توثيقاً، أي أن "
         f"الدول نفسها غائبة عن السجل من ثلاثة أوجه معاً: لا إيقاع، ولا استمارة، ولا رابط نتائج."))

    add(S,
        ("Where the register is silent", "أين يصمت السجل"),
        [fig("silent_rounds", ("Rounds with neither document nor link", "جولات بلا وثيقة ولا رابط"),
             len([r for c in COUNTRIES for r in c["rounds"] if not r["has_link"] and r["year"] in c["rounds_without_doc"]]),
             ("Rounds", "جولات"), "1932–2024"),
         fig("silent_share", ("Share of all rounds", "نسبة من كل الجولات"),
             fmt(round(100*len([r for c in COUNTRIES for r in c["rounds"] if not r["has_link"] and r["year"] in c["rounds_without_doc"]])/G["n_rounds"],1)) + "%",
             ("Silent rounds ÷ all rounds", "الجولات الصامتة ÷ كل الجولات"), "1932–2024"),
         fig("silent_countries", ("Countries affected", "الدول المتأثرة"),
             len({c["name"] for c in COUNTRIES for r in c["rounds"] if not r["has_link"] and r["year"] in c["rounds_without_doc"]}),
             ("Countries", "دول"), "1932–2024")],
        ("a silent round = no results link on the year AND no questionnaire document for it",
         "الجولة الصامتة = لا رابط نتائج على السنة ولا وثيقة استمارة لها"),
        ("This is the strictest test in the project: it requires both link types to be absent, so a round with either is not counted.",
         "هذا أشد اختبار في المشروع: يشترط غياب نوعي الروابط معاً، فأي جولة بأحدهما لا تُحسب."),
        (f"{len([r for c in COUNTRIES for r in c['rounds'] if not r['has_link'] and r['year'] in c['rounds_without_doc']])} rounds "
         f"({fmt(round(100*len([r for c in COUNTRIES for r in c['rounds'] if not r['has_link'] and r['year'] in c['rounds_without_doc']])/G['n_rounds'],1))}%) "
         f"carry neither a results link nor a questionnaire, across "
         f"{len({c['name'] for c in COUNTRIES for r in c['rounds'] if not r['has_link'] and r['year'] in c['rounds_without_doc']})} "
         f"countries. These are the entries that give a date and nothing else; for analytical work they are placeholders, and a "
         f"user of this app should treat them as such rather than as evidence that the census left no trace.",
         f"{len([r for c in COUNTRIES for r in c['rounds'] if not r['has_link'] and r['year'] in c['rounds_without_doc']])} جولة "
         f"({fmt(round(100*len([r for c in COUNTRIES for r in c['rounds'] if not r['has_link'] and r['year'] in c['rounds_without_doc']])/G['n_rounds'],1))}%) "
         f"لا تحمل رابط نتائج ولا استمارة، في "
         f"{len({c['name'] for c in COUNTRIES for r in c['rounds'] if not r['has_link'] and r['year'] in c['rounds_without_doc']})} "
         f"دولة. هذه هي المداخل التي تعطي تاريخاً ولا شيء غيره؛ وهي للعمل التحليلي عناصر نائبة، وعلى مستخدم التطبيق أن يعاملها "
         f"كذلك لا كدليل على أن التعداد لم يترك أثراً."))
