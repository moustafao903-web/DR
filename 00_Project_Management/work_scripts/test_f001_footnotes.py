import zipfile
from lxml import etree as ET
from collections import Counter

docx_path = r"F:\DR\01_Thesis\الخطة والاطروحه كامله.docx"
XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}

with zipfile.ZipFile(docx_path) as z:
    doc_tree = ET.fromstring(z.read("word/document.xml"))
    fn_tree = ET.fromstring(z.read("word/footnotes.xml"))

# Footnote references in document.xml
all_refs = doc_tree.xpath(".//w:footnoteReference", namespaces=NS)
del_refs = [r for r in all_refs if r.xpath("ancestor::w:del", namespaces=NS)]
active_refs = [r for r in all_refs if not r.xpath("ancestor::w:del", namespaces=NS)]

ref_ids_all = [r.get(f"{{{XMLNS}}}id") for r in all_refs]
ref_ids_active = [r.get(f"{{{XMLNS}}}id") for r in active_refs]

print(f"Total w:footnoteReference in document.xml: {len(all_refs)}")
print(f"Deleted refs in document.xml: {len(del_refs)}")
print(f"Active refs in document.xml: {len(active_refs)}")

# Footnote elements in footnotes.xml
all_fns = fn_tree.xpath(".//w:footnote", namespaces=NS)
fn_dict = {}
for fn in all_fns:
    fn_id = fn.get(f"{{{XMLNS}}}id")
    fn_type = fn.get(f"{{{XMLNS}}}type")
    txt = "".join(fn.itertext()).strip()
    fn_dict[fn_id] = {"type": fn_type, "text": txt}

print(f"Total w:footnote elements in footnotes.xml: {len(all_fns)}")
types = Counter(fn["type"] for fn in fn_dict.values())
print(f"Footnote types in footnotes.xml: {types}")

regular_fns = {k: v for k, v in fn_dict.items() if v["type"] not in ["separator", "continuationSeparator"]}
print(f"Regular footnotes (excluding separator/continuation): {len(regular_fns)}")

active_ref_set = set(ref_ids_active)
reg_fn_set = set(regular_fns.keys())

missing_in_fns = active_ref_set - reg_fn_set
uncalled_fns = reg_fn_set - active_ref_set

print(f"Refs without body: {len(missing_in_fns)} -> {missing_in_fns}")
print(f"Bodies without ref: {len(uncalled_fns)} -> {uncalled_fns}")
for fid in sorted(uncalled_fns, key=lambda x: int(x) if x.isdigit() else 999999):
    print(f"  Uncalled FN ID {fid}: {regular_fns[fid]['text'][:100]}")

# Also check duplicates in ref_ids_active
ref_counts = Counter(ref_ids_active)
dups = {k: v for k, v in ref_counts.items() if v > 1}
print(f"Duplicate references calling same FN ID: {len(dups)} -> {dups}")
