import json
from pathlib import Path

root = Path(r"F:\DR")
data = json.loads((root/"02_Text_and_Witnesses"/"master_data.json").read_text(encoding="utf-8"))
terms = ["الملك", "الضعيف", "العفو", "الحلم", "القوة", "الناس موتى", "العلم", "الفقر", "الغنى", "الدنيا", "الدهر", "الزمان", "العدل", "الظلم", "الهوى", "الهدى"]

for item in data:
    text = str(item.get("النص الأصلي",""))
    if "..." in text or "»" in text or "ـ" in text:
        pass
    if any(t in text for t in terms) and ("شاهد شعري" in str(item.get("نوع","")) or "بيت" in text):
        print({
            k:item.get(k) for k in ("Evidence_ID","النص الأصلي","الفصل","المبحث","موضع","رقم_الحاشية","موضع_دليل","الوجود")
            if k in item
        })
