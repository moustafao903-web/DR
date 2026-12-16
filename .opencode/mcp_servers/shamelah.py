import os, pyarabic.araby as ar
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
    return "\n---\n".join(out) if out else f"لم يُعثر على ({query}) في ملفات الشاملة المحلية"

if __name__ == "__main__": mcp.run()
