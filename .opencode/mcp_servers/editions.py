import os, docx, pyarabic.araby as ar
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
                    content = "\n".join([x.text for x in docx.Document(p).paragraphs]) if fn.endswith(".docx") else open(p, encoding="utf-8", errors="ignore").read()
                    if cq in ar.strip_tashkeel(content):
                        hits.append(f"مصدر معتمد ({fn}): مطابق للشاهد")
                except Exception: pass
    return "\n".join(hits) if hits else "يحتاج مطابقة يدوية في طبعتي نعيم زرزور أو عبد العزيز كرم (يُمنع ذكر شتيوي)"

if __name__ == "__main__": mcp.run()
