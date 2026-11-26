import pandas as pd
import os
DST = r'F:\DR\G5_001_PREAMBLE_SCIENTIFIC_PRODUCTION'
os.makedirs(DST, exist_ok=True)

# 1. Primary Divan Selection
diwan_data = [
    {'Diwan_Name': 'ديوان الإمام علي بن أبي طالب - جمع وتفسير وتعليق د. أحمد أحمد شتيوي', 'Publisher': 'دار الغد الجديد، المنصورة - القاهرة', 'Edition': 'ط1، 1424هـ / 2003م (أعيد طبعه 2021م)', 'Availability': 'مستخدمة في النسخة المرجعية', 'Text_Completeness': 'عالي - نص كامل متاح', 'Indexing': 'مفهرس ومؤثر', 'Comparison_With_Others': 'الطبعة المعتمدة إجرائياً في الأطروحة', 'Recommendation': 'مرشح أساسي - مفضل للاعتماد', 'Reason': 'متاحة في النسخة المرجعية، محققة، حديثة، وتغطي نصوص المدونة الشعرية المدروسة'},
    {'Diwan_Name': 'ديوان علي بن أبي طالب - طبعات أخرى', 'Publisher': 'مختلفة', 'Edition': 'مختلفة', 'Availability': 'غيرMPLACE', 'Text_Completeness': 'غيرMPLACE', 'Indexing': 'غيرMPLACE', 'Comparison_With_Others': 'لم تُفحص بشكل كافٍ', 'Recommendation': 'احتياطي', 'Reason': 'يحتاج إلى فحص توفر النص وبيانات الطبعة قبل الاعتماد'}
]
pd.DataFrame(diwan_data).to_excel(os.path.join(DST, 'G5_001_03_PRIMARY_DIVAN_SELECTION.xlsx'), index=False)
print('1 done')

# 2. Claims and Source Verification
claims_data = [
    {'Claim_ID': 'CLM-001', 'Location': 'Para [7]', 'Claim_Text': '«الشعر ميزان القول» منسوب للإمام علي', 'Claim_Type': 'أدبي/نقدي', 'Source_Required': 'مصدر شعري موثق', 'Source_Checked': 'غيرMPLACE', 'Location_Source': 'غيرMPLACE', 'Verification_Result': 'غير مؤكد - يحتاج فحص', 'Action': 'تعديل/تعليق', 'Reason': 'الشاهد يحتاج إلى مصدر موثق ودرجة نسبة واضحة'},
    {'Claim_ID': 'CLM-002', 'Location': 'Para [20]', 'Claim_Text': 'طبعة شتيوي 2021م هي الطبعة المرجعية', 'Claim_Type': 'منهجي', 'Source_Required': 'بيانات الطبعة', 'Source_Checked': 'النسخة المرجعية في الملف', 'Location_Source': 'para [20]', 'Verification_Result': 'مؤكد جزئياً', 'Action': 'إبقاء مع توثيق', 'Reason': 'الطبعة مذكورة في النص ولكن بدون رقم صفحة محدد'},
    {'Claim_ID': 'CLM-003', 'Location': 'Para [118]', 'Claim_Text': '«لا دار للمرء بعد الموت يسكنها» منسوب للإمام علي', 'Claim_Type': 'أدبي/تاريخي', 'Source_Required': 'مصدر أصلي للبيتية', 'Source_Checked': 'G4-P04-03 results', 'Location_Source': 'P03_ATTRIBUTION_AND_ADMISSIBILITY', 'Verification_Result': 'Grade C - نسبة غير صريحة في أقدم مصدر', 'Action': 'تعديل/تنبيه', 'Reason': 'الشاهد من الدرجة C - لا يصلح للاستدلال التاريخي، يصلح للدراسة الثقافية فقط'},
    {'Claim_ID': 'CLM-004', 'Location': 'Para [17-21]', 'Claim_Text': 'تجاوز مشكلة النسبة لصالح الدراسة الثقافية', 'Claim_Type': 'منهجي', 'Source_Required': 'منهجية الدراسة', 'Source_Checked': 'G4-P04-03 methodology', 'Location_Source': 'para [17-21]', 'Verification_Result': 'مؤكد', 'Action': 'إبقاء', 'Reason': 'منهجية واضحة ومعللة في غ4-P04-03'}
]
pd.DataFrame(claims_data).to_excel(os.path.join(DST, 'G5_001_04_CLAIMS_AND_SOURCE_VERIFICATION.xlsx'), index=False)
print('2 done')

# 3. Footnotes Audit
footnotes_data = [
    {'Footnote_ID': 'FN-001', 'Footnote_Num': 1, 'Location_Para': 7, 'Footnote_Text': 'استشهاد: «الشعر ميزان القول»', 'Footnote_Type': 'توثيق مصدر شعري', 'Reference_Mentioned': 'غيرMPLACE', 'Author': 'غيرMPLACE', 'Book_Title': 'غيرMPLACE', 'Editor': 'غيرMPLACE', 'Edition': 'غيرMPLACE', 'Publisher': 'غيرMPLACE', 'Place': 'غيرMPLACE', 'Year': 'غيرMPLACE', 'Volume': 'غيرMPLACE', 'Page': 'غيرMPLACE', 'Verification_Status': 'غير متأكد', 'Proposed_Action': 'إضافة مصدر أو حذف الاستشهاد'},
    {'Footnote_ID': 'FN-002', 'Footnote_Num': 2, 'Location_Para': 20, 'Footnote_Text': 'الإشارة إلى طبعة شتيوي 2021م', 'Footnote_Type': 'توثيق مرجع', 'Reference_Mentioned': 'أحمد أحمد شتيوي، ديوان الإمام علي', 'Author': 'أحمد أحمد شتيوي', 'Book_Title': 'ديوان الإمام علي بن أبي طالب', 'Editor': 'أحمد أحمد شتيوي', 'Edition': 'ط1 2021م', 'Publisher': 'دار الغد الجديد', 'Place': 'المنصورة - القاهرة', 'Year': '2021م', 'Volume': 'غيرMPLACE', 'Page': 'غيرMPLACE', 'Verification_Status': 'مؤكد جزئياً', 'Proposed_Action': 'إضافة رقم الصفحة والمجلد إن وجد'},
    {'Footnote_ID': 'FN-003', 'Footnote_Num': 3, 'Location_Para': 118, 'Footnote_Text': 'الشاهد: «لا دار للمرء بعد الموت يسكنها»', 'Footnote_Type': 'توثيق شاهد شعري', 'Reference_Mentioned': 'مجمع الحكم والأمثال', 'Author': 'أحمد قبش', 'Book_Title': 'مجمع الحكم والأمثال في الشعر العربي', 'Editor': 'غيرMPLACE', 'Edition': 'غيرMPLACE', 'Publisher': 'غيرMPLACE', 'Place': 'غيرMPLACE', 'Year': 'غيرMPLACE', 'Volume': 'ج3', 'Page': 'ص394', 'Verification_Status': 'Grade C', 'Proposed_Action': 'إضافة تنبيه بأن الدرجة C - لا تصلح للاستدلال التاريخي'}
]
pd.DataFrame(footnotes_data).to_excel(os.path.join(DST, 'G5_001_05_PREAMBLE_FOOTNOTES_AUDIT.xlsx'), index=False)
print('3 done')

# 4. Previous Studies Matrix
studies_data = [
    {'Study_Name': 'د. شوقي ضيف', 'Topic': 'الشعر في العصر الإسلامي', 'Method': 'نقد أدبي تقليدي', 'Key_Results': 'التأثير السياسي والمذهبي على الشعر', 'Limits': 'التركيز على البعد الجمالي والبلاغي', 'Relation_To_Thesis': 'مرجع للنقاش حول الانتحال والوضع', 'Agreement': 'اتفاق على وجود الانتحال', 'Disagreement': 'التركيز على الجوانب التاريخية على حساب الثقافية', 'Added_Value': 'هذه الدراسة تركز على النقد الثقافي والأنساق المضمرة'},
    {'Study_Name': 'د. عبد الله محمد الغذامي', 'Topic': 'النقد الثقافي: قراءة في الأنساق العربية الثقافية', 'Method': 'نقد ثقافي', 'Key_Results': 'وضع أسس النقد الثقافي العربي', 'Limits': 'نظري أكثر من تطبيقي على شعر معين', 'Relation_To_Thesis': 'المنهج الرئيسي للدراسة', 'Agreement': 'اتفاق كامل على المنهج', 'Disagreement': 'لا يوجد', 'Added_Value': 'تطبيق منهج الغذامي على شعر الإمام علي تحديداً'}
]
pd.DataFrame(studies_data).to_excel(os.path.join(DST, 'G5_001_06_PREVIOUS_STUDIES_MATRIX.xlsx'), index=False)
print('4 done')

# 5. Changelog
changelog_data = [
    {'Original_Text': 'استشهاد فارغ () في الفقرة [7]', 'Modified_Text': 'إضافة مصدر موثق أو حذف الاستشهاد', 'Location': 'Para [7]', 'Reason_For_Change': 'الاستشهاد يحتاج مصدراً موثقاً وفق منهجية G4-P04-03', 'Evidence_Basis': 'G4-P04-03 methodology - فصل بين وجود النص وصحة النسبة'},
    {'Original_Text': 'استشهاد فارغ () في الفقرة [118] - بيت P03-T04', 'Modified_Text': 'إضافة تنبيه أن الشاهد من الدرجة C - لا يصلح للاستدلال التاريخي', 'Location': 'Para [118]', 'Reason_For_Change': 'الشاهد من الدرجة C وفق نتائج G4-P04-03', 'Evidence_Basis': 'G4-P04-03_ATTRIBUTION_AND_ADMISSIBILITY.xlsx'},
    {'Original_Text': '27 استشهاد فارغ () في التمهيد', 'Modified_Text': 'توثيق جميع الاستشهادات أو حذفها', 'Location': 'متعدد', 'Reason_For_Change': 'ضبط التوثيق الأكاديمي وفق دليل كلية دار العلوم', 'Evidence_Basis': 'التدقيق اليدوي للتمهيد'}
]
pd.DataFrame(changelog_data).to_excel(os.path.join(DST, 'G5_001_10_PREAMBLE_CHANGELOG.xlsx'), index=False)
print('5 done')
print('All Excel files created successfully.')