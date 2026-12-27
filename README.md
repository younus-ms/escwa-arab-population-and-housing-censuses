# تعدادات إسكوا — تعدادات السكان والمساكن العربية

**أسئلة يجيبها:** أي البلدان نشرت تعدادها كاملًا؟ وأين تنقص بيانات المساكن؟
**Questions it answers:** Which countries published a complete census, and where are the housing tables missing?

> **البيانات غير مضمّنة في هذا المستودع** — ترخيص المصدر لا يسمح بإعادة توزيع البيانات. الكود وسكربتات البناء والتحليلات موجودة كاملة، وطريقة تنزيل البيانات من المصدر مشروحة في قسم تحديث البيانات أدناه.
> **The data is not included in this repository** — the source licence does not permit redistribution. The code, build scripts and analyses are complete; how to fetch the data yourself is described in the data-refresh section below.


![لقطة من البرنامج / Screenshot](shots/01-overview-en.png)

# ESCWA Arab Population and Housing Censuses — Open Data project

**اللغة / Language:** التطبيق ثنائي اللغة (عربي/إنجليزي) مع لغة افتراضية قابلة للتحديد من الشريط العلوي.
The app is bilingual (Arabic/English) with a configurable default language in the header.

---

## ما هذا المشروع — What this is

مشروع بيانات مفتوحة مبني على مصدر واحد: دليل تعدادات السكان والمساكن العربية في الإسكوا
(<https://www.unescwa.org/tools/census>)، الملتقط في 26 ديسمبر 2026 (الصفحة نفسها تقول: آخر تحديث أبريل 2023).
الدليل يسرد لكل دولة عربية سنوات تعدادها، والجهة المنتجة، وروابط استمارات التعداد، وروابط نتائج على سنوات التعداد.

An open-data project built on one source: the ESCWA Arab Population and Housing Censuses catalogue, captured on
26 December 2026 (the page itself says "Last updated: Apr 2023"). The catalogue lists, for each Arab country, its
census years, the producing office, questionnaire links and results links attached to the census years.

الأرقام في هذا المشروع كلها **معدودة أو مشتقة** من هذا الدليل: 22 دولة، 58 جولة تعداد، 61 وثيقة استمارة.
لا يوجد أي رقم سكاني في التطبيق لأن المصدر لا ينشر أعداد السكان.

Every figure in the project is **counted or derived** from that catalogue: 22 countries, 58 census rounds,
61 questionnaire documents. No population figure appears anywhere, because the source publishes none.

---

## الملفات — Files in this folder

| الملف | File | ما هو |
|---|---|---|
| `app.html` | the app | ملف واحد يعمل بالنقر المزدوج، بلا إنترنت وبلا مكتبات خارجية. Single offline file, no network, no libraries. |
| `escwa-census-source.zip` | source zip | الشيفرة الكاملة، البيانات الخام، سكربتات البناء والتحقق. Full source, raw extracts, build and verification scripts. |
| `README.md` | this file | عربي + إنجليزي. |
| `LOG.md` | build log | سجل البناء والقرارات والأخطاء المكتشفة. |
| `CODE-GUIDE.md` | code guide | شرح كل ملف في الشيفرة وكيف تُبنى الأرقام. |
| `screenshots/` | screenshots | صور حقيقية من التطبيق في المتصفح، بالعربية والإنجليزية. |

## كيف تفتحه — How to open it

انقر نقراً مزدوجاً على `app.html`. يعمل في أي متصفح حديث، دون إنترنت. اللقطة الكاملة للبيانات مدمجة داخل الملف.
Double-click `app.html`. It runs in any modern browser, offline; the full data snapshot is embedded in the file.

الروابط الظاهرة داخل التطبيق (روابط المصدر والاستمارات) تفتح صفحات إسكوا أو الجهات الوطنية عند النقر عليها،
لكن التطبيق نفسه لا يجري أي طلب شبكة أثناء التشغيل.

Links shown inside the app (source and questionnaire links) open ESCWA's or national offices' own pages when you
click them; the app itself makes no network request at runtime.

---

## ما بداخل التطبيق — What is inside

- **نظرة عامة / Overview:** مؤشرات رئيسية، الجولات حسب العقد، عمر آخر تعداد لكل دولة، الجولات لكل دولة، جدول 22 دولة.
- **السلاسل / Series:** خط زمني لجولات أي دولة، الفواصل بينها، وثائقها ولغاتها، وروابط نتائجها.
- **المقارنة / Comparison:** حتى ثلاث دول جنباً إلى جنب، وترتيب الدول الـ22 على أي مقياس.
- **المحاكاة / Simulation:** أربع محاكيات، كل واحدة تعرض صيغتها وتفصل المقيس عن المتوقع وتعطي حساباً عكسياً.
- **التحليلات المرقّمة / Numbered analyses:** 134 تحليلاً في 8 أقسام، كل واحد بأرقامه وصيغته بأرقام حقيقية وافتراضه ونتيجته.
- **المصادر والمنهج / Sources & method:** المصدر الدقيق، الترخيص، المنهج، الحدود، ونتائج التحقق.

كل شاشة وكل رسم وكل جدول وكل عنصر تحكم يحمل شرحاً مبسطاً قابلاً للفتح (شرح مبسط / Plain explanation):
ما يقيسه، تشبيه من الحياة، من أين تأتي الأرقام، ولماذا يهم.

Every screen, chart, table and control carries a collapsed plain explanation: what it measures, an everyday
analogy, where the numbers come from, and why it matters.

---

## المصدر والترخيص — Source and licence

- المصدر: <https://www.unescwa.org/tools/census> — «Arab Population and Housing Censuses» (APHC)، شعبة الإحصاء في الإسكوا.
- تاريخ الالتقاط: 26 ديسمبر 2026. آخر تحديث مذكور في الصفحة: أبريل 2023. لا توجد واجهة برمجية؛ قُرئت صفحة HTML العامة واستُخرج جدولها.
- الترخيص: موقع إسكوا يربط بشروط استخدام الأمم المتحدة (<https://www.un.org/en/about-us/terms-of-use>)،
  التي تسمح بتنزيل ونسخ المواد للاستخدام الشخصي غير التجاري، **دون أي حق في إعادة البيع أو التوزيع أو التجميع أو إنشاء أعمال مشتقة**.
  لذلك هذا المشروع للاستخدام الخاص غير التجاري، لا يعيد توزيع أي وثيقة من إسكوا، ويربط بالمصدر بدلاً من نسخه.

Licence: the ESCWA site links to the UN Terms of Use, which allow downloading and copying material for personal,
non-commercial use, with no right to resell, redistribute, compile or create derivative works. This project is
therefore private and non-commercial, redistributes no ESCWA document, and links to the source instead of copying it.

---

## التحقق — Verification

- سكربت مستقل (`build/verify.py`) يعيد حساب **42 رقماً** من الملفات الخام بمنطق خاص به، دون أي شيفرة مشتركة مع التطبيق،
  ثم يقرأ ما تطبعه الصفحة في متصفح حقيقي (Chrome) ويقارن: **42 مطابقة، 0 اختلاف**.
- اختبار ذاتي (`build/selftest.py`) ينقر كل شاشة وكل عنصر تحكم وكل تحليل باللغتين: **61/61 فحصاً ناجحاً، 0 أخطاء JavaScript**،
  وبلا أي طلب شبكة.

An independent script recomputes 42 figures from the raw files with its own logic (no code shared with the app),
then reads what the rendered page prints in a real Chrome browser: 42 matches, 0 mismatches. A self-test clicks
every screen, control and analysis in both languages: 61/61 checks passed, 0 JavaScript errors, no network requests.

## الحدود — Limits

- المصدر يسرد تواريخ التعداد وروابط الاستمارات، ولا ينشر أعداداً سكانية؛ لذلك لا رقم سكاني في هذا المشروع.
- 23 من 58 جولة بلا استمارة، و20 من 61 وثيقة بلا وسم لغة.
- مدخل لبنان هو 1932 ولا شيء بعده: فجوة في الدليل لا حكم على الدولة.
- رابط سنة 2017 لمصر يصل إلى صفحة تعرض بيانات التواصل فقط (عيب في المصدر، مُبلَّغ عنه ولم يُصحَّح هنا).
- «العمر» محسوب إلى 2026، سنة اللقطة، ولا يفترض عدم وجود تعداد لاحق.

The source lists dates and questionnaire links, not population counts; 23 of 58 rounds have no questionnaire and
20 of 61 documents carry no language tag; Lebanon's entry is 1932 only; Egypt's 2017 link leads to a contact page;
"age" is measured to 2026, the snapshot year, and does not assert that no later census exists.

---

## إعادة البناء — Rebuilding

من داخل مجلد المصدر بعد فك الضغط (Python 3 + Playwright + Chrome):

```bash
python3 build/build_data.py       # raw extracts -> data/*.csv, data/catalogue.json
python3 build/build_analyses.py   # -> data/analyses.json (134 analyses)
python3 build/verify.py           # independent recomputation + DOM comparison -> data/verify.json
python3 build/selftest.py         # clicks every screen/control in both languages -> data/selftest.json
python3 build/build_app.py        # -> app.html (single offline file)
```

## لينكس / Linux

```bash
bash run.sh
```

البيانات غير مضمّنة هنا، فالسكربت يتأكد من بايثون ويترجم سكربتات البناء ويطبع أمر البناء `python3 build/build_analyses.py` بعد تنزيل البيانات من المصدر.

```bash
bash run.sh
```

The data is not included, so the script checks python3, compiles the build scripts and prints the build command `python3 build/build_analyses.py` to run after fetching the data from the source.
