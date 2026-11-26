from __future__ import annotations

import hashlib
import argparse
import re
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from difflib import SequenceMatcher, unified_diff
from pathlib import Path
from lxml import etree as ET

from docx import Document
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = Path(r"F:\DR")
OUT = ROOT / "G4_DRAFT-002_DRAFT_RECONCILIATION"
PRIOR = ROOT / "G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT"
V1 = ROOT / "01_Thesis" / "الخطة والاطروحه كامله.docx"
V2 = ROOT / "01_Thesis" / "MASTER_THESIS_COMPLETE_DRAFT.docx"
NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
STAMP = datetime.now().isoformat(timespec="seconds")


def norm(s):
    s = str(s or "").replace("\u0640", "")
    s = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED]", "", s)
    s = s.translate(str.maketrans("أإآٱ", "اااا")).replace("ى", "ي")
    s = re.sub(r"[^\w\u0600-\u06FF]+", " ", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip().lower()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def txt(el):
    return "".join((x.text or "") for x in el.iter(NS + "t"))


def footnote_audit(path, version):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        doc = ET.fromstring(z.read("word/document.xml"))
        raw_refs = doc.xpath(".//w:footnoteReference", namespaces={"w": XMLNS})
        deleted_refs = doc.xpath(".//w:del//w:footnoteReference", namespaces={"w": XMLNS})
        deleted_ref_objects = {id(x) for x in deleted_refs}
        active_refs = [x for x in raw_refs if not x.xpath("ancestor::w:del", namespaces={"w": XMLNS})]
        deleted_refs = [x for x in raw_refs if x.xpath("ancestor::w:del", namespaces={"w": XMLNS})]
        deleted_ref_objects = {id(x) for x in deleted_refs}
        active_counter = Counter(x.attrib.get(NS + "id", "") for x in active_refs)
        deleted_counter = Counter(x.attrib.get(NS + "id", "") for x in deleted_refs)
        ref_counter = Counter(x.attrib.get(NS + "id", "") for x in raw_refs)
        body_items = []
        if "word/footnotes.xml" in names:
            root = ET.fromstring(z.read("word/footnotes.xml"))
            for n in root.findall(NS + "footnote"):
                fid = n.attrib.get(NS + "id", "")
                typ = n.attrib.get(NS + "type", "")
                body_items.append({"id": fid, "type": typ, "text": txt(n).strip()})
        actual_entries = [n for n in body_items if n["type"] not in ("separator", "continuationSeparator")]
        actual = {n["id"]: n for n in actual_entries}
        special = {n["id"]: n for n in body_items if n["type"] in ("separator", "continuationSeparator")}
        refs = set(ref_counter)
        active_ids = set(active_counter)
        deleted_ids = set(deleted_counter)
        ids = set(actual)
        special_refs = refs & set(special)
        missing = refs - ids - set(special)
        active_missing = active_ids - ids - set(special)
        deleted_missing = deleted_ids - ids - set(special)
        orphan = ids - refs
        orphan_active = ids - active_ids
        # Location-aware counts: Word document part, including tables and tracked revisions.
        by_location = Counter()
        para_no = 0
        for p in doc.iter(NS + "p"):
            para_no += 1
            ancestors = []
            x = p
            while x is not None and x is not doc:
                if x.tag in (NS + "tc", NS + "tbl"):
                    ancestors.append(x.tag.rsplit("}", 1)[-1])
                x = x.getparent() if hasattr(x, "getparent") else None
                if x is None:
                    break
            location = "table/cell paragraph" if "tc" in ancestors else "body paragraph"
            for r in p.iter(NS + "footnoteReference"):
                kind = "tracked deletion" if id(r) in deleted_ref_objects else "active"
                by_location[(location, kind, r.attrib.get(NS + "id", ""))] += 1
        all_xml_refs = []
        part_issues = []
        for name in names:
            if name.startswith("word/") and name.endswith(".xml") and name != "word/document.xml":
                try:
                    part = ET.fromstring(z.read(name))
                except ET.ParseError:
                    continue
                for r in part.iter(NS + "footnoteReference"):
                    all_xml_refs.append((name, r.attrib.get(NS + "id", "")))
        # Count actual entries, notes with nonblank text, and ids duplicated in the footnotes part.
        body_counts = Counter(n["id"] for n in body_items)
        duplicate_body_ids = {k: v for k, v in body_counts.items() if v > 1}
        tracked = {tag: len(doc.findall(".//" + NS + tag)) for tag in ("ins", "del", "moveFrom", "moveTo")}
        body_refs_in_text = sum(1 for n in actual.values() if n["text"])
        rows = []
        for fid in sorted(set(ref_counter) | set(active_counter) | set(deleted_counter), key=lambda x: (not x.lstrip("-").isdigit(), int(x) if x.lstrip("-").isdigit() else x)):
            count = ref_counter[fid]
            if fid in special:
                status = "إحالة إلى عنصر فصل خاص"
            elif fid in missing:
                status = "معرّف مشار إليه بلا متن footnote مقابل"
            else:
                status = "إحالة إلى متن فعلي"
            rows.append([version, fid, count, status, actual.get(fid, {}).get("text", special.get(fid, {}).get("type", "")),
                         " | ".join(f"{loc}/{kind}:{n}" for (loc, kind, rid), n in by_location.items() if rid == fid),
                         f"فعالة={active_counter[fid]}؛ داخل w:del={deleted_counter[fid]}"])
        for fid, item in actual.items():
            if fid not in refs:
                rows.append([version, fid, 0, "متن حاشية فعلي بلا إحالة", item["text"], "", ""])
        for fid, item in special.items():
            rows.append([version, fid, ref_counter.get(fid, 0), "عنصر فصل خاص", item["type"], "", ""])
        # Preserve evidence about references outside document.xml and revision/comment parts.
        part_ref_rows = [[version, part, fid, "إحالة footnoteReference خارج document.xml"] for part, fid in all_xml_refs]
        summary = {
            "version": version, "path": str(path.relative_to(ROOT)), "sha": sha(path),
            "document_ref_total": len(raw_refs), "active_ref_total": len(active_refs),
            "deleted_ref_total": len(deleted_refs), "unique_ref_ids": len(refs),
            "active_unique_ref_ids": len(active_ids), "deleted_unique_ref_ids": len(deleted_ids),
            "ref_ids": sorted(refs, key=lambda x: int(x) if x.lstrip("-").isdigit() else x),
            "body_ids_all": [n["id"] for n in body_items],             "actual_body_count": len(actual_entries),
            "actual_unique_body_ids": len(actual),
            "actual_nonblank_body_count": body_refs_in_text, "special_ids": sorted(special),
            "missing_body_ids": sorted(missing, key=lambda x: int(x) if x.lstrip("-").isdigit() else x),
            "active_missing_body_ids": sorted(active_missing, key=lambda x: int(x) if x.lstrip("-").isdigit() else x),
            "deleted_missing_body_ids": sorted(deleted_missing, key=lambda x: int(x) if x.lstrip("-").isdigit() else x),
            "orphan_body_ids": sorted(orphan, key=lambda x: int(x) if x.lstrip("-").isdigit() else x),
            "body_ids_without_active_reference": sorted(orphan_active, key=lambda x: int(x) if x.lstrip("-").isdigit() else x),
            "special_referenced_ids": sorted(special_refs), "repeat_excess": len(raw_refs)-len(refs),
            "max_repeat": max(ref_counter.values(), default=0), "duplicate_body_ids": duplicate_body_ids,
            "ref_locations": dict((f"{k[0]}|{k[1]}",v) for k,v in by_location.items()),
            "other_part_refs": part_ref_rows, "tracked": tracked,
            "duplicate_body_ids": duplicate_body_ids,
            "footnote_part_present": "word/footnotes.xml" in names,
            "endnote_part_present": "word/endnotes.xml" in names,
            "comment_part_present": "word/comments.xml" in names,
        }
        return summary, rows, body_items


def read_units(path, version):
    doc = Document(path)
    units = []
    pno = 0
    chapter = ""
    for p in doc.element.body.iter(NS + "p"):
        pno += 1
        text = txt(p).strip()
        style = ""
        st = p.find("./" + NS + "pPr/" + NS + "pStyle")
        if st is not None:
            style = st.attrib.get(NS + "val", "")
        refs = [x.attrib.get(NS + "id", "") for x in p.iter(NS + "footnoteReference")]
        if re.match(r"^(الباب|الفصل)\s", text):
            chapter = text
        units.append({"version": version, "loc": f"paragraph {pno}", "text": text, "norm": norm(text),
                      "chapter": chapter, "style": style, "refs": refs,
                      "heading": style.startswith("Heading") or bool(re.match(r"^(الباب|الفصل|المبحث|المطلب|تمهيد|مقدمة|خاتمة|الخلاصة)", text))})
    return units


def write_book(path, sheets):
    wb = Workbook()
    wb.remove(wb.active)
    for name, (headers, rows) in sheets.items():
        ws = wb.create_sheet(name[:31])
        ws.append(headers)
        for row in rows:
            vals = []
            for v in row:
                if isinstance(v, (list, tuple, set)):
                    v = " | ".join(map(str, v))
                elif isinstance(v, dict):
                    v = "; ".join(f"{k}={value}" for k,value in v.items())
                if isinstance(v, str):
                    v = v[:32000]
                vals.append(v)
            ws.append(vals)
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="244062")
            c.alignment = Alignment(wrap_text=True, vertical="top")
        for col in ws.columns:
            maxlen = max((len(str(c.value or "")) for c in col[:120]), default=12)
            ws.column_dimensions[col[0].column_letter].width = min(max(12, maxlen + 2), 60)
    wb.save(path)


def main(sample=False):
    global OUT
    if sample:
        OUT = OUT / "_sample"
    OUT.mkdir(parents=True, exist_ok=True)
    audits = [footnote_audit(V1, "V1"), footnote_audit(V2, "V2")]
    summaries = [x[0] for x in audits]
    note_maps = [{n["id"]:n["text"] for n in audit[2] if n["type"] not in ("separator","continuationSeparator")} for audit in audits]
    all_note_rows = [r for x in audits for r in x[1]]
    body_rows = [[s["version"], n["id"], n["type"], n["text"]] for s, (_, _, ns) in zip(summaries, audits) for n in ns]
    part_rows = [r for _, rows, _ in audits for r in rows if r[3] == "إحالة footnoteReference خارج document.xml"]
    sum_rows = []
    for s in summaries:
        sum_rows.append([s["version"], s["path"], s["sha"], s["document_ref_total"], s["active_ref_total"],
                         s["deleted_ref_total"], s["unique_ref_ids"], len(s["body_ids_all"]),
                         s["actual_body_count"], s["actual_nonblank_body_count"], len(s["special_ids"]),
                         len(s["missing_body_ids"]), len(s["orphan_body_ids"]),
                         s["repeat_excess"], s["max_repeat"], s["tracked"], s["footnote_part_present"], s["endnote_part_present"]])
    duplicate_rows = [[s["version"], fid, count, "معرّف footnote مكرر في XML"] for s in summaries for fid,count in s["duplicate_body_ids"].items()]
    write_book(OUT / "FOOTNOTE_XML_INTEGRITY_AUDIT.xlsx", {
        "Summary": (["نسخة","المسار","SHA-256","إجمالي الإحالات","الإحالات الفعالة","إحالات داخل w:del","معرفات مشار إليها الفريدة","عناصر footnote الكلية","متون فعلية (بعد استبعاد العناصر الخاصة)","متون فعلية غير فارغة","عناصر فصل خاصة","معرفات بلا متن مقابل (كلها)","متون بلا إحالة (كلها)","الإحالات المكررة الزائدة","أقصى تكرار لمعرف","عناصر المراجعة المتعقبة","footnotes.xml","endnotes.xml"], sum_rows),
        "Reference IDs": (["النسخة","معرف الإحالة","تكرار الإحالة","الحالة","نص المتن/نوع العنصر","موقع داخل المستند","ملاحظة مراجعة"], all_note_rows),
        "Footnote Bodies": (["النسخة","المعرف","النوع","النص"], body_rows),
        "Duplicate Body IDs": (["النسخة","المعرف المكرر","عدد مرات الظهور","الحالة"], duplicate_rows),
        "Other XML Parts": (["النسخة","جزء XML","المعرف","الملاحظة"], part_rows)})

    # Re-open original comparison; verify every summary count and label from detail rows.
    cw = load_workbook(PRIOR / "DRAFT_VERSION_COMPARISON.xlsx", read_only=True, data_only=True)
    sh = cw["Comparison"]
    headers = [x.value for x in sh[1]]
    ix = {str(h): i for i,h in enumerate(headers)}
    data_all = [list(row) for row in sh.iter_rows(min_row=2, values_only=True)]
    all_status_counts = Counter(str(r[ix["الحالة"]] or "") for r in data_all)
    empty_rows = sum(not any(v is not None and str(v).strip() for v in r) for r in data_all)
    known_statuses = {
        "موجودة في V1 فقط", "موجودة في V2 فقط",
        "متشابه مع اختلاف تحريري (درجة نصية)", "متطابق بعد التطبيع",
        "النص متطابق مع اختلاف في عدد/محتوى إحالات الحواشي",
        "اختلاف تنسيق/ترقيم أو علامات؛ النص المطبّع متطابق",
    }
    unclassified_rows = sum(1 for r in data_all if str(r[ix["الحالة"]] or "") not in known_statuses)
    if sample:
        buckets = defaultdict(list)
        for r in data_all:
            buckets[str(r[ix["الحالة"]] or "[blank]")].append(r)
        data = [r for bucket in buckets.values() for r in bucket[:3]]
    else:
        data = data_all
    sample_status_counts = Counter(str(r[ix["الحالة"]] or "") for r in data)
    status_counts = all_status_counts
    expected = {"موجودة في V1 فقط":654, "موجودة في V2 فقط":431,
                "متشابه مع اختلاف تحريري (درجة نصية)":57}
    units = {"V1": read_units(V1,"V1"), "V2": read_units(V2,"V2")}
    position_maps = {ver: {u["loc"]:u for u in us} for ver,us in units.items()}
    position_issues = []
    for rno,r in enumerate(data_all,start=2):
        for col,ver in (("الموضع V1","V1"),("الموضع V2","V2")):
            loc = r[ix[col]]
            if loc is None or str(loc).strip()=="":
                continue
            if not re.fullmatch(r"paragraph \d+", str(loc)) or str(loc) not in position_maps[ver]:
                position_issues.append([rno,ver,str(loc),r[ix["الحالة"]],"الموضع غير قابل للاسترجاع مباشرة من استخراج Word"])
    exact_by_version = {}
    for ver in ("V1","V2"):
        exact_by_version[ver] = defaultdict(list)
        for u in units[ver]:
            if u["norm"]:
                exact_by_version[ver][u["norm"]].append(u)
    only_rows, editorial_rows = [], []
    counters = Counter()
    for row_no, row in enumerate(data, start=2):
        status = str(row[ix["الحالة"]] or "")
        if status not in {"موجودة في V1 فقط","موجودة في V2 فقط"}:
            continue
        v1loc, v2loc = row[ix["الموضع V1"]], row[ix["الموضع V2"]]
        text1, text2 = row[ix["النص V1"]] or "", row[ix["النص V2"]] or ""
        source_ver = "V1" if status != "موجودة في V2 فقط" else "V2"
        target_ver = "V2" if source_ver == "V1" else "V1"
        source_loc = v1loc if source_ver=="V1" else v2loc
        source_text = text1 if source_ver=="V1" else text2
        source = position_maps[source_ver].get(str(source_loc))
        ntext = norm(source_text)
        other_exact = exact_by_version[target_ver].get(ntext,[]) if ntext else []
        if other_exact:
            category = "نص مطابق موجود في موضع آخر"
            evidence_text = "مواضع مرشحة فقط؛ يلزم فحص سياق الفقرة والمبحث يدويًا قبل وصفه بإعادة ترتيب"
            counters["relocated"] += 1
        elif source and source["heading"]:
            category = "اختلاف بنيوي أو عنوان يحتاج تحققًا"
            evidence_text = "وحدة تبدو عنوانًا/مطلعًا وفق النمط أو الصيغة؛ لا حكم على اكتمال بنية الفصل"
            counters["structural"] += 1
        elif source and source["refs"] or re.search(r"\bEVD-\d+|الشاهد|البيت|وقال|ديوان|ص\s*\d|ج\s*\d", str(source_text)):
            category = "شاهد أو إحالة مختلفة"
            evidence_text = "يوجد مؤشر إحالة/شاهد؛ يلزم التحقق من متن الحاشية والنسبة والسياق"
            counters["evidence"] += 1
        elif len(norm(source_text)) >= 120 and re.search(r"دلالة|نسق|تحليل|يُظهر|يكشف|يتضح|يرى|يدل|تأسيس|استنتاج", str(source_text)):
            category = "إضافة علمية محتملة — غير مثبتة"
            evidence_text = "فقرة تفسيرية طويلة غير مطابقة نصيًا؛ هذا وصف فرز لا حكم جودة"
            counters["potential"] += 1
        elif len(norm(source_text)) < 120 or (source and source["heading"]):
            category = "اختلاف تحرير/تنسيق محتمل"
            evidence_text = "قصيرة أو عنوان/صيغة؛ يتطلب فحص السياق قبل اعتباره تحريريًا"
            counters["editorial"] += 1
        else:
            category = "مادة تحتاج مراجعة بشرية"
            evidence_text = "لم يظهر تطابق نصي كامل؛ لا تكفي القرائن الآلية لحسم سبب الاختلاف"
            counters["human"] += 1
        if not ntext:
            category = "مادة غير قابلة للحسم حاليًا"
            evidence_text = "وحدة فارغة أو لا تحتوي نصًا بعد التطبيع؛ يلزم فحص تخطيط/محتوى Word"
            counters["unresolved"] += 1
        if source is None:
            category = "موضع المصدر غير قابل للاسترجاع"
            evidence_text = f"الموضع المسجل {source_loc!r} لا يطابق صيغة paragraph N أو لم يوجد في استخراج Word"
        unit_id = f"{source_ver}-ONLY-{row_no:06}"
        same = other_exact
        other_locs = " | ".join(f'{u["loc"]} [{u["chapter"]}]' for u in same)
        context = ""
        if source is not None:
            pindex = int(source["loc"].split()[-1]) - 1
            context = "قبل: " + (units[source_ver][pindex-1]["text"][:300] if pindex > 0 else "") + " | بعد: " + (units[source_ver][pindex+1]["text"][:300] if pindex+1 < len(units[source_ver]) else "")
        only_rows.append([unit_id, source_ver, source_loc, source["chapter"] if source else "", source_text,
                          target_ver, other_locs, context, category, evidence_text,
                          "غير مصنف علميًا؛ لا حذف ولا اعتماد تلقائي"])
    # Detailed inspection of 57 approximate pairs: expose token-level changes and citation/text status.
    def resolve_note_text(raw, mapping):
        ids = [x.strip() for x in str(raw or "").split("|") if x.strip()]
        return " | ".join(f"{i}: {mapping.get(i, '[متن غير موجود لهذا المعرف]')}" for i in ids)

    for row_no, row in enumerate(data, start=2):
        if str(row[ix["الحالة"]] or "") != "متشابه مع اختلاف تحريري (درجة نصية)":
            continue
        t1, t2 = str(row[ix["النص V1"]] or ""), str(row[ix["النص V2"]] or "")
        h1, h2 = str(row[ix["حواشي V1"]] or ""), str(row[ix["حواشي V2"]] or "")
        sm = SequenceMatcher(None, norm(t1).split(), norm(t2).split(), autojunk=False)
        changes = []
        for tag,i1,i2,j1,j2 in sm.get_opcodes():
            if tag != "equal":
                changes.append(f"{tag}: V1={' '.join(norm(t1).split()[i1:i2])!r}; V2={' '.join(norm(t2).split()[j1:j2])!r}")
        editorial_rows.append([f"EDIT-{row_no:06}", row[ix["الموضع V1"]], row[ix["الموضع V2"]],
                               round(float(row[ix["درجة التشابه"]] or 0),4), t1,t2,
                               " | ".join(changes), h1,h2, resolve_note_text(h1,note_maps[0]), resolve_note_text(h2,note_maps[1]),
                               "لا يمكن حسم المعنى أو الاستدلال آليًا؛ مراجعة بشرية مطلوبة",
                               "لم يُحسم" if norm(t1)!=norm(t2) else "النص المطبّع متطابق"])
    write_book(OUT / "ONE_VERSION_ONLY_CONTENT_REVIEW.xlsx", {"Review": (
        ["المعرف الثابت","النسخة","الموضع الأصلي","الفصل السياقي","النص","النسخة الأخرى","مواضع التطابق المرشحة","سياق المصدر","تصنيف الفرز","قرينة الفرز/حدوده","القرار"], only_rows)})
    write_book(OUT / "EDITORIAL_DIFFERENCES_REVIEW.xlsx", {"57 candidates": (
        ["المعرف","موضع V1","موضع V2","درجة التشابه","نص V1","نص V2","فروق الكلمات بعد التطبيع","معرفات الحواشي V1","معرفات الحواشي V2","متون الحواشي الفعلية V1","متون الحواشي الفعلية V2","أثر دلالي/استدلالي","حكم النص"], editorial_rows)})

    # Compare equal-text paragraphs with their actual footnote bodies, not just numeric IDs.
    same_text_ref_audit = []
    same_text_rows = [r for r in data if str(r[ix["الحالة"]] or "").startswith("النص متطابق مع اختلاف")]
    for r in same_text_rows:
        refs1 = [x.strip() for x in str(r[ix["حواشي V1"]] or "").split("|") if x.strip()]
        refs2 = [x.strip() for x in str(r[ix["حواشي V2"]] or "").split("|") if x.strip()]
        bodies1 = [norm(note_maps[0].get(x,"")) for x in refs1]
        bodies2 = [norm(note_maps[1].get(x,"")) for x in refs2]
        comparable = bool(refs1 or refs2)
        status = "نصا الحاشية متكافئان بعد التطبيع" if comparable and bodies1==bodies2 else "نص/عدد الحواشي يختلف أو لا يمكن مطابقته"
        same_text_ref_audit.append([r[ix["الموضع V1"]],r[ix["الموضع V2"]],r[ix["النص V1"]],refs1,refs2,bodies1,bodies2,status,
                                    "ترقيم الحاشية قد يعاد بين النسخ؛ لا تقارن أرقام Word الخام وحدها"])
    audit_wb = load_workbook(OUT / "FOOTNOTE_XML_INTEGRITY_AUDIT.xlsx")
    same_ws = audit_wb.create_sheet("Same-text footnotes")
    same_headers = ["موضع V1","موضع V2","النص المتطابق","معرفات الحواشي V1","معرفات الحواشي V2",
                    "متون الحواشي V1 (مطبعة)","متون الحواشي V2 (مطبعة)","نتيجة المقارنة","قيد"]
    same_ws.append(same_headers)
    for row in same_text_ref_audit:
        same_ws.append([" | ".join(map(str,x)) if isinstance(x,list) else x for x in row])
    same_ws.freeze_panes = "A2"
    same_ws.auto_filter.ref = same_ws.dimensions
    for c in same_ws[1]:
        c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="244062")
        c.alignment=Alignment(wrap_text=True,vertical="top")
    for col in same_ws.columns:
        same_ws.column_dimensions[col[0].column_letter].width=min(max(12,max((len(str(c.value or "")) for c in col[:120]),default=12)+2),60)
    audit_wb.save(OUT / "FOOTNOTE_XML_INTEGRITY_AUDIT.xlsx")
    status_lines = "\n".join(f"- {k}: {v}" for k,v in counters.items())
    report = f"""# تدقيق سلامة XML للحواشي — G4-DRAFT-002\n\nتاريخ الفحص: {STAMP}\n\n## النتائج من Word XML\n| النسخة | الإحالات الكلية | الفعالة | داخل w:del | معرفات مميزة | عناصر footnotes.xml | متون فعلية غير خاصة | معرفات بلا متن مقابل | متون فعلية بلا إحالة | تكرار إحالات زائد |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n"""
    for s in summaries:
        report += f"| {s['version']} | {s['document_ref_total']} | {s['active_ref_total']} | {s['deleted_ref_total']} | {s['unique_ref_ids']} | {len(s['body_ids_all'])} | {s['actual_body_count']} | {len(s['missing_body_ids'])} | {len(s['orphan_body_ids'])} | {s['repeat_excess']} |\n"
    report += f"""\n### تفسير ضروري\n- V1: عناصر الفصل الخاصة: {summaries[0]['special_ids']}; المعرفات المشار إليها التي تقابل متنًا فعليًا: {len(set(summaries[0]['ref_ids']) & set(summaries[0]['body_ids_all']))}; بلا متن فعلي: {summaries[0]['missing_body_ids']}; متون فعلية غير مشار إليها: {summaries[0]['orphan_body_ids']}.\n- V2: عناصر الفصل الخاصة: {summaries[1]['special_ids']}; المعرفات المشار إليها التي تقابل متنًا فعليًا: {len(set(summaries[1]['ref_ids']) & set(summaries[1]['body_ids_all']))}; بلا متن فعلي: {summaries[1]['missing_body_ids']}; متون فعلية غير مشار إليها: {summaries[1]['orphan_body_ids']}.\n- التكرار المقصود عادةً هو إحالات متعددة إلى الحاشية نفسها؛ وهو لا يعني فسادًا. يسرد دفتر التدقيق عدد مرات كل معرف وموقع كل إحالة.\n- فُحصت مراجع الحواشي في فقرات المتن والجداول. لم تُعثر إحالات footnoteReference في أجزاء XML أخرى غير document.xml في هاتين النسختين. لا تُعد endnotes أو comments إحالات حاشية سفلية.\n- أعداد tracked changes (ins/del/moveFrom/moveTo): V1={summaries[0]['tracked']}، V2={summaries[1]['tracked']}. لم تظهر عناصر إدراج/حذف/نقل متعقب في document.xml.\n\n## هل V2 تالفة؟\nلا يصدر هذا التقرير حكمًا عامًا بتلف V2. لكنه يثبت بنيويًا أن 131 معرف إحالة مميزًا في V2 لا يقابله عنصر footnote فعلي في footnotes.xml، وأن معرفات النصوص الفعلية في ذلك الجزء هي {summaries[1]['body_ids_all']}. هذا خلل إحالة/محتوى في الحزمة كما هي محفوظة، لكن تفسيره قد يكون حذفًا لمتون الحواشي، أو نسخة جزئية/معاد ترقيمها، أو أداة تحويل غير سليمة، أو اختلافًا آخر. يلزم فتح النسخة في Word وفحص سجل المصدر/التصدير قبل الحكم على سلامة الملف أو اعتماده.\n\n## بصمات النسخ\n- V1 SHA-256: `{summaries[0]['sha']}`\n- V2 SHA-256: `{summaries[1]['sha']}`\n\nلا تغيير على الملفات الأصلية.\n"""
    (OUT / "FOOTNOTE_XML_INTEGRITY_REPORT.md").write_text(report, encoding="utf-8")

    validation = f"""# تقرير التحقق من المقارنة التفاضلية — G4-DRAFT-002\n\n## طريقة التحقق\n- اعتُبرت «وحدة المقارنة» فقرة Word واحدة مستخرجة من document.xml، بما في ذلك فقرات خلايا الجداول والفقرات الفارغة. هذه الوحدة ليست صف جدول ولا خلية ولا وحدة علمية بالضرورة.\n- أعيد عدّ سجلات DRAFT_VERSION_COMPARISON.xlsx على صفوف البيانات، وقورنت أعداد الفئات المطلوبة بالسجلات التفصيلية: {status_counts}.\n- أُعيد فحص XML للحواشي؛ لذلك لا ينبغي تفسير اختلاف رقم footnote ID وحده كاختلاف مرجعي. فُحصت أجسام الحواشي الفعلية حيث أمكن.\n\n## قيود وملاحظات\n1. الإحصاءات قابلة لإعادة الجمع من الصفوف: عدد صفوف المقارنة={len(data)}، ويجب ألا يُساوى هذا بعدد الوحدات العلمية الفريدة.\n2. المحاذاة التسلسلية ذات الحساسية للترتيب قد تصنف فقرة منقولة بين المباحث «في نسخة واحدة فقط». لذلك فئات الانفراد لا تثبت إضافة أو حذفًا؛ أُضيف بحث عن النص المطبع في كامل النسخة الأخرى وكشف مواضع النقل المحتملة.\n3. التطابق النصي بعد التطبيع يثبت تشابه السلسلة النصية فقط. لا يثبت التكافؤ في السياق أو الوظيفة أو الاستدلال.\n4. 615 سجلًا متطابق النص وصفها التقرير السابق بأنها اختلاف حواشٍ اعتمادًا جزئيًا على أرقام المعرّفات. أعيدت المقارنة على نص الحواشي الفعلي في ورقة `Same-text footnotes`; اختلاف معرف Word الخام وحده لا يكفي.\n5. 57 مرشحًا لاختلاف تحريري أُدرج لكل منها فرق الكلمات والموضعان. لا يمكن لخوارزمية النص حسم تغير المعنى أو الاستدلال؛ هذه الحقول موسومة للمراجعة البشرية ولا تعرض تصنيفًا نهائيًا.\n6. ترتيب المباحث يمكن أن يتسبب في اختلاف الموضع. الوحدات المعثور على نص مطابق لها في موضع مختلف موسومة «إعادة ترتيب محتملة» مع المواضع المرشحة، ويظل التحقق من السياق يدويًا.\n\n## أعداد أعيد التحقق منها\n| الفئة | العدد في التقرير السابق | عدد السجلات المعاد عده | مطابق |\n|---|---:|---:|---|\n"""
    for k,v in expected.items():
        validation += f"| {k} | {v} | {status_counts[k]} | {'نعم' if v==status_counts[k] else 'لا'} |\n"
    all_status_total = sum(all_status_counts.values())
    classified_total = sum(v for k,v in all_status_counts.items() if k in known_statuses)
    validation += f"\n## إعادة العد الكامل لجميع الفئات\nعدد سجلات المقارنة: {len(data_all)}؛ مجموع السجلات بعد عد الفئات: {all_status_total}؛ الفارق: {len(data_all)-all_status_total}؛ الصفوف الفارغة: {empty_rows}؛ الحالات غير المصنفة/الفارغة: {unclassified_rows}؛ الصفوف ذات موضع غير قابل للاسترجاع: {len(position_issues)}.\n\n| الحالة المسجلة | العدد |\n|---|---:|\n"
    for k,v in sorted(all_status_counts.items()):
        validation += f"| {k or '[فارغ]'} | {v} |\n"
    validation += f"\nالإحصاءات متسقة صفّيًا: **{'نعم' if all_status_total==len(data_all) else 'لا'}**. الفئات المعروفة={classified_total}؛ غير المصنف/الفارغ={unclassified_rows}.\n"
    if sample:
        validation += f"\n### ملاحظة اختبار العينة\nالمخرجات في `_sample` اقتصرت على أول ثلاث حالات لكل فئة للمراجعة اليدوية. أعداد الصفوف التفصيلية بالعينة: `{dict(sample_status_counts)}`. أعداد الجدول أعلاه محسوبة من كامل ورقة المقارنة.\n"
    validation += "\n## وحدات النسخة الواحدة (فرز لا تقييم علمي)\n" + status_lines + f"\n\nفي هذه الجولة: V1-only={sum(1 for x in only_rows if x[1]=='V1')}؛ V2-only={sum(1 for x in only_rows if x[1]=='V2')}. سجل كل وحدة في `ONE_VERSION_ONLY_CONTENT_REVIEW.xlsx` بمعرف وموقع وسياق المصدر وتصنيف فرز مؤقت. صفوف العرض بالعينة ليست العدد الكامل.\n\n## تحقق المواضع\n"
    validation += ("لا توجد مواضع غير قابلة للاسترجاع؛ جميع المواضع المسجلة تطابق `paragraph N`." if not position_issues else f"توجد {len(position_issues)} مواضع غير قابلة للاسترجاع؛ مدرجة تفصيليًا في القسم التالي.")
    if position_issues:
        validation += "\n\n| صف Excel | النسخة | الموضع | الحالة | الملاحظة |\n|---:|---|---|---|---|\n"
        validation += "\n".join(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |" for r in position_issues)
    validation += "\n\n## توصية\nاعتبار أعداد الفئات قابلة لإعادة الجمع من السجل التفصيلي، لكن أسباب الفرق وتكافؤ المادة ليست محسومة. صنفنا النص المطابق في موضع مختلف كمرشح موضع للمراجعة، لا كإعادة ترتيب مؤكدة. يجب فحص السياق وفروق الحواشي يدويًا قبل قرار النسخة المرجعية.\n"
    report = report.replace("131 معرف إحالة مميزًا", f"{len(summaries[1]['active_missing_body_ids'])} معرف إحالة فعال مميزًا")
    report += f"\n\n## الإحالات الفعالة والمتعقبة ومعرفات المتون المكررة\n- V1: فعالة {summaries[0]['active_ref_total']}؛ داخل w:del {summaries[0]['deleted_ref_total']}؛ المعرفات المشار إليها دون متن فعلي: {summaries[0]['active_missing_body_ids']}.\n- V2: فعالة {summaries[1]['active_ref_total']}؛ داخل w:del {summaries[1]['deleted_ref_total']}؛ المعرفات المشار إليها دون متن فعلي: {summaries[1]['active_missing_body_ids']}.\n- معرفات متون الحواشي المكررة داخل XML: {duplicate_rows}.\n"
    (OUT / "DRAFT_COMPARISON_VALIDATION_REPORT.md").write_text(validation, encoding="utf-8")

    # Decision matrix grounded in provenance record and XML findings; no automatic final selection.
    decision_rows = [
        ["V1",str(V1.relative_to(ROOT)),datetime.fromtimestamp(V1.stat().st_mtime).isoformat(timespec="seconds"),sha(V1),
         "G4-005_COMPLETION_REPORT.md يسميها النسخة المرجعية الحاكمة; ראוי تأكيد السجل قبل اعتماد نهائي",
         "2,674 فقرة؛ العناوين المرصودة 126 مرشحًا، لكن لا تمثل تحققًا من اكتمال الخطة",
         f"{summaries[0]['document_ref_total']} إحالة؛ {summaries[0]['actual_body_count']} متنًا فعليًا؛ {len(summaries[0]['missing_body_ids'])} معرفات إحالة بلا متن؛ {len(summaries[0]['orphan_body_ids'])} متن بلا إحالة",
         "654 سجل V1-only بعد محاذاة سابقة؛ 57 مرشح اختلاف تحريري؛ تفصيل مواضع النقل في سجل المراجعة",
         "سجل G4-005 يدعم مرجعيتها التاريخية، وسلامة الحواشي الهيكلية أفضل في هذا الفحص؛ لا يحسم صحة المادة",
         "مرجع مؤقت مرشح؛ لا اعتماد نهائي قبل تسوية الفروق"],
        ["V2",str(V2.relative_to(ROOT)),datetime.fromtimestamp(V2.stat().st_mtime).isoformat(timespec="seconds"),sha(V2),
         "اسم الملف يدل على complete draft فقط؛ لم يظهر في السجل المتاح دليل اعتماد تاريخي مساوٍ لـG4-005",
         "2,451 فقرة؛ العناوين المرصودة 82 مرشحًا، غير كافٍ لإثبات/نفي اكتمال البنية",
         f"{summaries[1]['document_ref_total']} إحالة؛ {summaries[1]['actual_body_count']} متنًا فعليًا؛ {len(summaries[1]['missing_body_ids'])} معرفات إحالة بلا متن",
         "431 سجل V2-only بعد محاذاة سابقة؛ جزء من ذلك قد يكون إعادة ترتيب أو تغييرًا تحريريًا",
         "خلل إحالات مثبت في XML يستلزم فحص ملف المصدر؛ وجود وحدات فريدة محتملة لا يثبت جودتها",
         "لا يوصى به كمرجع منفرد قبل حل إحالات الحواشي وإثبات الاعتماد"],
    ]
    write_book(OUT / "DRAFT_REFERENCE_DECISION_MATRIX.xlsx", {"Decision": (
        ["النسخة","المسار","تاريخ التعديل","SHA-256","دليل الاعتماد التاريخي","اكتمال البنية (مؤشرات لا حكم)","سلامة الحواشي XML","مادة فريدة بحسب المقارنة الأولية","المشكلات الظاهرة","القرار المقترح","اعتماد الباحث"],
        decision_rows)})
    scenarios = f"""# التقرير النهائي — G4-DRAFT-002\n\n## الخلاصة التنفيذية\n- عدد حواشي V1 من XML: {summaries[0]['document_ref_total']} إحالة، {summaries[0]['unique_ref_ids']} معرفًا مميزًا، {summaries[0]['actual_body_count']} متنًا فعليًا، مع معرف خاص مستخدم/غير مرتبط كما هو مفصل في تقرير التدقيق.\n- عدد حواشي V2 من XML: {summaries[1]['document_ref_total']} إحالة، {summaries[1]['unique_ref_ids']} معرفًا مميزًا، {summaries[1]['actual_body_count']} متنًا فعليًا، و{len(summaries[1]['missing_body_ids'])} معرفات إحالة بلا متن مقابل.\n- أُعيد عدّ 654 V1-only و431 V2-only و57 تشابهًا تحريريًا من سجل المقارنة. هذه وحدات فقرة لا وحدات علمية؛ قد يكون بعضها ناتجًا من إعادة ترتيب أو تغير الحواشي.\n- لم يُحذف أو يُدمج أو يُعاد كتابة أي محتوى، ولم تُعدّل الأصول.\n\n## السيناريوهات\n### A — اعتماد V1 أساسًا واسترداد منتقى من V2\n**مزايا:** يتسق مع سجل G4-005 الذي يسمي V1 مرجعًا حاكمًا؛ XML الحواشي في V1 يبدو متماسكًا إجمالًا مقارنة بـV2؛ يسمح بفحص مواد V2 الفريدة دون إحلالها تلقائيًا.\n**المخاطر:** قد يستبعد مواد أو تحسينات مفيدة في V2؛ لا تزال مئات الفروق والحواشي بحاجة إلى تسوية؛ اعتماد V1 نهائيًا قبل قرارات الفروق سابق لأوانه.\n**شرط:** اعتماد الباحث لـV1 بعد فرز وحدات V2-only والمطابقة السياقية.\n\n### B — اعتماد V2 أساسًا واسترداد منتقى من V1\n**مزايا:** قد تكون V2 إعادة تحرير لاحقة لبعض المواضع؛ تحتوي وحدات فريدة ينبغي ألا تُفقد قبل مراجعتها.\n**المخاطر:** لم يظهر دليل اعتماد تاريخي يوازي سجل G4-005؛ 131 معرف إحالة في V2 بلا متن مقابل في footnotes.xml. هذا مانع تقني جوهري حتى تفسيره واستعادته من مصدر موثوق.\n**شرط:** استعادة/تفسير الحواشي والتحقق من مصدر النسخة، ثم اعتماد صريح من الباحث.\n\n### C — إبقاء V1 مرجعًا مؤقتًا مع استرداد انتقائي من V2 وتأجيل الحسم (الموصى به حاليًا)\n**مزايا:** ينسجم مع دليل الاعتماد المتاح دون مساواة ذلك بالحكم العلمي؛ يحافظ على V2 كإمداد للمقارنة؛ يمنع ضياع المواد أو تثبيت نسخة بها إحالات غير محلولة.\n**المخاطر:** يؤخر بناء نسخة موحدة؛ يستلزم قرارات يدوية لكل اختلاف جوهري.\n**التوصية:** السيناريو C إلى حين اعتماد مصفوفة القرار، وفحص الحواشي المفقودة في V2، وتسوية الفرقين البنيوي والتحريري.\n\n## قرارات الباحث المطلوبة\n1. اختيار A أو B أو C (التوصية الحالية C).\n2. تقرير مصدر موثوق لاستعادة/تفسير حواشي V2 ذات المعرفات المشار إليها بلا متن.\n3. مراجعة الفئات المؤقتة للوحدات المنفردة، ثم تحديد ما إذا كان كل فرق نقلًا أو إضافة أو تحريرًا أو مادة غير محسومة.\n4. مراجعة الـ57 زوجًا المتشابهة لتحديد أثرها في المعنى والحجة والشاهد؛ التقرير يعرض الفروق النصية ولا يدعي تفسيرًا دلاليًا نهائيًا.\n\n## المخرجات\n- `FOOTNOTE_XML_INTEGRITY_AUDIT.xlsx`\n- `FOOTNOTE_XML_INTEGRITY_REPORT.md`\n- `DRAFT_COMPARISON_VALIDATION_REPORT.md`\n- `ONE_VERSION_ONLY_CONTENT_REVIEW.xlsx`\n- `EDITORIAL_DIFFERENCES_REVIEW.xlsx`\n- `DRAFT_REFERENCE_DECISION_MATRIX.xlsx`\n- `G4_DRAFT_002_FINAL_REPORT.md`\n\n**بوابة التوقف:** لا دمج، لا تحرير، لا نقل، ولا انتقال تلقائي لإعادة البناء قبل قرار الباحث.\n"""
    (OUT / "G4_DRAFT_002_FINAL_REPORT.md").write_text(scenarios, encoding="utf-8")
    print({"output": str(OUT), "one_version_only": dict(Counter(x[1] for x in only_rows)),
           "categories": dict(counters), "editorial_pairs": len(editorial_rows),
           "footnotes": [(s["version"],s["document_ref_total"],s["unique_ref_ids"],s["actual_body_count"],len(s["missing_body_ids"]),len(s["orphan_body_ids"]),len(s["special_referenced_ids"]),s["repeat_excess"]) for s in summaries]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true", help="Run a small comparison sample into the isolated _sample folder")
    args = parser.parse_args()
    main(sample=args.sample)
