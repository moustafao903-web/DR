import zipfile
from lxml import etree as ET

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

with open(r"F:\DR\00_Project_Management\work_scripts\ch3_pilot_dump.txt", "w", encoding="utf-8") as out:
    for i in range(706, 771):
        p = paras_xml[i]
        t = "".join(p.itertext()).strip()
        refs = [r.get(f"{{{XMLNS}}}id") for r in p.xpath(".//w:footnoteReference", namespaces=NS)]
        fn_texts = [f"[FN {r}: {fn_dict.get(r, '')}]" for r in refs]
        if t:
            out.write(f"P{i}: {t}\n")
            if fn_texts:
                out.write("   -> " + " ".join(fn_texts) + "\n")
            out.write("-" * 50 + "\n")

print("Dumped 706-770 successfully to ch3_pilot_dump.txt")
