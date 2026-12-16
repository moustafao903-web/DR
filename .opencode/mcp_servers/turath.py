import httpx
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("turath_server")

@mcp.tool()def search_turath_io(query: str) -> str:
    """البحث المباشر في خزانة تراث (turath.io) واستخراج الكتاب والمؤلف والجزء والصفحة."""
    try:
        r = httpx.get("https://turath.io", params={"q": query, "ver": 3}, timeout=12.0)
        if r.status_code == 200:
            items = r.json().get("data", [])[:6]
            return "\n---\n".join([f"الكتاب: {x.get('book_name','')} | المؤلف: {x.get('author_name','')} | ص: {x.get('page','')}\n{x.get('text','')[:280]}" for x in items]) or "لا نتائج في تراث"
    except Exception as e:
        return f"خطأ اتصال تراث: {e}"
    return "لا نتائج"

if __name__ == "__main__": mcp.run()
