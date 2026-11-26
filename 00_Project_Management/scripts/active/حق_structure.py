import os

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'

print("=== MASTER_RESEARCH_PROJECT structure ===")
for item in os.listdir(base):
    full = os.path.join(base, item)
    if os.path.isdir(full):
        print(f"[DIR] {item}/")
        for sub in os.listdir(full):
            sub_full = os.path.join(full, sub)
            if os.path.isdir(sub_full):
                files = os.listdir(sub_full)
                print(f"  {sub}/ -> {len(files)} files")
            else:
                print(f"  {sub} (file, {os.path.getsize(sub_full)} bytes)")
    else:
        print(f"[FILE] {item} ({os.path.getsize(full)} bytes)")
