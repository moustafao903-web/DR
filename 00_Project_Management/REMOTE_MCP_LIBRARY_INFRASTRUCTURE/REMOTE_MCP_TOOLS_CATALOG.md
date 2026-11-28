# كتالوج الأدوات الفعلية لكل خادم MCP بعيد

**تاريخ التجميع:** 28 نوفمبر 2026  
**المصدر:** نتائج استدعاء `tools/list` الفعلي لكل خادم (ليس توثيقاً obsolete)

## 1. shamela — `https://mcp.shamela.ws` (4 أدوات)

| الأداة | الوظيفة | المعاملات المطلوبة | المعاملات الاختيارية | الاستخدام في البحث والقراءة والتوثيق |
|---|---|---|---|---|
| `shamela_find` | بحث في الكتب ويعيد صفحات مع預iewات مقتبسة ورابط اقتباس | `keywords` (مصفوفة من عبارات عربية) | `author_queries`, `book_queries`, `category_ids`, `cursor`, `difficulty`, `field` | الخطوة الأولى في أي بحث. يُستدعى قبل الإجابة من الذاكرة. يعيد `evidence.sources` مع `citation.markdown` لكل صفحة. |
| `shamela_find_scoped` | بحث مقيد داخل كتب/مؤلفين/فئات/صفحات محددة (تتبع لـ `shamela_find`) | (لا شيء مطلوباً) | `author_ids`, `author_names`, `book_ids`, `book_names`, `category_ids`, `query`, `queries`, `limit`, `sort`, `date_from`, `date_to`, `field`, `exclude_phrases`, `within_pages`, `cursor`, `map_limit` | تضييق نتائج البحث ضمن مصادر محددة. |
| `shamela_open` | فتح صفحة مصدر واحدة: نص، `citation.markdown`، معرفات الصفحات المجاورة، و `next_cursor` | `book_id`, `page_id` | `cursor`, `field` (body/footnotes), `max_chars` | قراءة النص المحيط بالشاهد. يُستدعى باستخدام `book_id` و `page_id` من نتائج البحث. يدعم قراءة الحاشية عبر `field=footnotes`. |
| `shamela_open_many` | فتح حتى 8 صفحة مصدر في دعوة واحدة، مع ما يصل إلى 3 صفحات مجاورة لكل صفحة | `pages` (مصفوفة من كائنات `book_id`+`page_id`) | `context` (0–3), `max_total_chars` | قراءة صفحات متعددة بكفاءة. يُستخدم cuando يكون النص مقتطعاً أو النسبة غير واضحة (`context=1`). |

**ملاحظات:** جميع الأدوات تتطلب `keywords` كمصفوفة (ليس سلسلة واحدة). الاستجابة تحتوي على `notice` و `citation.markdown` للرابط (`shamela.ws/book/{id}/{page}`).


## 2. khizanat-almaarif — `https://mcp.khizanat-almaarif.com/mcp` (73 أداة)

### أدوات البحث النصي والكتب والمؤلفين

| الأداة | الوظيفة | المعاملات المطلوبة | المعاملات الاختيارية |
|---|---|---|---|
| `search_text` | بحث نصي كامل في جميع الصفحات (بجملة أو كلمات) | `query` | `mode` (words/phrase/any/near), `book_id`, `category`, `author`, `death_range`, `limit`, `offset`, `group_editions` |
| `search_by_root` | بحث بالجذر العربي (يتوسع إلى جميع الأشكال المترادفة) | `root` | `also`, `strict`, `book_id`, `category`, `author`, `death_range`, `limit`, `offset` |
| `search_by_concept` | بحث بالمعنى (تقاطع صيغ بديلة) | `required` (مصفوفة) | `optional`, `book_id`, `category`, `author`, `death_range`, `limit` |
| `find_books` | إيجاد كتب حسب العنوان/المؤلف/التصنيف/نطاق الوفاة، يعيد `book_id` | (لا شيء) | `query`, `category`, `author`, `death_range`, `limit` |
| `book_info` | بطاقة كتاب: العنوان، المؤلف، بيانات الطبعة، الوصف، الفهرس العلوي، تغطية فهارس الآيات | `book_id` | — |
| `book_toc` | فهرس كتاب، تصفح مستوى بمستوى أو بحث في عناوين الفصول | (لا شيء) | `book_id`, `parent`, `query`, `limit` |
| `author_info` | سيرة مؤلف مع سنة الوفاة وقائمة كتبه في الشاملة | `name_or_id` | — |

### أدوات القراءة والصفحات

| الأداة | الوظيفة | المعاملات المطلوبة | المعاملات الاختيارية |
|---|---|---|---|
| `read_pages` | قراءة صفحات متتالية من كتاب (حتى 20 صفحة): بواسطة `page_rid`، أو `book_id`+`page_id`، أو `book_id`+`part`+`page_no` (الترقيم المطبوع ج/ص) | (لا شيء مطلوباً) | `book_id`, `page_id`, `part`, `page_no`, `count`, `max_chars`, `page_rid` |
| `page_image` | صورة الصفحة المطبوعة (JPEG) من أرشيف الإنترنت لنفس الطبعة | (لا شيء) | `page_rid`, `book_id`, `part`, `page_no`, `page_id` |

### أدوات التحقيق والتوثيق

| الأداة | الوظيفة | المعاملات المطلوبة | المعاملات الاختيارية |
|---|---|---|---|
| `verify_quotes` | التحقق من اقتباس وموقعه | `quote` | — |
| `poetry_search` | البحث في دواوين الشعر العربي بالكلمات، الشاعر، البحر، القافية | (لا شيء) | `query`, `poet`, `bahr`, `rhyme`, `limit`, `offset` |
| `poem_sources` | قصيدة من الدواوين مع أبياتها وبحرويها وقوافيها، وكل موضع في كتب الشاملة حيث occur أبياتها | (لا شيء) | `poem_id`, `book_id`, `page_id`, `rid`, `limit` |
| `search_hadith` | إيجاد حديث بكلماته وإدراج مكان وجوده في كتب الخدمة | `text` | `limit`, `per_layer`, `death`, `include_index_entries` |
| `search_dorar` | البحث في معجم دورار للحديث بالحديث | `text` | `grader`, `source`, `limit`, `offset` |
| `lexicon_lookup` | إدخال جذر في كل المعاجم المفهرسة | `word` | `book_id`, `kind`, `death_range`, `excerpt_chars`, `limit` |
| `search_narrators` | العثور على راوي حديث بأي شكل من اسمه | `name` | `narrates_from`, `narrated_by`, `rank_from`, `rank_to`, `death_from`, `death_to`, `tabaqa`, `limit` |
| `list_sources` | التغطية والدقة: القوائم خلف الفهارس (التصنيفات، salut، subject_index، الحديث، إلخ) | (لا شيء) | `of`, `query`, `kind`, `program_book` |

**ملاحظات:** `read_pages` يدعم `part`+`page_no` للترقيم المطبوع (ج/ص)، مما يميزه عن الترقيم الآلي. `page_image` يقدم صورة الصفحة المطبوعة للتحقق من النص ضد الطبعة. `poetry_search` يبحث في دواوين الشعر العربي من الجاهلية إلى الحديثة.

## 3. quran-gallery — `https://qurangallery.com/mcp/shamela` (15 أداة)

| الأداة | الوظيفة | المعاملات المطلوبة | المعاملات الاختيارية |
|---|---|---|---|
| `shamela_search_library` | بحث في رف واحد من المكتبة الكلاسيكية الإسلامية (8,594 عمل) لنصوص قابلة للاستشهاد مع كتاب، مؤلف، صفحة مطبوعة/مجلد، طبعة ورابط صفحة | `query`, `scope` | `limit` (max 10) |
| `search` | بحث في المكتبة الكاملة (بدون نطاق) ويعيد حتى 10 صفحات كـ `{id, title, url}` | `query` | — |
| `fetch` | قراءة صفحة مكتبة كاملة بالمعرف الذي أعاده `search`: النص الرئيسي ثم الحواشي تحت تصنيفها الخاص | `id` (صيغة `"{bookId}:{pageId}"`) | — |
| `shamela_verify_quote` | التحقق مما إذا كان اقتباس عربي يحدث في المكتبة وأين: كتاب، مؤلف، مجلد/صفحة مطبوعة، طبعة، وهل الكلمات في المتن أو الحاشية | `quote` (3 كلمات على الأقل) | `scope`, `bookId`, `limit` (max 10) |
| `shamela_search` | بحث نصي كامل داخل صفحات (متن وحواشي) الكتب المثبتة | (لا شيء) | `query`, `scope`, `options`, `limit`, `match`, `search_in`, `pipeline`, `deadline_ms` |
| `shamela_find` | فهرسة الكتب، العناوين، المؤلفين والرفوف الموجودة | (لا شيء) | `query`, `scope`, `options`, `limit`, `offset`, `title`, `author`, `edition`, `kind` |
| `shamela_read` | قراءة نص وهيكل كتاب مثبت بالمعرفات الداخلية | (لا شيء) | `book_id`, `page_id`, `count`, `title_id`, `unit`, `start_page_id` |
| `shamela_get_details` | سجل فهرسي لكتاب واحد أو مؤلف واحد | (لا شيء) | `book_id`, `author_id`, `include_cover`, `include_books`, `kind` |
| `shamela_cite` | بناء استشهاد لكتاب، مع صفحة ونص مقتبس اختيارياً | (لا شيء) | `book_id`, `page_id`, `text`, `style`, `page`, `part`, `mode` |
| `shamela_lookup_quran` | نص القرآن: البحث عن آيات بكلمات عربية أو قراءة آية محددة | (لا شيء) | `query`, `limit`, `offset`, `aya_id`, `surah`, `aya`, `count`, `mode` |
| `shamela_lookup_tafsir` | تفسير على آية واحدة: أي كتب تفسير تغطيها | (لا شيء) | `aya_id`, `surah`, `aya`, `book_ids`, `max_sources`, `mode` |
| `shamela_lookup_hadith` | حديث: إيجاد حديث بكلماته وتتبع تخريجه | (لا شيء) | `query`, `limit`, `hadith_key`, `downloaded_only`, `mode` |
| `shamela_lookup_rijal` | رجال الحديث وسلاسل الإسناد من سجل الرجال وفهرس الإسناد في الشاملة | (لا شيء) | `query`, `limit`, `offset`, `narrator_id`, `include_network`, `mode` |
| `shamela_survey_topic` | إحصاء كمية ما تحمله المكتبة على مصطلح وأين | `term` | `mode`, `scope`, `response_format` |
| `shamela_get_brief` | إعادة مصافحة capacities/ch limits/server handshake للERVER | (لا شيء) | `response_format` |

**ملاحظات:** `shamela_verify_quote` هي الأداة الأساسية للتحقيق النصي: تحدد ما إذا كان النص في المتن أو الحاشية (`matchedIn`)، وتعيد رقم الصفحة المطبوعة (`printedPage`) ورابط الصفحة الأصلية (`sourceUrl`). `fetch` يقرأ صفحة بالمعرف `{bookId}:{pageId}`.


## 4. shamela-link — `https://shamela.link/mcp` (أدوات غير مكتشفة — مصادقة مطلوبة)

لم يمكن اكتشاف الأدوات بسبب خطأ `missing authorization header`. تتطلب مصادقة OAuth. إذا منح الباحث الوصول، سيُعاد تشغيل `tools/list` وتحديث هذا الكتالوج.

## 5. makteb — `https://api.makteb.org/mcp` (أدوات غير مكتشفة — اتصال محظور)

اتصال محظور بواسطة Cloudflare (`Just a moment...` / `enable JavaScript and cookies`). لا يمكن اكتشاف الأدوات. لم يُضاف إلى الخوادم المعتمدة.

## 6. shamela-cloudflare — `https://shamela-mcp.themuhammadpersonal.workers.dev/mcp` (14 أداة — غير معتمدة)

| الأداة | الوظيفة | المعاملات المطلوبة |
|---|---|---|
| `get_categories` | قائمة التصنيفات الكاملة | — |
| `get_books_by_category` | كتب ضمن تصنيف | `category_id` |
| `get_book_details` | تفاصيل كتاب (المؤلف، المحقق، الناشر، الأجزاء، الترقيم، الفهرس) | `book_id` |
| `get_book_page` | نص صفحة معينة من كتاب | `book_id`, `page_number` |
| `search_books_by_name` | بحث عن كتب بالاسم | `query` |
| `search_library` | بحث كامل في المكتبة | `query` |
| `get_author_books` | كتب مؤلف | `author_id` |
| `get_narrator_biography` | ترجمة راوي | `narrator_id` |
| `get_recently_added` | الكتب المضافة مؤخراً | — |
| `list_all_books` | قائمة جميع الكتب | — |
| `get_hadith_by_number` | حديث برقم | `book_id`, `hadith_number` |
| `get_tafsir_by_ayah` | تفسير آية | `book_id`, `surah`, `ayah` |
| `list_canonical_editions` | قائمة الطبعات المعتمدة | — |
| `get_page_by_printed_number` | صفحة حسب الرقم المطبوع | `book_id`, `volume`, `printed_page` |

**ملاحظات:** nonostante توفر 14 أداة، فشل `search_library` في إعادة نتائج لجميع الشواهد المختبرة. لا يُعتمد هذا الخادم في التحقيق العلمي.

