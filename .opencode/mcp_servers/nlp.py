import pyarabic.araby as ar
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("arabic_nlp_server")

@mcp.tool()
def normalize_and_analyze_arabic(text: str) -> str:
    """تجريد النص من التشكيل وتوحيد الهمزات وإحصاء الكلمات لاستخراج القرائن اللغوية."""
    clean = ar.strip_tashkeel(text)
    words = ar.tokenize(clean)
    return f"النص المجرد: {clean}\nعدد الكلمات: {len(words)}"

if __name__ == "__main__": mcp.run()
