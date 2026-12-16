import os, json, openpyxl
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
    return "\n---\n".join(res[:8]) if res else f"لم يُعثر على {evd_id}"

if __name__ == "__main__": mcp.run()
