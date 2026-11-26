import os
import sys
import hashlib
import datetime

sys.stdout.reconfigure(encoding='utf-8')

roots_to_scan = [
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT",
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال",
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT",
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه"
]

def get_sha256(fp):
    try:
        h = hashlib.sha256()
        with open(fp, 'rb') as f:
            while chunk := f.read(65536):
                h.update(chunk)
        return h.hexdigest().upper()
    except Exception as e:
        return f"ERROR: {e}"

inventory = []
seen = set()

# Targeted files and folders
for root_target in roots_to_scan:
    if not os.path.exists(root_target):
        continue
    for root, dirs, files in os.walk(root_target):
        # Skip heavy node_modules, .venv, git
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '.venv', '__pycache__', 'AppData']]
        for f in files:
            fp = os.path.join(root, f)
            if fp in seen:
                continue
            seen.add(fp)
            
            # Filter relevant files: docx, xlsx, md, txt, json, csv, py
            ext = os.path.splitext(f)[1].lower()
            if ext not in ['.docx', '.xlsx', '.md', '.txt', '.json', '.csv', '.odt']:
                continue
            
            # Check relevance
            fl = f.lower()
            rl = root.lower()
            is_relevant = any(k in fl or k in rl for k in [
                'g0', 'g1', 'g2', 'g3', 'master', 'thesis', 'reference', 'diagnosis', 'comparative',
                'methodology', 'chapter', 'الفصل', 'التمهيد', 'الخطة', 'الباب', 'مراجع', 'مسودة', 'سجل'
            ])
            if not is_relevant and not any(k in fl for k in ['baseline', 'audit', 'inventory', 'manifest']):
                continue
                
            sz = os.path.getsize(fp)
            mtime = datetime.datetime.fromtimestamp(os.path.getmtime(fp)).strftime('%Y-%m-%d %H:%M:%S')
            sha = get_sha256(fp) if sz < 30 * 1024 * 1024 else "SKIPPED_LARGE"
            
            # Phase classification
            phase = "أصول الأطروحة"
            if "00_control" in rl or "project_baseline" in rl or "g0" in fl:
                phase = "G0 - الضبط والتحكم / الأصول"
            elif "03_g1" in rl or "g1_" in fl or "g1-" in fl:
                phase = "G1 - تشخيص المخطوطة"
            elif "04_g2" in rl or "g2_" in fl or "g2-" in fl or "comparative" in fl:
                phase = "G2 - دراسات مقارنة"
            elif "05_g3" in rl or "g3_" in fl or "g3-" in fl or "methodology" in fl:
                phase = "G3 - التصميم المنهجي"
            elif "فصل" in fl or "التمهيد" in fl or "الباب" in fl:
                phase = "فصول الأطروحة (مسودات)"
            elif "04_logs" in rl:
                phase = "سجلات النظام (Logs)"
                
            inventory.append({
                "name": f,
                "path": fp,
                "phase": phase,
                "ext": ext,
                "size": sz,
                "mtime": mtime,
                "sha256": sha
            })

print(f"Total collected relevant files: {len(inventory)}")
with open(r"c:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\inventory_raw.json", "w", encoding="utf-8") as jf:
    import json
    json.dump(inventory, jf, ensure_ascii=False, indent=2)
print("Saved inventory_raw.json")
