import os

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'

print("=== Project Structure ===")
for root, dirs, files in os.walk(base):
    # Skip .venv
    if '.venv' in root:
        continue
    
    # Calculate relative path
    rel_path = os.path.relpath(root, base)
    if rel_path == '.':
        print("MASTER_RESEARCH_PROJECT/")
    else:
        print(f"  {rel_path}/")
    
    for f in sorted(files):
        full = os.path.join(root, f)
        size = os.path.getsize(full)
        print(f"    {f} ({size:,} bytes)")

print("\n=== G4-006 QC Directory Status ===")
qc_dir = os.path.join(base, '06_G4_FIELD_VERIFICATION', '06_G4_FINAL_QUALITY_CONTROL')
if os.path.exists(qc_dir):
    files = os.listdir(qc_dir)
    print(f"Exists: YES - Files: {files}")
else:
    print("Exists: NO")
