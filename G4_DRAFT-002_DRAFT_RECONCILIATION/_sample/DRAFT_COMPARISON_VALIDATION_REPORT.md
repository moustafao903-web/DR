# تقرير التحقق من المقارنة التفاضلية — G4-DRAFT-002

## طريقة التحقق
- اعتُبرت «وحدة المقارنة» فقرة Word واحدة مستخرجة من document.xml، بما في ذلك فقرات خلايا الجداول والفقرات الفارغة. هذه الوحدة ليست صف جدول ولا خلية ولا وحدة علمية بالضرورة.
- أعيد عدّ سجلات DRAFT_VERSION_COMPARISON.xlsx على صفوف البيانات، وقورنت أعداد الفئات المطلوبة بالسجلات التفصيلية: Counter({'متطابق بعد التطبيع': 1341, 'موجودة في V1 فقط': 654, 'النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي': 615, 'موجودة في V2 فقط': 431, 'متشابه مع اختلاف تحريري (درجة نصية)': 57, 'اختلاف تنسيق/ترقيم أو علامات؛ النص المطبّع متطابق': 7}).
- أُعيد فحص XML للحواشي؛ لذلك لا ينبغي تفسير اختلاف رقم footnote ID وحده كاختلاف مرجعي. فُحصت أجسام الحواشي الفعلية حيث أمكن.

## قيود وملاحظات
1. الإحصاءات قابلة لإعادة الجمع من الصفوف: عدد صفوف المقارنة=18، ويجب ألا يُساوى هذا بعدد الوحدات العلمية الفريدة.
2. المحاذاة التسلسلية ذات الحساسية للترتيب قد تصنف فقرة منقولة بين المباحث «في نسخة واحدة فقط». لذلك فئات الانفراد لا تثبت إضافة أو حذفًا؛ أُضيف بحث عن النص المطبع في كامل النسخة الأخرى وكشف مواضع النقل المحتملة.
3. التطابق النصي بعد التطبيع يثبت تشابه السلسلة النصية فقط. لا يثبت التكافؤ في السياق أو الوظيفة أو الاستدلال.
4. 615 سجلًا متطابق النص وصفها التقرير السابق بأنها اختلاف حواشٍ اعتمادًا جزئيًا على أرقام المعرّفات. أعيدت المقارنة على نص الحواشي الفعلي في ورقة `Same-text footnotes`; اختلاف معرف Word الخام وحده لا يكفي.
5. 57 مرشحًا لاختلاف تحريري أُدرج لكل منها فرق الكلمات والموضعان. لا يمكن لخوارزمية النص حسم تغير المعنى أو الاستدلال؛ هذه الحقول موسومة للمراجعة البشرية ولا تعرض تصنيفًا نهائيًا.
6. ترتيب المباحث يمكن أن يتسبب في اختلاف الموضع. الوحدات المعثور على نص مطابق لها في موضع مختلف موسومة «إعادة ترتيب محتملة» مع المواضع المرشحة، ويظل التحقق من السياق يدويًا.

## أعداد أعيد التحقق منها
| الفئة | العدد في التقرير السابق | عدد السجلات المعاد عده | مطابق |
|---|---:|---:|---|
| موجودة في V1 فقط | 654 | 654 | نعم |
| موجودة في V2 فقط | 431 | 431 | نعم |
| متشابه مع اختلاف تحريري (درجة نصية) | 57 | 57 | نعم |

## إعادة العد الكامل لجميع الفئات
عدد سجلات المقارنة: 3105؛ مجموع السجلات بعد عد الفئات: 3105؛ الفارق: 0؛ الصفوف الفارغة: 0؛ الحالات غير المصنفة/الفارغة: 0؛ الصفوف ذات موضع غير قابل للاسترجاع: 544.

| الحالة المسجلة | العدد |
|---|---:|
| اختلاف تنسيق/ترقيم أو علامات؛ النص المطبّع متطابق | 7 |
| النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | 615 |
| متشابه مع اختلاف تحريري (درجة نصية) | 57 |
| متطابق بعد التطبيع | 1341 |
| موجودة في V1 فقط | 654 |
| موجودة في V2 فقط | 431 |

الإحصاءات متسقة صفّيًا: **نعم**. الفئات المعروفة=3105؛ غير المصنف/الفارغ=0.

### ملاحظة اختبار العينة
المخرجات في `_sample` اقتصرت على أول ثلاث حالات لكل فئة للمراجعة اليدوية. أعداد الصفوف التفصيلية بالعينة: `{'موجودة في V1 فقط': 3, 'متطابق بعد التطبيع': 3, 'النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي': 3, 'موجودة في V2 فقط': 3, 'متشابه مع اختلاف تحريري (درجة نصية)': 3, 'اختلاف تنسيق/ترقيم أو علامات؛ النص المطبّع متطابق': 3}`. أعداد الجدول أعلاه محسوبة من كامل ورقة المقارنة.

## وحدات النسخة الواحدة (فرز لا تقييم علمي)
- editorial: 6
- unresolved: 4

في هذه الجولة: V1-only=3؛ V2-only=3. سجل كل وحدة في `ONE_VERSION_ONLY_CONTENT_REVIEW.xlsx` بمعرف وموقع وسياق المصدر وتصنيف فرز مؤقت. صفوف العرض بالعينة ليست العدد الكامل.

## تحقق المواضع
توجد 544 مواضع غير قابلة للاسترجاع؛ مدرجة تفصيليًا في القسم التالي.

| صف Excel | النسخة | الموضع | الحالة | الملاحظة |
|---:|---|---|---|---|
| 1318 | V1 | paragraph 1275 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1318 | V2 | paragraph 1042 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1319 | V1 | paragraph 1276 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1319 | V2 | paragraph 1043 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1320 | V1 | paragraph 1277 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1320 | V2 | paragraph 1044 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1321 | V1 | paragraph 1278 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1321 | V2 | paragraph 1045 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1322 | V1 | paragraph 1279 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1322 | V2 | paragraph 1046 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1323 | V1 | paragraph 1280 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1323 | V2 | paragraph 1047 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1336 | V1 | paragraph 1293 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1336 | V2 | paragraph 1060 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1337 | V1 | paragraph 1294 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1337 | V2 | paragraph 1061 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1338 | V1 | paragraph 1295 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1338 | V2 | paragraph 1062 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1339 | V1 | paragraph 1296 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1339 | V2 | paragraph 1063 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1340 | V1 | paragraph 1297 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1340 | V2 | paragraph 1064 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1350 | V1 | paragraph 1307 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1350 | V2 | paragraph 1074 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1351 | V1 | paragraph 1308 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1351 | V2 | paragraph 1075 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1352 | V1 | paragraph 1309 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1352 | V2 | paragraph 1076 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1353 | V1 | paragraph 1310 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1353 | V2 | paragraph 1077 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1354 | V1 | paragraph 1311 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1354 | V2 | paragraph 1078 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1355 | V1 | paragraph 1312 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1355 | V2 | paragraph 1079 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1356 | V1 | paragraph 1313 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1356 | V2 | paragraph 1080 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1357 | V1 | paragraph 1314 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1357 | V2 | paragraph 1081 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1370 | V1 | paragraph 1327 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1370 | V2 | paragraph 1094 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1371 | V1 | paragraph 1328 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1371 | V2 | paragraph 1095 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1372 | V1 | paragraph 1329 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1372 | V2 | paragraph 1096 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1373 | V1 | paragraph 1330 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1373 | V2 | paragraph 1097 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1374 | V1 | paragraph 1331 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1374 | V2 | paragraph 1098 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1375 | V1 | paragraph 1332 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1375 | V2 | paragraph 1099 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1376 | V1 | paragraph 1333 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1376 | V2 | paragraph 1100 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1377 | V1 | paragraph 1334 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1377 | V2 | paragraph 1101 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1378 | V1 | paragraph 1335 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1378 | V2 | paragraph 1102 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1379 | V1 | paragraph 1336 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1379 | V2 | paragraph 1103 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1380 | V1 | paragraph 1337 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1380 | V2 | paragraph 1104 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1381 | V1 | paragraph 1338 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1381 | V2 | paragraph 1105 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1395 | V1 | paragraph 1352 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1395 | V2 | paragraph 1119 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1396 | V1 | paragraph 1353 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1396 | V2 | paragraph 1120 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1397 | V1 | paragraph 1354 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1397 | V2 | paragraph 1121 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1398 | V1 | paragraph 1355 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1398 | V2 | paragraph 1122 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1399 | V1 | paragraph 1356 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1399 | V2 | paragraph 1123 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1400 | V1 | paragraph 1357 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1400 | V2 | paragraph 1124 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1461 | V1 | paragraph 1418 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1461 | V2 | paragraph 1185 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1462 | V1 | paragraph 1419 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1462 | V2 | paragraph 1186 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1463 | V1 | paragraph 1420 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1463 | V2 | paragraph 1187 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1464 | V1 | paragraph 1421 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1464 | V2 | paragraph 1188 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1465 | V1 | paragraph 1422 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1465 | V2 | paragraph 1189 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1466 | V1 | paragraph 1423 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1466 | V2 | paragraph 1190 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1476 | V1 | paragraph 1433 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1476 | V2 | paragraph 1200 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1477 | V1 | paragraph 1434 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1477 | V2 | paragraph 1201 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1478 | V1 | paragraph 1435 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1478 | V2 | paragraph 1202 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1479 | V1 | paragraph 1436 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1479 | V2 | paragraph 1203 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1480 | V1 | paragraph 1437 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1480 | V2 | paragraph 1204 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1490 | V1 | paragraph 1447 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1490 | V2 | paragraph 1214 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1491 | V1 | paragraph 1448 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1491 | V2 | paragraph 1215 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1492 | V1 | paragraph 1449 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1492 | V2 | paragraph 1216 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1493 | V1 | paragraph 1450 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1493 | V2 | paragraph 1217 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1494 | V1 | paragraph 1451 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1494 | V2 | paragraph 1218 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1495 | V1 | paragraph 1452 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1495 | V2 | paragraph 1219 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1496 | V1 | paragraph 1453 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1496 | V2 | paragraph 1220 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1497 | V1 | paragraph 1454 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1497 | V2 | paragraph 1221 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1498 | V1 | paragraph 1455 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1498 | V2 | paragraph 1222 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1499 | V1 | paragraph 1456 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1499 | V2 | paragraph 1223 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1500 | V1 | paragraph 1457 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1500 | V2 | paragraph 1224 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1501 | V1 | paragraph 1458 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1501 | V2 | paragraph 1225 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1502 | V1 | paragraph 1459 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1502 | V2 | paragraph 1226 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1503 | V1 | paragraph 1460 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1503 | V2 | paragraph 1227 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1513 | V1 | paragraph 1470 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1513 | V2 | paragraph 1237 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1514 | V1 | paragraph 1471 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1514 | V2 | paragraph 1238 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1515 | V1 | paragraph 1472 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1515 | V2 | paragraph 1239 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1516 | V1 | paragraph 1473 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1516 | V2 | paragraph 1240 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1517 | V1 | paragraph 1474 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1517 | V2 | paragraph 1241 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1518 | V1 | paragraph 1475 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1518 | V2 | paragraph 1242 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1519 | V1 | paragraph 1476 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1519 | V2 | paragraph 1243 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1520 | V1 | paragraph 1477 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1520 | V2 | paragraph 1244 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1521 | V1 | paragraph 1478 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1521 | V2 | paragraph 1245 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1522 | V1 | paragraph 1479 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1522 | V2 | paragraph 1246 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1523 | V1 | paragraph 1480 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1523 | V2 | paragraph 1247 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1524 | V1 | paragraph 1481 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1524 | V2 | paragraph 1248 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1525 | V1 | paragraph 1482 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1525 | V2 | paragraph 1249 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1535 | V1 | paragraph 1492 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1535 | V2 | paragraph 1259 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1536 | V1 | paragraph 1493 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1536 | V2 | paragraph 1260 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1537 | V1 | paragraph 1494 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1537 | V2 | paragraph 1261 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1538 | V1 | paragraph 1495 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1538 | V2 | paragraph 1262 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1539 | V1 | paragraph 1496 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1539 | V2 | paragraph 1263 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1540 | V1 | paragraph 1497 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1540 | V2 | paragraph 1264 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1541 | V1 | paragraph 1498 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1541 | V2 | paragraph 1265 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1595 | V1 | paragraph 1552 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1595 | V2 | paragraph 1319 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1596 | V1 | paragraph 1553 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1596 | V2 | paragraph 1320 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1597 | V1 | paragraph 1554 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1597 | V2 | paragraph 1321 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1598 | V1 | paragraph 1555 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1598 | V2 | paragraph 1322 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1599 | V1 | paragraph 1556 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1599 | V2 | paragraph 1323 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1600 | V1 | paragraph 1557 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1600 | V2 | paragraph 1324 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1612 | V1 | paragraph 1569 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1612 | V2 | paragraph 1336 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1613 | V1 | paragraph 1570 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1613 | V2 | paragraph 1337 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1614 | V1 | paragraph 1571 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1614 | V2 | paragraph 1338 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1615 | V1 | paragraph 1572 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1615 | V2 | paragraph 1339 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1616 | V1 | paragraph 1573 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1616 | V2 | paragraph 1340 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1617 | V1 | paragraph 1574 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1617 | V2 | paragraph 1341 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1625 | V1 | paragraph 1582 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1625 | V2 | paragraph 1349 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1626 | V1 | paragraph 1583 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1626 | V2 | paragraph 1350 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1627 | V1 | paragraph 1584 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1627 | V2 | paragraph 1351 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1628 | V1 | paragraph 1585 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1628 | V2 | paragraph 1352 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1629 | V1 | paragraph 1586 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1629 | V2 | paragraph 1353 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1630 | V1 | paragraph 1587 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1630 | V2 | paragraph 1354 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1642 | V1 | paragraph 1599 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1642 | V2 | paragraph 1366 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1643 | V1 | paragraph 1600 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1643 | V2 | paragraph 1367 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1644 | V1 | paragraph 1601 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1644 | V2 | paragraph 1368 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1645 | V1 | paragraph 1602 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1645 | V2 | paragraph 1369 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1646 | V1 | paragraph 1603 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1646 | V2 | paragraph 1370 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1647 | V1 | paragraph 1604 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1647 | V2 | paragraph 1371 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1648 | V1 | paragraph 1605 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1648 | V2 | paragraph 1372 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1658 | V1 | paragraph 1615 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1658 | V2 | paragraph 1382 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1659 | V1 | paragraph 1616 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1659 | V2 | paragraph 1383 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1660 | V1 | paragraph 1617 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1660 | V2 | paragraph 1384 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1661 | V1 | paragraph 1618 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1661 | V2 | paragraph 1385 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1662 | V1 | paragraph 1619 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1662 | V2 | paragraph 1386 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1663 | V1 | paragraph 1620 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1663 | V2 | paragraph 1387 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1664 | V1 | paragraph 1621 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1664 | V2 | paragraph 1388 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1720 | V1 | paragraph 1677 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1720 | V2 | paragraph 1444 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1721 | V1 | paragraph 1678 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1721 | V2 | paragraph 1445 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1722 | V1 | paragraph 1679 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1722 | V2 | paragraph 1446 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1723 | V1 | paragraph 1680 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1723 | V2 | paragraph 1447 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1737 | V1 | paragraph 1694 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1737 | V2 | paragraph 1461 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1738 | V1 | paragraph 1695 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1738 | V2 | paragraph 1462 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1739 | V1 | paragraph 1696 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1739 | V2 | paragraph 1463 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1740 | V1 | paragraph 1697 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1740 | V2 | paragraph 1464 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1741 | V1 | paragraph 1698 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1741 | V2 | paragraph 1465 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1742 | V1 | paragraph 1699 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1742 | V2 | paragraph 1466 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1756 | V1 | paragraph 1713 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1756 | V2 | paragraph 1480 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1757 | V1 | paragraph 1714 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1757 | V2 | paragraph 1481 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1758 | V1 | paragraph 1715 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1758 | V2 | paragraph 1482 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1759 | V1 | paragraph 1716 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1759 | V2 | paragraph 1483 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1869 | V1 | paragraph 1825 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1869 | V2 | paragraph 1593 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1870 | V1 | paragraph 1826 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1870 | V2 | paragraph 1594 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1871 | V1 | paragraph 1827 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1871 | V2 | paragraph 1595 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1872 | V1 | paragraph 1828 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1872 | V2 | paragraph 1596 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1873 | V1 | paragraph 1829 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1873 | V2 | paragraph 1597 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1874 | V1 | paragraph 1830 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1874 | V2 | paragraph 1598 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1887 | V1 | paragraph 1843 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1887 | V2 | paragraph 1611 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1888 | V1 | paragraph 1844 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1888 | V2 | paragraph 1612 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1889 | V1 | paragraph 1845 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1889 | V2 | paragraph 1613 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1890 | V1 | paragraph 1846 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1890 | V2 | paragraph 1614 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1905 | V1 | paragraph 1861 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1905 | V2 | paragraph 1629 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1906 | V1 | paragraph 1862 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1906 | V2 | paragraph 1630 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1918 | V1 | paragraph 1874 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1918 | V2 | paragraph 1642 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1919 | V1 | paragraph 1875 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1919 | V2 | paragraph 1643 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1920 | V1 | paragraph 1876 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1920 | V2 | paragraph 1644 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1921 | V1 | paragraph 1877 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1921 | V2 | paragraph 1645 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1922 | V1 | paragraph 1878 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1922 | V2 | paragraph 1646 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1923 | V1 | paragraph 1879 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1923 | V2 | paragraph 1647 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1948 | V1 | paragraph 1904 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1948 | V2 | paragraph 1672 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1949 | V1 | paragraph 1905 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1949 | V2 | paragraph 1673 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1950 | V1 | paragraph 1906 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1950 | V2 | paragraph 1674 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1951 | V1 | paragraph 1907 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1951 | V2 | paragraph 1675 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1964 | V1 | paragraph 1920 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1964 | V2 | paragraph 1688 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1965 | V1 | paragraph 1921 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1965 | V2 | paragraph 1689 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1966 | V1 | paragraph 1922 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1966 | V2 | paragraph 1690 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1967 | V1 | paragraph 1923 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1967 | V2 | paragraph 1691 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1980 | V1 | paragraph 1936 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1980 | V2 | paragraph 1704 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1981 | V1 | paragraph 1937 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1981 | V2 | paragraph 1705 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1982 | V1 | paragraph 1938 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1982 | V2 | paragraph 1706 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1983 | V1 | paragraph 1939 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1983 | V2 | paragraph 1707 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1996 | V1 | paragraph 1952 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1996 | V2 | paragraph 1720 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1997 | V1 | paragraph 1953 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1997 | V2 | paragraph 1721 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1998 | V1 | paragraph 1954 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1998 | V2 | paragraph 1722 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1999 | V1 | paragraph 1955 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 1999 | V2 | paragraph 1723 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2026 | V1 | paragraph 1982 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2026 | V2 | paragraph 1750 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2027 | V1 | paragraph 1983 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2027 | V2 | paragraph 1751 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2028 | V1 | paragraph 1984 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2028 | V2 | paragraph 1752 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2029 | V1 | paragraph 1985 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2029 | V2 | paragraph 1753 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2030 | V1 | paragraph 1986 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2030 | V2 | paragraph 1754 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2031 | V1 | paragraph 1987 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2031 | V2 | paragraph 1755 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2045 | V1 | paragraph 2001 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2045 | V2 | paragraph 1769 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2046 | V1 | paragraph 2002 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2046 | V2 | paragraph 1770 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2047 | V1 | paragraph 2003 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2047 | V2 | paragraph 1771 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2048 | V1 | paragraph 2004 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2048 | V2 | paragraph 1772 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2062 | V1 | paragraph 2018 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2062 | V2 | paragraph 1786 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2063 | V1 | paragraph 2019 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2063 | V2 | paragraph 1787 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2064 | V1 | paragraph 2020 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2064 | V2 | paragraph 1788 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2065 | V1 | paragraph 2021 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2065 | V2 | paragraph 1789 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2079 | V1 | paragraph 2035 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2079 | V2 | paragraph 1803 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2080 | V1 | paragraph 2036 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2080 | V2 | paragraph 1804 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2081 | V1 | paragraph 2037 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2081 | V2 | paragraph 1805 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2082 | V1 | paragraph 2038 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2082 | V2 | paragraph 1806 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2124 | V1 | paragraph 2080 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2124 | V2 | paragraph 1848 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2125 | V1 | paragraph 2081 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2125 | V2 | paragraph 1849 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2126 | V1 | paragraph 2082 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2126 | V2 | paragraph 1850 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2127 | V1 | paragraph 2083 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2127 | V2 | paragraph 1851 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2183 | V1 | paragraph 2132 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2183 | V2 | paragraph 1903 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2184 | V1 | paragraph 2133 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2184 | V2 | paragraph 1904 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2185 | V1 | paragraph 2134 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2185 | V2 | paragraph 1905 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2186 | V1 | paragraph 2135 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2186 | V2 | paragraph 1906 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2187 | V1 | paragraph 2136 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2187 | V2 | paragraph 1907 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2188 | V1 | paragraph 2137 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2188 | V2 | paragraph 1908 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2190 | V1 | paragraph 2138 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V1 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2196 | V2 | paragraph 1909 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V2 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2201 | V1 | paragraph 2146 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2201 | V2 | paragraph 1915 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2202 | V1 | paragraph 2147 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2202 | V2 | paragraph 1916 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2203 | V1 | paragraph 2148 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2203 | V2 | paragraph 1917 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2204 | V1 | paragraph 2149 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2204 | V2 | paragraph 1918 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2205 | V1 | paragraph 2150 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2205 | V2 | paragraph 1919 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2206 | V1 | paragraph 2151 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2206 | V2 | paragraph 1920 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2208 | V1 | paragraph 2152 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V1 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2214 | V2 | paragraph 1921 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V2 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2219 | V1 | paragraph 2159 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2219 | V2 | paragraph 1927 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2220 | V1 | paragraph 2160 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2220 | V2 | paragraph 1928 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2221 | V1 | paragraph 2161 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2221 | V2 | paragraph 1929 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2222 | V1 | paragraph 2162 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2222 | V2 | paragraph 1930 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2225 | V1 | paragraph 2163 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V1 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2231 | V2 | paragraph 1931 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V2 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2237 | V1 | paragraph 2171 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2237 | V2 | paragraph 1939 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2238 | V1 | paragraph 2172 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2238 | V2 | paragraph 1940 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2239 | V1 | paragraph 2173 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2239 | V2 | paragraph 1941 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2240 | V1 | paragraph 2174 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2240 | V2 | paragraph 1942 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2241 | V1 | paragraph 2175 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2241 | V2 | paragraph 1943 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2242 | V1 | paragraph 2176 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2242 | V2 | paragraph 1944 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2244 | V1 | paragraph 2177 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V1 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2246 | V2 | paragraph 1945 (table/cell paragraph; XML ancestor path tbl/tr/tc) | موجودة في V2 فقط | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2356 | V1 | paragraph 2193 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2356 | V2 | paragraph 2053 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2357 | V1 | paragraph 2194 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2357 | V2 | paragraph 2054 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2358 | V1 | paragraph 2195 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2358 | V2 | paragraph 2055 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2359 | V1 | paragraph 2196 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2359 | V2 | paragraph 2056 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2360 | V1 | paragraph 2197 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2360 | V2 | paragraph 2057 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2375 | V1 | paragraph 2208 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2375 | V2 | paragraph 2064 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2376 | V1 | paragraph 2209 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2376 | V2 | paragraph 2065 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2377 | V1 | paragraph 2210 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2377 | V2 | paragraph 2066 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2378 | V1 | paragraph 2211 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2378 | V2 | paragraph 2067 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2379 | V1 | paragraph 2212 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2379 | V2 | paragraph 2068 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2391 | V1 | paragraph 2220 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2391 | V2 | paragraph 2076 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2392 | V1 | paragraph 2221 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2392 | V2 | paragraph 2077 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2393 | V1 | paragraph 2222 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2393 | V2 | paragraph 2078 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2394 | V1 | paragraph 2223 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2394 | V2 | paragraph 2079 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2395 | V1 | paragraph 2224 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2395 | V2 | paragraph 2080 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2405 | V1 | paragraph 2232 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2405 | V2 | paragraph 2087 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2406 | V1 | paragraph 2233 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2406 | V2 | paragraph 2088 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2407 | V1 | paragraph 2234 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2407 | V2 | paragraph 2089 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2408 | V1 | paragraph 2235 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2408 | V2 | paragraph 2090 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2409 | V1 | paragraph 2236 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2409 | V2 | paragraph 2091 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2472 | V1 | paragraph 2250 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2472 | V2 | paragraph 2153 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2473 | V1 | paragraph 2251 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2473 | V2 | paragraph 2154 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2474 | V1 | paragraph 2252 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2474 | V2 | paragraph 2155 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2475 | V1 | paragraph 2253 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2475 | V2 | paragraph 2156 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2476 | V1 | paragraph 2254 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2476 | V2 | paragraph 2157 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2484 | V1 | paragraph 2262 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2484 | V2 | paragraph 2165 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2485 | V1 | paragraph 2263 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2485 | V2 | paragraph 2166 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2486 | V1 | paragraph 2264 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2486 | V2 | paragraph 2167 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2487 | V1 | paragraph 2265 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2487 | V2 | paragraph 2168 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2488 | V1 | paragraph 2266 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2488 | V2 | paragraph 2169 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2495 | V1 | paragraph 2273 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2495 | V2 | paragraph 2176 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2496 | V1 | paragraph 2274 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2496 | V2 | paragraph 2177 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2497 | V1 | paragraph 2275 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2497 | V2 | paragraph 2178 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2498 | V1 | paragraph 2276 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2498 | V2 | paragraph 2179 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2499 | V1 | paragraph 2277 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2499 | V2 | paragraph 2180 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2507 | V1 | paragraph 2283 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2507 | V2 | paragraph 2187 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2508 | V1 | paragraph 2284 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2508 | V2 | paragraph 2188 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2509 | V1 | paragraph 2285 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2509 | V2 | paragraph 2189 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2510 | V1 | paragraph 2286 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2510 | V2 | paragraph 2190 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2511 | V1 | paragraph 2287 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2511 | V2 | paragraph 2191 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2593 | V1 | paragraph 2299 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2593 | V2 | paragraph 2266 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2594 | V1 | paragraph 2300 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2594 | V2 | paragraph 2267 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2595 | V1 | paragraph 2301 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2595 | V2 | paragraph 2268 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2596 | V1 | paragraph 2302 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2596 | V2 | paragraph 2269 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2597 | V1 | paragraph 2303 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2597 | V2 | paragraph 2270 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2614 | V1 | paragraph 2314 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2614 | V2 | paragraph 2278 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2615 | V1 | paragraph 2315 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2615 | V2 | paragraph 2279 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2616 | V1 | paragraph 2316 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2616 | V2 | paragraph 2280 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2617 | V1 | paragraph 2317 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2617 | V2 | paragraph 2281 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2618 | V1 | paragraph 2318 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2618 | V2 | paragraph 2282 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2639 | V1 | paragraph 2333 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2639 | V2 | paragraph 2290 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2640 | V1 | paragraph 2334 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2640 | V2 | paragraph 2291 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2641 | V1 | paragraph 2335 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2641 | V2 | paragraph 2292 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2642 | V1 | paragraph 2336 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2642 | V2 | paragraph 2293 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2643 | V1 | paragraph 2337 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2643 | V2 | paragraph 2294 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2644 | V1 | paragraph 2338 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2644 | V2 | paragraph 2295 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2645 | V1 | paragraph 2339 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2645 | V2 | paragraph 2296 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2662 | V1 | paragraph 2350 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2662 | V2 | paragraph 2304 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2663 | V1 | paragraph 2351 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2663 | V2 | paragraph 2305 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2664 | V1 | paragraph 2352 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2664 | V2 | paragraph 2306 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2665 | V1 | paragraph 2353 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2665 | V2 | paragraph 2307 (table/cell paragraph; XML ancestor path tbl/tr/tc) | متطابق بعد التطبيع | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2666 | V1 | paragraph 2354 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |
| 2666 | V2 | paragraph 2308 (table/cell paragraph; XML ancestor path tbl/tr/tc) | النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي | الموضع غير قابل للاسترجاع مباشرة من استخراج Word |

## توصية
اعتبار أعداد الفئات قابلة لإعادة الجمع من السجل التفصيلي، لكن أسباب الفرق وتكافؤ المادة ليست محسومة. صنفنا النص المطابق في موضع مختلف كمرشح موضع للمراجعة، لا كإعادة ترتيب مؤكدة. يجب فحص السياق وفروق الحواشي يدويًا قبل قرار النسخة المرجعية.
