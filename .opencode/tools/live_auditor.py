import os, sys, json, docx, httpx, zipfile, xml.etree.ElementTree as ET
import pyarabic.araby as ar

BASE_DIR = r"F:/DR"

def audit_anything(query: str):
    q = query.strip()
    if not q: return
    print("\n" + "="*60)
    print(f"🔍 جاري الفحص الشامل لـ: {q}")
    print("="*60)

    # 1. إذا كان المدخل ملف وورد (.docx) -> يفحص الحواشي السفلية XML
    if q.lower().endswith(".docx") and os.path.exists(q):
        try:
            with zipfile.ZipFile(q, 'r') as z:
                if 'word/footnotes.xml' in z.namelist():
                    root = ET.fromstring(z.read('word/footnotes.xml'))
                    notes = [e for e in root.iter() if e.tag.endswith('footnote')]
                    print(f"✅ [فحص XML]: الملف سليم ويحتوي على {max(0, len(notes)-2)} حاشية سفلية حقيقية.")
                    for n in notes[2:12]:
                        txt = "".join(n.itertext()).strip()
                        if txt: print(f"   - حاشية ({n.attrib.get('{http://openxmlformats.org}id','')}): {txt[:120]}")
                else:
                    print("⚠️ [فحص XML]: لا توجد حواشٍ سفلية حقيقية في هذا الملف!")
        except Exception as e:
            print(f"❌ خطأ في فحص الوورد: {e}")
        return

    # 2. البحث في قواعد الشواهد والطبعات المعتمدة وملفات الأطروحة المحلية
    cq = ar.strip_tashkeel(q)
    local_hits = []
    for root_dir, _, files in os.walk(BASE_DIR):
        if any(x in root_dir for x in [".venv", ".git", "node_modules"]): continue
        for fn in files:
                       rel = os.path.relpath(p, BASE_DIR)
            try:
                if fn.endswith((".json", ".md", ".txt", ".csv")):
                    txt = open(p, encoding="utf-8", errors="ignore").read()
                    st = ar.strip_tashkeel(txt)
                    if cq in st:
                        idx = st.find(cq)
                        local_hits.append(f"📂 [{rel}]:\n   {txt[max(0,idx-90):min(len(txt),idx+220)].strip()}")
                elif fn.endswith(".docx") and not fn.startswith("~$"):
                    doc = docx.Document(p)
                    for i, para in enumerate(doc.paragraphs):
                        if cq in ar.strip_tashkeel(para.text):
                            local_hits.append(f"📄 [{rel} - فقرة {i}]:\n   {para.text[:220].strip()}")
            except Exception: pass
            if len(local_hits) >= 6: break

    print(f"\n📌 [نتائج المستودع والطبعات المعتمدة ({len(local_hits)})]:")
    for h in local_hits:
        if "شتيوي" in h:
            print("   🚫 تنبيه: هذا السجل يذكر طبعة شتيوي (محظورة التوثيق).")
        print(h)

    # 3. البحث المباشر في خزانة تراث (turath.io) إذا كان النص عربياً وليس مجرد كود EVD
    if not q.upper().startswith("EVD-"):
        print("\n🌐 [نتائج خزانة تراث المباشرة (turath.io)]:")
        try:
            r = httpx.get("https://turath.io", params={"q": q, "ver": 3}, timeout=10.0)
            if r.status_code == 200:
                items = r.json().get("data", [])[:4]
                if items:
                    for it in items:
                        print(f"   📖 {it.get('book_name','')} ({it.get('author_name','')}) - ص {it.get('page','')}: {it.get('text','')[:180].strip()}...")
                else:
                    print("   — لا توجد نتائج مطابقة حرفياً في تراث.")
        except Exception as e:
            print(f"   — تعذر الاتصال المباشر بتراث: {e}")

if __name__ == "__main__":
    print(">>> [Bash 1 - محطة الفحص والتخريج التراثي الشاملة] جاهزة الآن!")
    print(">>> اكتب أي رقم شاهد (مثل EVD-0019) أو شطر بيت أو نص حاشية أو مسار ملف .docx واضغط Enter:")
    while True:
        try:
            inp = input("\n[فحص] > ")
            if inp.lower() in ("exit", "quit"): break
            audit_anything(inp)
        except KeyboardInterrupt:
            break
