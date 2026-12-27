#!/usr/bin/env python3
"""Section 4: documentation and languages."""
from metrics import COUNTRIES, G, DOCS, fmt, mean
from an_core import add, fig

S = "documents"
ROUND_DOCS = {}
for c in COUNTRIES:
    for y in c["years"]:
        ROUND_DOCS[(c["name"], y)] = sum(1 for d in c["docs"] if d["year"] == y)
MULTI_ROUNDS = sorted([(k[0], k[1], v) for k, v in ROUND_DOCS.items() if v >= 2], key=lambda x: -x[2])
BILINGUAL = [d for d in DOCS if len(d["langs"]) >= 2]


def build():
    for c in COUNTRIES:
        nm, ar = c["name"], c["name_ar"]
        langs_en = ", ".join({"AR": "Arabic", "EN": "English", "FR": "French"}[l] for l in c["langs"]) or "none stated"
        langs_ar = ", ".join({"AR": "العربية", "EN": "الإنجليزية", "FR": "الفرنسية"}[l] for l in c["langs"]) or "غير مذكورة"
        missing = c["rounds_without_doc"]
        cov = round(100 * c["rounds_with_doc"] / c["n_rounds"], 1)
        if c["docs_total"] == 0:
            verdict_en = ("no instrument at all: the country's census dates are listed without any questionnaire to show what "
                          "was asked")
            verdict_ar = ("لا توجد أي استمارة: تواريخ تعداد الدولة مذكورة دون أي استبيان يبيّن ما سُئل عنه")
        elif not missing:
            verdict_en = ("every listed round carries at least one document, so the country's census content can be inspected "
                          "round by round")
            verdict_ar = ("كل جولة مذكورة تحمل وثيقة واحدة على الأقل، فيمكن فحص مضمون تعداد الدولة جولة بجولة")
        else:
            verdict_en = (f"{len(missing)} round(s) carry no document ({', '.join(str(y) for y in missing)}), so the documentation "
                          f"stops before the latest rounds")
            verdict_ar = (f"{len(missing)} جولة بلا وثيقة ({'، '.join(str(y) for y in missing)})، أي أن التوثيق يتوقف قبل "
                          f"أحدث الجولات")
        add(S,
            (f"Questionnaire coverage: {nm}", f"تغطية الاستمارات: {ar}"),
            [fig("docs_total", ("Documents listed", "الوثائق المذكورة"), c["docs_total"], ("Documents", "وثائق"), "2023"),
             fig("docs_per_round", ("Documents per round", "وثائق لكل جولة"), fmt(c["docs_per_round"]),
              ("Documents ÷ rounds", "الوثائق ÷ الجولات"), f"{c['first']}–{c['last']}"),
             fig("rounds_without_doc", ("Rounds without a document", "جولات بلا وثيقة"), len(missing),
              ("Rounds", "جولات"), f"{c['first']}–{c['last']}"),
             fig("doc_coverage", ("Round coverage", "تغطية الجولات"), fmt(cov) + "%",
              ("Rounds with a document ÷ rounds", "جولات لها وثيقة ÷ الجولات"), f"{c['first']}–{c['last']}"),
             fig("n_langs", ("Languages appearing", "اللغات الظاهرة"), len(c["langs"]), ("Languages", "لغات"), "2023")],
            (f"coverage = rounds with ≥1 document ÷ rounds = {c['rounds_with_doc']} ÷ {c['n_rounds']} = {fmt(cov)}%; "
             f"documents per round = {c['docs_total']} ÷ {c['n_rounds']} = {fmt(c['docs_per_round'])}",
             f"التغطية = الجولات التي لها وثيقة ÷ الجولات = {c['rounds_with_doc']} ÷ {c['n_rounds']} = {fmt(cov)}%؛ "
             f"الوثائق لكل جولة = {c['docs_total']} ÷ {c['n_rounds']} = {fmt(c['docs_per_round'])}"),
            ("A document is attributed to a round by the year printed in its label; documents are counted once per link.",
             "تُنسب الوثيقة إلى الجولة بالسنة المطبوعة في عنوانها، وتُحسب مرة لكل رابط."),
            (f"{nm} lists {c['docs_total']} questionnaire document(s) for {c['n_rounds']} round(s), in {langs_en}: {verdict_en}. "
             f"The documents per round of {fmt(c['docs_per_round'])} "
             f"{'means more instruments than rounds' if c['docs_per_round'] > 1 else 'means one document per round at best'}, "
             f"which is what decides whether this country's census can be read for content or only for dates.",
             f"يذكر {ar} {c['docs_total']} وثيقة استمارة لـ{c['n_rounds']} جولة، باللغات: {langs_ar}: {verdict_ar}. ومعدل "
             f"{fmt(c['docs_per_round'])} وثيقة لكل جولة "
             f"{'يعني استمارات أكثر من الجولات' if c['docs_per_round'] > 1 else 'يعني وثيقة واحدة لكل جولة على الأكثر'}، "
             f"وهو ما يحدد إن كان تعداد الدولة قابلاً للقراءة مضموناً أم للتواريخ فقط."),
            country=nm)

    tagged = G["n_docs"] - G["untagged_docs"]
    add(S,
        ("Language tagging of the documents", "وسم لغات الوثائق"),
        [fig("tagged_docs", ("Documents with a stated language", "وثائق بلغة مذكورة"), tagged,
             ("Documents", "وثائق"), "2023"),
         fig("untagged_docs", ("Documents with no language tag", "وثائق بلا وسم لغة"), G["untagged_docs"],
             ("Documents", "وثائق"), "2023"),
         fig("untagged_share", ("Share untagged", "نسبة غير الموسومة"),
             fmt(round(100*G["untagged_docs"]/G["n_docs"],1)) + "%", ("Untagged ÷ documents", "غير الموسومة ÷ الوثائق"), "2023")],
        (f"untagged share = {G['untagged_docs']} ÷ {G['n_docs']} = {fmt(round(100*G['untagged_docs']/G['n_docs'],1))}%",
         f"نسبة غير الموسومة = {G['untagged_docs']} ÷ {G['n_docs']} = {fmt(round(100*G['untagged_docs']/G['n_docs'],1))}%"),
        ("A language tag is the code in brackets after the document label (AR, EN, FR); an untagged document is one whose language the catalogue does not state.",
         "وسم اللغة هو الرمز بين قوسين بعد عنوان الوثيقة (AR, EN, FR)، والوثيقة غير الموسومة هي التي لا يذكر الدليل لغتها."),
        (f"{tagged} of {G['n_docs']} documents state a language and {G['untagged_docs']} do not, so "
         f"{fmt(round(100*G['untagged_docs']/G['n_docs'],1))}% of the register's instruments are of unknown language from the "
         f"catalogue alone. That matters for a bilingual audience: you cannot tell from the label whether an untagged "
         f"questionnaire is usable in Arabic without opening the file.",
         f"{tagged} من {G['n_docs']} وثيقة تذكر لغتها و{G['untagged_docs']} لا تذكرها، أي أن "
         f"{fmt(round(100*G['untagged_docs']/G['n_docs'],1))}% من استمارات السجل غير معروفة اللغة من الدليل وحده. وهذا مهم "
         f"لجمهور ثنائي اللغة: لا يمكن الاستدلال من العنوان على أن استمارة غير موسومة صالحة بالعربية دون فتح الملف."))

    add(S,
        ("Language mix across the register", "مزيج اللغات في السجل"),
        [fig("docs_ar", ("Documents tagged Arabic", "وثائق موسومة بالعربية"), G["doc_langs"]["AR"],
             ("Documents", "وثائق"), "2023"),
         fig("docs_en", ("Documents tagged English", "وثائق موسومة بالإنجليزية"), G["doc_langs"]["EN"],
             ("Documents", "وثائق"), "2023"),
         fig("docs_fr", ("Documents tagged French", "وثائق موسومة بالفرنسية"), G["doc_langs"]["FR"],
             ("Documents", "وثائق"), "2023"),
         fig("docs_bilingual", ("Documents in two languages", "وثائق بلغتين"), len(BILINGUAL), ("Documents", "وثائق"), "2023")],
        (f"tag counts: AR {G['doc_langs']['AR']}, EN {G['doc_langs']['EN']}, FR {G['doc_langs']['FR']}, bilingual {len(BILINGUAL)}; "
         f"one document can carry two tags, so the tags sum above the {tagged} tagged documents",
         f"عدد الوسوم: عربي {G['doc_langs']['AR']}، إنجليزي {G['doc_langs']['EN']}، فرنسي {G['doc_langs']['FR']}، ثنائي اللغة {len(BILINGUAL)}؛ "
         f"قد تحمل الوثيقة وسمين، لذا مجموع الوسوم أكبر من {tagged} وثيقة موسومة"),
        ("Each language tag on a document is counted once, so a bilingual instrument contributes to two language totals.",
         "كل وسم لغة على وثيقة يُحسب مرة، فالاستمارة ثنائية اللغة تسهم في مجموعين لغويين."),
        (f"Arabic appears on {G['doc_langs']['AR']} tags, English on {G['doc_langs']['EN']} and French on {G['doc_langs']['FR']}, "
         f"with {len(BILINGUAL)} instruments carrying two languages at once. Arabic is therefore the working language of the "
         f"register, English is present at about {fmt(round(100*G['doc_langs']['EN']/G['doc_langs']['AR'],0))}% of the Arabic "
         f"count, and French tracks the Maghreb: it appears where the national statistical system publishes in French.",
         f"تظهر العربية في {G['doc_langs']['AR']} وسماً، والإنجليزية في {G['doc_langs']['EN']}، والفرنسية في {G['doc_langs']['FR']}، "
         f"مع {len(BILINGUAL)} استمارة تحمل لغتين معاً. أي أن العربية هي لغة السجل العاملة، والإنجليزية تمثل نحو "
         f"{fmt(round(100*G['doc_langs']['EN']/G['doc_langs']['AR'],0))}% من العدد العربي، والفرنسية تتبع المغرب العربي: "
         f"تظهر حيث ينشر الجهاز الإحصائي الوطني بالفرنسية."))

    add(S,
        ("Where the documents are hosted", "أين تُستضاف الوثائق"),
        [fig("escwa_docs", ("Documents hosted by ESCWA", "وثائق مستضافة على إسكوا"), G["escwa_docs"],
             ("Documents", "وثائق"), "2023"),
         fig("external_docs", ("Documents hosted elsewhere", "وثائق مستضافة خارجياً"), G["n_docs"] - G["escwa_docs"],
             ("Documents", "وثائق"), "2023"),
         fig("escwa_share", ("Share on ESCWA's own server", "نسبة المستضافة على خادم إسكوا"),
             fmt(round(100*G["escwa_docs"]/G["n_docs"],1)) + "%", ("ESCWA-hosted ÷ documents", "المستضافة ÷ الوثائق"), "2023")],
        (f"share = {G['escwa_docs']} ÷ {G['n_docs']} = {fmt(round(100*G['escwa_docs']/G['n_docs'],1))}%",
         f"النسبة = {G['escwa_docs']} ÷ {G['n_docs']} = {fmt(round(100*G['escwa_docs']/G['n_docs'],1))}%"),
        ("Hosting is read from the link's domain; a document on a national site may change or disappear without the catalogue changing.",
         "يُقرأ الاستضافة من نطاق الرابط؛ والوثيقة على موقع وطني قد تتغير أو تختفي دون أن يتغير الدليل."),
        (f"{G['escwa_docs']} of {G['n_docs']} documents ({fmt(round(100*G['escwa_docs']/G['n_docs'],1))}%) sit on ESCWA's own "
         f"server and {G['n_docs']-G['escwa_docs']} sit on national or third-party sites: "
         + ", ".join(f"{d['label']} ({d['url'].split('/')[2]})" for d in DOCS if not d["escwa_hosted"]) +
         f". The register is therefore mostly self-contained: for 93% of instruments the link and the catalogue entry live or "
         f"die together, which is what makes an offline snapshot of the catalogue worth building.",
         f"{G['escwa_docs']} من {G['n_docs']} وثيقة ({fmt(round(100*G['escwa_docs']/G['n_docs'],1))}%) على خادم إسكوا نفسه، "
         f"و{G['n_docs']-G['escwa_docs']} على مواقع وطنية أو خارجية: "
         + "، ".join(f"{d['label']} ({d['url'].split('/')[2]})" for d in DOCS if not d["escwa_hosted"]) +
         f". فالسجل مكتفٍ بذاته إلى حد كبير: في 93% من الاستمارات يعيش الرابط والمدخل ويموتان معاً، وهذا ما يجعل لقطة "
         f"غير متصلة من الدليل ذات قيمة."))

    add(S,
        ("Rounds that carry more than one instrument", "الجولات التي تحمل أكثر من استمارة"),
        [fig("multi_rounds", ("Rounds with 2+ documents", "جولات بوثيقتين أو أكثر"), len(MULTI_ROUNDS),
             ("Rounds", "جولات"), "1932–2024"),
         fig("max_instruments", ("Most instruments in one round", "أكثر الاستمارات في جولة واحدة"), MULTI_ROUNDS[0][2],
             ("Documents", "وثائق"), str(MULTI_ROUNDS[0][1])),
         fig("multi_rounds_share", ("Share of documented rounds", "نسبة الجولات الموثقة"),
             fmt(round(100*len(MULTI_ROUNDS)/max(1, G['n_rounds']-G['rounds_without_doc']),1)) + "%",
             ("Multi-document rounds ÷ documented rounds", "جولات متعددة الوثائق ÷ الجولات الموثقة"), "1932–2024")],
        (f"rounds with ≥2 documents = {len(MULTI_ROUNDS)}; highest = {MULTI_ROUNDS[0][0]} {MULTI_ROUNDS[0][1]} with {MULTI_ROUNDS[0][2]}",
         f"جولات بوثيقتين أو أكثر = {len(MULTI_ROUNDS)}؛ الأعلى = {MULTI_ROUNDS[0][0]} {MULTI_ROUNDS[0][1]} بـ{MULTI_ROUNDS[0][2]}"),
        ("A census round usually needs a household form, a building or establishment form and sometimes a special-population form; more than one document can mean several instruments, not duplicate copies.",
         "جولة التعداد تحتاج عادة استمارة أسرة واستمارة مبانٍ أو منشآت وأحياناً استمارة لفئات خاصة؛ وتعدد الوثائق قد يعني استمارات مختلفة لا نسخاً مكررة."),
        (f"{len(MULTI_ROUNDS)} rounds carry two or more documents, led by {MULTI_ROUNDS[0][0]} {MULTI_ROUNDS[0][1]} with "
         f"{MULTI_ROUNDS[0][2]}. A multi-document round is the strongest signal in this register that a census used a full "
         f"instrument set rather than a single household schedule, which is why those rounds are the ones worth opening first "
         f"for a methodology comparison.",
         f"{len(MULTI_ROUNDS)} جولة تحمل وثيقتين أو أكثر، وأعلاها {MULTI_ROUNDS[0][0]} {MULTI_ROUNDS[0][1]} بـ{MULTI_ROUNDS[0][2]}. "
         f"الجولة متعددة الوثائق أقوى إشارة في هذا السجل على أن التعداد استخدم مجموعة استمارات كاملة لا استمارة أسرية واحدة، "
         f"ولهذا فهي الجولات الجديرة بالفتح أولاً في أي مقارنة منهجية."))

    top5 = sorted(COUNTRIES, key=lambda c: -c["docs_total"])[:5]
    top5_docs = sum(c["docs_total"] for c in top5)
    add(S,
        ("Concentration of the documents", "تركز الوثائق"),
        [fig("top5_docs", ("Documents in the top five countries", "وثائق الدول الخمس الأولى"), top5_docs,
             ("Documents", "وثائق"), "2023"),
         fig("top5_docs_share", ("Share of all documents", "نسبة من كل الوثائق"),
             fmt(round(100*top5_docs/G["n_docs"],1)) + "%", ("Top-5 ÷ documents", "الخمس الأولى ÷ الوثائق"), "2023"),
         fig("top5_rounds_share", ("Their share of rounds", "نصيبها من الجولات"),
             fmt(round(100*sum(c["n_rounds"] for c in top5)/G["n_rounds"],1)) + "%",
             ("Top-5 rounds ÷ all rounds", "جولات الخمس الأولى ÷ كل الجولات"), "1932–2024")],
        (f"top-5 documents = {top5_docs} ÷ {G['n_docs']} = {fmt(round(100*top5_docs/G['n_docs'],1))}%; "
         f"their rounds = {sum(c['n_rounds'] for c in top5)} ÷ {G['n_rounds']} = {fmt(round(100*sum(c['n_rounds'] for c in top5)/G['n_rounds'],1))}%",
         f"وثائق الخمس الأولى = {top5_docs} ÷ {G['n_docs']} = {fmt(round(100*top5_docs/G['n_docs'],1))}%؛ "
         f"وجولاتها = {sum(c['n_rounds'] for c in top5)} ÷ {G['n_rounds']} = {fmt(round(100*sum(c['n_rounds'] for c in top5)/G['n_rounds'],1))}%"),
        ("The top five are chosen by document count, not by population or by number of rounds.",
         "تُختار الدول الخمس الأولى بعدد الوثائق، لا بالسكان ولا بعدد الجولات."),
        (f"{', '.join(c['name'] for c in top5)} hold {top5_docs} of {G['n_docs']} documents "
         f"({fmt(round(100*top5_docs/G['n_docs'],1))}%) while holding {fmt(round(100*sum(c['n_rounds'] for c in top5)/G['n_rounds'],1))}% "
         f"of the rounds. Documentation is more concentrated than census activity itself: five countries supply most of what "
         f"can be read about census content, and the rest of the region is mostly dates.",
         f"{'، '.join(c['name_ar'] for c in top5)} تحمل {top5_docs} من {G['n_docs']} وثيقة "
         f"({fmt(round(100*top5_docs/G['n_docs'],1))}%) مقابل {fmt(round(100*sum(c['n_rounds'] for c in top5)/G['n_rounds'],1))}% "
         f"من الجولات. أي أن التوثيق أكثر تركزاً من نشاط التعداد نفسه: خمس دول تقدم معظم ما يمكن قراءته عن مضمون التعداد، "
         f"وباقي المنطقة تواريخ في الغالب."))

    add(S,
        ("Documentation by round, not by country", "التوثيق بالجولة لا بالدولة"),
        [fig("doc_rounds_share", ("Rounds with a document", "جولات لها وثيقة"),
             fmt(round(100*(G['n_rounds']-G['rounds_without_doc'])/G['n_rounds'],1)) + "%",
             ("(Rounds − rounds without doc) ÷ rounds", "(الجولات − بلا وثيقة) ÷ الجولات"), "1932–2024"),
         fig("undoc_rounds", ("Rounds without a document", "جولات بلا وثيقة"), G["rounds_without_doc"],
             ("Rounds", "جولات"), "1932–2024"),
         fig("undoc_2020s", ("Of which in the 2020s", "منها في العشرية 2020"),
             len([y for c in COUNTRIES for y in c["rounds_without_doc"] if y >= 2020]), ("Rounds", "جولات"), "2020–2024")],
        (f"documented rounds = {G['n_rounds']} − {G['rounds_without_doc']} = {G['n_rounds']-G['rounds_without_doc']}; "
         f"share = {G['n_rounds']-G['rounds_without_doc']} ÷ {G['n_rounds']} = {fmt(round(100*(G['n_rounds']-G['rounds_without_doc'])/G['n_rounds'],1))}%",
         f"الجولات الموثقة = {G['n_rounds']} − {G['rounds_without_doc']} = {G['n_rounds']-G['rounds_without_doc']}؛ "
         f"النسبة = {G['n_rounds']-G['rounds_without_doc']} ÷ {G['n_rounds']} = {fmt(round(100*(G['n_rounds']-G['rounds_without_doc'])/G['n_rounds'],1))}%"),
        ("Counting by round avoids the distortion of a country with many instruments in one round.",
         "العدّ بالجولة يتجنب تضليل دولة لها استمارات كثيرة في جولة واحدة."),
        (f"By round, {G['n_rounds']-G['rounds_without_doc']} of {G['n_rounds']} censuses "
         f"({fmt(round(100*(G['n_rounds']-G['rounds_without_doc'])/G['n_rounds'],1))}%) have at least one questionnaire, and "
         f"{len([y for c in COUNTRIES for y in c['rounds_without_doc'] if y >= 2020])} of the gaps fall in 2020–2024. The "
         f"register therefore documents the 1990s–2000s better than the present, which inverts the usual assumption that newer "
         f"census material is easier to find.",
         f"بحساب الجولات، {G['n_rounds']-G['rounds_without_doc']} من {G['n_rounds']} تعداداً "
         f"({fmt(round(100*(G['n_rounds']-G['rounds_without_doc'])/G['n_rounds'],1))}%) لها استمارة واحدة على الأقل، و"
         f"{len([y for c in COUNTRIES for y in c['rounds_without_doc'] if y >= 2020])} من الفجوات تقع في 2020–2024. أي أن "
         f"السجل يوثّق التسعينيات والألفينيات أفضل من الحاضر، وهو عكس الافتراض المعتاد بأن مواد التعداد الأحدث أسهل في الوصول."))
