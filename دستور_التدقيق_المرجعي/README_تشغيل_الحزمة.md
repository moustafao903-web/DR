# دليل تشغيل حزمة دستور التدقيق المرجعي

## الملفات

- `دستور_التدقيق_المرجعي_v1.0.md`: الوثيقة الحاكمة الكاملة.
- `protocols/ID_SCHEME.md`: مخطط الكيانات والمعرفات.
- `protocols/ADMISSIBILITY_CRITERIA.md`: معايير الصلاحية حسب غرض الاستخدام.
- `protocols/B2_SAMPLING_PLAN.md`: خطة معايرة العينة الطبقية.
- `protocols/SOURCE_DEPENDENCY_METHOD.md`: منهج تبعية المصادر.
- `schemas/mcp_result.schema.json`: مخطط JSON موحد لاستدعاءات MCP.
- `scripts/00_baseline_audit.py`: جرد غير إتلافي وخط أساس آلي.
- `templates/AUDIT_LOG_TEMPLATE.md`: سجل الاعتماد والبوابات والتشغيل.
- `templates/DECISIONS_REGISTER_TEMPLATE.md`: سجل قرارات الباحث.

## تشغيل B0

يتطلب Python 3.10+ و`openpyxl`:

```bash
pip install openpyxl python-docx
python scripts/00_baseline_audit.py --root /path/to/DR --output BASELINE_AUDIT.json
```

ويمكن تضييق الإدخال إلى ملفات محددة:

```bash
python scripts/00_baseline_audit.py --root /path/to/DR --include '02_Text_and_Witnesses/*.xlsx' --output BASELINE_AUDIT.json
```

ينتج السكريبت ملف JSON وملف `FILES_MANIFEST.csv`، ولا يغير ملفات المصدر، ولا يختار الملف الحاكم، ولا يحكم على النسبة أو مطابقة الاستشهاد. يجب اعتماد B0 كتابة من الباحث بعد فحص النتائج.

## ترتيب التشغيل

1. اعتماد الوثيقة في `AUDIT_LOG.md`.
2. B0 جرد النسخ والملفات وبصماتها وتحديد المرجع الحاكم.
3. B1 فحص live لجميع خدمات MCP ذات الصلة ومخططات الأدوات.
4. B2 اختبار البروتوكول على عينة معايرة متنوعة وتعديل المنهج بموافقة الباحث.
5. B3 تدقيق كامل 100% من عناصر نسخة الأطروحة المراد اعتمادها.
6. B4 مراجعة مستقلة وإغلاق بقرار مكتوب.

## ملاحظة على الخدمات

بيانات حالة الخوادم في الدستور هي لقطة من ملفات المستودع المؤرخة 28–29 نوفمبر 2026. يجب تحديثها من بيئة Cline الفعلية عند كل تشغيل، ولا تستخدم `FULLY_VERIFIED` بمعنى «محقق علميًا».
