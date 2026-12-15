# دليل تشغيل إعلانات البحث لشركة تاورينج

ابدأ من [مسار التشغيل](CONTEXT.md) أو [مسودة جلي الرخام](campaigns/riyadh-marble/CONTEXT.md) و[معاينتها](campaigns/riyadh-marble/revisions/r001/06_export/output/campaign-preview.md). المقترح الأول يحتاج تأكيد الفريق والجدوى. للمسودة مرحلة مراجعة مستقلة عن تفعيل الإعلان.

## التهيئة المحلية

من جذر المشروع استخدم Python 3.10 أو أحدث. ثبّت المتطلبات في البيئة المحلية وافتح Claude Code في ملف Chrome الذي سجلت فيه الدخول.

```sh
python -m pip install -r pipelines/google-ads/requirements.txt
claude --agent google-ads-specialist --chrome
```

يشغّل هذا الأمر الوكيل المتخصص للجلسة كاملة. تأكد من ظهوره في `/agents` واتصال الإضافة عبر `/chrome`. على ويندوز شغّله من PowerShell مباشرة. اطلب منه «راجع جاهزية riyadh-marble r001 من الملفات وحدد ما ينقصها». بإمكانك استدعاء مهارات المشروع بأسمائها، مثل `/towering-rsa-asset-writer`. إذا لم تتوفر أدوات Chrome للوكيل الفرعي، تتولى الجلسة الرئيسية خطوات المتصفح.

## العمل اليومي

| المهمة | نقطة البداية |
|---|---|
| متابعة مسودة أو تجهيز حملة لخدمة أخرى | [سجل الحملات وأوامره](campaigns/CONTEXT.md) |
| مراجعة الإعلانات والصفحة | [التجهيز](stages/04_ads-and-landing-page/CONTEXT.md) ثم [فحص الجاهزية](stages/05_review/CONTEXT.md) |
| حفظ حملة متوقفة أو تفعيل نسخة معتمدة | [ضوابط العمل داخل الحساب](references/browser.md) |
| مراقبة الحملات ومقارنة أسبوعين | [التدقيق اليومي](references/monitoring.md) |
| تنفيذ تجربة وتحليل نتيجتها | [التعديل الموثق](stages/09_optimization/CONTEXT.md) |
| إغلاق حملة أو استعادتها | [الأرشيف](_archive/_index.md) و[خطوات الإغلاق](_archive/CONTEXT.md) |
| مراجعة نتائج التجارب السابقة | [الدروس المعتمدة](learnings/_index.md) |

```sh
python pipelines/google-ads/_tools/ads.py status riyadh-marble r001
```

تظهر أول مرحلة تحتاج عملًا. بعد المراجعة شغّل أمر الفحص المكتوب في نهاية المرحلة ودوّن مرجع القرار. احفظ رقم الحساب وتقارير العملاء وبيانات التشغيل الخاصة محليًا في المسارات المستثناة. يتحدّث الفهرس مع أوامر الإنشاء والمراجعة والتصدير. بعد التعديل اليدوي شغّل أمر الفهرسة.

## من المسودة إلى التسليم

تعليمات المراحل التسع داخل `stages/`. لكل إصدار ملف `campaign.yaml` واحد في جذر الإصدار. تجد نتائج كل مرحلة من 01 إلى 06 في مجلد `output/` داخل مرحلة الإصدار، ويُحفظ `check.md` بجانبها عند الفحص. تفتح أرقام المراحل في الفهرس مجلدات أحدث إصدار. وجود الملفات وحده لا يعني اجتياز الفحص.

مثال من [بحث حملة الرخام](campaigns/riyadh-marble/revisions/r001/02_keyword-research/output/) يجمع [مصادر الكلمات](campaigns/riyadh-marble/revisions/r001/02_keyword-research/output/research.md) و[جدول الكلمات](campaigns/riyadh-marble/revisions/r001/02_keyword-research/output/keywords.csv) و[دراسة المنافسين](campaigns/riyadh-marble/revisions/r001/02_keyword-research/output/competitors.md). تفتح مرحلة التصميم هذه الملفات مباشرة من الإصدار نفسه.

استخدم [الفهرس](campaigns/_index.md) للتمييز بين أحدث مسودة وآخر إصدار معتمد. احفظ هدف الحملات المشتركة في [مجموعات الحملات](campaign-groups/CONTEXT.md)، والمجموعات الإعلانية داخل تعريف الحملة.

```sh
python pipelines/google-ads/_tools/ads.py preview riyadh-marble r001
python pipelines/google-ads/_tools/ads.py index
```

تستطيع معاينة أي مسودة. بعد اجتياز المراجعة يسجّل المسؤول قرار الاعتماد وبصمة الإصدار في `05_review/output/approval.md`. عندها يمكن [توليد ملفات التسليم](stages/06_export/CONTEXT.md) والتحقق منها.

```sh
python pipelines/google-ads/_tools/ads.py export SLUG REV
python pipelines/google-ads/_tools/ads.py verify-export SLUG REV
```

استبدل `SLUG` باسم الحملة و`REV` برقم الإصدار. اعمل عبر Chrome افتراضيًا. ملفات Editor اختيارية وتحتاج [مراجعة الإعدادات اليدوية](references/editor-export.md). الحفظ بحالة متوقفة والتفعيل قراران مستقلان. سجّل الحالة المرصودة محليًا في `deployment.md` واحفظ التدقيق والتغييرات في `post-launch/`. عند غياب السجل تحقّق من الحساب أولًا.

للتدقيق المتكرر، اختبر [أمر التدقيق](daily.md) في جلسة محلية متصلة. استخدمه في مهمة محلية يومية بعد انتهاء يوم الحساب مع بقاء الجهاز نشطًا واتصال الإضافة متاحًا. تحقق من ظهور تقرير اليوم ونتيجة الفحص بعد أول تشغيل مجدول. إذا تعذرت القراءة دوّن السبب وأعد المحاولة بعد استعادة الاتصال. راجع أحدث سجل فعلي قبل أي تغيير.

راجع [متطلبات القياس](references/measurement.md) قبل تفسير أرقام الاتصال والواتساب. تقرير HTML يعرض الأداء محليًا من ملفات التصدير، ويستبعد الأيام التي تنتظر اكتمال التحويلات من المقارنة.

## إنهاء حملة وحفظ خبرتها

تظل ملفات كل حملة في مكانها. ينقل أمر الأرشفة اسمها من الفهرس المفتوح إلى فهرس الأرشيف، ويحتفظ بتاريخ كل دورة في `closure.md`. تظل الحملة الموقوفة مؤقتًا في الفهرس المفتوح. جميع الأوامر التالية محلية.

1. تحقّق من الحساب في Chrome وسجّل آخر حالة مرصودة في `deployment.md` حسب [قالب السجل](_templates/deployment.md). اختر آخر إصدار نُفّذ فعلًا. يقبل الإغلاق حالتي `ended` و`removed`.
2. نفّذ التدقيق النهائي بعد اكتمال مهلة التحويلات. ضمّن بيانات كل يوم من بداية الفترة إلى نهايتها. استبدل `START` و`END` و`AUDIT` بتواريخ بصيغة `YYYY-MM-DD`، و`SAR` بالميزانية المعتمدة للفترة كاملة.

```sh
python pipelines/google-ads/_tools/ads.py closeout SLUG REV --start START --end END --audit AUDIT --budget SAR
```

3. افتح مجلد المراجعة الخاصة الذي يطبعه الأمر، مثل `post-launch/closures/c001/`. راجع `results.md` وأكمل `closure.md`. بعد اعتماد المسؤول للملخص والنتائج شغّل أمر الأرشفة.

```sh
python pipelines/google-ads/_tools/ads.py archive SLUG
```

4. لنقل درس قابل لإعادة الاختبار، نقّح `lesson.md` الخاص بتلك الدورة وفق [ضوابط المشاركة](learnings/CONTEXT.md). بعد الاعتماد المنفصل شغّل `python pipelines/google-ads/_tools/ads.py learn SLUG c001` مع رقم الدورة الفعلي. غياب درس معتمد لا يمنع الأرشفة.
5. لاسترجاع الحملة إلى فهرس العمل شغّل `python pipelines/google-ads/_tools/ads.py restore SLUG`. تبقى الدورات السابقة محفوظة. يظل التفعيل في Google Ads قرارًا مستقلًا.

تتحدّث الفهارس الثلاثة تلقائيًا. لإعادة بنائها بعد تعديل يدوي استخدم `python pipelines/google-ads/_tools/ads.py index`. احتفظ بنسخة احتياطية خاصة من سجل النشر والتقارير، فهي مستثناة من Git.
