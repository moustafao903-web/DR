import zipfile, re
from lxml import etree as ET
import openpyxl

XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}

docx_path = r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\الخطة والاطروحه كامله.docx"

with zipfile.ZipFile(docx_path) as z:
    doc_tree = ET.fromstring(z.read("word/document.xml"))
    fn_tree = ET.fromstring(z.read("word/footnotes.xml"))

fn_dict = {}
for fn in fn_tree.xpath(".//w:footnote", namespaces=NS):
    fn_id = fn.get(f"{{{XMLNS}}}id")
    body = "".join(fn.itertext()).strip()
    fn_dict[fn_id] = body

paras_xml = doc_tree.xpath(".//w:body/w:p", namespaces=NS)

ch3_paras = []
start_idx = 689
end_idx = 897

for idx in range(start_idx, end_idx):
    p = paras_xml[idx]
    text = "".join(p.itertext()).strip()
    refs = [r.get(f"{{{XMLNS}}}id") for r in p.xpath(".//w:footnoteReference", namespaces=NS)]
    ch3_paras.append({
        "idx": idx,
        "text": text,
        "refs": refs,
        "fns": [fn_dict.get(r, "") for r in refs]
    })

print(f"Total paragraphs in Chapter 3: {len(ch3_paras)}")

for p in ch3_paras:
    t = p["text"]
    if any(k in t for k in ["المطلب الأول", "المطلب الثاني", "المطلب الثالث", "المطلب الرابع", "تمهيد"]):
        print("Idx " + str(p["idx"]) + ": " + t[:100])
