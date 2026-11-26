@mcp.tool()
def search_turath_online(query: str) -> str:
    """البحث عبر الإنترنت في آلاف الكتب التراثية والأدبية والدواوين في منصة تراث (turath.io)"""
    try:
        url = "https://turath.io"
        params = {"q": query, "ver": "3"}
        with httpx.Client(headers=HEADERS, timeout=20.0, follow_redirects=True) as client:
            resp = client.get(url, params=params)
            resp.raise_for_status()
            data = resp.json()
            results = data.get("data", [])[:10]
            if not results:
                return "لا توجد نتائج مطابقة في تراث."
            out = []
            for r in results:
                b_id = r.get("book_id")
                page = r.get("page")
                snippet = r.get("text", "").replace("<em>", "«").replace("</em>", "»")
                out.append(f"[تراث] معرف الكتاب: {b_id} | الصفحة: {page}\nالنص: {snippet}")
            return "\n\n---\n\n".join(out)
    except Exception as e:
        return f"خطأ أثناء البحث في تراث: {str(e)}"
