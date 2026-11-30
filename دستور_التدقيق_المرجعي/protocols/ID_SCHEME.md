# مخطط المعرفات الموحد — ID SCHEME v1.0

## 1. الغرض

إنشاء هوية ثابتة لكل كيان في قاعدة أدلة الأطروحة. لا تستبدل المعرفات الأصلية القديمة؛ تحفظ في `legacy_id` ويضاف إليها `canonical_id`.

## 2. صيغ المعرفات

الصيغة القياسية للمعرفات الجديدة: `PREFIX-000001`، تسلسل عالمي داخل كل نوع، لا يحمل المعرف أي معلومة عن الفصل أو المصدر أو الأب. **معرفات EVD الموجودة في قاعدة المشروع تحفظ كما هي إذا كانت فريدة وقابلة للربط**؛ لا يعاد تنسيق `EVD-001` إلى `EVD-000001`. تستخدم الست خانات للشواهد الجديدة فقط. المعرف القديم المكرر/الفارغ/المتعارض يعالج بقرار موثق وملف Crosswalk ولا يصحح آليًا.

| Prefix | Entity | Meaning |
|---|---|---|
| EVD | Evidence | وحدة الشاهد/النص قيد التحقيق |
| REF | Reference manifestation | كتاب/عمل في طبعة أو نسخة محددة |
| SRC | Source location | موضع نص أو دليل داخل طبعة محددة |
| VAR | Variant | قراءة نصية متميزة |
| OCC | Thesis occurrence | موضع ورود EVD في نسخة الأطروحة |
| FNT | Footnote | حاشية محددة في نسخة الأطروحة |
| CIT | Citation | إحالة مرجعية واحدة داخل متن أو حاشية |
| CLM | Claim | ادعاء ذري مستقل يحتاج إلى دليل |
| DEP | Dependency | علاقة تبعية/نقل بين مصدرين |
| RUN | Tool run | استدعاء واحد لخادم/أداة أو برنامج |
| DEC | Decision | قرار الباحث أو قرار مراجعة مخول |

## 3. العلاقات والمفاتيح

- `EVD` 1:N `SRC`
- `EVD` 1:N `VAR`
- `EVD` 1:N `OCC`
- `REF` 1:N `SRC`
- `FNT` 1:N `CIT`
- `CIT` N:M `CLM` عبر جدول ربط `CIT_CLAIM`
- `SRC` N:M `EVD` إذا كان الموضع نفسه يحتوي أكثر من شاهد، مع جدول ربط صريح.
- `DEP` يربط `REF` بـ `REF`، وقد يربط موضعي `SRC` عند الحاجة.
- `RUN` يرتبط بواحد أو أكثر من `EVD/REF/SRC/FNT/CIT/CLM` عبر جدول `RUN_ENTITY`.
- `DEC` يرتبط بالكيانات المتأثرة والملفات/الإصدارات التي يشملها القرار.

## 4. الحقول الإلزامية العامة

`canonical_id`, `legacy_id` (nullable), `created_at_utc`, `created_by`, `record_status`, `source_of_record`, `version`, `notes`.

حقول الحالة الشائعة: `ACTIVE`, `PENDING`, `SUPERSEDED`, `MERGED_ALIAS`, `SPLIT_PARENT`, `RETIRED_WITH_REASON`. لا تستخدم `DELETED` لإزالة سجل علمي.

## 5. حقول الكيانات الأساسية

### EVD
`original_text`, `normalized_search_text`, `unit_type`, `evidence_scope`, `legacy_id`, `first_seen_in_thesis_version`.

### REF
`title_as_printed`, `normalized_title`, `author_as_printed`, `editor`, `publisher`, `publication_place`, `publication_year`, `edition_statement`, `volume_count`, `isbn_or_catalog_id`, `source_type`, `access_url`, `file_sha256`.

### SRC
`ref_id`, `book_id`, `page_id`, `page_rid`, `printed_volume`, `printed_page`, `section_title`, `source_url`, `matched_field` (body/footnotes/index/snippet), `verbatim_excerpt`, `context_excerpt`, `run_id`.

### VAR
`evd_id`, `variant_text_raw`, `variant_normalized`, `variant_type`, `source_ids`, `editorial_status`, `meaning_impact`, `selection_reason`.

### OCC
`evd_id`, `thesis_version_id`, `chapter_id`, `section_id`, `paragraph_anchor`, `table_id`, `footnote_id`, `occurrence_text_raw`, `occurrence_type`.

### FNT
`thesis_version_id`, `footnote_number`, `chapter_id`, `paragraph_anchor`, `footnote_text_raw`, `note_kind`.

### CIT
`footnote_id` or `inline_location`, `ref_id`, `src_id`, `citation_text_raw`, `citation_style`, `locator_as_written`, `locator_verified`, `claim_ids`.

### CLM
`thesis_version_id`, `chapter_id`, `paragraph_anchor`, `claim_text_raw`, `claim_type`, `required_support_type`, `support_status`, `limits`.

### DEP
`from_ref_id`, `to_ref_id`, `dependency_type`, `evidence_note`, `supporting_src_ids`, `confidence`, `review_status`.

### RUN
`server_name`, `endpoint`, `tool_name`, `tool_schema_hash`, `arguments`, `raw_response_ref`, `response_sha256`, `started_at_utc`, `finished_at_utc`, `status`, `linked_entity_ids`.

## 6. قواعد الحفاظ على الهوية

0. معرفات `EVD` التاريخية الفريدة تُحفظ حرفيًا؛ لا يعاد ترقيمها لمجرد توحيد عدد الخانات.
1. لا يعاد استخدام معرف ملغى أو متقاعد.
2. لا يعاد ترقيم سجل بسبب انتقاله من فصل إلى فصل.
3. إذا ظهر شاهد في فصلين، ينشأ `OCC` منفصل لكل ظهور، ولا ينشأ `EVD` جديد إذا كانت وحدة الدليل واحدة.
4. اختلاف القراءة ينتج `VAR`، ولا يدمج في `EVD` آخر إلا بعد قرار موثق بأن النصين شاهدان مختلفان لا قراءتان لشاهد واحد.
5. اختلاف الطبعة ينشئ `REF` مستقلًا؛ وموضع كل طبعة ينشئ `SRC` مستقلًا.
6. تكرار الاستشهاد بمرجع واحد في حواشٍ مختلفة ينشئ `CIT` لكل إحالة، مع إعادة استخدام `REF` و`SRC` عند تطابق الموضع.
7. الحاشية متعددة المصادر لا تختزل في `CIT` واحد.
8. لا يحمل المعرف في ذاته أي حكم مثل ثابت/ضعيف/صحيح.
9. عند دمج/تقسيم السجلات يحفظ سجل العلاقة ولا تمحى أية قيمة سابقة.
10. كل مفتاح أجنبي غير موجود في الجدول الأب خطأ يوقف الإغلاق.

## 7. الانتقال من المعرفات القديمة

يُنشأ ملف `ID_CROSSWALK.csv` بأعمدة: `legacy_id`, `canonical_id`, `entity_type`, `mapping_status`, `mapping_reason`, `approved_by`, `approved_at_utc`. لا تتم إعادة ترقيم EVD الأصلي آليًا. أي سجل قديم لا يمكن ربطه بثقة يبقى `UNMAPPED_PENDING` ولا يدمج تخمينًا.
