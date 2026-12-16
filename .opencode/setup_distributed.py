import json, os

base = os.getcwd().replace("\\", "/")
py_exe = f"{base}/.venv/Scripts/python.exe"

servers = {
    "turath_server": "turath.py",
    "shamelah_server": "shamelah.py",
    "diwan_editions_server": "editions.py",
    "arabic_nlp_server": "nlp.py",
    "evidence_registry_server": "registry.py",
    "office_docx_server": "docx_tool.py"
}

mcp_cfg = {
    name: {
        "type": "local",
        "command": [py_exe, f"{base}/.opencode/mcp_servers/{script}"],
        "enabled": True
    }
    for name, script in servers.items()
}

with open("opencode.json", "w", encoding="utf-8") as f:
    json.dump({"$schema": "https://opencode.ai", "mcp": mcp_cfg}, f, indent=2, ensure_ascii=False)

# 1. خادم تراث (turath.py)
with open(".opencode/mcp_servers/turath.py", "w", encoding="utf-8") as f:
    f.write('''import httpx
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("turath_server")

@mcp.tool()def search_turath_io(query: str) -> str:
    """البحث المباشر في خزانة تراث (turath.io) واستخراج الكتاب والمؤلف والجزء والصفحة."""
    try:
        r = httpx.get("https://turath.io", params={"q": query, "ver": 3}, timeout=12.0)
        if r.status_code == 200:
            items = r.json().get("data", [])[:6]
            return "\\n---\\n".join([f"الكتاب: {x.get('book_name','')} | المؤلف: {x.get('author_name','')} | ص: {x.get('page','')}\\n{x.get('text','')[:280]}" for x in items]) or "لا نتائج في تراث"
    except Exception as e:
        return f"خطأ اتصال تراث: {e}"
    return "لا نتائج"

if __name__ == "__main__": mcp.run()
''')

# 2. خادم الشاملة والمراجع المحلية (shamelah.py)
with open(".opencode/mcp_servers/shamelah.py", "w", encoding="utf-8") as f:
    f.write('''import os, pyarabic.araby as ar
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("shamelah_server")
SEARCH_DIRS = [r"F:/DR"]

@mcp.tool()
def search_shamelah_and_texts(query: str) -> str:
    """البحث المجرد من التشكيل في نصوص الشاملة والمصادر التراثية المخزنة محلياً."""
    cq = ar.strip_tashkeel(query).strip()
    out = []
    for d in SEARCH_DIRS:
        for root, _, files in os.walk(d):
            if any(x in root for x in [".venv", ".git", "node_modules"]): continue
            for fn in files:
                if fn.endswith((".txt", ".md")):
                    p = os.path.join(root, fn)
                    try:
                        txt = open(p, encoding="utf-8", errors="ignore").read()
                        st = ar.strip_tashkeel(txt)
                        if cq in st:
                            i = st.find(cq)
                            out.append(f"[{fn}]: {txt[max(0,i-100):min(len(txt),i+220)]}")
                    except Exception: pass
                if len(out) >= 6: break
    return "\\n---\\n".join(out) if out else f"لم يُعثر على ({query}) في ملفات الشاملة المحلية"

if __name__ == "__main__": mcp.run()
''')

# 3. خادم الطبعات المعتمدة (editions.py)
with open(".opencode/mcp_servers/editions.py", "w", encoding="utf-8") as f:
    f.write('''import os, docx, pyarabic.araby as ar
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("diwan_editions_server")

@mcp.tool()
def verify_approved_edition(verse: str) -> str:
    """فحص الشاهد في طبعتي نعيم زرزور وعبد العزيز كرم وحظر طبعة شتيوي أو الإحالات الرقمية."""
    cq = ar.strip_tashkeel(verse).strip()[:25]
    hits = []
    for root, _, files in os.walk(r"F:/DR"):
        if ".venv" in root or ".git" in root: continue
        for fn in files:
            if any(k in fn for k in ["زرزور", "كرم", "ديوان", "طبعات", "تحقيق", "G4"]) and fn.endswith((".docx", ".md", ".json")):
                p = os.path.join(root, fn)
                try:
                    content = "\\n".join([x.text for x in docx.Document(p).paragraphs]) if fn.endswith(".docx") else open(p, encoding="utf-8", errors="ignore").read()
                    if cq in ar.strip_tashkeel(content):
                        hits.append(f"مصدر معتمد ({fn}): مطابق للشاهد")
                except Exception: pass
    return "\\n".join(hits) if hits else "يحتاج مطابقة يدوية في طبعتي نعيم زرزور أو عبد العزيز كرم (يُمنع ذكر شتيوي)"

if __name__ == "__main__": mcp.run()
''')

# 4. خادم المعالجة اللغوية العربية (nlp.py)
with open(".opencode/mcp_servers/nlp.py", "w", encoding="utf-8") as f:
    f.write('''import pyarabic.araby as ar
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("arabic_nlp_server")

@mcp.tool()
def normalize_and_analyze_arabic(text: str) -> str:
    """تجريد النص من التشكيل وتوحيد الهمزات وإحصاء الكلمات لاستخراج القرائن اللغوية."""
    clean = ar.strip_tashkeel(text)
    words = ar.tokenize(clean)
    return f"النص المجرد: {clean}\\nعدد الكلمات: {len(words)}"

if __name__ == "__main__": mcp.run()
''')

# 5. خادم سجل الشواهد والإحصاء (registry.py)
with open(".opencode/mcp_servers/registry.py", "w", encoding="utf-8") as f:
    f.write('''import os, json, openpyxl
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("evidence_registry_server")

@mcp.tool()
def inspect_evidence_id(evd_id: str) -> str:
    """البحث عن معرف الشاهد (مثل EVD-0019) في جميع قواعد JSON و Excel لحل التعارض العددي."""
    res = []
    for root, _, files in os.walk(r"F:/DR"):
        if ".venv" in root or ".git" in root: continue
        for fn in files:
            p = os.path.join(root, fn)
            if fn.endswith(".json"):
                try:
                    txt = open(p, encoding="utf-8", errors="ignore").read()
                    if evd_id in txt:
                        idx = txt.find(evd_id)
                        res.append(f"[JSON: {fn}] {txt[max(0,idx-50):min(len(txt),idx+350)]}")
                except Exception: pass
            elif fn.endswith(".xlsx") and not fn.startswith("~$"):
                try:
                    wb = openpyxl.load_workbook(p, read_only=True)
                    for sheet in wb.sheetnames:
                        for row in wb[sheet].iter_rows(values_only=True):
                            row_str = " | ".join([str(c) for c in row if c is not None])
                            if evd_id in row_str:
                                res.append(f"[XLSX: {fn} -> {sheet}] {row_str[:300]}")
                except Exception: pass
    return "\\n---\\n".join(res[:8]) if res else f"لم يُعثر على {evd_id}"

if __name__ == "__main__": mcp.run()
''')

# 6. خادم فحص وإخراج الوورد والحواشي XML (docx_tool.py)
with open(".opencode/mcp_servers/docx_tool.py", "w", encoding="utf-8") as f:
    f.write('''import zipfile, xml.etree.ElementTree as ET
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("office_docx_server")

@mcp.tool()
def audit_docx_footnotes(docx_path: str) -> str:
    """فحص بنية XML لملف Word واستخراج عدد الحواشي السفلية الحقيقية ومطابقتها."""
    try:
        with zipfile.ZipFile(docx_path, 'r') as z:
            names = z.namelist()
            if 'word/footnotes.xml' not in names:
                return "تحذير: الملف لا يحتوي على حواشٍ سفلية حقيقية (word/footnotes.xml مفقود)!"
            xml_data = z.read('word/footnotes.xml')
            root = ET.fromstring(xml_data)
            notes = [elem for elem in root.iter() if elem.tag.endswith('footnote')]
            return f"بنية XML سليمة. عدد الحواشي السفلية الفعلية المسجلة: {max(0, len(notes)-2)}"
    except Exception as e:
        return f"خطأ فحص الوورد: {e}"

if __name__ == "__main__": mcp.run()
''')

print("SUCCESS: 6 Specialized MCP Servers Created & Protocol Configured!")
