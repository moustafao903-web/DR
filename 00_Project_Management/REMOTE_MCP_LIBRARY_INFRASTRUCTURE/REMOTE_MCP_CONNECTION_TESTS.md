# نتائج اختبار الاتصال بخوادم MCP البعيدة

**تاريخ الاختبار:** 28 نوفمبر 2026  
**منهجية:** خمس طبقات (الاتصال → اكتشاف الأدوات → البحث → القراءة والتوثيق → الملاءمة لأطروحة الإمام علي)  
**بروتوكول النقل:** Streamable HTTP (MCP) عبر `StreamableHTTPClientTransport` من `@modelcontextprotocol/sdk` v1.32.2  
**صيغة الإعدادات المعتمدة:** `serverUrl`

## ملخص نتائج الطبقات الخمس

| الخادم | L1 الاتصال | L2 اكتشاف الأدوات | L3 البحث | L4 القراءة والتوثيق | L5 الملاءمة للأطروحة | الحالة النهائية |
|---|---|---|---|---|---|---|
| shamela | ✅ ناجح | ✅ 4 أدوات | ✅ 3/3 شواهد | ✅ 3/3 شواهد | ✅ مناسب | معتمد |
| khizanat-almaarif | ✅ ناجح | ✅ 73 أداة | ✅ 3/3 شواهد | ✅ شاهد واحد على الأقل | ✅ مناسب (شعر + نثر) | معتمد |
| quran-gallery | ✅ ناجح | ✅ 15 أداة | ✅ 3/3 شواهد | ✅ شاهد واحد (إFetch) | ✅ مناسب (تحقيق نصي) | معتمد |
| shamela-link | ❌ فشل (OAuth) | ❌ لا يمكن الاكتشاف | ❌ غير مختبر | ❌ غير مختبر | ⏳ بانتظار المصادقة | معلق على الباحث |
| makteb | ❌ فشل (Cloudflare) | ❌ لا يمكن الاكتشاف | ❌ غير مختبر | ❌ غير مختبر | ❌ غير مناسب | مستبعد |
| shamela-cloudflare | ✅ ناجح | ✅ 14 أداة | ❌ بحث فاشل | ❌ لا قراءة | ❌ غير مناسب | مستبعد |

## التفاصيل حسب الخادم

### shamela — `https://mcp.shamela.ws`

- **L1 الاتصال:** نجح. `Streamable HTTP` conectado.
- **L2 اكتشاف الأدوات:** 4 أدوات: `shamela_find` (required: `keywords`), `shamela_find_scoped`, `shamela_open` (required: `book_id`, `page_id`), `shamela_open_many`.
- **L3 البحث:** نجح لجميع الشواهد الثلاثة (EVD-0089, EVD-0091, EVD-0092).
- **L4 القراءة والتوثيق:** نجح لجميع الشواهد عبر `shamela_open` مع `citation.markdown` ورابط صفحة.
  - EVD-0089 → كتاب 9065 صفحة 1543
  - EVD-0091 → كتاب 12929 صفحة 3777 ("مجمع الأمثال (٢/ ٢٤٣)")
  - EVD-0092 → كتاب 23789 صفحة 421 ("العقد الفريد")
- **L5 الملاءمة:** مناسب. Shamela يقدم نصوصاً مع مصادر موثقة ورابط اقتباس.

### khizanat-almaarif — `https://mcp.khizanat-almaarif.com/mcp`

- **L1 الاتصال:** نجح.
- **L2 اكتشاف الأدوات:** 73 أداة (including `search_text`, `read_pages`, `page_image`, `verify_quotes`, `poetry_search`, `search_hadith`, `search_dorar`, `lexicon_lookup`).
- **L3 البحث:** نجح لجميع الشواهد عبر `search_text`:
  - EVD-0089: 524 نتيجة.
  - EVD-0091: 19 نتيجة.
  - EVD-0092: 5 نتيجة (بما في ذلك العقد الفريد).
- **L4 القراءة والتوثيق:** نجح لـ EVD-0091 عبر `read_pages` (كتاب "دروس للشيخ سعيد بن مسفر" ج20/ص20). `verify_quotes` فشل.
- **L5 الملاءمة:** مناسب جداً للشعر والنصوص التاريخية واللغوية. يقدم `page_image` وصورة الصفحة المطبوعة، ويميز بين رقم الصفحة المطبوعة والرقم الآلي.

### quran-gallery — `https://qurangallery.com/mcp/shamela`

- **L1 الاتصال:** نجح (HTTP 200).
- **L2 اكتشاف الأدوات:** 15 أداة (including `shamela_verify_quote`, `search`, `fetch`).
- **L3 البحث:** نجح لجميع الشواهد عبر `search` و `shamela_verify_quote`.
- **L4 القراءة والتوثيق:** نجح لـ EVD-0092 عبر `fetch` (كتاب "حدائق الأزاهر" لابن عاصم الغرناطي، الصفحة 77، `matchedIn=body`).
- **L5 الملاءمة:** مناسب جداً للتحقيق النصي والتوثيق. يميز بين المتن والحواشي، ويعيد رقم الصفحة المطبوعة، ورابط الصفحة الأصلية (`sourceUrl`).

### shamela-link — `https://shamela.link/mcp`

- **L1 الاتصال:** HTTP ينجح (405 على GET)، لكن استدعاء MCP يفشل.
- **الخطأ:** `missing authorization header` — يتطلب مصادقة OAuth.
- **L2 اكتشاف الأدوات:** لا يمكن (ممنوع بدون تفويض).
- **L3/L4/L5:** غير مختبرة.
- **الحالة:** معلق على تدخل الباحث لإنشاء حساب أو الموافقة على تسجيل الدخول.

### makteb — `https://api.makteb.org/mcp`

- **L1 الاتصال:** فشل. نقطة الاتصال تعيد صفحة تحدٍ من Cloudflare (`Just a moment...` / `enable JavaScript and cookies`).
- **L2-L5:** غير قابلة للاختبار.
- **الحالة:** مستبعد. لا يُضاف إلى الخوادم المعتمدة.

### shamela-cloudflare — `https://shamela-mcp.themuhammadpersonal.workers.dev/mcp`

- **L1 الاتصال:** نجح.
- **L2 اكتشاف الأدوات:** 14 أداة (بما في ذلك `search_library`, `get_book_page`).
- **L3 البحث:** فشل لجميع الشواهد الثلاثة عبر `search_library` (استجابة خطأ 437 بايت).
- **L4 القراءة:** لا يمكن (لا نتائج بحث لفتح صفحة منها).
- **L5 الملاءمة:** غير مناسب للبحث العلمي في حالته الحالية.
- **الحالة:** مستبعد حتى اجتياز الاختبارات.

## أخطاء مسجلة

| الخادم | الخطأ | النوع |
|---|---|---|
| shamela-link | `missing authorization header` | مصادقة OAuth مطلوبة |
| makteb | صفحة تحدٍ من Cloudflare (HTML) | حظر network / حماية DDoS |
| shamela-cloudflare | `search_library` يعيد خطأ 437 بايت لكل استدعاء | أداة البحث غير فعالة |
| khizanat-almaarif | `verify_quotes` أعاد خطأ (262 بايت) | مشكلة في معاملات الأداة |
| shamela | لا أخطاء في الطبقات L1-L4 | — |

## حدود الاستخدام المسجلة

| الخادم | الحدود المسجلة |
|---|---|
| shamela | `shamela_find` 최대 64 عبارة، `shamela_open_many` 최대 8 صفحات، `max_chars` حتى 16000 |
| khizanat-almaarif | `search_text` default `limit=20`، `read_pages` 최대 20 صفحة، `max_chars` 500–50000 |
| quran-gallery | `shamela_verify_quote` max 10 matches، `search` max 10 pages |
| shamela-cloudflare | `search_library` limit 10، `list_all_books` limit 100 |
| shamela-link | غير معروفة (معلقة على المصادقة) |
| makteb | غير معروفة (اتصال محظور) |

## توصية

يُعتمد ثلاثة خوادم فقط في الإعدادات: `shamela` (الموجود)، `khizanat-almaarif`، و `quran-gallery`. يُسجل `shamela-link` كمُنتظر مصادقة researcher، ويُستبعد `makteb` و `shamela-cloudflare` حتى يُثبتا الفائدة.

