import zipfile, xml.etree.ElementTree as ET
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
