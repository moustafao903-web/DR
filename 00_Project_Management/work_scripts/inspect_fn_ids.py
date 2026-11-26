import zipfile
from lxml import etree as ET

XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}

docx_path = r"F:\DR\01_Thesis\الخطة والاطروحه كامله.docx"
with zipfile.ZipFile(docx_path) as z:
    fn_tree = ET.fromstring(z.read("word/footnotes.xml"))

all_fns = fn_tree.xpath(".//w:footnote", namespaces=NS)
for fn in all_fns:
    fn_id = fn.get(f"{{{XMLNS}}}id")
    fn_type = fn.get(f"{{{XMLNS}}}type")
    body = "".join(fn.itertext()).strip()
    if fn_id in ("0", "1", "292"):
        print(f"FN ID={fn_id}, type={fn_type}, text={repr(body[:200])}")
